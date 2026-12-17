"""Cache English chapter HTML and compare article assets without fetching media."""

import hashlib
import json
import re
import time
from collections import Counter
from datetime import datetime, timezone
from html.parser import HTMLParser
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.parse import parse_qs, unquote, urljoin, urlsplit
from urllib.request import Request, urlopen

CACHE = Path(".temp/audit-cache/http")
INDEXES = ("https://composingprograms.com/pages/", "https://composingprograms.com/3ed/")
SOURCE_HOSTS = {"composingprograms.com", "www.composingprograms.com"}
VOID = set("area base br col embed hr img input link meta param source track wbr".split())


def digest(text):
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def normalized(text):
    return " ".join(text.split())


def youtube_id(url):
    parts = urlsplit(url if not url.startswith("www.") else "https://" + url)
    host = (parts.hostname or "").removeprefix("www.").removeprefix("m.")
    names = parts.path.strip("/").split("/")
    if host == "youtu.be":
        candidate = names[0]
    elif host in {"youtube.com", "youtube-nocookie.com"}:
        candidate = (
            names[1] if len(names) > 1 and names[0] in {"embed", "shorts", "live", "v"}
            else parse_qs(parts.query).get("v", [""])[0]
        )
    else:
        return None
    return candidate if re.fullmatch(r"[A-Za-z0-9_-]{11}", candidate) else None


def path_key(url):
    return urlsplit(url).path.rstrip("/") or "/"


def image_key(url):
    name = unquote(urlsplit(url).path).rsplit("/", 1)[-1]
    return re.sub(r"-[a-f0-9]{16,64}(?=\.)", "", name, flags=re.I).lower()


def source_urls():
    urls = set(INDEXES)
    for path in Path("docs").rglob("*.md"):
        front = path.read_text(encoding="utf-8-sig").split("---", 2)
        if len(front) == 3 and not front[0]:
            match = re.search(r"^source:\s*(https://\S+)", front[1], re.M)
            if match:
                urls.add(match[1])
    return sorted(urls)


def cache_paths(url):
    key = CACHE / digest(url)
    return key.with_suffix(".json"), key.with_suffix(".html")


def fetch_pages(refresh=False):
    CACHE.mkdir(parents=True, exist_ok=True)
    for url in source_urls():
        meta, body = cache_paths(url)
        old = json.loads(meta.read_text(encoding="utf-8")) if meta.exists() else {}
        if not refresh and old.get("status") == 200 and body.is_file():
            continue
        if urlsplit(url).hostname not in SOURCE_HOSTS:
            continue
        request = Request(url, headers={"User-Agent": "CP-Content-Audit/0.2", "Accept": "text/html"})
        for header, key in (("If-None-Match", "etag"), ("If-Modified-Since", "last_modified")):
            if old.get(key) and body.is_file():
                request.add_header(header, old[key])
        result = {"source_url": url, "fetched_at": datetime.now(timezone.utc).isoformat()}
        try:
            with urlopen(request, timeout=12) as response:
                raw = response.read(5_000_001)
                if len(raw) > 5_000_000 or response.headers.get_content_type() != "text/html":
                    raise ValueError("Expected chapter HTML up to 5 MB")
                text = raw.decode(response.headers.get_content_charset() or "utf-8", errors="replace")
                body.write_text(text, encoding="utf-8", newline="\n")
                result.update(status=response.status, effective_url=response.url,
                              etag=response.headers.get("ETag"),
                              last_modified=response.headers.get("Last-Modified"),
                              html_sha256=digest(text), previous_html_sha256=old.get("html_sha256"))
        except HTTPError as error:
            if error.code == 304 and body.is_file():
                result = {**old, "revalidated_at": result["fetched_at"], "revalidation_status": 304}
            else:
                result.update(status=error.code, error=str(error.reason))
        except (URLError, OSError, ValueError) as error:
            result.update(status="error", error=type(error).__name__)
        meta.write_text(json.dumps(result, ensure_ascii=False), encoding="utf-8")
        print(result["status"], url, flush=True)
        time.sleep(1)


