"""Import Classic English pages from the Phase 0 cache without executing original scripts."""

import argparse
import hashlib
import html
import json
import re
import subprocess
from collections import Counter
from pathlib import Path
from urllib.parse import unquote, urljoin, urlsplit, urlunsplit

from classic_html import Document, legacy_trace, section_number
from upstream import SOURCE_HOSTS, VOID, cache_paths, cached_page, digest, youtube_id

ALLOWED = set("a b blockquote cite col colgroup div em footer h1 h2 h3 h4 i img li ol p pre span strong table tbody td th thead tr tt ul".split())
ATTRS = set("alt class id align valign width height start border rel title".split())
SCHEME = re.compile(r'\$c\.(\w+)\(("(?:[^"\\]|\\.)*"),\s*(\[[^\]]*\]),\s*"(scheme|logic)"\);')
UPSTREAM_TUTOR = re.compile(r"var (example_\d+)_trace\s*=\s*(\{.*\});?\s*$", re.S)
SOURCE_SEAL = re.compile(r"<!-- classic-import: ([a-f0-9]{64}) -->\n")
REVIEW_VIDEOS = "classic-video-gap"
# Descriptions of the shared figures, checked against their captions in docs/classic.
FIGURE_ALT = {
    "call_expression.png": "Operator and operands in a call expression",
    "expression_tree.png": "Expression tree for a nested call",
    "function_abs.png": "Input and output of the pure function abs",
    "function_print.png": "Return value and side effect of print",
    "pi_sum.png": "Series converging to pi",
    "newton.png": "Newton's method approaching a zero along a tangent",
    "curves.png": "Curves and their zeros for a = 64 and n = 2, 3, and 6",
    "constraints.png": "Constraint network converting Celsius to Fahrenheit",
    "multiple_inheritance.png": "Inheritance diagram for AsSeenOnTVAccount",
    "fib.png": "Tree of calls evaluating fib(6)",
    "fib_memo.png": "Tree of calls evaluating fib(5) with memoization",
    "set_trees.png": "Binary search trees representing the same set of integers",
    "star.png": "Nested five-pointed stars drawn with turtle graphics",
    "sier.png": "Sierpinski triangle",
    "factorial_machine.png": "Factorial register machine flowchart",
    "clientserver.png": "Client-server architecture diagram",
    "deadlock.png": "Three processes in a circular wait",
}


def read_json(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))


def write_json(path, obj, compact=False):
    Path(path).write_text(json.dumps(obj, ensure_ascii=False,
                                    indent=None if compact else 2,
                                    separators=(",", ":") if compact else None) + "\n", encoding="utf-8")


def escaped_attr(value):
    return html.escape(str(value), quote=True)


def escape_text(value, pre=False):
    safe = html.escape(value, quote=False).replace("{", "&#123;")
    return safe.replace("\n", "&#10;") if pre else re.sub(r"[\r\n]+", " ", safe)


def write_page(path, text, bun, replace_generated=False):
    mark = SOURCE_SEAL.search(text)
    if mark:
        raise ValueError("Unexpected marker in transformed source")
    marker = "<!-- classic-import: " + "0" * 64 + " -->\n"
    front_end = text.index("\n---\n", 4) + 5
    rendered = subprocess.run(
        [bun, "run", "oxfmt", "--stdin-filepath", path.as_posix()],
        input=text[:front_end] + marker + text[front_end:],
        capture_output=True, encoding="utf-8", check=True,
    ).stdout
    checksum = digest(SOURCE_SEAL.sub("", rendered, count=1))
    rendered = rendered.replace(marker, f"<!-- classic-import: {checksum} -->\n", 1)
    if path.exists():
        current = path.read_text(encoding="utf-8")
        if current == rendered:
            return "unchanged"
        previous = SOURCE_SEAL.search(current)
        if not replace_generated or not previous or digest(SOURCE_SEAL.sub("", current, count=1)) != previous[1]:
            raise ValueError(f"{path}: existing page differs; preserve it and review the import before updating")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(rendered, encoding="utf-8", newline="\n")
    return "written"


def original_url(url):
    parts = urlsplit(url)
    if parts.hostname in SOURCE_HOSTS or youtube_id(url):
        return urlunsplit(("https", parts.netloc, parts.path, parts.query, parts.fragment))
    return url


