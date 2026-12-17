"""Inventory the built bilingual textbook without executing examples."""

import argparse
import ast
import builtins
from collections import Counter, defaultdict
from difflib import SequenceMatcher
import hashlib
import json
from pathlib import Path
import re
import runpy
from urllib.parse import unquote, urljoin, urlsplit

from classic_html import Document, section_number
from import_classic import read_json, write_json
from validate_classic import app_document, built_path

BOOK = runpy.run_path("scripts/check-python.py")
REPORT = Path("reports/full-content-audit.json")
CACHE = Path(".temp/phase41-structure-detail.json")
HEADING = {"h1", "h2", "h3", "h4", "h5", "h6"}
INERT = {"script", "style", "button"}
OUTSIDE = re.compile(r"\b(urlopen|requests|socket|urllib|open\(|subprocess|sqlite3\.connect|pathlib|multiprocessing)\b")
PLACEHOLDER = re.compile(r"\bTODO\b|原文待补充|待补充|not yet written", re.I)
EXERCISE = re.compile(r"\b(exercise|example)\b|示例|练习", re.I)


def compact(text):
    return " ".join(text.split())


def code_ast(source):
    try:
        tree = ast.parse(source)
    except SyntaxError:
        return source.rstrip()
    for node in ast.walk(tree):
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef, ast.Module)):
            if ast.get_docstring(node, clean=False) is not None:
                node.body.pop(0)
    return ast.dump(tree, include_attributes=False)


def code_item(text, language):
    source = text.strip("\r\n")
    normalized_source = re.sub(r"^[ \u00a0]+", lambda m: m[0].replace("\u00a0", " "), source, flags=re.M)
    prompts = bool(re.search(r"^>>>", source, re.M))
    kind = language or ("sql" if source.startswith("sqlite>") else
                        "python" if prompts or re.search(r"^(?:def |class |import |from )", source, re.M)
                        else "unlabeled")
    dependencies = None
    if kind in ("py", "python"):
        if prompts:
            kind = "python_repl"
            entries = BOOK["parse_doctest_block"](normalized_source)
            key = [code_ast(item.source) for item in entries]
            outputs = [item.expected.strip().replace("\u00a0", " ") for item in entries]
        else:
            try:
                tree = ast.parse(normalized_source)
                known = BOOK["_collect_assigned_names"](normalized_source) | set(dir(builtins))
                dependencies = sorted({node.id for node in ast.walk(tree)
                                       if isinstance(node, ast.Name) and isinstance(node.ctx, ast.Load)
                                       and node.id not in known})
                kind = "python_with_possible_prerequisites" if dependencies else "python_standalone_candidate"
            except SyntaxError:
                kind = "python_fragment"
            key, outputs = [code_ast(normalized_source)], []
    else:
        key, outputs = [source], []
    return {
        "kind": kind, "source": source,
        "fingerprint": hashlib.sha256(json.dumps(key, ensure_ascii=False).encode()).hexdigest(),
        "outputs": outputs,
        "possible_prerequisites": dependencies,
        "expected_exception": bool(re.search(r"Traceback \(|\b\w+(?:Error|Exception):", source)),
        "external_or_file": bool(OUTSIDE.search(source)),
    }


