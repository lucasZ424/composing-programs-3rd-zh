# 内容与资源审计工具

从仓库根目录使用已安装的项目依赖。Python 只使用标准库，无需虚拟环境。Bun 复用原有 VitePress Markdown-It 解析器和 Sharp，后者是锁文件中的传递依赖。若 Bun 尚未加入 PATH，使用 `--bun` 指定可执行文件。

```powershell
bun install --frozen-lockfile
bun run build
python -B tools/audit/upstream.py --image-headers
python -B tools/audit/audit.py --ocr tesseract
python -B -m unittest discover -s tools/audit
bun test tools/audit/markdown.test.ts
```

联网命令只访问英文教材 HTML 和站内配图的 HTTP 头，单请求串行，间隔至少一秒。已有成功缓存会复用。用 `--refresh` 发送条件请求并记录前后 HTML 哈希。直接运行 `audit.py` 只读取本地文件和缓存，上游未抓取的页面以未验证标记。可省略 `--ocr`，文字内容标记为待人工检查。

`.temp/audit-cache/` 已由现有 `.temp` 规则忽略。Markdown 使用内容哈希及解析器依赖指纹更新缓存。报告写入 `reports/`，审计只写缓存与报告。增量运行不会再请求已有成功缓存。Markdown 解析错误写入报告，命令以非零退出；已知资产差异作为报告条目，供后续质量门禁决策。

本地定位使用相对文件路径、行号、小节标题及段落或资源序号。上游定位使用来源 URL 和 HTML 行号或正文节点序号。自动比对用归一化文本和图片文件名提示人工核对，特别是译文语义、图片文字及嵌入组件。上游图片 HEAD 仅核对可用性和媒体类型。

## 经典版中英资源回归

```powershell
python -B tools/audit/import_classic.py
bun run build
python -B tools/audit/validate_classic.py
bun run oxfmt reports/phase2-validation.json
```

导入器读取现有经典英文缓存，生成英文 Markdown、站点映射、录制轨迹与资源对照。已有英文页与新结果不同时默认停止。只有经过校验的旧生成稿可以通过 `--replace-generated` 更新。运行验证器可重新检查构建后的语言切换、锚点、本地链接、图片、公式及视频入口。浏览器和命令结果通过可选的 `--browser-evidence`、`--checks` JSON 归档，省略时只输出已执行的构建产物检查。
