"""Verify bilingual coverage and resources against a freshly built VitePress site."""

import argparse
import hashlib
import json
import re
from collections import Counter
from pathlib import Path
from urllib.parse import unquote, urlsplit

from classic_html import Document
from import_classic import read_json, write_json

DIST = Path(".vitepress/dist")


def app_document(path):
    return next(n for n in Document(path.read_text(encoding="utf-8")).root.nodes("div")
                if n.has_class("vp-doc"))


def built_path(route):
    path = DIST / unquote(route).lstrip("/")
    if route.endswith("/") or route == "":
        return path / "index.html"
    return path if path.suffix else path.with_suffix(".html")


def indexes(routes):
    return {route: {n.attrs["id"] for n in Document(built_path(route).read_text(encoding="utf-8")).root.nodes()
                    if "id" in n.attrs} for route in routes if built_path(route).is_file()}


def issues_for_links(article, route, ids):
    issues = []
    for link in article.nodes("a"):
        href = link.attrs.get("href", "")
        parts = urlsplit(href)
        if parts.netloc or parts.scheme or not href or (parts.path and not parts.path.startswith("/")):
            continue
        target = parts.path or route
        if not built_path(target).is_file():
            issues.append({"route": route, "link": href, "issue": "missing_internal_target"})
        elif parts.fragment and target in ids and unquote(parts.fragment) not in ids[target]:
            issues.append({"route": route, "link": href, "issue": "missing_local_anchor"})
    return issues


def reading_path(home, expected):
    visited = []
    route = home
    while route and route not in visited and built_path(route).is_file():
        visited.append(route)
        document = Document(built_path(route).read_text(encoding="utf-8"))
        route = next((link.attrs.get("href") for link in document.root.nodes("a")
                      if link.has_class("pager-link") and link.has_class("next")), None)
    return {"visited": visited, "valid": visited == [home, *expected] and route is None,
            "stop_at": route}


