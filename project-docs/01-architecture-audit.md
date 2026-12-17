# Phase 0.2 — 站点架构审计

基线为 `dev/3ed-bilingual` 上的 `56cbeeaae3c0b7e69643aa36340e9ece8eac958c`。工具链和 Windows 检出的换行差异见 [Phase 0.1 基线](00-environment-baseline.md)。

## 模块依赖

```mermaid
flowchart LR
    Content["docs Markdown 与 frontmatter"] --> VitePress["VitePress 配置与 rewrites"]
    VitePress --> Renderer["Markdown-It、Shiki、脚注与 MathJax"]
    Renderer --> Fences["Python Tutor 与 Scheme 围栏插件"]
    Fences --> Theme["Vue 主题与 ClientOnly 组件"]
    Tracer["Python 轨迹生成脚本"] --> Trace["预生成轨迹 JSON"]
    Trace --> Theme
    Scheme["CodeMirror、BiwaScheme 与页面会话"] --> Theme
    Asset["docs/public 与主题字体"] --> Build["Vite 静态构建"]
    Theme --> Build
    VitePress --> Build
    CI["GitHub Actions"] --> Build
    Build --> Hosting["静态产物与托管配置"]
```

| 模块            | 当前实现                                                                                                                                                                                                                                     | 后续处理                                                                                               |
| --------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------ |
| 页面与 rewrites | `.vitepress/config.ts` 将 `docs` 设为源目录。经典版由 `classic/:chapter/:page.md` 映射到 `/:chapter/:page`，第三版由 `3ed/:section/:page.md` 映射到 `/3ed/:page`。第三版附录沿用同一 rewrites。VitePress 使用 clean URLs。                   | 复用构建和旧路由。扩展第三版语言路由，保持现有分享链接可达，提前约定稳定锚点。                         |
| 导航与搜索      | 顶栏按版本切换，侧栏按 `/3ed/` 和 `/` 分组。第三版侧栏标签已经中文化。Vite 别名把默认搜索框换成 `SearchBox.vue`，它基于 MiniSearch、VitePress 本地索引和当前侧栏。                                                                           | 复用版本信息、侧栏和快速跳转。按语言生成链接、设置索引范围及搜索结果语言。                             |
| Vue 主题        | `theme/index.ts` 扩展 VitePress 默认布局。SourceLink 使用 frontmatter 中的原文信息，NavActions 提供 GitHub 星数和主题切换。Giscus 以页面标题匹配讨论。                                                                                       | 复用组件和样式。设计语言切换入口、讨论映射及每语言元数据。                                             |
| Markdown        | Markdown-It 解析 Markdown，Shiki 高亮，`logic` 映射为 Scheme；脚注插件和 `math: true` 扩展标记。VitePress 调用 MathJax 生成公式标记。两个围栏插件依次包装默认渲染器并输出 ClientOnly Vue 组件。                                              | 直接复用解析器、公式、脚注与代码高亮。保留链接 ID、公式区间和围栏参数。                                |
| Python Tutor    | `pytutor-fence.ts` 解析 `step`、`cumulative`、`height`。组件按代码哈希加载轨迹，支持步进、滑块、帧和指针；找不到轨迹时渲染外部 Python Tutor iframe。轨迹来自 `scripts/generate-pytutor-traces.py`。                                          | 英中页面中的同一代码可共享轨迹。翻译说明时保持代码哈希稳定，或按显式再生成流程验证新轨迹。             |
| Scheme          | `scheme run` 经过 `cleanFenceCode` 后进入 `SchemeRunBlock.vue`。CodeMirror 编辑代码，BiwaScheme 求值；会话按页面及围栏序号执行并复用定义。普通 `scheme` 只高亮。                                                                             | 直接复用经典版实现。第三版的普通 Gleam 围栏沿用高亮，运行能力目前没有对应组件。                        |
| 资源            | `docs/public/img` 和 `docs/public/3ed/img` 按现有 URL 原样复制。`.vitepress/theme/fonts` 由主题 CSS 导入并由 Vite 打包。`assets/og-image.svg` 在 public 目录外，构建中的分享图引用 public PNG。                                              | 复用公共 URL 和字体。对图片标签与 alt 文本建立语言处理规则。                                           |
| 构建与 CI       | `bun run dev` 启动开发服务器，`bun run build` 构建到 `.vitepress/dist` 并生成 sitemap。Ubuntu CI 依次执行冻结安装、types、lint、format、tests、build。Dependabot 有独立的非大版本自动合并工作流。                                            | 复用现有命令和测试，按需要接入内容清单、资源引用及跨语言锚点检查。                                     |
| 部署            | `netlify.toml` 使用 Bun 1.4.5 构建并发布 `.vitepress/dist`，含旧 Netlify 域 301 和 Giscus CSS CORS 配置。`cloudflare.config.ts` 声明自定义域、自动末尾斜杠和 404 页；`docs/public/_headers` 也声明 Giscus CSS CORS。仓库 CI 未声明部署步骤。 | 复用静态产物约定。发布前按 fork 的域名配置 canonical、sitemap 和站点外部集成，再单独验证真实托管行为。 |

## 下一阶段需要建立的能力

1. 用稳定的章节标识建立第三版英文来源、中文译文与两种公开 URL 的映射。以章节标识和稳定锚点连接对应页面。
2. 定义新增语言路由的兼容规则、VitePress 导航和搜索范围，以及每语言的 canonical、语言元数据和交叉语言链接。当前 `lang` 全站为 `zh-Hans`，canonical 由 `pageData.relativePath` 和原中文站域拼接。
3. 定义译文复用和增量更新的验收口径。复用 `TRANSLATION.md`、`GLOSSARY.md`、代码审计脚本和测试；基于清单增加来源快照、段落对齐和人工确认状态。
4. 明确视频展示需求后再新增相应能力。现有第三版教材的 YouTube 资源以链接展示，现有 iframe 是 Python Tutor 缺轨迹时的回退。
5. 将本次找到的 28 处断锚点和经典版视频差异作为现状登记。新增质量门禁前要决定旧差异的处理方式。