def check_image_headers(refresh=False):
    """Check upstream image availability with HEAD only."""
    urls = {
        item["url"]
        for source in source_urls()
        for parser in [cached_page(source)[1]]
        if parser and not parser.whole_page
        for item in parser.items
        if item["kind"] == "image" and item.get("url")
        and urlsplit(item["url"]).hostname in SOURCE_HOSTS
    }
    output = CACHE / "image-headers.json"
    previous = json.loads(output.read_text(encoding="utf-8")) if output.exists() else {}
    for url in sorted(urls):
        if not refresh and previous.get(url, {}).get("status") == 200:
            continue
        row = {"method": "HEAD", "checked_at": datetime.now(timezone.utc).isoformat()}
        try:
            request = Request(url, method="HEAD", headers={"User-Agent": "CP-Content-Audit/0.2"})
            with urlopen(request, timeout=10) as response:
                row.update(status=response.status, content_type=response.headers.get_content_type(),
                           content_length=response.headers.get("Content-Length"))
        except HTTPError as error:
            row.update(status=error.code)
        except (URLError, OSError) as error:
            row.update(status="error", error=type(error).__name__)
        previous[url] = row
        output.write_text(json.dumps(previous), encoding="utf-8")
        print(row["status"], url, flush=True)
        time.sleep(1)


class Article(HTMLParser):
    """Extract visible content signals from the MyST article or classic inner-content."""

    def __init__(self, url, whole_page=False):
        super().__init__(convert_charrefs=True)
        self.url = url
        self.whole_page = whole_page
        self.stack = []
        self.found = False
        self.ids = set()
        self.items = []
        self.section = ""
        self.ordinal = 0

    def handle_starttag(self, tag, attributes):
        attrs = dict(attributes)
        classes = set(attrs.get("class", "").split())
        parent = self.stack[-1] if self.stack else {}
        root = tag == "article" or "inner-content" in classes
        self.found |= root
        area = self.whole_page or root or parent.get("area", False)
        skip = tag in {"script", "style", "nav", "template"} or parent.get("skip", False)
        active = area and not skip
        target = None
        if active:
            if attrs.get("id"):
                self.ids.add(attrs["id"])
            kind = {"a": "link", "img": "image", "iframe": "iframe", "p": "paragraph",
                    "pre": "code", "h1": "heading", "h2": "heading",
                    "h3": "heading", "h4": "heading", "h5": "heading"}.get(tag)
            if tag == "img" and not attrs.get("src"):
                kind = None
            if tag == "div" and "myst-jp-nb-block" in classes:
                kind = "myst_notebook_block"
            if kind:
                self.ordinal += 1
                target = {"kind": kind, "ordinal": self.ordinal, "line": self.getpos()[0],
                          "section": self.section, "attrs": attrs, "text": []}
        if tag not in VOID:
            self.stack.append(dict(tag=tag, area=area, skip=skip, item=target))
        elif target:
            self.finish(target)

    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)
        if tag not in VOID:
            self.handle_endtag(tag)

    def handle_endtag(self, tag):
        for i in range(len(self.stack) - 1, -1, -1):
            if self.stack[i]["tag"] == tag:
                for frame in reversed(self.stack[i:]):
                    if frame["item"]:
                        self.finish(frame["item"])
                del self.stack[i:]
                break

    def handle_data(self, data):
        if self.stack and not self.stack[-1]["skip"]:
            for frame in self.stack:
                if frame["item"]:
                    frame["item"]["text"].append(data)

    def finish(self, item):
        text = normalized("".join(item["text"])).rstrip("¶# ").strip()
        attrs = item.pop("attrs")
        item["text"] = text
        kind = item["kind"]
        if kind == "heading":
            self.section = text
        attr_url = attrs.get("href") if kind == "link" else attrs.get("src")
        if attr_url:
            item["url"] = urljoin(self.url, attr_url)
        if kind == "iframe":
            item["title"] = attrs.get("title")
        if kind == "link" and attrs.get("onclick"):
            match = re.search(r"https?://(?:www\.)?youtube(?:-nocookie)?\.com/embed/[\w-]+", attrs["onclick"])
            if match:
                item.update(kind="deferred_iframe", url=match[0])
        self.items.append(item)