def inspect(doc, initial):
    groups = defaultdict(lambda: defaultdict(list))
    current = initial
    identifiers = set()

    def walk(node, language="", supplement=None):
        nonlocal current
        if node.tag in INERT:
            return
        if node.attrs.get("id"):
            identifiers.add(node.attrs["id"])
        if node.tag == "section" and node.has_class("classic-addition"):
            supplement = node.attrs["id"]
        if node.tag in HEADING and not supplement:
            number = section_number(node.text())
            if number:
                current = number
                groups[current]["headings"].append({"title": compact(node.text()), "level": int(node.tag[1])})
        group = groups[supplement or current]
        for css in node.attrs.get("class", "").split():
            if css.startswith("language-"):
                language = css.removeprefix("language-")
        if node.tag in ("p", "li", "td"):
            value = compact(node.text())
            if value:
                group[{"p": "paragraphs", "li": "list_items", "td": "table_cells"}[node.tag]].append(value)
                if node.tag == "p":
                    group["prose_terms"].append([compact(c.text()) for c in node.nodes("code")])
                    if PLACEHOLDER.search(value):
                        group["placeholders"].append(value)
                    if EXERCISE.search(value):
                        group["examples_or_exercises"].append(value[:100])
                    if next(node.nodes("strong"), None):
                        group["emphasized_paragraphs"].append(value[:100])
        if node.tag == "pre":
            group["code"].append(code_item(node.text(), language))
            return
        if node.tag == "code":
            group["inline_code"].append(compact(node.text()))
        if node.tag == "img":
            group["images"].append({"src": node.attrs.get("src"), "alt": node.attrs.get("alt", "")})
        if node.tag in ("figure", "figcaption") or node.has_class("caption"):
            group["captions"].append(compact(node.text()))
        if node.tag in ("mjx-container", "math"):
            # Compare structural operators and emitted glyphs without layout coordinates.
            signature = [
                f'{part.tag}:{part.attrs.get("class", "")}'
                for part in node.nodes()
                if part.tag.startswith("mjx-m") or part.tag == "mjx-c"
            ]
            group["formulas"].append(" ".join(signature) or compact(node.text()))
        if node.tag == "a" and node.attrs.get("href"):
            group["links"].append(node.attrs["href"])
        if node.has_class("footnote-item") or node.has_class("footnote"):
            group["footnotes"].append(compact(node.text()))
        if node.attrs.get("data-video-id"):
            group["videos"].append(node.attrs["data-video-id"])
        for child in node.children:
            if not isinstance(child, str):
                walk(child, language, supplement)

    walk(doc)
    return groups, identifiers


def aligned_code(english, chinese):
    matches = []
    remaining = list(range(len(chinese)))
    for index, en in enumerate(english):
        counterpart = next((i for i in remaining if chinese[i]["fingerprint"] == en["fingerprint"]), None)
        if counterpart is not None:
            remaining.remove(counterpart)
            matches.append({"english": index + 1, "chinese": counterpart + 1,
                            "output_equal": en["outputs"] == chinese[counterpart]["outputs"]})
    return matches


def prose_alignment(english, chinese):
    def fingerprint(terms):
        return tuple(value for value in terms if re.search(r"[a-zA-Z_]{3,}", value))

    en, zh = ([fingerprint(row) for row in side["prose_terms"]] for side in (english, chinese))
    en_counts, zh_counts = Counter(en), Counter(zh)
    # Only unique, non-empty anchor signatures on each side can delimit a gap.
    anchors = {value for value in en_counts if value and en_counts[value] == zh_counts[value] == 1}
    en_index = {value: i for i, value in enumerate(en) if value in anchors}
    zh_index = {value: i for i, value in enumerate(zh) if value in anchors}
    matcher = SequenceMatcher(None, list(en_index), list(zh_index), autojunk=False)
    aligned = [(en_index[key], zh_index[key]) for block in matcher.get_matching_blocks()
               for key in list(en_index)[block.a:block.a + block.size]]
    candidates = []
    for (en_start, zh_start), (en_end, zh_end) in zip(aligned, aligned[1:]):
        if en_end - en_start >= 3 and zh_end - zh_start == 1:
            candidates.append({"english_paragraphs": [en_start + 2, en_end],
                               "between_chinese_paragraphs": [zh_start + 1, zh_end + 1]})
    return {"anchor_pairs": [[i + 1, j + 1] for i, j in aligned], "gap_candidates": candidates}


def statistics(group):
    counts = {key: len(values) for key, values in group.items() if key != "prose_terms"}
    counts.update(code_kinds=dict(Counter(item["kind"] for item in group["code"])),
                  code_external_or_file=sum(item["external_or_file"] for item in group["code"]),
                  code_expected_exception=sum(item["expected_exception"] for item in group["code"]))
    return counts


