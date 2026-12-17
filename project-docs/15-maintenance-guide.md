# 个人版维护指南

## 修改正文与资源

1. **经典中文正文。** 编辑 `docs/classic/<章>/<节>.md`，保留章节编号和已有标题锚点。中文术语及本地化写法参见 [术语表](12-terminology.md)。
2. **经典英文。** 将来源 HTML 留在现有缓存中。英文 `docs/en/` 的生成稿有内容校验，经过审核的局部修订放入 `tools/audit/classic-errata.json`，续用可追踪的原文匹配及中英文编者片段。更新前可运行 `python -B tools/audit/import_classic.py --section 2.3` 校验预期。默认导入在文字冲突时退出。只有校对过生成差异后才使用 `--replace-generated`。
3. **双语增补。** 编辑 `content/classic-additions/<id>.zh.md` 和对应 `.en.md`，来源和插入点由 `.vitepress/data/classic-additions.json` 维护。保留现有 `addition-<id>`。
4. **教学图片。** 原静态资源在 `docs/public/img/`，教材用 `/img/...` 访问。检查版权来源、双语引用和替代文本，能复用已有图片时沿用原路径。经典英文共享 PNG 的说明见导入器 `FIGURE_ALT`。
5. **视频与外链。** 已恢复的视频由现有导入映射和 `ClassicVideo` 组件维护。核对视频 ID、来源小节和原始观看链接。修复站内链接应先查实际目标锚点，外部教学资源保留其来源入口。
6. **稳定锚点。** 经典小节使用 `section-章-节-小节`，附录和增补使用 `addition-<id>`。更改任一位置后重新导入并运行生产验证，核对锚点和导航链。[双语映射](../reports/classic-bilingual-map.json)

## 回归与重新打包

按受影响范围先做局部检查。改动正文、双语导航或资源后，运行生产回归：

```powershell
bun run typecheck
bun run lint
bun run test
bun run build
python -B tools/audit/validate_classic.py --output .temp/maintenance-validation.json
python -B tools/audit/run_classic_examples.py
python -B tools/release/pack.py
```

网站改动先用 `bun run dev` 查看。阅读包改动用独立目录解压、双击 `Start-Reading.cmd`，检查深层地址、刷新及实际联网边界。文件位于 `release-local/`，用同名 `.zip.sha256` 核对。生成中的记录和本地结果保留于已忽略的 `.temp/`，版本审核证据保留于 `reports/`。

`bun run format:check` 在含历史 CRLF 的 Windows 工作树可能失败。检查改动文件的格式，团队如需统一行尾，应单独审议仓库级规则。

## 查看上游

经用户同意获取上游信息后，可用 `git fetch upstream`，再用 `git log HEAD..upstream/main` 和 `git diff HEAD upstream/main -- <path>` 审阅。先检查当前分支和工作树，保留个人修订与原始缓存，再按小节选择技术修正。把新原文、个人变更及第三版增补逐项对照。更新源缓存或重建生成稿前确认原件仍可回溯。涉及发布或对外再分发时参照[许可清单](17-sources-and-licenses.md)。