def verify(browser=None, checks=None, output="reports/phase2-validation.json"):
    bilingual_map = read_json("reports/classic-bilingual-map.json")
    mapping = bilingual_map["pages"]
    appendices = bilingual_map.get("appendices", [])
    parity = read_json("reports/classic-resource-parity.json")
    original_inventory = read_json("reports/asset-inventory.json")
    input_images = {a["path"]: a for a in original_inventory["images"]}
    baseline = read_json("reports/content-inventory.json")["files"]
    third_routes = [p["route"] for p in baseline if p["edition"] == "3ed"]
    homes = bilingual_map.get("homes", {})
    route_ids = indexes([r for p in mapping + appendices for r in (p["zh"], p["en"])]
                        + third_routes + list(homes.values()))
    errors = []
    totals = Counter()
    rows = []
    browser_videos = (browser or {}).get("videos", {})
    for entry, page in zip(mapping, parity["pages"], strict=True):
        if entry["id"] != page["id"]:
            raise ValueError("Classic mapping and resource evidence order differ")
        row = {"id": entry["id"], "zh_route": entry["zh"], "en_route": entry["en"],
               "shared_anchors": len(entry["shared"]), "videos": []}
        docs = {}
        for lang in ("zh", "en"):
            route = entry[lang]
            out = built_path(route)
            if not out.exists():
                errors.append({"route": route, "issue": "page_missing"})
                continue
            raw = out.read_text(encoding="utf-8")
            if "classic-language-switch" not in raw:
                errors.append({"route": route, "issue": "language_switch_missing"})
            for marker in entry["shared"]:
                if marker not in route_ids[route]:
                    errors.append({"route": route, "issue": "shared_marker_missing", "id": marker})
            docs[lang] = app_document(out)
            totals[lang + "_pages"] += 1
        if len(docs) != 2:
            continue
        article = next(n for n in docs["en"].nodes("div") if n.has_class("classic-source"))
        errors.extend(issues_for_links(article, entry["en"], route_ids))
        english_images = [n.attrs.get("src") for n in article.nodes("img")]
        chinese_images = [n.attrs.get("src") for n in docs["zh"].nodes("img")]
        for image in page["images"]:
            src = image["english_src"]
            asset = input_images.get(image.get("local_path"))
            built = DIST / src.lstrip("/") if src.startswith("/") else None
            if image["status"] == "reuse" and src in english_images and src in chinese_images and built and built.is_file():
                if asset and hashlib.sha256(built.read_bytes()).hexdigest() == asset["sha256"]:
                    totals["images_reused_and_verified"] += 1
                    continue
            errors.append({"route": entry["en"], "issue": "image_requires_review", "source": image["source_url"]})
        additions = {
            lang: {node.attrs.get("id"): node for node in doc.nodes("section")
                   if node.has_class("classic-addition")}
            for lang, doc in docs.items()
        }
        for marker in [name for name in entry["shared"] if name.startswith("addition-")]:
            if not all(marker in nodes and nodes[marker].text().strip() for nodes in additions.values()):
                errors.append({"route": entry["en"], "issue": "addition_content_missing", "id": marker})
                continue
            totals["bilingual_additions"] += 1
            for lang, nodes in additions.items():
                supplement = nodes[marker]
                errors.extend(issues_for_links(supplement, entry[lang], route_ids))
                for picture in supplement.nodes("img"):
                    src = picture.attrs.get("src", "")
                    if not src.startswith("/") or not built_path(src).is_file():
                        errors.append({"route": entry[lang], "issue": "addition_image_missing", "source": src})
                    else:
                        totals["addition_image_references"] += 1
        counts = Counter(n.tag for n in article.nodes())
        addition_math = sum(len(list(node.nodes("mjx-container"))) for node in additions["en"].values())
        counts["mjx-container"] -= addition_math
        totals["english_addition_math"] += addition_math
        row["english_math_rendered"] = counts["mjx-container"]
        expected_math = page.get("imported_math_spans", page["source_math_spans"]) + page.get("source_math_displays", 0)
        if counts["mjx-container"] != expected_math or counts["mjx-merror"] or counts["merror"]:
            errors.append({"route": entry["en"], "issue": "math_rendering_mismatch"})
        totals["english_math"] += counts["mjx-container"]
        totals["english_source_code_blocks"] += page["source_code_blocks"]
        for interaction in page["source_interactions"]:
            totals[interaction["status"]] += 1
        for video in page["videos"]:
            identifier = video["video_id"]
            chinese_position = video["chinese_position"]
            if not chinese_position or chinese_position["section"] != video["english_section"]:
                errors.append({"route": entry["zh"], "issue": "video_chinese_section_mismatch", "id": identifier})
            placements = {}
            for lang in ("en", "zh"):
                matches = [n for n in docs[lang].nodes("div") if n.attrs.get("data-video-id") == identifier]
                if len(matches) != 1:
                    errors.append({"route": entry[lang], "issue": "video_placement_count", "id": identifier})
                    continue
                block = matches[0]
                matching_link = any(n.attrs.get("href") == video["watch_url"] for n in block.nodes("a"))
                collapsed = not list(block.nodes("iframe")) and any(
                    b.attrs.get("aria-expanded") == "false" for b in block.nodes("button")
                )
                placements[lang] = {"link_present": matching_link, "initially_collapsed": collapsed}
                if not (matching_link and collapsed):
                    errors.append({"route": entry[lang], "issue": "invalid_initial_video_structure", "id": identifier})
            observed = browser_videos.get(identifier, {})
            row["videos"].append({
                **video, "placements": placements, "browser_embed": observed.get("embed", "not_tested"),
                "playback": observed.get("playback", "not_verified"),
            })
            if len(placements) == 2 and all(v["link_present"] and v["initially_collapsed"] for v in placements.values()):
                totals["approved_videos_on_both_languages"] += 1
        rows.append(row)
    for appendix in appendices:
        for locale in ("zh", "en"):
            route = appendix[locale]
            if route not in route_ids:
                errors.append({"route": route, "issue": "appendix_missing"})
                continue
            page = built_path(route).read_text(encoding="utf-8")
            if "classic-language-switch" not in page:
                errors.append({"route": route, "issue": "appendix_language_switch_missing"})
            doc = app_document(built_path(route))
            sections = [node.attrs.get("id") for node in doc.nodes("section")
                        if node.has_class("classic-addition") and node.text().strip()]
            if sections != appendix["shared"]:
                errors.append({"route": route, "issue": "appendix_sections_missing_or_out_of_order"})
            code = [node for node in doc.nodes("div") if node.has_class("language-gleam")]
            if not code or not all(any("--shiki-light:" in span.attrs.get("style", "")
                                       for span in block.nodes("span")) for block in code):
                errors.append({"route": route, "issue": "gleam_highlighting_missing"})
            errors.extend(issues_for_links(doc, route, route_ids))
            totals["appendix_pages"] += 1
            totals["gleam_highlighted_blocks"] += len(code)
    totals["third_pages"] = sum(route in route_ids for route in third_routes)
    if totals["third_pages"] != len(third_routes):
        errors.append({"issue": "third_edition_coverage"})
    if totals["approved_videos_on_both_languages"] != 26:
        errors.append({"issue": "approved_video_coverage"})
    reading_paths = {lang: reading_path(home, [chapter[lang] for chapter in mapping])
                     for lang, home in homes.items()}
    errors.extend({"issue": "reading_path", "language": lang}
                  for lang, evidence in reading_paths.items() if not evidence["valid"])
    report = {"schema_version": 1, "static_evidence": "fresh production build", "totals": dict(totals),
              "static_errors": errors, "pages": rows,
              "reading_paths": reading_paths,
              "automated_commands": checks or {}, "browser": browser or {"status": "not_tested"},
              "known_limits": {
                  "logic": "Original code and deep links; no local Logic interpreter.",
                  "external_video": "Playback requires external service reachability; per-ID client results are separate.",
                  "third_edition_baseline": "Phase 0 recorded 28 broken Gleam anchor references.",
              }}
    write_json(output, report)
    print(json.dumps({"totals": dict(totals), "static_errors": errors}, ensure_ascii=False))
    return bool(errors)


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--browser-evidence", help="Optional JSON with performed browser checks")
    cli.add_argument("--checks", help="Optional JSON with performed commands and exit codes")
    cli.add_argument("--output", default="reports/phase2-validation.json")
    args = cli.parse_args()
    raise SystemExit(verify(read_json(args.browser_evidence) if args.browser_evidence else None,
                            read_json(args.checks) if args.checks else None,
                            args.output))