def chinese_video_positions(markdown):
    positions = {}
    current_section = None
    for line, text in enumerate(markdown.splitlines(), 1):
        heading = re.match(r"^#{1,4}\s+(\d+\.\d+(?:\.\d+)?)\s", text)
        if heading:
            current_section = heading[1]
        video = re.fullmatch(r'<ClassicVideo video-id="([A-Za-z0-9_-]{11})"\s*/>', text.strip())
        if video:
            if video[1] in positions:
                raise ValueError(f"Duplicate Classic video {video[1]}")
            positions[video[1]] = {"line": line, "section": current_section}
    return positions


class Chapter:
    def __init__(self, entry, links, expected, local_assets, additions=()):
        self.entry = entry
        self.url = entry["source_url"]
        self.links = links
        self.expected = expected
        self.local_assets = local_assets
        self.additions = additions
        status, parser = cached_page(self.url)
        _, body_path = cache_paths(self.url)
        if not parser or status.get("status") != 200:
            raise ValueError(f"Missing or invalid Classic HTML cache for {self.url}")
        raw = body_path.read_text(encoding="utf-8")
        if status["html_sha256"] != digest(raw):
            raise ValueError(f"Cache content hash does not match metadata for {self.url}")
        document = Document(raw)
        self.article = next(n for n in document.root.nodes("div") if n.has_class("inner-content"))
        self.footer = next(document.root.nodes("footer"))
        self.legacy_traces = {}
        self.prompts = {}
        self.unhandled_scripts = []
        self.images = []
        self.videos = []
        self.video_links = []
        self.interactions = []
        self.unresolved_links = []
        self.trace_data = {}
        self.math = 0
        self.code_blocks = 0
        self.current_section = entry["section_id"]
        self.ids = {n.attrs["id"] for n in self.article.nodes() if n.attrs.get("id")}
        for addition in additions:
            if sum(n.attrs.get("id") == addition["target"] for n in self.article.nodes("div")) != 1:
                raise ValueError(f"{self.url}: addition target is missing or ambiguous: {addition['target']}")
        self.headings = {}
        for n in self.article.nodes():
            if n.tag in ("h1", "h2", "h3", "h4"):
                number = section_number(n.text())
                if number:
                    self.headings[number] = n.text().strip()
        self.snapshot = status["html_sha256"]
        self.effective_url = status.get("effective_url", self.url)
        self.ordinal = {
            youtube_id(i["url"]): (i["section"], i["ordinal"])
            for i in parser.items if i["kind"] == "deferred_iframe"
        }
        for script in self.article.nodes("script"):
            text = script.text().strip()
            trace = UPSTREAM_TUTOR.fullmatch(text)
            prompt = SCHEME.fullmatch(text)
            if trace:
                self.legacy_traces[trace[1]] = json.loads(trace[2])
            elif prompt:
                method, target, deps, lang = prompt.groups()
                self.prompts[json.loads(target)] = (method, json.loads(deps), lang)
            elif text:
                self.unhandled_scripts.append(script.line)
        # The upstream order gives each runnable example a stable index.
        self.prompt_indexes = {key: i for i, key in enumerate(self.prompts)}

    def render_video(self, node):
        urls = [
            re.search(r"https?://(?:www\.)?youtube(?:-nocookie)?\.com/embed/[\w-]+", a.attrs.get("onclick", ""))
            for a in node.nodes("a")
        ]
        match = next((m for m in urls if m), None)
        video = youtube_id(match[0]) if match else None
        verified = self.expected.get(video)
        source_section, ordinal = self.ordinal.get(video, (None, None))
        if not verified or verified["source_section"] != source_section or verified["source_ordinal"] != ordinal:
            raise ValueError(f"{self.url}:{node.line}: unreviewed upstream video position {video}")
        self.videos.append({**verified, "source_html_line": node.line,
                            "english_section": self.current_section,
                            "watch_url": f"https://www.youtube.com/watch?v={video}",
                            "embed_url": f"https://www.youtube-nocookie.com/embed/{video}"})
        return f'<ClassicVideo video-id="{video}" />'

    def render_tutor(self, node):
        key = node.attrs["id"]
        trace = self.legacy_traces[key]
        if node.text().strip() != trace["code"].strip():
            raise ValueError(f"{self.url}:{node.line}: rendered Tutor code disagrees with original trace")
        prop_key = f'{self.entry["section_id"]}-{key}'
        self.trace_data[prop_key] = legacy_trace(trace)
        source_step = int(node.attrs["data-step"])
        # A negative original index opens on the recorded final state.
        step = len(trace["trace"]) - 1 if source_step == -1 else source_step
        if not 0 <= step < len(trace["trace"]):
            raise ValueError(f"Invalid recorded Tutor step for {prop_key}")
        outputs = node.attrs.get("data-output") == "True"
        labels = node.attrs.get("data-showallframelabels") == "True"
        self.interactions.append({"id": key, "kind": "python_tutor", "source_line": node.line,
                                  "section": self.current_section, "source_step": source_step,
                                  "initial_step": step, "show_output": outputs,
                                  "show_all_frame_labels": labels, "trace_steps": len(trace["trace"]),
                                  "trace_origin": "upstream_recorded", "status": "local_trace",
                                  "code_sha256": digest(trace["code"])})
        code = escaped_attr(json.dumps(trace["code"], ensure_ascii=False))
        fallback = f'<pre v-pre><code>{escape_text(trace["code"], pre=True)}</code></pre>'
        return (f'<div id="{key}"><ClientOnly><PythonTutorBlock :code="{code}" '
                f'original-trace-key="{prop_key}" :step="{step}" :show-output="{str(outputs).lower()}" '
                f':show-all-frame-labels="{str(labels).lower()}" />'
                f'<template #fallback>{fallback}</template></ClientOnly></div>')

    def render_prompt(self, node):
        key = node.attrs["id"]
        method, dependencies, lang = self.prompts[key]
        code = node.text().strip("\r\n")
        mode = "scheme_runner" if lang == "scheme" and method == "prompt" else (
            "original_link" if lang == "logic" else "frozen_example"
        )
        self.interactions.append({"id": key, "kind": lang, "source_line": node.line,
                                  "section": self.current_section, "dependencies": dependencies,
                                  "original_method": method, "status": mode, "code_sha256": digest(code)})
        pre = f'<pre v-pre><code>{escape_text(code, pre=True)}</code></pre>'
        if mode == "scheme_runner":
            escaped = escaped_attr(json.dumps(code, ensure_ascii=False))
            dep = escaped_attr(json.dumps([self.prompt_indexes[x] for x in dependencies]))
            return (f'<div id="{key}"><ClientOnly><SchemeRunBlock :index="{self.prompt_indexes[key]}" '
                    f':code="{escaped}" :prerequisite-indices="{dep}" />'
                    f'<template #fallback>{pre}</template></ClientOnly></div>')
        if mode == "original_link":
            original = escaped_attr(self.url + "#" + key)
            return f'<div id="{key}">{pre}<p><a href="{original}">Open the original Logic demonstration</a></p></div>'
        return f'<div id="{key}">{pre}</div>'

    def render(self, node, pre=False):
        if isinstance(node, str):
            return escape_text(node, pre)
        tag, attrs = node.tag, node.attrs
        if tag == "script":
            return ""
        if node.has_class("youtube"):
            return self.render_video(node)
        if node.has_class("example"):
            return self.render_tutor(node)
        if tag == "pre" and attrs.get("id") in self.prompts:
            self.code_blocks += 1
            return self.render_prompt(node)
        if tag not in ALLOWED:
            raise ValueError(f"{self.url}:{node.line}: unsupported upstream element {tag}")
        attributes = {k: value for k, value in attrs.items() if k in ATTRS}
        if tag == "a" and "href" in attrs:
            url = original_url(urljoin(self.effective_url, attrs["href"]))
            parts = urlsplit(url)
            if parts.scheme not in ("http", "https", "mailto"):
                raise ValueError(f"{self.url}:{node.line}: unexpected link scheme {parts.scheme}")
            if video := youtube_id(url):
                self.video_links.append({"video_id": video, "source_html_line": node.line, "url": url})
            remote = self.links.get(parts.path) if parts.hostname in SOURCE_HOSTS else None
            if remote:
                section_url, target_ids = remote
                if not parts.fragment or unquote(parts.fragment) in target_ids:
                    url = section_url + ("#" + parts.fragment if parts.fragment else "")
                else:
                    self.unresolved_links.append({"source_line": node.line, "url": url, "status": "upstream_fragment_absent"})
            attributes["href"] = url
        if tag == "img":
            source = original_url(urljoin(self.effective_url, attrs["src"]))
            public_url = urlsplit(source).path
            file = Path("docs/public" + public_url)
            local = public_url.startswith("/img/") and file.is_file()
            attributes["src"] = public_url if local else source
            attributes["loading"] = "lazy"
            if local and file.name in FIGURE_ALT:
                if not attributes.get("alt"):
                    attributes["alt"] = FIGURE_ALT[file.name]
                with file.open("rb") as image:
                    header = image.read(24)
                if header[:8] != b"\x89PNG\r\n\x1a\n" or header[12:16] != b"IHDR" or len(header) != 24:
                    raise ValueError(f"Invalid PNG header: {file}")
                attributes.setdefault("width", str(int.from_bytes(header[16:20], "big")))
                attributes.setdefault("height", str(int.from_bytes(header[20:24], "big")))
            chinese_matches = [a["line"] for a in self.local_assets if a.get("resolved_path") == file.as_posix()]
            self.images.append({"source_url": source, "source_html_line": node.line,
                                "local_path": file.as_posix() if local else None,
                                "english_src": attributes["src"], "chinese_lines_phase0": chinese_matches,
                                "section": self.current_section,
                                "status": "reuse" if local and chinese_matches else "needs_review"})
        if tag in ("h1", "h2", "h3", "h4"):
            number = section_number(node.text())
            if number:
                self.current_section = number
                attributes.update(id="section-" + number.replace(".", "-"), **{"class": "classic-location"})
        if tag == "pre":
            self.code_blocks += 1
            attributes["class"] = (attributes.get("class", "") + " classic-code").strip()
            attributes["v-pre"] = ""
        if tag == "span" and node.has_class("rawlatex"):
            self.math += 1
        if tag == "tt":
            tag = "code"
        attr = "".join(f' {k}="{escaped_attr(v)}"' for k, v in attributes.items())
        if tag in VOID:
            return f"<{tag}{attr}>"
        parts = [self.render(child, pre or tag == "pre") for child in node.children]
        before = ""
        for addition in self.additions:
            if tag != "div" or attrs.get("id") != addition["target"]:
                continue
            marker = f'<div data-classic-addition="{addition["id"]}"></div>'
            if addition["placement"] == "replace":
                parts = [part for child, part in zip(node.children, parts)
                         if not isinstance(child, str) and child.tag in ("h2", "h3")] + [marker]
            elif addition["placement"] == "before":
                before += marker
            elif addition["placement"] == "end":
                parts.append(marker)
        return f'{before}<{tag}{attr}>{"".join(parts)}</{tag}>'

    def english(self):
        title = next(n.text().strip() for n in self.article.nodes("h2"))
        title = " ".join(title.split())
        front = "\n".join(f"{key}: {json.dumps(value, ensure_ascii=False)}" for key, value in {
            "title": title, "source": self.url, "sourceTitle": title,
            "editLink": False, "comment": False, "sourceSnapshot": self.snapshot,
        }.items())
        article = self.render(self.article)
        if set(x["video_id"] for x in self.videos) != set(self.expected):
            raise ValueError(f"{self.url}: approved videos did not all match the original")
        notice = self.render(self.footer)
        return title, (f"---\n{front}\n---\n\n"
                       f'<div class="classic-source" lang="en">{article}{notice}</div>\n')


