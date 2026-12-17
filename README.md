# Composing Programs — Extended Edition

基于 CS Five 经典版中文翻译的个人双语学习版本。以 John DeNero 的《Composing Programs》经典版四章 29 节为主线，保留 Python、Scheme、SQL 和原有实例，加入经审核的第三版知识、双语 Gleam 选读附录及少量 CS 61A 课程入口。第三版英文仍可独立查阅。本项目由个人维护，当前为 **v1.0.0 Release Candidate**。

## 开始阅读

- **已有独立阅读包**。完整解压 `Composing-Programs-Extended-v1.0.0.zip`，双击里面的 `Start-Reading.cmd`。需要 [Python 3.9 或更新版本](https://www.python.org/downloads/windows/)，无需安装项目依赖。浏览器在本地服务就绪后打开。
- **已有源码和生产构建**。双击项目根目录的 `Start-Reading.cmd`。默认地址为 `http://127.0.0.1:5173/`，若端口已被占用，则使用控制台显示的新地址。结束阅读时按 Ctrl+C 或关闭控制台窗口。
- **切换语言**。在经典版正文或 Gleam 附录顶部选择 English 或简体中文。共享章节锚点用于保留小节位置。

## 开发和重新打包

使用兼容的 Bun 及锁文件安装开发依赖。工具版本见 [环境基线](project-docs/00-environment-baseline.md)。

```powershell
bun install --frozen-lockfile
bun run dev
bun run build
python -B tools/release/pack.py
```

生产构建位于 `.vitepress/dist/`。`pack.py` 根据已有构建生成 `release-local/` 中的阅读 ZIP 与 SHA-256 文件。只阅读已有构建或阅读包时，可以直接启动。

## 离线与联网

| 场景                                                                        | 使用条件                                                     |
| --------------------------------------------------------------------------- | ------------------------------------------------------------ |
| 双语正文、切换、查找、图片、随站字体、代码高亮和数学公式                    | 本地可用。                                                   |
| 随站发行的 Python Tutor 环境轨迹、Scheme 编辑运行                           | 本地可用。当前 Tutor 轨迹覆盖已录制示例。                    |
| YouTube、Python Tutor 外站、Logic 原站、Gleam Playground、CS 61A 和参考页面 | 需要网络。视频折叠时无需播放器，外部参考入口由读者主动访问。 |

Gleam 示例提供源码和高亮。附录的编译和运行由外部工具提供。Windows CRLF 工作树的整仓格式检查和实际 LF 快照结果见[最终验收](project-docs/16-release-readiness-report.md)。

## 目录

| 路径                                         | 用途                                         |
| -------------------------------------------- | -------------------------------------------- |
| `docs/classic/`、`docs/en/`                  | 经典中文正文、经典英文导入稿与英文附录。     |
| `docs/3ed/`、`docs/appendices/`              | 独立第三版参考和中文版 Gleam 附录。          |
| `content/classic-additions/`、`docs/public/` | 成对增补片段和静态教学资源。                 |
| `.vitepress/`                                | 路由、主题、组件、搜索、构建及本地互动数据。 |
| `tools/audit/`、`tools/release/`             | 来源导入、审计、独立启动和打包工具。         |
| `project-docs/`、`reports/`                  | 项目进度、决策、审阅及验证证据。             |

## 来源与署名

感谢原作者 [John DeNero](https://denero.org/)，SICP 作者 Harold Abelson、Gerald Jay Sussman 与 Julie Sussman，以及 [CS Five 译者与贡献者](https://github.com/csfive/composing-programs-zh/graphs/contributors)。英文来源是[经典版](https://composingprograms.com/pages/)和[第三版](https://composingprograms.com/3ed/)。[上游项目及其在线版本](https://composingprograms.csfive.org/)仍可查阅。

站点代码保留上游 [MIT 许可](LICENSE)。中文译文、英文原作、第三版内容、图片和第三方组件的声明与待核对事项见[来源与许可清单](project-docs/17-sources-and-licenses.md)。日常维护见[维护指南](project-docs/15-maintenance-guide.md)，改动历史见[变更记录](CHANGELOG.md)。
