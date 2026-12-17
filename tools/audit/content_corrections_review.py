"""Render reviewer-only items from the consolidated content audit."""

import json
from pathlib import Path


def generate(audit):
    phase = "4.2" if "phase42_reconciliation" in audit else "4.1"
    pieces = [f"# Phase {phase} 修订与裁决审阅稿",
              "只列实际修订和待外审裁决的项目。正文扫描、范围和已接受差异见结构化报告。"]
    for issue in audit["issues"]:
        if issue["status"] not in ("fixed", "needs_review"):
            continue
        status = "已修复" if issue["status"] == "fixed" else "待外审"
        pieces.extend([
            f"## {issue['id']} · {issue['section']} · {issue['severity']} · {status}",
            f"{issue['reason']} [原文或技术依据]({issue['basis']})",
        ])
        for edit in issue["edits"]:
            pieces.extend([
                f"位置 `{edit['path']}` · `#{edit['anchor']}`",
                "**修订前**", edit["before"],
                "**修订后或建议**", edit["after"],
            ])
            if secondary := edit.get("secondary_edit"):
                pieces.append(f"同处脚注移除「{secondary['before']}」。{secondary['reason']}")
            pieces.append(edit["verification"])
        if issue["id"] == "A41-13" and audit.get("phase42_link_mapping"):
            lines = ["| 源码行 | 原地址 | 新地址 | 映射依据 |",
                     "| --- | --- | --- | --- |"]
            lines.extend(f"| {link['line']} | `{link['old']}` | `{link['new']}` | {link['basis']} |"
                         for link in audit["phase42_link_mapping"])
            pieces.append("\n".join(lines))
    return "\n\n".join(pieces) + "\n"


if __name__ == "__main__":
    audit = json.loads(Path("reports/full-content-audit.json").read_text(encoding="utf-8"))
    Path("reports/content-corrections-review.md").write_text(generate(audit),encoding="utf-8",newline="\n")
