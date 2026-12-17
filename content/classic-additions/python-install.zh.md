请为你的操作系统安装稳定版 Python 3。

**Windows**。从 python.org 或 Microsoft Store 安装 [Python 安装管理器](https://docs.python.org/3/using/windows.html#python-install-manager)。打开新的终端，运行 `python --version` 和 `python -c "import sys; print(sys.executable)"`，核对版本及可执行文件路径。如果机器上装有多个 Python，`pymanager list` 会列出可用的解释器。再用 `py -3 -c "import sys; print(sys.executable)"` 比较两个命令指向的路径。如果 `python` 调起了其他安装，请使用已核对的启动命令或目标解释器的完整路径。如果命令打开了商店或命中了意外的别名，请查阅 [Windows 故障排查说明](https://docs.python.org/3/using/windows.html#troubleshooting)。

**macOS**。下载 [官方 Python 3 macOS 安装包](https://www.python.org/downloads/macos/)，打开 `.pkg` 文件并按提示安装。如安装过程有提示，请在安装好的 Python 文件夹中运行 `Install Certificates.command`。打开新的终端，用 `python3 --version` 和 `python3 -c "import sys; print(sys.executable)"` 核对版本及路径。如果装有多个版本，请使用所需解释器的可执行文件路径。[Python 的 macOS 官方文档](https://docs.python.org/3/using/mac.html)

Julia Oh 制作的原教程仍可供参考，其中的安装界面可能与当前版本不同。[Windows 安装](https://www.youtube.com/watch?v=54-wuFsPi0w) · [Mac 安装](https://www.youtube.com/watch?v=smHuBHxJdK8)
