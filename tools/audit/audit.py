"""Scan the local corpus and compare cached upstream HTML. Run from the repository root."""

import argparse
from collections import Counter
import hashlib
import json
from pathlib import Path
import re
import subprocess
from urllib.parse import unquote, urljoin, urlsplit
import xml.etree.ElementTree as ET

from upstream import Article, INDEXES, cached_page, compare, image_key, path_key, source_urls, youtube_id

REPORTS = Path("reports")
DIST = Path(".vitepress/dist")
PUBLIC = Path("docs/public")
CACHE = Path(".temp/audit-cache")
IMAGE_SUFFIXES = {".png", ".jpg", ".jpeg", ".svg", ".webp", ".gif", ".avif"}
SITE = "https://composingprograms.csfive.org"
TRACE_PATH = ".vitepress/data/pytutor-traces.json"
CODE_SIGNALS = re.compile(r">>>|\b(?:def|return|lambda|import|print|var|let|fn)\b|\w+\s*\([^)]*\)")
ENGLISH_SIGNALS = re.compile(r"\b(?:argument|body|call|definition|environment|expression|frame|function|global|operator|operand|parameter|recursive|value|stack)\b", re.I)


def save(name, data):
    output = REPORTS / name
    pending = CACHE / (name + ".pending")
    pending.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n",
                       encoding="utf-8", newline="\n")
    pending.replace(output)


def content_type(path, meta, headings):
    parts = Path(path).parts
    if path == "docs/index.md":
        return "classic", "preface", None, None, "/"
    if parts[1] == "classic":
        chapter, section = parts[2], Path(path).stem
        return "classic", "body", chapter, f"{chapter}.{section}", f"/{chapter}/{section}"
    if parts[1] != "3ed":
        raise ValueError(f"Unrecognized edition at {path}")
    slug = Path(path).stem
    kind = "preface" if slug == "index" else "appendix" if parts[2] == "appendix" else (
        "reference" if slug == "functions" else "body"
    )
    chapter = parts[2] if parts[2].isdigit() else None
    number = re.match(r"\d+\.\d+", meta.get("sourceTitle", "") or headings[0]["title"]) if kind == "body" else None
    return "3ed", kind, chapter, number[0] if number else (None if kind == "preface" else slug), (
        "/3ed/" if kind == "preface" else f"/3ed/{slug}"
    )


def language(prose):
    text = " ".join(item["language_text"] for item in prose)
    han = len(re.findall(r"[\u3400-\u4dbf\u4e00-\u9fff\uf900-\ufaff]", text))
    latin = len(re.findall(r"\b[A-Za-z]+(?:['’-][A-Za-z]+)*\b", text))
    zh_paragraphs = sum(len(re.findall(r"[\u3400-\u9fff]", p["language_text"])) >= 4 for p in prose)
    en_paragraphs = sum(
        not re.search(r"[\u3400-\u9fff]", p["language_text"]) and
        len(re.findall(r"\b[A-Za-z]+\b", p["language_text"])) >= 12 for p in prose
    )
    label = "mixed" if zh_paragraphs and en_paragraphs >= 2 else (
        "zh" if zh_paragraphs or han >= 3 else "en" if latin else "und"
    )
    return label, han + latin, {"han_characters": han, "latin_words": latin,
                                "zh_paragraphs": zh_paragraphs, "en_paragraphs": en_paragraphs}


def asset_html(html, line, section, paragraph, links=True):
    class Fragment(Article):
        def finish(self, item):
            attrs = item["attrs"]
            super().finish(item)
            item["raw_url"] = attrs.get("src") if item["kind"] in {"image", "iframe"} else attrs.get("href")
            item["alt"] = attrs.get("alt")
            item["title"] = attrs.get("title") or item["text"]
    parser = Fragment("https://audit.invalid/", whole_page=True)
    parser.feed(html)
    return [
        {"line": line + i["line"] - 1, "section": section, "paragraph": paragraph,
         "url": i["raw_url"], "title": i["title"], "alt": i["alt"],
         "presentation": {"image": "html_img", "link": "hyperlink", "iframe": "iframe"}[i["kind"]]}
        for i in parser.items if i.get("raw_url") and
        (i["kind"] in {"image", "iframe"} or (links and i["kind"] == "link"))
    ]


