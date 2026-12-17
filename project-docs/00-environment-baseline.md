# Phase 0.1 — 开发环境基线

验证日期为 2026-12-15，使用 Windows 原生 PowerShell。站点预览与静态构建已验证，Windows 工作区的格式检查受 Git 换行配置影响。

## 仓库与工具

| 项目      | 基线                                                                                                                           |
| --------- | ------------------------------------------------------------------------------------------------------------------------------ |
| 系统      | Windows 26H2 x64，NT 10.0.26300，PowerShell 7.7.0                                                                              |
| Git       | 2.50.1.windows.1                                                                                                               |
| origin    | https://github.com/lucasZ424/composing-programs-3rd-zh.git                                                                     |
| upstream  | https://github.com/csfive/composing-programs-zh.git                                                                            |
| 开发分支  | 从干净的本地 `main` 创建 `dev/3ed-bilingual`                                                                                   |
| 原始 HEAD | `56cbeeaae3c0b7e69643aa36340e9ece8eac958c`                                                                                     |
| Node.js   | 24.16.0，已在 PATH                                                                                                             |
| Bun       | 1.4.5（`a7733435c`），官方 Windows x64 二进制，解压在项目的 `.temp`                                                            |
| Python    | `python` 调用 LibreOffice 的 3.12.13，`python3` 指向 WindowsApps 别名，`py --version` 报告找不到已安装的 Python                |
| Git Bash  | Git for Windows 自带，PATH 中的 `bash` 优先指向 Windows 的启动器。Codex 沙箱拒绝启动 Git 自带的 Bash，本次在 PowerShell 中完成 |
| 虚拟环境  | 无活跃 Python 虚拟环境，未新建 `.venv`                                                                                         |

两个远程地址在任务开始前已配置。上游 fetch 未执行，本地分支指向原始 HEAD。

## 仓库结构与运行机制

- VitePress 1.6.4、Vite 5.4.19、Vue 3.5.47 和 TypeScript。文档在 `docs/`，站点配置和组件在 `.vitepress/`，静态输出为 `.vitepress/dist/`。仓库有 54 个教材 Markdown 文件。
- Markdown 使用 Shiki 高亮、Markdown-It 脚注和 MathJax 公式渲染。自定义围栏将 Scheme 示例接入 CodeMirror 和 BiwaScheme，将 `py tutor` 示例接入 Vue 组件。
- Python Tutor 动态加载已入库的 `.vitepress/data/pytutor-traces.json`（1,086,632 字节）。本次使用原有轨迹。生成脚本使用 Python 标准库，`bun run pytutor:gen` 会调用 `python3` 并写入轨迹文件。
- `scripts/check-python.py` 使用标准库，`--help` 在本机正常。动态检查依赖 Windows 没有的 `signal.alarm`。`scripts/build-fonts.py` 额外需要 `fontTools`，并包含网络下载逻辑。这些脚本独立于本阶段的 CI。
- `.github/workflows/ci.yml` 在 Ubuntu 上用 Bun 安装冻结依赖，再依次执行下表的五项检查。单元测试使用 `bun:test`，覆盖 Scheme 会话、解析与求值、Markdown 围栏及 Python Tutor 工具。

## 重新初始化与日常开发

在已有仓库中进入根目录并切换到 `dev/3ed-bilingual`。如果需要从头检出，使用 `git clone --config core.autocrlf=false https://github.com/lucasZ424/composing-programs-3rd-zh.git` 保留 LF，再核对分支起点和上游地址。新检出可从 [Bun 官方发布页](https://github.com/oven-sh/bun/releases/tag/bun-v1.4.5) 获取本次使用的 `bun-windows-x64.zip`，解压至项目内的 `.temp/bun-1.4.5`。

在 PowerShell 中执行：

```powershell
$env:Path = (Resolve-Path .temp/bun-1.4.5/bun-windows-x64).Path + ';' + $env:Path
$env:BUN_INSTALL_CACHE_DIR = Join-Path (Resolve-Path .temp).Path 'bun-cache'
bun --version
bun install --frozen-lockfile
bun run dev
```

PATH 的设置只影响当前终端。若 Bun 已在 PATH，可直接运行 Bun 命令。开发服务器默认使用 [localhost:5173](http://localhost:5173/)，停止前台服务用 Ctrl+C。

## 安装与验证

| 实际命令                                 | 退出码 | 耗时    | 结果                                                                                          |
| ---------------------------------------- | ------ | ------- | --------------------------------------------------------------------------------------------- |
| `bun install --frozen-lockfile`          | 0      | 33.56 s | 安装 257 个包，锁文件 SHA-256 前后一致                                                        |
| `bun run typecheck`                      | 0      | 4.63 s  | 通过，未见警告                                                                                |
| `bun run lint`                           | 0      | 0.19 s  | 通过，未见警告                                                                                |
| `bun run format:check`（当前检出）       | 1      | 0.20 s  | 101 个文件被报告为格式异常。提交使用 LF，本机 `core.autocrlf=true` 检出为 CRLF                |
| `bun run format:check`（原提交 LF 快照） | 0      | 0.20 s  | 101 个文件全部通过，格式配置和版本相同                                                        |
| `bun run test`                           | 0      | 1.07 s  | 5 个文件，40 项通过，0 项失败                                                                 |
| `bun run build`                          | 0      | 21.98 s | 静态输出和 sitemap 正常生成。BiwaScheme 有 3 条 `eval` 警告，另有压缩后分块超过 500 kB 的警告 |

LF 复核使用 `git -c core.autocrlf=false archive` 导出原提交，再用原版 Oxfmt 执行项目命令。当前检出仍保留 CRLF，推荐在按 LF 检出的副本上运行格式检查。依赖安装在 Codex 沙箱内遇到 Bun 临时目录 `EBADF`，在沙箱外按同一锁文件安装成功。

## 本地预览

`bun run dev` 已启动，监听 `[::1]:5173`。以下地址均返回 HTTP 200，并通过浏览器访问：

| 页面                        | 路径                           |
| --------------------------- | ------------------------------ |
| 经典版首页                  | `/`                            |
| 第三版首页                  | `/3ed/`                        |
| 1.2 Elements of Programming | `/3ed/elements-of-programming` |
| 1.3 Defining New Functions  | `/3ed/defining-new-functions`  |
| 1.4 Designing Functions     | `/3ed/designing-functions`     |
| 2.2 Sequences               | `/3ed/sequences`               |
| 3.2 Functional Programming  | `/3ed/functional-programming`  |

两版侧栏正常，第三版五个章节均通过侧栏跳转。五节均有代码高亮，1.2 的四张配图和 3.2 的两张配图实际加载成功。第三版「增长阶」附录渲染了 99 个 MathJax 节点。1.3 的 Python Tutor 「下一步」将滑块值从 0 推进到 1。1.2、1.3 和 1.4 的 YouTube 链接已检查链接目标，外站播放未执行。

浏览器控制台未捕获 error 级日志。观察到 Vue 重复注册 `Badge` 的警告，以及 giscus 找不到讨论的提示。构建产物中检查了上述七页和「增长阶」附录引用的 19 条本地静态资源路径，缺失 0 条。本次未抓取全站网络请求。完整教材 Python 动态检查、字体构建和轨迹再生成未执行。

可以进入 Phase 0.2。当前 Windows 检出的格式检查仍需在 LF 环境中复现，构建和浏览器警告已记录。
