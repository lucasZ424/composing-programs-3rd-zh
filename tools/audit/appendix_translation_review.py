"""Generate Phase 3.2 review from rendered-page sources and the Phase 3.1 baseline."""

import json
from pathlib import Path

from core_translation_review import CONTENT, review_sections

CONTEXT = {
    "functions-reference": ("1.7.5 后的函数参考", "经典第一章章末。", "双语查阅说明指向已有第三版页面。"),
    "ai-assisted": ("1.5.6 后的代码验证选读", "经典第一章的测试小节末。", "双语编辑导语依据课程修订说明，衔接现有断言和边界测试。"),
    "gleam-tour-intro": ("Gleam 最小阅读入口", "附录第一节。", "节选模块、triple、块与尾表达式，附官方 Playground 入口，移去原页失效的细分链接。"),
    "static-typing": ("静态类型、类型推断与泛型", "附录第二节。", "衔接 triple 的类型检查和 twice 的类型参数约束，再用编者注关联经典版 Python 注解。"),
    "pattern-matching": ("结构模式匹配", "附录第三节。", "保留值匹配和守卫，以及 last_two 完整的结构匹配和覆盖。"),
    "algebraic-data-types": ("代数数据类型", "附录第四节。", "保留两种 User 表示、Contact 与 contact_example，说明替代声明应分开使用。"),
    "value-errors": ("Result 与基于值的错误处理", "附录第五节。", "保留库签名、Ok/Error、value_or 和 first_two；标明所需导入与管道参数位置。"),
    "gleam-functions-reference": ("Gleam Functions and Control", "附录官方参考资料第一项。", "提供第三版页面及官方导览链接。"),
    "gleam-data-reference": ("Gleam Data Types", "附录官方参考资料第二项。", "提供第三版页面及官方自定义类型链接。"),
    "animator": ("第三章章末 Animator", "经典 3.5.3 后的课程选读。", "双语编辑导语介绍按路径交接解释器和渲染器，保留官方作业入口。"),
    "application-design": ("4.6.2 后的应用设计", "经典 4.6.3 之前。", "依据课程材料概述需求分解、边界、状态归属和模块接口。"),
}


def generate():
    sections = review_sections(CONTEXT, [
        "# Phase 3.2 翻译审阅稿",
        "双语正文和示例来自入站 Markdown 片段。Gleam 示例的预期结果以源代码注释或断言为准。",
    ])
    sections.append("## Phase 3.1 外部审核修订对照")
    history = json.loads(Path("tools/audit/phase32-revisions.json").read_text(encoding="utf-8"))
    for item in history:
        path = CONTENT / f"{item['id']}.{item['locale']}.md"
        paragraphs = path.read_text(encoding="utf-8").split("\n\n")
        index = next(i for i, paragraph in enumerate(paragraphs)
                     if paragraph.startswith(item["prefix"]))
        revised = paragraphs[index]
        if item["editor_note"]:
            revised += "\n\n" + paragraphs[index + 1]
        sections.extend([
            f"### {item['id']} · {item['locale']}",
            "**修订前**", item["before"],
            "**实际入站**", revised.strip(),
        ])
    return "\n\n".join(sections) + "\n"


if __name__ == "__main__":
    Path("reports/phase32-translation-review.md").write_text(
        generate(), encoding="utf-8", newline="\n"
    )
