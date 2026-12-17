"""Validate Phase 1 editorial references and recompute manifest totals."""

import json
import re
import subprocess
from collections import Counter
from functools import lru_cache
from pathlib import Path

MANIFEST = Path("reports/integration-manifest.json")
INVENTORY = Path("reports/content-inventory.json")
DECISIONS = {"KEEP", "REPLACE", "SUPPLEMENT", "APPEND", "SKIP", "NEEDS_REVIEW"}
PROPOSED = {"REPLACE", "SUPPLEMENT", "APPEND"}
DELTA_TYPES = {
    "IDENTICAL", "REPHRASED", "REORGANIZED", "EXPANDED", "NEW", "MODERNIZED",
    "ALTERNATIVE", "REDUCED", "REMOVED", "UNCERTAIN",
}
PRIORITIES = {"P0", "P1", "P2"}


def totals(items):
    proposed = [item for item in items if item["decision"] in PROPOSED]
    seen = {}
    for item in proposed:
        ranges = item["source_word_ranges"]
        for span in ranges:
            path = span["path"]
            first, last = span["start_line"], span["end_line"]
            if first > last or first < 1 or any(
                start <= last and first <= end for start, end in seen.get(path, ())
            ):
                raise ValueError(f"{item['id']}: invalid or overlapping range {path}:{first}-{last}")
            seen.setdefault(path, []).append((first, last))
        if sum(span["english_prose_words"] for span in ranges) != item["estimated_word_count"]:
            raise ValueError(f"{item['id']}: source word count does not match its ranges")
    return {
        "knowledge_items": len(items),
        "decisions": dict(sorted(Counter(i["decision"] for i in items).items())),
        "delta_types": dict(sorted(Counter(i["delta_type"] for i in items).items())),
        "priorities": dict(sorted(Counter(i["priority"] for i in items).items())),
        "comparison_axes": dict(sorted(Counter(i["comparison_axis"] for i in items).items())),
        "words": sum(i["estimated_word_count"] for i in proposed),
        "core_words": sum(i["estimated_word_count"] for i in proposed if i["priority"] != "P2"),
        "images_reused": len({a["path"] for i in proposed for a in i["related_assets"]["images"]}),
        "videos_added": len({a["video_id"] for i in proposed for a in i["related_assets"]["videos"]}),
        "interactive_references": len({(a["path"], a["line"]) for i in proposed
                                       for a in i["related_assets"]["interactive_components"]}),
    }


def validate(items, inventory, mapping, toc, audit, source_commit=None):
    @lru_cache(maxsize=None)
    def source_lines(path):
        if source_commit:
            text = subprocess.check_output(["git", "show", f"{source_commit}:{path}"]).decode("utf-8")
        else:
            text = Path(path).read_text(encoding="utf-8")
        return text.splitlines()

    expected = {page["local_path"]: page for page in inventory}
    classic = {p for p, entry in expected.items() if entry["edition"]=="classic" and entry["kind"]=="body"}
    third = {p for p, entry in expected.items() if entry["edition"]=="3ed"}
    for name, document in (("edition mapping", mapping), ("proposed TOC", toc)):
        links = re.findall(r"\]\(\.\./(docs/classic/\d/\d+\.md)\)", document)
        if set(links) != classic or len(links) != len(classic):
            raise ValueError(f"{name}: must contain each Classic section exactly once")
    ids = [i["id"] for i in items]
    if len(set(ids)) != len(ids) or any(not re.fullmatch(r"[a-z0-9-]+", i) for i in ids):
        raise ValueError("Manifest IDs must be unique stable slugs")
    audit_ids = re.findall(r"^`([a-z0-9-]+)` · ([A-Z]+) · \*\*([A-Z_]+) / (P[012])\*\*", audit, re.M)
    if audit_ids != [(i["id"], i["delta_type"], i["decision"], i["priority"]) for i in items]:
        raise ValueError("Knowledge report and manifest decisions differ")
    third_refs = set()
    for item in items:
        key = item["id"]
        if (item["decision"] not in DECISIONS or item["priority"] not in PRIORITIES
                or item["delta_type"] not in DELTA_TYPES or item["review_status"] != "pending"):
            raise ValueError(f"{key}: invalid decision, priority, diff type or review status")
        for source in item["classic_source"] + item["third_edition_source"]:
            path = source["local_path"]
            if path not in expected or expected[path]["source_url"] != source["source_url"]:
                raise ValueError(f"{key}: source URL not in the Phase 0 inventory")
            lines = source_lines(path)
            line = source["heading_line"]
            if not 1 <= line <= source["line"] <= len(lines) or source["heading"].strip() not in lines[line-1].replace("`", ""):
                raise ValueError(f"{key}: invalid local source position {path}:{line}")
        third_refs.update(source["local_path"] for source in item["third_edition_source"])
        anchor = item["insertion_anchor"]
        path, line = anchor["path"], anchor["line"]
        if path not in classic:
            raise ValueError(f"{key}: target must resolve in the existing Classic curriculum")
        lines = source_lines(path)
        if not 1 <= line <= len(lines) or anchor["heading"].strip() not in lines[line-1].replace("`", ""):
            raise ValueError(f"{key}: invalid target heading {path}:{line}")
        if item["decision"] in PROPOSED:
            if not all(item[field] for field in ("prerequisites", "downstream_effect", "content_scope",
                                                 "excluded_duplicates", "implementation_complexity")):
                raise ValueError(f"{key}: incomplete integration proposal")
            if any(not Path(image["path"]).is_file() for image in item["related_assets"]["images"]):
                raise ValueError(f"{key}: missing reused image")
    if third_refs != third:
        raise ValueError(f"Third Edition reference coverage differs: {sorted(third - third_refs)}")
    return totals(items)


if __name__ == "__main__":
    inventory = json.loads(INVENTORY.read_text(encoding="utf-8"))["files"]
    manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
    documents = [Path("project-docs", name).read_text(encoding="utf-8") for name in
                 ("05-edition-mapping.md", "07-proposed-extended-toc.md", "06-knowledge-delta-audit.md")]
    phase1 = [{**item, **item.get("phase1_review", {})} for item in manifest["items"]]
    print(json.dumps(
        validate(phase1, inventory, *documents, source_commit=manifest.get("phase1_source_commit")),
        ensure_ascii=False, indent=2,
    ))
