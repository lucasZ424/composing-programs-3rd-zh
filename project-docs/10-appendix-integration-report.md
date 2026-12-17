# Phase 3.2 — 审核修订与选读整合

完成五处 Phase 3.1 外审修订和全部 11 个获批 APPEND 条目。63 条清单记录逐项核对，其中 22 项已实施、38 项保留、3 项跳过。审核结论与实施状态分别保存在清单中。[整合清单](../reports/integration-manifest.json)

## 外审修订

- 「类型转换」改为符合相应数值格式的字符串可转换，沿用原示例和 `ValueError` 说明。
- 「类型注解」按要求写明形式参数在调用时绑定到实参值。
- Hog Two Ways 明确 Python 版本在掷骰函数内部维护可变状态，显式传递状态的版本由调用者传入旧状态并接收下一状态。
- 「效率实测」保留源书的嵌套过程解释和两种 `overlap` 对重复值的差异。双语编者注限定乘积分析的前提，本例比较次数为 $n^2$。
- 「递归生成器」的双语编者注限定 `yield from` 的对照在本例逐项取值时成立。保留源书关于按需分拆的论述，补充运行时间取决于实现与消费方式。

三处纯中文措辞修订沿用原英文片段。技术边界在两语页面同步呈现。[Phase 3.1 审阅稿](../reports/phase3-translation-review.md) · [Phase 3.2 审阅稿及修订前后对照](../reports/phase32-translation-review.md)

## 11 项选读

| 位置         | 条目                                                | 实施内容                                                                                                                                                                               |
| ------------ | --------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 1.7.5 后     | `functions-reference`                               | 复用站内第三版函数参考。[原版](https://composingprograms.com/3ed/functions/)                                                                                                           |
| 1.5.6 后     | `ai-assisted`                                       | 用简短导语衔接预期行为、断言、边界测试和代码执行分析。[CS 61A Fall 2026](https://cs61a.org/fa26/articles/whats-new/)                                                                   |
| 章末独立附录 | `gleam-tour-intro`                                  | 用 `triple` 讲模块、`fn`、`pub` 和尾表达式。[第三版 3.2](https://composingprograms.com/3ed/functional-programming/#functions)                                                          |
| 同上         | `static-typing`                                     | 依次说明静态类型检查、类型推断和 `twice` 中每次调用的类型约束。[泛型函数](https://tour.gleam.run/functions/generic-functions/)                                                         |
| 同上         | `pattern-matching`                                  | 用 `describe_positive`、`describe` 和 `last_two` 区分值、守卫、结构、名称绑定与覆盖。[列表模式](https://tour.gleam.run/flow-control/list-patterns/)                                    |
| 同上         | `algebraic-data-types`                              | 对照两个 `User` 声明，以 `Contact` 表示联系方式的三种变体，说明构造器与载荷。[第三版代数数据类型](https://composingprograms.com/3ed/functional-programming/#algebraic-data-types)      |
| 同上         | `value-errors`                                      | 保留 `list.first` 的签名及 `value_or`、`first_two` 示例，用 `case` 处理 `Ok` 与 `Error`。[第三版 Results](https://composingprograms.com/3ed/functional-programming/#results)           |
| 附录最后     | `gleam-functions-reference`、`gleam-data-reference` | 链接至第三版的两篇参考页和官方导览。[函数与控制](https://composingprograms.com/3ed/gleam-functions-and-control/) · [数据类型](https://composingprograms.com/3ed/gleam-lists-and-data/) |
| 3.5.3 后     | `animator`                                          | 介绍解释器与渲染模块经绘图路径协作，列出经典版前置章节和课程规则入口。[官方项目](https://cs61a.org/fa26/projects/animator/)                                                            |
| 4.6.2 后     | `application-design`                                | 用课程选读引入需求拆分、模块边界、状态归属和接口。[第 33 讲](https://cs61a.org/fa26/lectures/33-applications/)                                                                         |

Gleam 选读由第三章末进入，使用独立的双语页面。七个共享锚点涵盖五个正文小节和两个参考入口。章末的经典版后续阅读仍指向第 4 章。[中文附录](http://localhost:5177/appendices/gleam) · [英文附录](http://localhost:5177/en/appendices/gleam)

## 验证及限制

- 11 段 Gleam 代码逐段与第三版源文件比对，两版代码一致。原书中的结果以注释和断言保留。分别说明两个 `User` 声明的用法、`None` 和 `gleam/int` 的导入、`list.first` 的签名，以及 `first_two` 与 `value_or` 的依赖。本机未发现 Gleam 运行环境，Gleam 编译及执行未运行。
- 两版附录的 22 处代码呈现通过现有 Shiki 高亮检查。资源回归覆盖 58 个经典正文页面、24 个第三版页面、26 条已恢复视频入口及原版插图、公式和互动资源清单。
- 浏览器逐一验证附录七个锚点的双向定位。在 390 像素视口下，由 3.5 章末进入附录，再切换代数数据类型小节，页面无横向溢出。另核对 1.5.6、1.7.5、3.5.3 和 4.6.2 的选读入口，点击经典版 3.5 的下一节进入 4.1。抽验 1.2 视频展开与收起、原图加载、1.6 Python Tutor 步进及第三版 3.2。视频播放未重新实测。
- 类型检查、Lint、生产构建，以及 42 项站点测试、2 项 Bun 审计测试和 18 项 Python 审计测试通过。当前 Windows 检出的整仓格式检查报告 79 个既有 CRLF 文件，同一工作树的 LF 快照中 216 个文件通过整仓检查。
- 课程和参考链接已核对官方页面。原第三版的历史断锚点仍见 Phase 2 记录，附录采用可访问的参考页入口。Phase 2 的 Logic 示例仍通过原站入口访问。
- 审阅稿通过 `python -B tools/audit/core_translation_review.py` 和 `python -B tools/audit/appendix_translation_review.py` 直接读取入站双语片段生成。英文导入复用现有生成页保护。