def run(selected=None, replace_generated=False, bun="bun"):
    inventory = read_json("reports/content-inventory.json")
    manifest = read_json("reports/integration-manifest.json")
    asset_inventory = read_json("reports/asset-inventory.json")
    additions = read_json(".vitepress/data/classic-additions.json")
    errata = read_json("tools/audit/classic-errata.json")
    videos = next(p["related_assets"]["candidate_videos"] for p in manifest["items"] if p["id"] == REVIEW_VIDEOS)
    entries = sorted((e for e in inventory["files"] if e["edition"] == "classic" and e["kind"] == "body"),
                     key=lambda entry: tuple(map(int, entry["section_id"].split("."))))
    if len(entries) != 29:
        raise ValueError("Expected the 29 inventoried Classic sections")
    links = {}
    chapters = []
    for entry in entries:
        path = entry["local_path"]
        chapter = Chapter(entry, links, {v["video_id"]: v for v in videos if v["path"] == path},
                          [a for a in asset_inventory["image_references"] if a["path"] == path],
                          additions.get(entry["section_id"], []))
        chapters.append(chapter)
        links[urlsplit(chapter.url).path] = ("/en" + entry["route"], chapter.ids)
    maps, parity, traces = [], [], {}
    for chapter in chapters:
        entry = chapter.entry
        zh = Path(entry["local_path"])
        en_path = Path("docs/en" + entry["route"] + ".md")
        chinese = zh.read_text(encoding="utf-8")
        chinese_headings = re.findall(r"^#{1,4}\s+(\d+\.\d+(?:\.\d+)?)\s", chinese, re.M)
        title, rendered = chapter.english()
        for correction in errata.get(entry["section_id"], []):
            before = correction["before"]
            if rendered.count(before) != 1:
                raise ValueError(f"{chapter.url}: ambiguous or missing {correction['issue']} source")
            rendered = rendered.replace(before, correction["after"], 1)
        video_positions = chinese_video_positions(chinese)
        for video in chapter.videos:
            video["chinese_position"] = video_positions.get(video["video_id"])
        shared = [s for s in chapter.headings if s in chinese_headings]
        supplement_ids = [p["id"] for p in chapter.additions]
        chinese_ids = re.findall(r'<div data-classic-addition="([a-z-]+)"></div>', chinese)
        if chinese_ids != supplement_ids:
            raise ValueError(f"{zh}: supplement markers differ from the approved placements")
        for id in supplement_ids:
            for locale in ("zh", "en"):
                if not Path(f"content/classic-additions/{id}.{locale}.md").is_file():
                    raise ValueError(f"{zh}: missing {locale} supplement for {id}")
        maps.append({"id": entry["section_id"], "title": title, "zh": entry["route"], "en": "/en" + entry["route"],
                     "chinese_path": zh.as_posix(), "english_path": en_path.as_posix(),
                     "source_url": chapter.url, "snapshot_sha256": chapter.snapshot,
                     "shared": ["section-" + number.replace(".", "-") for number in shared]
                               + ["addition-" + id for id in supplement_ids],
                     "english_only_sections": sorted(set(chapter.headings) - set(chinese_headings)),
                     "chinese_only_sections": sorted(set(chinese_headings) - set(chapter.headings))})
        traces.update(chapter.trace_data)
        if not selected or selected == entry["section_id"]:
            write_page(en_path, rendered, bun, replace_generated)
        parity.append({"id": entry["section_id"], "english_source": chapter.url,
                       "chinese_path": zh.as_posix(), "english_path": en_path.as_posix(),
                       "images": chapter.images, "videos": chapter.videos, "original_video_links": chapter.video_links,
                       "source_interactions": chapter.interactions, "source_code_blocks": chapter.code_blocks,
                       "source_math_spans": chapter.math, "unhandled_scripts": chapter.unhandled_scripts,
                       "imported_math_spans": rendered.count('<span class="rawlatex">'),
                       "source_math_displays": len(re.findall(r"\\begin&#123;(?:align\*|equation\*)}", rendered)),
                       "upstream_unresolved_links": chapter.unresolved_links,
                       "chinese_code_blocks_phase0": entry["code_block_count"],
                       "chinese_interactive_blocks_phase0": entry["interactive_block_count"]})
    if selected and not any(p["id"] == selected for p in maps):
        raise ValueError(f"Unknown Classic section {selected}")
    appendix = {
        "id": "gleam", "title": "Optional Appendix: Gleam",
        "zh": "/appendices/gleam", "en": "/en/appendices/gleam",
        "shared": ["addition-" + item["id"] for item in additions["gleam"]],
    }
    for locale in ("zh", "en"):
        text = Path("docs" + appendix[locale] + ".md").read_text(encoding="utf-8")
        markers = re.findall(r'<div data-classic-addition="([a-z-]+)"></div>', text)
        if ["addition-" + key for key in markers] != appendix["shared"]:
            raise ValueError(f"Unmatched {locale} Gleam appendix markers")
        for key in markers:
            if not Path(f"content/classic-additions/{key}.{locale}.md").is_file():
                raise ValueError(f"Missing {locale} appendix fragment for {key}")
    write_json(".vitepress/data/classic-bilingual.json",
               [{k:p[k] for k in ("id", "title", "zh", "en", "shared")} for p in [*maps, appendix]])
    write_json(".vitepress/data/classic-en-traces.json", traces, compact=True)
    if not selected:
        write_json("reports/classic-bilingual-map.json", {"schema_version": 1, "homes": {"zh": "/", "en": "/en/"},
                                                         "pages": maps, "appendices": [appendix]})
        write_json("reports/classic-resource-parity.json", {"schema_version": 1,
            "preserved_differences": [{"path": "docs/classic/2/2.md", "issue": "Chinese uses math.gcd; English preserves fractions.gcd."}],
            "pages": parity})
    generated = [".vitepress/data/classic-bilingual.json", ".vitepress/data/classic-en-traces.json"]
    if not selected:
        generated += ["reports/classic-bilingual-map.json", "reports/classic-resource-parity.json"]
    subprocess.run([bun, "run", "oxfmt", *generated], check=True)
    print(f"Classic pages: {1 if selected else len(maps)} · {len(traces)} recorded Tutor traces · "
          f"{sum(len(p['videos']) for p in parity)} approved original videos")


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--section", help="Pilot a section, for example 1.2")
    cli.add_argument("--bun", default="bun", help="Use the repository's existing Bun executable")
    cli.add_argument("--replace-generated", action="store_true",
                     help="Replace a previously generated page only if it still matches its embedded digest")
    args = cli.parse_args()
    run(args.section, args.replace_generated, args.bun)
