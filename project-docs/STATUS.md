# STATUS — Composing Programs — Extended Edition

更新于 2026-12-16。每次开发任务开始前读取本页，完成阶段性任务后更新决策、验证结果和遗留问题。执行规范见 [AGENTS.md](../AGENTS.md)，阶段范围见 [路线图](04-project-roadmap.md)。

## 当前项目与决策

- 目标是个人长期使用的双语计算机科学教材。经典版（第二版）的四章、29 节、编号、递进顺序和现有中文译文构成主体。保留 Scheme、异常处理、解释器及第四章全部内容，从第三版选择有教学价值的知识与资源。第三版英文继续作为独立参考。
- 方向修订。旧方向为完整翻译第三版；新方向为以经典版为主，有限引入第三版材料。先审核知识增量，再规划对应的双语展示与整合。
- 当前版本为 **v1.0.0 Release Candidate**，用于个人本地阅读。等待用户完成最终人工确认。开发分支为 `dev/3ed-bilingual`，HEAD 为 `56cbeeaae3c0b7e69643aa36340e9ece8eac958c`。远程配置沿用 [origin](https://github.com/lucasZ424/composing-programs-3rd-zh) 和 [upstream](https://github.com/csfive/composing-programs-zh)。
- 经典版英文负责教材结构与原意，现有中文译文是复用优先的译文基线，第三版英文和明确选取的官方 CS 61A 材料是增补来源。保留经人工审阅的内容和来源。 [经典版英文](https://composingprograms.com/pages/) · [第三版英文](https://composingprograms.com/3ed/)

## 已完成工作与交付物

| 阶段 | 已完成成果                                                                                                                                                                                                                                                                                                                                                               |
| ---- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| 0.1  | [环境基线](00-environment-baseline.md) 包含 Windows、Bun、Git、依赖、CI 和浏览器预览验证。                                                                                                                                                                                                                                                                               |
| 0.2  | [架构](01-architecture-audit.md)、[内容](02-content-audit.md)、[资源](03-asset-audit.md) 审计完成。保留 [内容清单](../reports/content-inventory.json)、[资源清单](../reports/asset-inventory.json)、[上游差异](../reports/upstream-diff.json)、[摘要](../reports/audit-summary.md) 与 [审计工具及测试](../tools/audit/README.md)。54 页完成扫描，54 页完成上游信号对照。 |
| 0.3  | 建立新版 [工程规范](../AGENTS.md)、[路线图](04-project-roadmap.md) 与本交接文件。工作区仍保留前两阶段的未跟踪成果。                                                                                                                                                                                                                                                      |
| 1    | 完成 [版本映射](05-edition-mapping.md)、[知识差异](06-knowledge-delta-audit.md)、[目录草案](07-proposed-extended-toc.md)、[整合清单](../reports/integration-manifest.json) 和 [摘要](../reports/content-delta-summary.md)。经典 29 节，第三版 18 节、参考页、4 个附录及两版前言已核对。63 条决策的 Phase 1 待审快照已保留。                                              |
| 2    | 完成经典中英各 29 页、165 个共享锚点、26 个视频恢复与 17 张图复用。[工程报告](08-phase2-implementation-report.md) · [验证记录](../reports/phase2-validation.json)                                                                                                                                                                                                        |
| 3.1  | 10 项按已审核范围实施，包含 11 个双语锚点、5 张复用图片。[实施报告](09-core-integration-report.md) · [译文审阅稿](../reports/phase3-translation-review.md)                                                                                                                                                                                                               |
| 3.2  | 完成五处外审修订与 11 项选读。经典主线维持 29 节，章末新增独立双语 Gleam 附录。[实施报告](10-appendix-integration-report.md) · [审阅稿](../reports/phase32-translation-review.md)                                                                                                                                                                                        |

Phase 0.2 架构审计的第三版主线双语建议属于旧方向。稳定 ID、锚点、资源和组件复用建议适用于新方向。README 和 CONTRIBUTING 保留为上游项目说明与贡献惯例，fork 当前范围以本页、AGENTS.md 和新路线图为准。

## 已废弃的要求

完整翻译第三版、复杂跨版本翻译记忆库、自动追踪并同步第三版全部更新、公众社区协作体系，以及仅为公开发布增加的工程复杂度。公开部署、GitHub Pages 和上游贡献是待用户单独决定的选项。

## 最新验证

- Phase 5 提供 Windows 启动入口、离线阅读 ZIP 和 SHA-256，关闭四类继承的非必要联网服务。独立解压后验证经典中英各 29 节、附录、回环静态资源和断网交互。[交付报告](16-release-readiness-report.md) · [维护指南](15-maintenance-guide.md) · [来源与许可](17-sources-and-licenses.md)

- Phase 4.2 落实四项外审裁决，处理 28 处历史断锚，修复英文独立公式和图像替代文本。经典双语各 29 节的下一页链路通过，四种视口的浅色与深色完成浏览器实测。[最终验收](13-final-acceptance-report.md) · [人工清单](14-manual-acceptance-checklist.md) · [验证数据](../reports/phase42-validation.json)

- Phase 4.1 已完成 29 节中英文结构扫描及逐节语义抽样，修复 9 项，4 项待外审，3 项为已接受记录。11 组隔离实跑和经典 546 个 Python 围栏静态检查通过。[全书审计](11-full-content-audit.md) · [修订审阅稿](../reports/content-corrections-review.md) · [核心术语](12-terminology.md)

- Phase 3.2 完成两版页面、附录锚点、代码高亮、移动端、既有导航和资源回归。本机未发现 Gleam 运行环境，示例与第三版源码完成静态核对。

- Phase 3.1 六组中英 Python 示例和异常边界通过实际执行。静态回归覆盖 58 个经典页面、24 个第三版页面、11 个新增共享锚点、5 张新增引用图片与 26 个既有视频。浏览器复验六个章节的全部 11 个锚点，并抽验视频、配图、Tutor、公式和第三版。
- Phase 2 类型检查、Lint、生产构建、42 项站点测试及 12 项审计测试通过。整仓 Oxfmt 在现有 Windows CRLF 检出下报告既有行尾差异，本轮范围通过。实测桌面六节、移动端三节及移动菜单、刷新与历史位置、Tutor 和 Scheme。26 个视频嵌入结构经浏览器验证，1 个确认实际播放。
- Phase 1 新的 `python -B tools/audit/delta_manifest.py` 验证两份目录覆盖、清单与逐项报告一致、来源文件、章节锚点、P0–P2 和待审状态，并复算无重叠英语词数和去重图片。Python 审计单测 7 项（含本轮新增 2 项）、Bun 审计单测 2 项、原站点单测 40 项均通过。
- Phase 1 为文档、清单和审计工具任务，完整站点构建和浏览器预览沿用 Phase 0 的记录。本轮新文档与清单使用定向 Oxfmt 检查。

- Phase 0.3 中 `bun run typecheck`、`bun run lint`、`bun run build` 均通过。原有单元测试 40 项，Bun 审计测试 2 项，Python 审计测试 5 项，均通过。
- Phase 0.3 确认本地、上游两个审计 CLI 的 `--help` 可用。开发服务器验证时 5173 已被占用，VitePress 成功启动于 5174，临时验证进程已停止。完整审计沿用 Phase 0.2，浏览器验收沿用 Phase 0.1 的七页基线。
- 本阶段三份治理文档定向 Oxfmt 检查通过。整仓 `bun run format:check` 退出码为 1，仍报告既有的 101 个 CRLF 文件。Phase 0.1 的同提交 LF 快照通过。

## 遗留问题

- 经典版 26 个视频保留按需加载以及原始链接，Phase 4.2 抽查播放器展开及卸载，实际播放仍需按网络环境确认。26 个 Logic 示例保留代码与外站入口，站内没有 Logic 执行器。Gleam 附录已核对高亮，本机未运行编译器。
- 经典版英文目录显示 CC BY-SA 3.0 Unported，经典版英文 1.1 正文提及非商业条件，仓库 README 标注经典版及其译文为 CC BY-NC-SA 3.0。英文全文导入和公开发布前需核对适用的来源许可与署名。[经典版英文目录](https://composingprograms.com/pages/) · [经典版英文 1.1](https://www.composingprograms.com/pages/11-getting-started.html)
- Windows 检出的 CRLF、`python3` 的 WindowsApps 别名和示例动态检查的 `signal.alarm` 兼容性已知。构建仍有 BiwaScheme `eval` 与大分块警告。Phase 0.1 预览记录了 Vue Badge 重复注册及 Giscus 讨论提示。
- Phase 3.1 的译文逐段核对，审阅稿从入站片段直接生成。
- Phase 3.1 已完成两个原作 TODO 编者注和 Hog Two Ways 选读链接。4.2.2 另有一处原作引用占位，保持原状。

## 待办与下一步

个人阅读版已具备正式冻结条件，候选状态等待用户最终确认。由用户决定提交和标签时机。公开发布前的许可核对仍待单独决定。
