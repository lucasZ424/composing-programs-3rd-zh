"""Generate the Phase 3.1 review directly from the published Markdown fragments."""

import json
import re
from pathlib import Path

CATALOG = Path(".vitepress/data/classic-additions.json")
CONTENT = Path("content/classic-additions")
MAP = Path("reports/classic-bilingual-map.json")
OUTPUT = Path("reports/phase3-translation-review.md")
PREVIEW_URL = "http://localhost:5177"

CONTEXT = {
    "python-install": ("1.1.2 安装 Python 3", "替换经典版安装步骤。交互式会话及原安装视频入口保留。",
                       "按 Python 官方现行安装管理器和 macOS 安装文档双语修订，核验命令的解释器路径，省略固定补丁版本和旧版安装界面。"),
    "vscode": ("1.1.3 交互式会话之前", "完成 Python 安装后，读者可选择系统终端或编辑器。",
               "选译安装和扩展、集成终端与配图。按 VS Code 官方文档补选解释器；课程账户及 Copilot 设置超出范围。"),
    "type-inspection": ("2.1.1 原生数据类型后", "沿用上文的 type 例，转向根据类型选择打印方式。",
                        "保留 show 的代码、输入和输出。"),
    "type-coercion": ("2.1.1 内，运行时类型检查后", "辨别运行时检查、显式转换和混合算术。",
                       "保留四组转换示例；用短编者注说明整数文本、ValueError 和浮点数向零截断。"),
    "type-hints": ("2.1.1 末尾，类型转换后", "复用函数定义和形式参数，最后用联合类型承接前面的类型检查。",
                   "保留 square、double 和结果，核对 TypeError 在乘法处发生。类型别名和泛型语法留待后续。"),
    "data-classes": ("2.5.2 定义类后、2.5.3 前", "先完成经典版类和实例，读者已见装饰器与类型注解。",
                     "省略已学 class 的前瞻说明；保留 Position、坐标与输出。编者注点明自动初始化、默认可变及注解行为。"),
    "growth-experiment": ("2.8.5 增长类别后", "以经典版 exp、fast_exp 和增长阶为实验前置。",
                          "保留三条第三版实测曲线和双层循环。节录标准库 repeat，移除绘图依赖，辨明两种 overlap 的重复元素语义。"),
    "recursive-generators": ("4.2.7 后、4.2.8 前", "复用 yield 和经典 Link，衔接经典版分割计数。",
                             "保留 yield from 等价写法和 partitions_gen。加一句经典版 Link 对接和一个只取首解的可执行例；省略源书的大输入计时。"),
    "iterators-todo": ("4.2.3 内置迭代器末尾", "已有原文示例占位，读者可接着阅读 for 语句。",
                       "保留两版占位。这里只添加同义编者注。"),
    "streams-todo": ("4.2.9 流末尾", "保留原作 Streams 占位，以下仍为经典版 Python 流。",
                     "保留两版占位。这里只添加同义编者注。"),
    "hog-state-passing": ("2.4.4 局部状态后、2.4.5 前", "先观察经典版取款闭包。",
                          "只引用官方对照实例，用短句说明由调用方传入和接回状态；不包含项目文件。"),
}


def review_sections(context, entries):
    catalog = json.loads(CATALOG.read_text(encoding="utf-8"))
    mapping = json.loads(MAP.read_text(encoding="utf-8"))
    pages = {p["id"]: p for p in mapping["pages"] + mapping.get("appendices", [])}
    sections = list(entries)
    seen = set()
    for page, additions in catalog.items():
        matched = pages[page]
        for item in additions:
            key = item["id"]
            if key not in context:
                continue
            seen.add(key)
            anchor = f"addition-{key}"
            if anchor not in matched["shared"]:
                raise ValueError(f"Missing published bilingual anchor: {anchor}")
            location, prerequisite, edit = context[key]
            snippets = [Path(CONTENT, f"{key}.{locale}.md").read_text(encoding="utf-8").strip()
                        for locale in ("en", "zh")]
            languages = re.findall(r"^```(\w+)$", snippets[0], re.M)
            sections.extend([
                f"## {location}",
                f"{prerequisite} [英文页面]({PREVIEW_URL}{matched['en']}#{anchor}) · "
                f"[中文页面]({PREVIEW_URL}{matched['zh']}#{anchor})",
                f"编辑差异与理由：{edit} [来源]({item['source']})",
                f"代码块：{len(languages)}" + (f"（{'、'.join(languages)}）" if languages else "") + "，随正文列出。",
                "**实际采用的英文正文**", snippets[0],
                "**对应的完整中文译文**", snippets[1],
            ])
    if seen != set(context):
        raise ValueError(f"Missing review items: {sorted(set(context) - seen)}")
    return sections


def generate():
    sections = review_sections(CONTEXT, [
        "# Phase 3.1 翻译审阅稿",
        "本稿直接引用教材构建使用的中英文 Markdown 片段。代码和图仍在各自的正文位置，图的站内路径以预览站点根目录为基准。",
    ])
    return "\n\n".join(sections) + "\n"


if __name__ == "__main__":
    OUTPUT.write_text(generate(), encoding="utf-8", newline="\n")
