# Phase 4.2 人工验收清单

预计 18 分钟。打开 [本地生产预览](http://localhost:5180/)。若服务已关闭，在项目根目录依次运行 `bun run build` 和 `bun run vitepress preview --port 5180 --strictPort`。

- [ ] **双语和导航 · 3 分钟。** 打开[中文首页](http://localhost:5180/)和[英文首页](http://localhost:5180/en/)，各点一次底部下一页。两边均进入本语言的 1.1，继续下一页到 1.2。打开[旧标题锚点](http://localhost:5180/en/2/8#orders-of-growth)，切换到中文，再刷新、后退、前进。预期保留对应小节，标题可见，返回中文首页可看到上一次英文阅读的偏好入口。
- [ ] **完全数与锁 · 3 分钟。** 打开[中文 2.3.3](http://localhost:5180/2/3#section-2-3-3)和[英文 4.8.5](http://localhost:5180/en/4/8#section-4-8-5)。核对历史输出含 1，正确示例输出 `[6, 28, 496]`，最小周长示例的首项为 4。切换锁小节语言，核对 Lock 可以跨线程释放，RLock 由持有线程释放。
- [ ] **数学和图片 · 3 分钟。** 在[英文 2.8.3](http://localhost:5180/en/2/8#section-2-8-3)和[英文 2.8.4](http://localhost:5180/en/2/8#section-2-8-4)切换浅色和深色，并在浏览器设备模式设为 390 × 844。预期根号、分行公式、递归树和[效率图](http://localhost:5180/2/8#addition-growth-experiment)清楚可见，页面本身无横向滚动。
- [ ] **代码和交互 · 3 分钟。** 在[中文 1.2](http://localhost:5180/1/2)复制 `>>> 42` 示例并粘贴到纯文本编辑器，预期保留提示符和输出。前往[英文 1.6](http://localhost:5180/en/1/6)推进环境图一步，到[中文 3.2](http://localhost:5180/3/2)确认 `(quotient 10 2)` 输出 5。抽看[中文 SQL](http://localhost:5180/4/3)的缩进和局部横向滚动。
- [ ] **跨版本参考和附录 · 3 分钟。** 从[中文 1.7 函数参考](http://localhost:5180/1/7#addition-functions-reference)打开第三版函数参考，浏览器后退恢复锚点。从[中文 3.5](http://localhost:5180/3/5)进入 Gleam 附录，在[代数数据类型](http://localhost:5180/appendices/gleam#addition-algebraic-data-types)切换语言，再返回第三章并进入 4.1。预期附录中有代码高亮，主线直接从 3.5 到 4.1。
- [ ] **外部资源降级 · 3 分钟。** 在[英文 1.2](http://localhost:5180/en/1/2)展开再收起一个视频，预期首次进入不加载播放器，外链始终可用作备用入口。若能访问 YouTube，点播放确认。打开[中文 4.5.4](http://localhost:5180/4/5#section-4-5-4)展开事实和规则，预期即使原站执行器打不开，本地查询、事实和规则仍可阅读。