def routed_file(route):
    if route.endswith("/"):
        return DIST / (route.lstrip("/") + "index.html")
    return DIST / (route.lstrip("/") + ".html")


def normalize_target(route, url):
    parts = urlsplit(urljoin(SITE + route, url))
    return unquote(parts.path), unquote(parts.fragment)


def image_file(source_path, route, url):
    parts = urlsplit(url)
    if parts.scheme or parts.netloc:
        if parts.netloc != urlsplit(SITE).netloc:
            return None, None
    path, _ = normalize_target(route, url)
    public = PUBLIC / path.lstrip("/")
    relative = Path(source_path).parent / unquote(parts.path)
    if public.is_file() or parts.path.startswith("/") or parts.netloc:
        return public, DIST / path.lstrip("/")
    return relative.resolve().relative_to(Path.cwd()), None


def probe_image(path, ocr):
    data = path.read_bytes()
    row = {"path": path.as_posix(), "bytes": len(data),
           "sha256": hashlib.sha256(data).hexdigest(), "parse": "ok"}
    if path.is_relative_to(PUBLIC):
        output = DIST / path.relative_to(PUBLIC)
        row["built_path"] = output.as_posix()
        row["build"] = (
            "verified_identical" if output.is_file() and output.read_bytes() == data else
            "different_bytes" if output.is_file() else "missing" if DIST.is_dir() else "not_built"
        )
    if path.suffix.lower() == ".svg":
        try:
            root = ET.fromstring(data)
            if root.tag.rsplit("}", 1)[-1] != "svg":
                raise ValueError("not SVG")
            row["width"] = root.get("width")
            row["height"] = root.get("height")
            evidence = " ".join("".join(n.itertext()).strip() for n in root.iter()
                                if n.tag.rsplit("}", 1)[-1] in {"text", "title", "desc"})
            row["nested_image_hrefs"] = [v for n in root.iter() if n.tag.rsplit("}", 1)[-1] == "image"
                                         for k, v in n.attrib.items() if k.rsplit("}", 1)[-1] == "href"]
            row["content_evidence"] = "svg_text"
        except (ET.ParseError, ValueError):
            row.update(parse="invalid_svg", content_review="manual_required")
            return row
    else:
        evidence = ""
        row["content_evidence"] = "none"
        if ocr:
            try:
                result = subprocess.run([ocr, str(path), "stdout", "-l", "eng", "--psm", "11"],
                                        capture_output=True, timeout=20, check=False,
                                        encoding="utf-8", errors="replace")
                if result.returncode == 0:
                    evidence = result.stdout.strip()
                    row["content_evidence"] = "tesseract_eng"
                else:
                    row["ocr_status"] = "decoder_or_ocr_failed"
            except (OSError, subprocess.TimeoutExpired):
                row["ocr_status"] = "unavailable"
    if evidence:
        row["text_sample"] = " ".join(evidence.split())[:200]
    row["code_in_image"] = "candidate" if CODE_SIGNALS.search(evidence) else "undetermined"
    row["english_labels"] = "candidate" if ENGLISH_SIGNALS.search(evidence) else "undetermined"
    row["content_review"] = "validate_candidate" if "candidate" in (
        row["code_in_image"], row["english_labels"]
    ) else "manual_required"
    return row


