# Phase 3.1 — 核心知识增量实施

本轮完成获批的 10 项任务，共 11 个双语片段。经典版四章 29 节及路由、经典译文编号和第三版独立页面沿用 Phase 2。增补使用原页面中的稳定标记和现有 Markdown 渲染器，英文导入器只生成原版页面与插入标记。中英文片段存放在 `content/classic-additions/`，英文重新导入前后均由这些片段提供正文。发现人工编辑的生成页面时，导入器继续拒绝覆盖。

| 条目                    | 状态与最终位置                | 来源和实际范围                                                                                                                                                                                                                                                                                                                                               |
| ----------------------- | ----------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| `python-install`        | 已完成，1.1.2 内替换过时步骤  | 使用第三版 1.1 的安装结构，按官方现行说明双语改写 Windows 安装管理器、macOS 安装包及版本和可执行路径核验。保留 Julia Oh 的两条历史视频。[第三版 1.1](https://composingprograms.com/3ed/getting-started/#installing-python-3) · [Windows 官方文档](https://docs.python.org/3/using/windows.html) · [macOS 官方文档](https://docs.python.org/3/using/mac.html) |
| `vscode`                | 已完成，1.1.3 前              | 只选用编辑器、Python 扩展、集成终端及两张配图。补充解释器选择与路径核对，保留纯终端方式。省略账户及 Copilot 设置。[第三版 1.1](https://composingprograms.com/3ed/getting-started/#installing-and-configuring-visual-studio-code) · [VS Code 官方教程](https://code.visualstudio.com/docs/python/python-tutorial)                                             |
| `type-inspection`       | 已完成，2.1.1 末尾第一项      | 保留 `isinstance` 与 `show` 的分支、舍入和原输出。[第三版 Type Inspection](https://composingprograms.com/3ed/data/#type-inspection)                                                                                                                                                                                                                          |
| `type-coercion`         | 已完成，接续类型检查          | 保留 `str`、`float`、`int` 四组转换，补一则编者注，说明隐式数值转换、`ValueError` 及向零截断。[第三版 Type Coercion](https://composingprograms.com/3ed/data/#type-coercion)                                                                                                                                                                                  |
| `type-hints`            | 已完成，接续类型转换          | 保留 `square`、`double` 和联合类型。逐段确认运行时不会强制检查注解，字符串示例的异常来自乘法。高级注解语法留在原版。[第三版 Type Hints](https://composingprograms.com/3ed/data/#type-hints)                                                                                                                                                                  |
| `data-classes`          | 已完成，2.5.2 后、2.5.3 前    | 保留 `Position`、`lat`、`lon` 和原输出。用编者注衔接此前已讲的 `__init__`，说明默认可变及字段注解的边界。[第三版 Data Classes](https://composingprograms.com/3ed/compound-data/#data-classes)                                                                                                                                                                |
| `growth-experiment`     | 已完成，2.8.5 末尾            | 保留三张原版时间图及双层循环例。用标准库 `repeat` 节录计时步骤，衔接经典 `exp`／`fast_exp` 和第三版 `exp_fast`。注明两种 `overlap` 对重复值的计数差异，区分实测曲线与增长阶。[第三版 Comparing Efficiency](https://composingprograms.com/3ed/efficiency/#comparing-efficiency)                                                                               |
| `recursive-generators`  | 已完成，4.2.7 后、4.2.8 前    | 保留 `yield from` 的等价例与 `partitions_gen` 的两个分支。编者注衔接经典 `Link` 和空元组，并验证只取前缀的最小示例；省略大输入的计时数据。[第三版 Recursive Generators](https://composingprograms.com/3ed/lazy-evaluation/#recursive-generators)                                                                                                             |
| `iterators-and-streams` | 已完成，4.2.3 与 4.2.9 各一处 | 保留两处原占位，仅附编者注。4.2.2 的另一处引文占位保持原状。[经典英文 4.2](https://www.composingprograms.com/pages/42-implicit-sequences.html)                                                                                                                                                                                                               |
| `hog-state-passing`     | 已完成，2.4.4 后、2.4.5 前    | 增加选读链接，比较闭包保留局部状态和调用方显式传入、接回状态两种模型。[Hog Two Ways](https://composingprograms.com/3ed/dice-example/)                                                                                                                                                                                                                        |

## 术语、代码与排版

沿用「迭代器」「可迭代对象」「生成器」「增长阶」「形式参数」及经典版标题中的「分割」。在枚举语境用「分拆」指具体表示，避免把「分拆数」与「分拆列表」混用。采用「类型注解」对应 type hints，采用「类型转换」对应本节针对原生类型的 type coercion。采用「数据类」对应 data classes。代码保留名称和输出，中文的注释及文档字符串按仓库惯例翻译。

[翻译审阅稿](../reports/phase3-translation-review.md) 由 `python -B tools/audit/core_translation_review.py` 直接读取实际片段生成，包含各项的来源、衔接、完整双语正文、代码和局部编辑理由。审阅稿独立于站点。涉及源文保留和方便运行的编辑段落在页面中分别标注。

## 验证

- Python 3.12.13 下以中英文最终代码分别运行 6 组测试。以经典版 `Link` 或幂函数建立最小上下文，核对 REPL 输出、运行时注解行为、数据类默认行为、分拆前缀及边界、`ValueError`、`TypeError` 和嵌套比较次数。计时调用实际运行，教材图仍为第三版原图；没有用本地计时结果替换它们。
- `bun run typecheck`、`bun run lint`、`bun run test` 和 `bun run build` 通过，42 项站点测试、2 项 Bun 审计测试和 16 项 Python 审计测试通过。当前 Windows 工作树的整仓格式检查报告 81 个既有 CRLF 文件。同一工作树的 LF 快照中，187 个文件通过整仓格式复核。
- 使用 `python -B tools/audit/validate_classic.py --output .temp/phase31-bilingual-validation.json` 校验 58 个经典页面、24 个第三版页面、11 个新增双语锚点、5 张新引用的已有图片和 26 条既有视频的结构。139 个既有英文公式和 1 个新增英文公式渲染正确，未发现新增静态链接问题。
- 浏览器实测 1.1、2.1、2.4、2.5、2.8、4.2 的 11 个增补锚点双向定位，查看 5 张图、效率公式和递归代码，并抽测原视频展开和收起、原配图、英文版 Tutor 步进、上下节和第三版 2.2。未重测所有视频的实际播放。

## 边界

本机执行了 Python 示例与终端版本核验。Windows 安装管理器和 macOS 安装步骤依据官方文档核对，未实际在两套系统上重装。保留 Phase 2 的 Logic 原站入口和第三版已知断锚点记录。Phase 3.2 尚未启动。
