# Phase 0.2 — 教材内容审计

完整清单见 [content-inventory.json](../reports/content-inventory.json)。输入包括 `docs/index.md`、`docs/classic/` 和 `docs/3ed/`，共 54 个 Markdown 文件，均完成解析且有静态页面。统计从 Markdown token 提取，按 frontmatter、路径与正文结构区分页面类型。

| 版本   | 正文 | 前言 | 参考 | 附录 | 正文语言  |
| ------ | ---: | ---: | ---: | ---: | --------- |
| 经典版 |   29 |    1 |    0 |    0 | 29 节中文 |
| 第三版 |   18 |    1 |    1 |    4 | 18 节英文 |

经典版首页为中文。第三版首页是混合正文，检测到 35 个汉字、297 个英文词元，其中 1 段中文、6 段英文长段落。第三版参考页和 4 个附录为英文。判定基于正文段落中汉字和拉丁词的分布，去除围栏、行内代码及公式后统计。侧栏中文标签和页面标题不参与正文语言判定。机器语言标签可用于筛查，译文完成状态仍需人工确认。

`word_count` 为中文正文汉字数加拉丁词元数，`content_hash` 为规范化为 UTF-8、LF 后的 SHA-256。公式、媒体、链接与代码按出现次数计。Markdown 链接和 HTML 链接分类保存在清单中，内容资源数据见 [asset-inventory.json](../reports/asset-inventory.json)。

## 历史数字复核

| 口径              | 历史参考 | 本次第三版正文 |
| ----------------- | -------: | -------------: |
| 正文章节          |       18 |             18 |
| 图片引用          |    约 21 |             21 |
| Python Tutor 围栏 |    约 39 |             39 |
| YouTube 引用      |    约 26 |             26 |
| 代码块            |   约 406 |            406 |

历史参考与本次正文口径一致。若合并附录和参考页，第三版共 418 个代码块、40 个 Python Tutor 围栏，图片和视频引用数仍为 21 和 26。详细分类见 [audit-summary.md](../reports/audit-summary.md)。

## 英文原站对照

2026-12-15 逐页抓取，经典版 30 页、第三版 24 页均获得 HTTP 200，两个原站目录与本地页面映射无缺节。经典版首页为译站的项目介绍，目录对照用于验证版本和章节覆盖。缓存中保存最终 URL、抓取时间、ETag、Last-Modified 及 HTML 哈希。当前只有一轮快照，所有页面的 Last-Modified 响应均为 2026-11-10，无法用它确定具体近期内容改动。[英文经典版目录](https://composingprograms.com/pages/) · [英文第三版目录](https://composingprograms.com/3ed/)

- 第三版英文 HTML 提取 1,101 个段落、421 个块级代码，其中 1,038 个段落、372 个代码块与本地规范化文本精确匹配。代码相同以归一化的文本哈希为证据。MyST 输出、段落拆分、代码分块和标记差异会影响计数。抽查 1.6 的求根示例和「增长阶」附录时，发现原站公式的视觉标记和辅助文本会造成文字重复。逐页报告保留其余候选项的节点序号与小节，未核实为正文缺失。
- 经典版 HTML 提取 1,403 个段落、663 个块级代码，512 个代码块与本地匹配。中文正文需要语义对齐，英文段落精确匹配率不用于判断经典版缺译。
- 第三版 1.3 的原站视频是带标题的 YouTube iframe，本地保持同一 ID 的普通链接；原站含 MyST notebook 容器，本地使用 Python Tutor 围栏。容器数量包括普通 notebook 单元，不能直接作为缺失的交互图数量。[英文第三版 1.3](https://composingprograms.com/3ed/defining-new-functions/)
- 经典版 1.2–1.7 的 26 个延迟加载 iframe 视频在对应中文章节中没有同 ID 链接。经典版 1.1 的两条安装教程链接已保留，英文原站也以链接展示。[英文经典版 1.1](https://www.composingprograms.com/pages/11-getting-started.html) · [英文经典版 1.3](https://www.composingprograms.com/pages/13-defining-new-functions.html)
- 逐页资源对照、上游同源已抓取目标的锚点检查以及未匹配候选项见 [upstream-diff.json](../reports/upstream-diff.json)。跨语言段落等价、动态 notebook 内容及首次快照之前的更新历史仍待核实。