def scan(args):
    raw = subprocess.run([args.bun, "tools/audit/markdown.ts", str(CACHE / "markdown")],
                         capture_output=True, encoding="utf-8", check=True)
    pages = json.loads(raw.stdout)
    errors = [{"path": p["path"], "error": p["error"].replace(str(Path.cwd()), "<repo>")}
              for p in pages if "error" in p]
    pages = [p for p in pages if "error" not in p]
    data = json.loads(Path(TRACE_PATH).read_text(encoding="utf-8"))
    for page in pages:
        fields = content_type(page["path"], page["meta"], page["headings"])
        page.update(zip(("edition", "kind", "chapter_id", "section_id", "route"), fields))
        page["source_url"] = page["meta"].get("source") or (
            INDEXES[0] if page["path"] == "docs/index.md" else None
        )
    known_routes = {page["route"].rstrip("/") or "/": page for page in pages}
    public_keys = {"/" + path.relative_to(PUBLIC).as_posix() for path in PUBLIC.rglob("*") if path.is_file()}
    anchors = {}
    for page in pages:
        output = routed_file(page["route"])
        if output.is_file():
            parser = Article(SITE + page["route"], whole_page=True)
            parser.feed(output.read_text(encoding="utf-8"))
            anchors[page["route"].rstrip("/") or "/"] = parser.ids

    inventory, references, issues = [], [], []
    for page in pages:
        path, route = page["path"], page["route"]
        for fragment in page["html"]:
            for ref in asset_html(fragment["html"], fragment["line"], fragment["section"], fragment["paragraph"]):
                page["images" if ref["presentation"] == "html_img" else "links"].append(ref)
        page["videos"] = []
        link_counts = Counter()
        for link in page["links"]:
            url = link["url"]
            if not url:
                continue
            video = youtube_id(url)
            if video:
                page["videos"].append({**link, "video_id": video})
            elif re.search(r"(?:youtu\.be/|youtube(?:-nocookie)?\.com/(?:watch|embed|shorts|live))", url):
                issues.append({"path": path, "line": link["line"], "kind": "youtube_id_unparsed", "url": url})
            parts = urlsplit(url)
            if parts.scheme not in {"", "http", "https"} or (parts.netloc and parts.netloc != urlsplit(SITE).netloc):
                link_counts["external"] += 1
                continue
            link_counts["internal"] += 1
            target, anchor = normalize_target(route, url)
            key = target.removesuffix(".html").removesuffix("/index").rstrip("/") or "/"
            if target not in public_keys and key not in known_routes:
                issues.append({"path": path, "line": link["line"], "kind": "missing_internal_target", "url": url})
            elif anchor and key in anchors and anchor not in anchors[key]:
                issues.append({"path": path, "line": link["line"], "kind": "missing_built_anchor", "url": url})
        for code in page["code"]:
            if code["interactive"] != "python_tutor":
                continue
            trace = data.get(code["trace_key"])
            code["trace_steps"] = len(trace.get("steps", [])) if trace else 0
            code["trace_status"] = ("missing" if not trace else "empty" if not code["trace_steps"] else
                                    "step_out_of_range" if code["step"] >= code["trace_steps"] else "ok")
            code["trace_code_match"] = bool(trace and hashlib.sha256(
                trace.get("code", "").encode("utf-8")
            ).hexdigest() == code["code_sha256"])
            unmatched = [flag for flag in code["flags"] if flag != "tutor" and
                         not re.fullmatch(r"(?:step|height)=\d+|cumulative=(?:true|false)", flag, re.I)]
            if unmatched:
                issues.append({"path": path, "line": code["line"], "kind": "tutor_flag_review", "flags": unmatched})
            if code["trace_status"] != "ok" or not code["trace_code_match"]:
                issues.append({"path": path, "line": code["line"], "kind": "tutor_trace", **code})
        for position, ref in enumerate(page["images"], 1):
            references.append({"path": path, "route": route, "occurrence": position, **ref})
        label, word_count, evidence = language(page["prose"])
        page["language"] = label
        math = Counter(x["kind"] for x in page["math"])
        inventory.append({
            "edition": page["edition"], "kind": page["kind"], "chapter_id": page["chapter_id"],
            "section_id": page["section_id"], "title": next(
                (h["title"] for h in page["headings"] if h["level"] == 1), page["meta"].get("title")
            ), "source_url": page["source_url"], "local_path": path, "route": route,
            "language": label, "language_evidence": evidence, "word_count": word_count,
            "content_hash": page["content_hash"], "code_block_count": len(page["code"]),
            "image_count": len(page["images"]), "video_count": len(page["videos"]),
            "math_block_count": math["block"], "math_inline_count": math["inline"],
            "math_symbols_in_prose": len(re.findall(r"[≤≥≠≈×÷√∑∏∞∈∉⊂→]", " ".join(p["language_text"] for p in page["prose"]))),
            "interactive_block_count": sum(bool(c["interactive"]) for c in page["code"]),
            "internal_link_count": link_counts["internal"], "external_link_count": link_counts["external"],
            "paragraph_count": len(page["prose"]), "built_page": (route.rstrip("/") or "/") in anchors,
        })

    for path in [*Path(".vitepress/theme").rglob("*.vue"), Path(".vitepress/config.ts")]:
        text = path.read_text(encoding="utf-8")
        for i, line in enumerate(text.splitlines(), 1):
            pattern = r"""['"`](https://composingprograms\.csfive\.org/[^'"`]+|(?:\$\{HOST\})?/[^'"`]+\.(?:png|svg|jpeg|jpg|webp))['"`]"""
            for match in re.finditer(pattern, line, flags=re.I):
                url = match[1].replace("${HOST}", SITE)
                if Path(urlsplit(url).path).suffix.lower() in IMAGE_SUFFIXES:
                    references.append({"path": path.as_posix(), "route": "/", "line": i,
                                       "url": url, "presentation": "site_source"})
        if path.suffix == ".vue":
            for match in re.finditer(r"<img\b[^>]*>", text, re.I | re.S):
                line = text.count("\n", 0, match.start()) + 1
                for image in asset_html(match[0], line, None, None, links=False):
                    references.append({"path": path.as_posix(), "route": "/", **image})
                if re.search(r"(?:v-bind)?:src\s*=", match[0]):
                    issues.append({"path": path.as_posix(), "line": line, "kind": "dynamic_image_source_review"})
    image_paths = {path for directory in (PUBLIC, Path("assets"), Path(".vitepress/theme"))
                   for path in directory.rglob("*") if path.suffix.lower() in IMAGE_SUFFIXES}
    for ref in references:
        if not ref["url"]:
            continue
        asset, built = image_file(ref["path"], ref["route"], ref["url"])
        ref.update(resolved_path=asset.as_posix() if asset else None,
                   existence="external_not_fetched" if asset is None else "ok" if asset.is_file() else "missing",
                   built_path=built.as_posix() if built else None)
        if asset and asset.is_file():
            image_paths.add(asset)
        elif asset:
            issues.append({"path": ref["path"], "line": ref["line"], "kind": "missing_image", "url": ref["url"]})
    images = [probe_image(path, args.ocr) for path in sorted(image_paths)]
    for image in images:
        if Path(image["path"]).suffix.lower() == ".svg":
            continue
        # The Bun bridge uses the same installed Sharp/libvips dependency as the project.
        result = subprocess.run([args.bun, "tools/audit/decode.ts", image["path"]],
                                capture_output=True, encoding="utf-8", check=False)
        image.update(json.loads(result.stdout) if result.returncode == 0 else {"parse": "decoder_failed"})
    for image in images:
        if image["parse"] != "ok" or image.get("build") in {"missing", "different_bytes"}:
            issues.append({"path": image["path"], "line": None, "kind": "image_integrity", "result": image["parse"], "build": image.get("build")})

    upstream = {url: cached_page(url) for url in source_urls()}
    available = {path_key(url): parser.ids for url, (_, parser) in upstream.items() if parser}
    known_paths = {path_key(url) for url in upstream}
    diff_rows = []
    video_titles = {}
    header_cache = CACHE / "http/image-headers.json"
    headers = json.loads(header_cache.read_text(encoding="utf-8")) if header_cache.exists() else {}
    for page in pages:
        url = page["source_url"]
        status, parser = upstream.get(url, ({"status": "not_applicable"}, None))
        row = {"local_path": page["path"], "edition": page["edition"], "kind": page["kind"],
               **status, "comparison": "signals_only" if parser and (parser.found or parser.whole_page) else "unverified"}
        if row["comparison"] == "signals_only":
            row.update(compare(page, parser, available, known_paths))
            for image in row["upstream_images"]:
                image["head_check"] = headers.get(image["url"], {"status": "not_checked"})
            for video in row["upstream_videos"]:
                if video["title"]:
                    video_titles[video["video_id"]] = video["title"]
        diff_rows.append(row)
    resource_files = []
    for directory in (PUBLIC, Path("assets"), Path(".vitepress/theme/fonts"), Path(".vitepress/data")):
        for path in sorted(p for p in directory.rglob("*") if p.is_file()):
            resource_files.append({"path": path.as_posix(), "bytes": path.stat().st_size,
                                   "sha256": hashlib.sha256(path.read_bytes()).hexdigest()})
    REPORTS.mkdir(exist_ok=True)
    save("content-inventory.json", {"schema_version": 1, "files": inventory, "scan_errors": errors,
                                    "counting": "SHA-256 on UTF-8 LF; prose Han characters plus Latin word tokens"})
    used_traces = {c["trace_key"] for p in pages for c in p["code"] if "trace_key" in c}
    save("asset-inventory.json", {"schema_version": 1, "files": resource_files,
        "images": images, "image_references": references,
        "code_blocks": [{"path": p["path"], **c} for p in pages for c in p["code"]],
        "videos": [{"path": p["path"], "chapter_id": p["chapter_id"], "section_id": p["section_id"], **v,
                    "video_title": video_titles.get(v["video_id"]) or v.get("title") or None,
                    "title_source": "upstream_iframe" if v["video_id"] in video_titles else "local_label_unverified"}
                   for p in pages for v in p["videos"]],
        "math": [{"path": p["path"], **m} for p in pages for m in p["math"]],
        "trace_keys": len(data), "unreferenced_trace_keys": sorted(set(data) - used_traces), "issues": issues})
    index_reports = []
    for index in INDEXES:
        status, parser = upstream[index]
        indexed = {path_key(i["url"]) for i in parser.items if i["kind"] == "link" and
                   i.get("url") and urlsplit(i["url"]).hostname in {"composingprograms.com", "www.composingprograms.com"}}
        prefix = urlsplit(index).path
        edition_urls = {path_key(p["source_url"]) for p in pages if p["source_url"] and p["source_url"] != index and
                        urlsplit(p["source_url"]).path.startswith(prefix)}
        index_reports.append({**status, "indexed_without_local": sorted(
            path for path in indexed - edition_urls if path.startswith(prefix)
        ), "local_not_in_index": sorted(edition_urls - indexed)} if parser else {
            **status, "indexed_without_local": None, "local_not_in_index": None
        })
    save("upstream-diff.json", {"schema_version": 1, "sources": index_reports, "pages": diff_rows})
    lines = ["# 内容与资源审计摘要", "", "| 版本 | 页面类型 | 页面 | 代码 | 图片引用 | 视频引用 | 交互 | 块级公式 | 行内公式 |",
             "| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |"]
    for edition, kind in sorted({(p["edition"], p["kind"]) for p in inventory}):
        group = [p for p in inventory if (p["edition"], p["kind"]) == (edition, kind)]
        keys = ("code_block_count", "image_count", "video_count", "interactive_block_count", "math_block_count", "math_inline_count")
        lines.append("| " + " | ".join(map(str, [edition, kind, len(group), *(sum(p[k] for p in group) for k in keys)])) + " |")
    issue_counts = Counter(row["kind"] for row in issues)
    remote_images = {i["url"]: i["head_check"] for row in diff_rows for i in row.get("upstream_images", [])}
    usable_headers = sum(i.get("status") == 200 and i.get("content_type", "").startswith("image/")
                         for i in remote_images.values())
    missing_videos = {video for row in diff_rows for video in row.get("missing_video_ids", [])}
    lines.extend(["", f"- 扫描 {len(inventory)} 个 Markdown 文件，扫描错误 {len(errors)} 个。",
                  f"- 图片文件 {len(images)} 个，文件解析通过 {sum(i['parse'] == 'ok' for i in images)} 个。",
                  f"- 上游逐页信号可核对 {sum(r['comparison'] == 'signals_only' for r in diff_rows)} 页，共 {len(diff_rows)} 页。",
                  f"- 上游图片 HEAD 返回 200 且为图片的 URL 有 {usable_headers} 条，共 {len(remote_images)} 条。",
                  f"- 上游存在但相应本地页面缺少的唯一 YouTube ID 有 {len(missing_videos)} 个。",
                  "- 定位与分类见对应 JSON。异常计数为 " +
                  ("，".join(f"{kind} {count}" for kind, count in sorted(issue_counts.items())) or "0") + "。",
                  "- 段落、代码和图片匹配是线索，需要结合版本、翻译和展示结构确认。"])
    (REPORTS / "audit-summary.md").write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
    subprocess.run([args.bun, "run", "oxfmt", *(
        str(REPORTS / name) for name in
        ("content-inventory.json", "asset-inventory.json", "upstream-diff.json", "audit-summary.md")
    )], check=True)
    print(f"Scanned {len(inventory)} pages; {len(errors)} scan errors; {len(issues)} findings.")
    return bool(errors)


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--bun", default="bun", help="Bun executable already available locally")
    cli.add_argument("--ocr", help="Optional installed Tesseract executable for image evidence")
    raise SystemExit(scan(cli.parse_args()))