def link_audit(documents, route_ids):
    result = {"internal": 0, "external": 0, "failing": [], "external_hosts": Counter()}
    for route, collection in documents:
        for section, group in collection.items():
            for target in group["links"]:
                original = urlsplit(target)
                if original.scheme or original.netloc:
                    result["external"] += 1
                    result["external_hosts"][original.hostname or original.scheme] += 1
                    continue
                parsed = urlsplit(urljoin(route, target))
                result["internal"] += 1
                missing = not built_path(parsed.path).exists()
                canonical = parsed.path.removesuffix(".html").rstrip("/") or "/"
                if missing or (parsed.fragment and canonical in route_ids and
                               unquote(parsed.fragment) not in route_ids[canonical]):
                    result["failing"].append({"route": route, "section": section, "target": target,
                                              "reason": "target_missing" if missing else "fragment_missing"})
    result["external_hosts"] = dict(result["external_hosts"].most_common())
    return result


def inventory(mapping):
    rows, details, documents, route_ids = [], {}, [], {}
    for item in mapping["pages"] + mapping.get("appendices", []):
        scans = {}
        for lang in ("zh", "en"):
            route = item[lang]
            scans[lang], route_ids[route] = inspect(app_document(built_path(route)), item["id"])
            documents.append((route, scans[lang]))
        rows_for_page = []
        for section in dict.fromkeys([*scans["en"], *scans["zh"]]):
            zh, en = (scans[lang].get(section, defaultdict(list)) for lang in ("zh", "en"))
            matches = aligned_code(en["code"], zh["code"])
            rows_for_page.append({"section": section,
                                  "en": statistics(en), "zh": statistics(zh),
                                  "english_headings": en["headings"], "chinese_headings": zh["headings"],
                                  "prose_alignment": prose_alignment(en, zh),
                                  "matching_formula_signatures": sum(
                                      (Counter(en["formulas"]) & Counter(zh["formulas"])).values()
                                  ),
                                  "normalized_code_pairs": matches})
        rows.append({"chapter": item["id"], "zh": item["zh"], "en": item["en"],
                     "source_url": item.get("source_url"),
                     "english_snapshot": item.get("snapshot_sha256"), "sections": rows_for_page})
        details[item["id"]] = scans
    return rows, details, documents, route_ids


def run(details=False):
    mapping = read_json("reports/classic-bilingual-map.json")
    rows, raw, documents, route_ids = inventory(mapping)
    third = [entry for entry in read_json("reports/content-inventory.json")["files"]
             if entry["edition"] == "3ed"]
    third_documents = []
    for entry in third:
        route = entry["route"]
        groups, route_ids[route] = inspect(app_document(built_path(route)), route)
        third_documents.append((route, groups))
    links = link_audit(documents, route_ids)
    previous = read_json(REPORT) if REPORT.exists() else {}
    output = {**previous, "schema_version": 1, "structure": rows,
              "links": links, "third_edition_links": link_audit(third_documents, route_ids), "method": {
                  "scope": "Built Classic bilingual pages and the independent bilingual Gleam appendix.",
                  "alignment": "Numbered headings and shared supplement IDs. Counts and code mismatches are leads, not translation verdicts.",
                  "code_normalization": "AST for parseable Python input; REPL input and printed output compared separately. Non-Python uses source text.",
                  "external_links": "Inventory of rendered links; live checks, where performed, are recorded separately.",
              }}
    write_json(REPORT, output)
    if details:
        write_json(CACHE, raw)
    print(json.dumps({"pages": len(rows), "sections": sum(len(p["sections"]) for p in rows),
                      "internal": links["internal"], "external": links["external"],
                      "broken_internal": len(links["failing"])}, ensure_ascii=False))


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--details", action="store_true", help="Save local candidate excerpts to ignored cache")
    run(cli.parse_args().details)