def cached_page(url):
    meta, body = cache_paths(url)
    if not meta.exists():
        return {"source_url": url, "status": "not_fetched"}, None
    status = json.loads(meta.read_text(encoding="utf-8"))
    if status["status"] != 200 or not body.exists():
        return status, None
    parser = Article(status.get("effective_url", url), url in INDEXES)
    parser.feed(body.read_text(encoding="utf-8"))
    parser.close()
    parser.items.sort(key=lambda item: item["ordinal"])
    return status, parser


def compare(page, parser, available, known_paths):
    by_kind = {kind: [item for item in parser.items if item["kind"] == kind] for kind in
               ("paragraph", "code", "image", "heading", "myst_notebook_block")}
    local_code = Counter(item["compare_sha256"] for item in page["code"])
    remote_codes = [item for item in by_kind["code"] if item["text"]]
    local_prose = Counter(digest(normalized(item["text"])) for item in page["prose"] if item["text"])
    remote_prose = [item for item in by_kind["paragraph"] if item["text"]]
    local_images = Counter(image_key(item["url"]) for item in page["images"])
    remote_images = [item for item in by_kind["image"] if item.get("url")]
    videos = []
    links = []
    for item in parser.items:
        url = item.get("url", "")
        video = youtube_id(url)
        if video:
            videos.append({"video_id": video, "url": url, "presentation": item["kind"],
                           "title": item.get("title"), "section": item["section"],
                           "ordinal": item["ordinal"], "html_line": item["line"]})
        if item["kind"] != "link" or urlsplit(url).hostname not in SOURCE_HOSTS:
            continue
        target, anchor = path_key(url), unquote(urlsplit(url).fragment)
        if target in known_paths and target not in available:
            links.append({"url": url, "ordinal": item["ordinal"], "status": "known_target_unavailable"})
        elif target in available and anchor and anchor not in available[target]:
            links.append({"url": url, "ordinal": item["ordinal"], "status": "anchor_not_in_parsed_html"})
    links = list({(link["url"], link["status"]): link for link in links}.values())
    return {
        "upstream_counts": {kind: len(items) for kind, items in by_kind.items()},
        "paragraph_exact_matches": sum((local_prose & Counter(digest(i["text"]) for i in remote_prose)).values()),
        "paragraph_review_basis": "Same-language normalized exact matches only; translation and layout affect counts.",
        "local_paragraph_count": len(page["prose"]),
        "upstream_nonmatching_paragraph_candidates": [
            {"ordinal": i["ordinal"], "section": i["section"], "html_line": i["line"],
             "sha256": digest(i["text"])} for i in remote_prose
            if page.get("language") == "en" and len(i["text"].split()) >= 8 and digest(i["text"]) not in local_prose
        ],
        "upstream_headings": [i["text"] for i in by_kind["heading"]],
        "code_exact_matches": sum((local_code & Counter(digest(i["text"]) for i in remote_codes)).values()),
        "upstream_nonmatching_code_candidates": [
            {"ordinal": i["ordinal"], "section": i["section"], "sha256": digest(i["text"])}
            for i in remote_codes if digest(i["text"]) not in local_code
        ],
        "image_exact_name_matches": sum((local_images & Counter(image_key(i["url"]) for i in remote_images)).values()),
        "upstream_image_name_candidates": [
            {"url": i["url"], "section": i["section"], "ordinal": i["ordinal"]}
            for i in remote_images if image_key(i["url"]) not in local_images
        ],
        "upstream_images": [
            {"url": i["url"], "section": i["section"], "ordinal": i["ordinal"], "html_line": i["line"]}
            for i in remote_images
        ],
        "upstream_videos": videos,
        "missing_video_ids": sorted({i["video_id"] for i in videos} - {i["video_id"] for i in page["videos"]}),
        "unresolved_upstream_links": links,
        "upstream_html_image_bytes": "not_fetched",
    }


if __name__ == "__main__":
    import argparse

    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--refresh", action="store_true", help="Revalidate cache with ETag/Last-Modified")
    cli.add_argument("--image-headers", action="store_true", help="Also check upstream images with HEAD")
    args = cli.parse_args()
    fetch_pages(args.refresh)
    if args.image_headers:
        check_image_headers(args.refresh)

