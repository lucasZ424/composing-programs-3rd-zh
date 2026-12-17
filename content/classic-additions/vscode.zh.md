### 安装和配置 Visual Studio Code

编辑器是用来编写和修改程序的应用。请从 [Visual Studio Code 下载页面](https://code.visualstudio.com/download) 获取适合你的操作系统的官方安装包。

**Windows**。下载与你的计算机架构相符的用户安装程序并运行。

**macOS**。下载通用版压缩包，解压后把 Visual Studio Code 拖入「应用程序」文件夹。

> 编者注：VS Code 是可选工具，下一小节也可以直接在系统终端中操作。

要添加 Python 支持，请点击左侧栏的「扩展」图标 ![“扩展”图标](/3ed/img/vscode_extension-6e48208a51b452571a78165ec368c39a.png)，搜索 `python`，安装由 Microsoft 发布的 [Python 扩展](https://marketplace.visualstudio.com/items?itemName=ms-python.python)。

打开命令面板，运行 **Python: Select Interpreter**，选择上一小节已核对的解释器。再从「终端 → 新建终端」打开集成终端，重复核对版本及可执行文件路径。随后可以按下一小节的步骤直接在该终端启动 Python。下图演示的是一次交互式会话，版本信息取决于你的实际安装。[VS Code Python 官方教程](https://code.visualstudio.com/docs/python/python-tutorial)

![在 VS Code 集成终端中运行的 Python 交互式会话](/3ed/img/vscode_terminal-98f51557563a5065d45757cb3a2f9df1.png)
