# Phase 1 — 知识差异与整合建议

A 类以两版英文的定义、代码、图示和依赖为证据，再核对经典中文。B 类对照经典英文与现有译文，独立登记资源缺失及有意兼容修订。课程材料另列。以下所有决定均待用户审核。置信度高表示对应机制可由正文或代码支持，中表示链接、证据边界或选材仍待裁决。英文词数为所选来源段落的工作量基准，不计代码、图字及纯链接。

分类口径为知识相同（IDENTICAL）、改写（REPHRASED）、重组（REORGANIZED）、扩展（EXPANDED）、新增（NEW）、现代化（MODERNIZED）、替代（ALTERNATIVE）、压缩（REDUCED）、当前版本缺席（REMOVED）、或未定（UNCERTAIN）。来源行用于翻阅本地对应内容；英文出处和缓存哈希随清单给出。

## 第一章 · 函数

### Python 安装与解释器选择

`python-install` · MODERNIZED · **REPLACE / P0** · 证据 A · 置信度 高

- **经典覆盖** 经典英文和译文给通用安装入口、旧视频；Windows 启动路径含糊。 [docs/classic/1/1.md:32](../docs/classic/1/1.md)
- **对照覆盖** 分 Windows、macOS 安装与 PATH；旧安装器选项和硬编码版本有时效风险。 [docs/3ed/1/getting-started.md:32](../docs/3ed/1/getting-started.md)
- **教学判断** 课堂命令连到正确解释器是运行示例的前置。本仓 Windows 曾遇别名与实际 Python 不一致，优先解决首次启动。
- **目标与范围** 替换 1.1.2 的安装步骤；保留 1.1.3 的入门 REPL 实验，锚点 `1.1.2 安装 Python 3 `。Windows 官方安装管理器优先，macOS 官方安装入口；命令核验版本及实际可执行文件。来源步骤仅作更新线索。 [docs/classic/1/1.md:32](../docs/classic/1/1.md)
- **前置与后续** 先掌握识别操作系统、终端能运行命令。确保后续 Python 和 REPL 示例使用相同解释器；旧安装视频留为历史参考。
- **排除重复** 不固定补丁版本、不照搬 PATH 复选框，不把安装视频作为唯一途径。
- **实施** 87 英文词（所选段落估算），低难度。涉及代码块 0、图片 0、视频 0、交互 0。

### VS Code 配置与终端

`vscode` · MODERNIZED · **SUPPLEMENT / P1** · 证据 A · 置信度 高

- **经典覆盖** 用系统终端开 REPL，未专门配置编辑器与扩展。 [docs/classic/1/1.md:40](../docs/classic/1/1.md)
- **对照覆盖** Python 扩展及集成终端，含两张图。 [docs/3ed/1/getting-started.md:40](../docs/3ed/1/getting-started.md)
- **教学判断** 连接编辑器、选中解释器与终端核验；若省略，初学者需自行解决编辑器与 shell 的解释器不一致。
- **目标与范围** 1.1.3 开头前插入可跳过的编辑器说明，锚点 `1.1.3 交互式会话 `。官方 VS Code、Python 扩展、选择解释器、集成终端验证。 [docs/classic/1/1.md:40](../docs/classic/1/1.md)
- **前置与后续** 先掌握先完成 1.1.2 Python 安装。支持随后在终端复现实例；纯终端学习路线照常。
- **排除重复** 不重复 1.1.2 安装，也不把编辑器配置设为运行门槛。
- **实施** 246 英文词（所选段落估算），低难度。涉及代码块 0、图片 2、视频 0、交互 0。

### 纯函数与非纯函数

`pure-functions` · REORGANIZED · **KEEP / P1** · 证据 A · 置信度 高

- **经典覆盖** 1.2.6 的纯函数、print 副作用、输出与返回值的图区别已落实。 [docs/classic/1/2.md:261](../docs/classic/1/2.md)
- **对照覆盖** 拆成 Pure／Non-Pure 标题，保留 abs 和 print 对照。 [docs/3ed/1/elements-of-programming.md:266](../docs/3ed/1/elements-of-programming.md)
- **教学判断** 沿用原译文与图；新增标题没有引入新的副作用机制。

### 表达式与嵌套求值

`expression-evaluation` · IDENTICAL · **KEEP / P0** · 证据 A · 置信度 高

- **经典覆盖** 先求运算符和操作数，再应用；表达式树记录由内及外的值。 [docs/classic/1/2.md:212](../docs/classic/1/2.md)
- **对照覆盖** 同样使用嵌套 add/mul 树，Phase 0 两图哈希相同。 [docs/3ed/1/elements-of-programming.md:221](../docs/3ed/1/elements-of-programming.md)
- **教学判断** 继续复用经典图和层级求值规则。

### 环境图与调用帧

`environment-diagrams` · REORGANIZED · **KEEP / P0** · 证据 A · 置信度 高

- **经典覆盖** 环境帧、形参绑定到实参及返回位置已有 Tutor 示例。 [docs/classic/1/3.md:75](../docs/classic/1/3.md)
- **对照覆盖** Def Statements 独立，后续以相同调用模型和步进例解释。 [docs/3ed/1/defining-new-functions.md:77](../docs/3ed/1/defining-new-functions.md)
- **教学判断** 教学机制已在位，沿用现有 Tutor 和逐步状态；视频差异另审。

### Shakespeare 第一个示例

`classic-first-example` · REMOVED · **KEEP / P1** · 证据 A · 置信度 高

- **经典覆盖** 经典英文和译文用 urlopen、set 与反转切片展示全程。 [docs/classic/1/1.md:55](../docs/classic/1/1.md)
- **对照覆盖** 1.1 由 REPL 转入 Errors，未发布该串联例。 [docs/3ed/1/getting-started.md:57](../docs/3ed/1/getting-started.md)
- **教学判断** 经典原位置保留；若网络访问成为障碍，先核查资源，勿借版本差异删例。

### 文档字符串与默认参数

`function-design` · IDENTICAL · **KEEP / P1** · 证据 A · 置信度 高

- **经典覆盖** 文档、默认实参与调用接口已有例。 [docs/classic/1/4.md:16](../docs/classic/1/4.md) · [docs/classic/1/4.md:44](../docs/classic/1/4.md)
- **对照覆盖** 保留 docstring 和缺省实参应用。 [docs/3ed/1/designing-functions.md:18](../docs/3ed/1/designing-functions.md) · [docs/3ed/1/designing-functions.md:46](../docs/3ed/1/designing-functions.md)
- **教学判断** 不用出第二套相同的函数设计例。

### 断言

`assertions` · IDENTICAL · **KEEP / P0** · 证据 A · 置信度 高

- **经典覆盖** assert 检验期待值，失败触发错误，有边界值测试。 [docs/classic/1/5.md:260](../docs/classic/1/5.md)
- **对照覆盖** 同一机制，另成小标题；例子的 Fibonacci 约定见独立条目。 [docs/3ed/1/control.md:282](../docs/3ed/1/control.md)
- **教学判断** 维持测试概念与现有示例体系；不要因标题变化重复补段。

### Doctests

`doctests` · REPHRASED · **KEEP / P1** · 证据 A · 置信度 高

- **经典覆盖** 已有 docstring 的 REPL 示例及 doctest 逐输出验证。 [docs/classic/1/5.md:279](../docs/classic/1/5.md)
- **对照覆盖** 仍用交互会话验证，调整命令及讲述形式。 [docs/3ed/1/control.md:303](../docs/3ed/1/control.md)
- **教学判断** 继续用已有内容，Python 命令兼容性归安装条目。

### Fibonacci 索引约定

`fib-index` · ALTERNATIVE · **KEEP / P1** · 证据 A · 置信度 高

- **经典覆盖** 英文原文与译文均用从第一项计数的 fib(8)=13。 [docs/classic/1/5.md:214](../docs/classic/1/5.md) · [docs/classic/1/5.md:263](../docs/classic/1/5.md)
- **对照覆盖** 以 0 作第零项，fib(8)=21，循环边界与测试配套。 [docs/3ed/1/control.md:236](../docs/3ed/1/control.md) · [docs/3ed/1/control.md:287](../docs/3ed/1/control.md)
- **教学判断** 避免从第三版单独搬测试导致现有函数看似出错；比较案例注明各自索引。

### 词法作用域

`lexical-scope` · REORGANIZED · **KEEP / P0** · 证据 A · 置信度 高

- **经典覆盖** sqrt_update 通过定义环境找到 a，两条父帧规则已明确。 [docs/classic/1/6.md:252](../docs/classic/1/6.md)
- **对照覆盖** Lexical Scope 单列并沿用 sqrt 例。 [docs/3ed/1/higher-order-functions.md:262](../docs/3ed/1/higher-order-functions.md)
- **教学判断** 保留现有图和“定义时环境决定父帧”的规则。

### 嵌套定义与闭包

`nested-functions` · IDENTICAL · **KEEP / P0** · 证据 A · 置信度 高

- **经典覆盖** 嵌套 def 在外层调用时求值，返回函数保留父环境。 [docs/classic/1/6.md:225](../docs/classic/1/6.md) · [docs/classic/1/6.md:329](../docs/classic/1/6.md)
- **对照覆盖** 局部定义及返回函数仍展示同样行为。 [docs/3ed/1/higher-order-functions.md:235](../docs/3ed/1/higher-order-functions.md) · [docs/3ed/1/higher-order-functions.md:341](../docs/3ed/1/higher-order-functions.md)
- **教学判断** 以原有嵌套调用和返回路径验证，不增设同义小节。

### 高阶函数

`higher-order` · IDENTICAL · **KEEP / P0** · 证据 A · 置信度 高

- **经典覆盖** 求和的 term 参数和 improve 承载抽象计算方法。 [docs/classic/1/6.md:30](../docs/classic/1/6.md) · [docs/classic/1/6.md:144](../docs/classic/1/6.md)
- **对照覆盖** 保留函数参数、通用方法和作为返回值的示例。 [docs/3ed/1/higher-order-functions.md:32](../docs/3ed/1/higher-order-functions.md) · [docs/3ed/1/higher-order-functions.md:154](../docs/3ed/1/higher-order-functions.md)
- **教学判断** 复用函数作为值与算法/策略解耦的现有例。

### 函数装饰器

`decorators` · IDENTICAL · **KEEP / P1** · 证据 A · 置信度 高

- **经典覆盖** 已有用 @ 包装函数的求值效果。 [docs/classic/1/6.md:613](../docs/classic/1/6.md)
- **对照覆盖** 同样由 trace 包装说明装饰后的绑定。 [docs/3ed/1/higher-order-functions.md:641](../docs/3ed/1/higher-order-functions.md)
- **教学判断** 复用概念，效率章节的 memo 案例不重复教装饰语法。

### 递归及分拆计数

`recursion` · REORGANIZED · **KEEP / P0** · 证据 A · 置信度 高

- **经典覆盖** 基本情形、互递归、树形递归与 count_partitions。 [docs/classic/1/7.md:73](../docs/classic/1/7.md) · [docs/classic/1/7.md:262](../docs/classic/1/7.md)
- **对照覆盖** 保留计数，另在树结构及惰性序列内展示列举。 [docs/3ed/1/recursive-functions.md:75](../docs/3ed/1/recursive-functions.md) · [docs/3ed/1/recursive-functions.md:266](../docs/3ed/1/recursive-functions.md) · [docs/3ed/2/compound-data.md:495](../docs/3ed/2/compound-data.md)
- **教学判断** 保留计数版本，递归生成器只比较实际枚举。

### Functions Reference

`functions-reference` · REORGANIZED · **APPEND / P2** · 证据 A · 置信度 高

- **经典覆盖** 原生运算、调用及内置函数分布于 1.2–1.3。 [docs/classic/1/3.md:315](../docs/classic/1/3.md)
- **对照覆盖** 按表达式、名字、调用、内置函数和数字整理。 [docs/3ed/1/functions.md:6](../docs/3ed/1/functions.md)
- **教学判断** 只建章末查阅入口；没有索引时读者需要反复跳回多节搜索。
- **目标与范围** 1.7.5 后作为第一章章末参考，锚点 `1.7.5 示例：分割 `。指向 Functions Reference 的有范围索引，仅列相关子主题。 [docs/classic/1/7.md:262](../docs/classic/1/7.md)
- **前置与后续** 先掌握读完 1.2–1.3。独立备查，无后续章节硬依赖。
- **排除重复** 不翻译整页，也不重述表达式／调用／函数求值。
- **实施** 0 英文词（所选段落估算），低难度。涉及代码块 0、图片 0、视频 0、交互 0。

### 经典版 1.2–1.7 视频资源缺口

`classic-video-gap` · REORGANIZED · **NEEDS_REVIEW / P2** · 证据 B · 置信度 中

- **经典覆盖** 经典原文有 26 个对应本地缺失的视频 ID；现有译文含文字和部分图/交互。 [docs/classic/1/2.md:6](../docs/classic/1/2.md) · [docs/classic/1/7.md:6](../docs/classic/1/7.md)
- **对照覆盖** 多处同 ID 视频在第三版用 iframe 展示，本地第三版是外链。 [docs/3ed/1/elements-of-programming.md:6](../docs/3ed/1/elements-of-programming.md) · [docs/3ed/1/recursive-functions.md:6](../docs/3ed/1/recursive-functions.md)
- **教学判断** 这是原文→译文的资产差异与两版展示差异；先定恢复范围、位置及是否只用外链。

## 第二章 · 数据及跨章迁移

### 原生数据类型

`native-types` · IDENTICAL · **KEEP / P0** · 证据 A · 置信度 高

- **经典覆盖** 已有字面值、类型、int/float/complex 与算术示例。 [docs/classic/2/1.md:12](../docs/classic/2/1.md)
- **对照覆盖** 扩容标题与非数值类型提示，核心原生类型判断相通。 [docs/3ed/2/data.md:12](../docs/3ed/2/data.md)
- **教学判断** 继续以经典现有内容起步，增量只拆出有可操作收益的机制。

### 浮点近似与相等

`float-precision` · IDENTICAL · **KEEP / P1** · 证据 A · 置信度 高

- **经典覆盖** 经典已有有限精度、比较与近似的算例，2.2 对比精确有理数。 [docs/classic/2/1.md:42](../docs/classic/2/1.md)
- **对照覆盖** 用除法和相等测试说明有限表示。 [docs/3ed/2/data.md:42](../docs/3ed/2/data.md)
- **教学判断** 复用经典浮点教学与 2.2 的精确表示衔接。

### 运行时类型检查

`type-inspection` · EXPANDED · **SUPPLEMENT / P1** · 证据 A · 置信度 高

- **经典覆盖** 已有 type 查看类型，isinstance 等用法散落于后续类示例。 [docs/classic/2/1.md:14](../docs/classic/2/1.md) · [docs/classic/2/5.md:330](../docs/classic/2/5.md)
- **对照覆盖** 用 show 示例按 float 分类处理、其他值直出。 [docs/3ed/2/data.md:82](../docs/3ed/2/data.md)
- **教学判断** 读者可区分观察具体类型和判断实例关系，能阅读数据类和后续查验代码。
- **目标与范围** 接在 2.1.1 原生类型实例之后，保持同一小节，锚点 `2.1.1 原生数据类型 `。沿用 type 示例，补 isinstance 与类型分支的简例。 [docs/classic/2/1.md:12](../docs/classic/2/1.md)
- **前置与后续** 先掌握原生类型，经典 1.5 条件判断。为数据类、输入处理及后续方法分派建立读码入口。
- **排除重复** 不再定义原生类型，不深入继承或 introspection API。
- **实施** 36 英文词（所选段落估算），低难度。涉及代码块 1、图片 0、视频 0、交互 0。

### 类型转换与失败边界

`type-coercion` · EXPANDED · **SUPPLEMENT / P1** · 证据 A · 置信度 高

- **经典覆盖** 已有整数除法产出近似 float，显式转换分布在案例中。 [docs/classic/2/1.md:33](../docs/classic/2/1.md) · [docs/classic/2/2.md:26](../docs/classic/2/2.md)
- **对照覆盖** 集中说明原生类型间的构造器转换及转换结果。 [docs/3ed/2/data.md:98](../docs/3ed/2/data.md)
- **教学判断** 读者能判断数据输入何时可转换、何时会失败，也能识别显式转换与混合算术的区别。
- **目标与范围** 接「运行时类型检查」之后，仍在 2.1.1 末尾，锚点 `2.1.1 原生数据类型 `。显式 str/int/float 转换、失败边界和混合算术；保留经典除法例。 [docs/classic/2/1.md:12](../docs/classic/2/1.md)
- **前置与后续** 先掌握原生数值与字符串例，条件判断。为 2.2 的精确表示及 3.3 的错误类型建立具体例。
- **排除重复** 不复制浮点精度、精确有理数或异常处理教程。
- **实施** 69 英文词（所选段落估算），低难度。涉及代码块 1、图片 0、视频 0、交互 0。

### Python 类型注解

`type-hints` · NEW · **SUPPLEMENT / P1** · 证据 A · 置信度 高

- **经典覆盖** 用 docstring 说明函数用途，2.1 无系统的签名注解。 [docs/classic/2/1.md:12](../docs/classic/2/1.md) · [docs/classic/1/4.md:16](../docs/classic/1/4.md)
- **对照覆盖** 通过 square 与联合类型区分声明意图和运行时行为，后续还有较新别名和泛型语法。 [docs/3ed/2/data.md:117](../docs/3ed/2/data.md)
- **教学判断** 可读懂注解并判断错误来自实际运算还是静态检查，从而读懂第三版示例及工具生成代码。
- **目标与范围** 同一节末尾，类型检查与转换之后，锚点 `2.1.1 原生数据类型 `。简单形参/返回注解，最小联合类型示例；验证运行时不据注解拒收。 [docs/classic/2/1.md:12](../docs/classic/2/1.md)
- **前置与后续** 先掌握1.3 定义函数，1.4 docstring，2.1.1 原生类型。为数据类字段和可选 Gleam 静态检查比较做准备；经典示例无需批量注解。
- **排除重复** 不引入 type 声明、方括号类型参数、类型检查器配置或已讲过的转换机制。
- **实施** 175 英文词（所选段落估算），低难度。涉及代码块 3、图片 0、视频 0、交互 0。

### 序列解包

`sequence-unpacking` · REORGANIZED · **KEEP / P1** · 证据 A · 置信度 高

- **经典覆盖** 现有译文已有定长元素的 for 解包及与多重赋值的对应。 [docs/classic/2/3.md:102](../docs/classic/2/3.md) · [docs/classic/1/5.md:229](../docs/classic/1/5.md)
- **对照覆盖** 单列标题，保留多个目标名绑定到元素的示例。 [docs/3ed/2/sequences.md:160](../docs/3ed/2/sequences.md)
- **教学判断** 解包不是新增机制，复用当前示例。

### 字典与元组

`dicts-tuples` · REORGANIZED · **KEEP / P1** · 证据 A · 置信度 高

- **经典覆盖** 元组不可变、字典键值映射，位置分开。 [docs/classic/2/4.md:74](../docs/classic/2/4.md) · [docs/classic/2/4.md:253](../docs/classic/2/4.md)
- **对照覆盖** 合并进序列章节附近并引入点表达式入口。 [docs/3ed/2/sequences.md:509](../docs/3ed/2/sequences.md) · [docs/3ed/2/sequences.md:604](../docs/3ed/2/sequences.md)
- **教学判断** 保留现有类型边界和不可变语义，避免把映射讲成序列。

### 数据类

`data-classes` · MODERNIZED · **SUPPLEMENT / P1** · 证据 A · 置信度 高

- **经典覆盖** 现有类章节显式定义构造器、实例与属性。 [docs/classic/2/5.md:55](../docs/classic/2/5.md) · [docs/classic/2/5.md:223](../docs/classic/2/5.md)
- **对照覆盖** Position 通过 @dataclass 声明字段，另有 **str**。 [docs/3ed/2/compound-data.md:69](../docs/3ed/2/compound-data.md)
- **教学判断** 让读者能识别声明式字段与生成的初始化方法；展示现代写法仍以保留显式类实现为基础。
- **目标与范围** 2.5.2 类定义与实例创建讲完后、2.5.3 前，锚点 `2.5.2 定义类 `。Position 字段与自动初始化，对照显式 **init**；说明数据类默认仍可变、注解未作运行时约束。 [docs/classic/2/5.md:55](../docs/classic/2/5.md)
- **前置与后续** 先掌握2.1 型别注解、1.6.9 装饰器、2.5.2 类与实例。读懂 2.7 及可选 Examples 中的字段，经典 Account 路线保留。
- **排除重复** 暂不引入 **str**、可变默认值、重写 Link/Tree 或把继承当先修。
- **实施** 184 英文词（所选段落估算），中难度。涉及代码块 2、图片 0、视频 0、交互 0。

### 复合数据与对象隐喻

`compound-data` · REORGANIZED · **KEEP / P1** · 证据 A · 置信度 高

- **经典覆盖** 用位置的表示及 date/对象行为解释组合数据。 [docs/classic/2/2.md:8](../docs/classic/2/2.md) · [docs/classic/2/4.md:12](../docs/classic/2/4.md)
- **对照覆盖** 把对象隐喻与复合数据合并成一节。 [docs/3ed/2/compound-data.md:10](../docs/3ed/2/compound-data.md)
- **教学判断** 复用两个经典入口，用交叉参考化解分散，不搬整节。

### 数据抽象屏障

`data-abstraction` · REORGANIZED · **KEEP / P0** · 证据 A · 置信度 高

- **经典覆盖** 有理数的构造器、选择器与多层屏障把接口和表示分开。 [docs/classic/2/2.md:18](../docs/classic/2/2.md) · [docs/classic/2/2.md:162](../docs/classic/2/2.md)
- **对照覆盖** 同一原则以类接口表述，有理数后置。 [docs/3ed/2/compound-data.md:143](../docs/3ed/2/compound-data.md) · [docs/3ed/2/object-abstraction.md:165](../docs/3ed/2/object-abstraction.md)
- **教学判断** 保留先于对象系统讲抽象屏障的原进度。

### 链表

`linked-lists` · ALTERNATIVE · **KEEP / P0** · 证据 A · 置信度 高

- **经典覆盖** 既有 first/rest 的抽象也有 Link 类。 [docs/classic/2/3.md:604](../docs/classic/2/3.md) · [docs/classic/2/9.md:10](../docs/classic/2/9.md)
- **对照覆盖** 用数据类表示，扩充操作与模板。 [docs/3ed/2/compound-data.md:153](../docs/3ed/2/compound-data.md) · [docs/3ed/appendix/examples.md:17](../docs/3ed/appendix/examples.md)
- **教学判断** 初学者仍可先用抽象接口再看类。类的简写已在数据类条目处理。

### 树

`trees` · ALTERNATIVE · **KEEP / P0** · 证据 A · 置信度 高

- **经典覆盖** 已有根、子树、叶与树递归，并有 Tree 类。 [docs/classic/2/3.md:434](../docs/classic/2/3.md) · [docs/classic/2/9.md:200](../docs/classic/2/9.md)
- **对照覆盖** 改用数据类表示，集中放在 Compound Data。 [docs/3ed/2/compound-data.md:402](../docs/3ed/2/compound-data.md) · [docs/3ed/2/compound-data.md:483](../docs/3ed/2/compound-data.md) · [docs/3ed/appendix/examples.md:74](../docs/3ed/appendix/examples.md)
- **教学判断** 保留既有定义和递归；数据类与独立 examples 不重复带入基础结构。

### 可变容器与共享

`mutable-containers` · REORGANIZED · **KEEP / P0** · 证据 A · 置信度 高

- **经典覆盖** 列表共享、同一性与字典修改有实作和例子。 [docs/classic/2/4.md:74](../docs/classic/2/4.md) · [docs/classic/2/4.md:253](../docs/classic/2/4.md)
- **对照覆盖** 集中讨论别名、可变容器及修改效果。 [docs/3ed/2/mutable-data.md:12](../docs/3ed/2/mutable-data.md)
- **教学判断** 用原例验证两个名称可指向同一对象，避免重复引入图示。

### 局部状态与 nonlocal

`local-state` · REORGANIZED · **KEEP / P0** · 证据 A · 置信度 高

- **经典覆盖** 提现闭包演示持久状态、重新绑定、副作用与成本。 [docs/classic/2/4.md:327](../docs/classic/2/4.md) · [docs/classic/2/4.md:448](../docs/classic/2/4.md) · [docs/classic/2/4.md:494](../docs/classic/2/4.md)
- **对照覆盖** 仍以局部状态和变更的收益、代价为主，重新分标题。 [docs/3ed/2/mutable-data.md:173](../docs/3ed/2/mutable-data.md) · [docs/3ed/2/mutable-data.md:287](../docs/3ed/2/mutable-data.md) · [docs/3ed/2/mutable-data.md:333](../docs/3ed/2/mutable-data.md)
- **教学判断** 沿用已有运行模型，不把课程的显式状态案例混进本节主线。

### 面向对象与对象协作

`oop` · IDENTICAL · **KEEP / P0** · 证据 A · 置信度 高

- **经典覆盖** 已有账户、类/实例、绑定方法、继承与对象组合。 [docs/classic/2/5.md:14](../docs/classic/2/5.md) · [docs/classic/2/5.md:308](../docs/classic/2/5.md) · [docs/classic/2/5.md:475](../docs/classic/2/5.md)
- **对照覆盖** 同一账户教学路线及对象角色。 [docs/3ed/2/object-oriented-programming.md:12](../docs/3ed/2/object-oriented-programming.md) · [docs/3ed/2/object-oriented-programming.md:310](../docs/3ed/2/object-oriented-programming.md) · [docs/3ed/2/object-oriented-programming.md:475](../docs/3ed/2/object-oriented-programming.md)
- **教学判断** 保持连续的对象接口与协作模型，数据类仅作窄增量。

### 分派字典与对象模型

`dispatch-dicts` · REORGANIZED · **KEEP / P1** · 证据 A · 置信度 高

- **经典覆盖** 已先讲分派字典，再模拟实例和类。 [docs/classic/2/4.md:636](../docs/classic/2/4.md) · [docs/classic/2/6.md:14](../docs/classic/2/6.md)
- **对照覆盖** 将分派字典搬进模拟类的开头。 [docs/3ed/2/implementing-classes-and-objects.md:14](../docs/3ed/2/implementing-classes-and-objects.md)
- **教学判断** 局部导航可指回旧位置，避免重复解释字符串键到操作的映射。

### 特殊方法与多表示

`special-methods` · REDUCED · **KEEP / P1** · 证据 A · 置信度 高

- **经典覆盖** str/repr，运算符、复数矩形/极坐标和泛型分派均有。 [docs/classic/2/7.md:12](../docs/classic/2/7.md) · [docs/classic/2/7.md:74](../docs/classic/2/7.md) · [docs/classic/2/7.md:169](../docs/classic/2/7.md) · [docs/classic/2/7.md:291](../docs/classic/2/7.md)
- **对照覆盖** 保留特殊方法，以 Ratios 作为主要案例。 [docs/3ed/2/object-abstraction.md:74](../docs/3ed/2/object-abstraction.md) · [docs/3ed/2/object-abstraction.md:165](../docs/3ed/2/object-abstraction.md)
- **教学判断** 继续用经典章理解区分接口、表示和跨类型分派。

### 惰性求值与生成器基本机制

`lazy-evaluation` · REORGANIZED · **KEEP / P0** · 证据 A · 置信度 高

- **经典覆盖** next/iter、惰性 map、yield 暂停恢复、缓存尾部的流。 [docs/classic/4/2.md:20](../docs/classic/4/2.md) · [docs/classic/4/2.md:138](../docs/classic/4/2.md) · [docs/classic/4/2.md:207](../docs/classic/4/2.md) · [docs/classic/4/2.md:411](../docs/classic/4/2.md)
- **对照覆盖** 前移到第 2 章；以迭代器/生成器为主，未复写经典 Stream 实现。 [docs/3ed/2/lazy-evaluation.md:50](../docs/3ed/2/lazy-evaluation.md) · [docs/3ed/2/lazy-evaluation.md:150](../docs/3ed/2/lazy-evaluation.md) · [docs/3ed/2/lazy-evaluation.md:198](../docs/3ed/2/lazy-evaluation.md)
- **教学判断** 保留经典 4.2 原序，递归委托与早停放在独立建议。

### 递归生成器与按需分拆

`recursive-generators` · NEW · **SUPPLEMENT / P1** · 证据 A · 置信度 高

- **经典覆盖** 已有 yield 产生序列和分拆计数，未给 yield from 或递归惰性枚举分拆。 [docs/classic/4/2.md:307](../docs/classic/4/2.md) · [docs/classic/1/7.md:262](../docs/classic/1/7.md)
- **对照覆盖** 用委托和 partitions_gen 逐项产出，同一递归分支可只取前缀。 [docs/3ed/2/lazy-evaluation.md:247](../docs/3ed/2/lazy-evaluation.md) · [docs/3ed/2/lazy-evaluation.md:314](../docs/3ed/2/lazy-evaluation.md)
- **教学判断** 读者能区分计数、完整构建与只消费前 k 个结果；可用 next 观察递归暂停及早停。
- **目标与范围** 4.2.7 完成后、4.2.8 迭代器接口前，锚点 `4.2.7 使用 yield 创建可迭代对象 `。委托的最小等价例，使用分拆的两个递归分支，比较只取前 k 个解。 按参考代码的 Link/空元组表示，注明调用约定。 [docs/classic/4/2.md:307](../docs/classic/4/2.md)
- **前置与后续** 先掌握1.7.5 分拆递归、2.9.1 Link 类、4.2.5 生成器、4.2.7 yield 组合。后续接口、流照常；让读者区分按需迭代和缓存尾部。
- **排除重复** 不重讲 next/iter 或 yield，不把递归生成器当经典流，不照搬硬件跑时和超大输入。
- **实施** 161 英文词（所选段落估算），中难度。涉及代码块 2、图片 0、视频 0、交互 0。

### 记忆化

`memoization` · IDENTICAL · **KEEP / P1** · 证据 A · 置信度 高

- **经典覆盖** 已有字典缓存与 Fibonacci 调用树，让相同参数不重复求值。 [docs/classic/2/8.md:105](../docs/classic/2/8.md)
- **对照覆盖** 仍用 memo 包装函数及缓存图。 [docs/3ed/2/efficiency.md:101](../docs/3ed/2/efficiency.md)
- **教学判断** 重复机制保持原图和解释；新版图 fib 的参数不同，不直接替换。

### 增长阶定义和快速幂

`growth-core` · REORGANIZED · **KEEP / P0** · 证据 A · 置信度 高

- **经典覆盖** 已有 Θ 界、快速幂、典型增长类别。 [docs/classic/2/8.md:142](../docs/classic/2/8.md) · [docs/classic/2/8.md:189](../docs/classic/2/8.md) · [docs/classic/2/8.md:268](../docs/classic/2/8.md)
- **对照覆盖** 同一套定义与证明移到附录。 [docs/3ed/appendix/orders-of-growth.md:8](../docs/3ed/appendix/orders-of-growth.md) · [docs/3ed/appendix/orders-of-growth.md:57](../docs/3ed/appendix/orders-of-growth.md) · [docs/3ed/appendix/orders-of-growth.md:99](../docs/3ed/appendix/orders-of-growth.md)
- **教学判断** 保留在主线，避免把已有复杂度前置知识变成可选材料。

### 效率实测与规模曲线

`growth-experiment` · EXPANDED · **SUPPLEMENT / P1** · 证据 A · 置信度 高

- **经典覆盖** 已有调用计数及渐近分类。 [docs/classic/2/8.md:268](../docs/classic/2/8.md) · [docs/classic/2/8.md:189](../docs/classic/2/8.md)
- **对照覆盖** timeit.repeat 及 exp、exp_fast、overlap 曲线，另讨论两输入规模。 [docs/3ed/2/efficiency.md:140](../docs/3ed/2/efficiency.md) · [docs/3ed/2/efficiency.md:183](../docs/3ed/2/efficiency.md) · [docs/3ed/2/efficiency.md:318](../docs/3ed/2/efficiency.md) · [docs/3ed/appendix/orders-of-growth.md:109](../docs/3ed/appendix/orders-of-growth.md)
- **教学判断** 读者可检验墙钟曲线和操作计数如何支持但不能单独证明增长阶；无需图形库作为依赖。
- **目标与范围** 2.8.5 增长类别结束后，作为实验阅读，锚点 `2.8.5 增长类别 `。比较 exp/exp_fast/overlap 的现有三张时间曲线；用标准库 repeat 与计数作交叉验证、区分样本长度与 Θ 界。 [docs/classic/2/8.md:268](../docs/classic/2/8.md)
- **前置与后续** 先掌握2.8.1 衡量效率、2.8.3–2.8.5 增长阶及快速幂。给 4.2 惰性枚举实验同一套验证口径，不更改经典数学定义。
- **排除重复** 不重写经典快速幂或证明，不复制调用数图与 matplotlib 绘图代码，不复用硬件绝对时间。
- **实施** 537 英文词（所选段落估算），中难度。涉及代码块 8、图片 3、视频 0、交互 0。

### 集合表示与操作

`collections-classic` · REMOVED · **KEEP / P1** · 证据 A · 置信度 高

- **经典覆盖** 已有序列、有序表示和搜索树对集合运算的实现差异。 [docs/classic/2/9.md:270](../docs/classic/2/9.md)
- **对照覆盖** 树仍存在，Gleam Dict 是键值映射，未复写该集合实现系列。 [docs/3ed/2/compound-data.md:483](../docs/3ed/2/compound-data.md) · [docs/3ed/3/functional-programming.md:409](../docs/3ed/3/functional-programming.md)
- **教学判断** 保留集合表示选择与复杂度取舍。

### 有理数 gcd 的译本兼容修复

`classic-gcd-fix` · MODERNIZED · **KEEP / P0** · 证据 B · 置信度 高

- **经典覆盖** 经典英文例属旧导入，中文已改 math.gcd 并注明。 [docs/classic/2/2.md:147](../docs/classic/2/2.md) · [docs/classic/2/2.md:242](../docs/classic/2/2.md)
- **对照覆盖** Ratios 是不同例，不能用它推定经典漏译。 [docs/3ed/2/object-abstraction.md:165](../docs/3ed/2/object-abstraction.md)
- **教学判断** 记录为 B 类有意兼容调整，现代 Python 不需要再次替换。

## 第三章 · 语言和解释器

### 函数式编程的经典主线

`functional-programming` · ALTERNATIVE · **KEEP / P0** · 证据 A · 置信度 高

- **经典覆盖** Scheme 的表达式、过程、符号数据、交互块及海龟绘图已在。 [docs/classic/3/2.md:14](../docs/classic/3/2.md) · [docs/classic/3/2.md:58](../docs/classic/3/2.md) · [docs/classic/3/2.md:231](../docs/classic/3/2.md)
- **对照覆盖** Gleam 承担同一课程位置，以类型和数据构造为新侧重点。 [docs/3ed/3/functional-programming.md:16](../docs/3ed/3/functional-programming.md) · [docs/3ed/3/functional-programming.md:99](../docs/3ed/3/functional-programming.md)
- **教学判断** 保留 Scheme，支撑经典解释器与程序即数据；可选比较案例分开。

### Gleam 最小阅读入口

`gleam-tour-intro` · ALTERNATIVE · **APPEND / P2** · 证据 A · 置信度 高

- **经典覆盖** 以 Scheme 作为第二语言，已示范表达式和返回。 [docs/classic/3/2.md:272](../docs/classic/3/2.md)
- **对照覆盖** Gleam 模块、fn、pub、块尾表达式与管道提供同一程序的另一种表述。 [docs/3ed/3/functional-programming.md:16](../docs/3ed/3/functional-programming.md) · [docs/3ed/3/functional-programming.md:72](../docs/3ed/3/functional-programming.md)
- **教学判断** 附录读者可把熟悉的函数模型迁移到静态类型语言，主线读者不需安装工具或学习另一套语法。
- **目标与范围** 章末可选 Gleam 附录第一项；建议在读完 3.2 后，锚点 `3.5.3 作为程序的数据 `。一段模块、fn、pub、块尾返回，配一个可读最短函数，链接 Playground。 [docs/classic/3/5.md:84](../docs/classic/3/5.md)
- **前置与后续** 先掌握1.3 函数、3.2 Scheme 表达式。给后续静态类型及模式条目建立最小语法；经典解释器可独立阅读。
- **排除重复** 不搬整节语法、I/O 深入、管道教程或替代 Scheme。
- **实施** 129 英文词（所选段落估算），中难度。涉及代码块 2、图片 0、视频 0、交互 0。

### 静态检查、推断与泛型

`static-typing` · NEW · **APPEND / P2** · 证据 A · 置信度 高

- **经典覆盖** Scheme 与 Python 示例不以静态类型匹配决定调用是否通过。 [docs/classic/3/2.md:58](../docs/classic/3/2.md) · [docs/classic/2/1.md:12](../docs/classic/2/1.md)
- **对照覆盖** Gleam 在运行前校验类型，示例同时展示显式和推断类型。 [docs/3ed/3/functional-programming.md:29](../docs/3ed/3/functional-programming.md) · [docs/3ed/3/functional-programming.md:131](../docs/3ed/3/functional-programming.md)
- **教学判断** 读者可将 Python 的提示比较到 Gleam 的实际检查，解释调用为什么在执行前被拒绝。
- **目标与范围** Gleam 附录第二项，紧接最小阅读入口，锚点 `3.5.3 作为程序的数据 `。用 triple 说明输入/输出与类型推断，简短对照 Python 的注解。 [docs/classic/3/5.md:84](../docs/classic/3/5.md)
- **前置与后续** 先掌握Gleam 附录入口、2.1 型别注解。读懂参数类型与后续变体字段；编译器可选，可从文档和 Playground 验证。
- **排除重复** 不复制 Python 注解用法；泛型只点出参数化类型阅读所需知识。
- **实施** 176 英文词（所选段落估算），中难度。涉及代码块 2、图片 0、视频 0、交互 0。

### 结构模式匹配

`pattern-matching` · EXPANDED · **APPEND / P2** · 证据 A · 置信度 高

- **经典覆盖** 经典已有合一的模式概念，Scheme 对复合值主要显式取部件。 [docs/classic/4/5.md:12](../docs/classic/4/5.md) · [docs/classic/3/2.md:152](../docs/classic/3/2.md)
- **对照覆盖** case 拆分列表和元组，使用守卫并在匹配时绑定。 [docs/3ed/3/functional-programming.md:149](../docs/3ed/3/functional-programming.md) · [docs/3ed/3/functional-programming.md:244](../docs/3ed/3/functional-programming.md)
- **教学判断** 读者可理解单向分解和分支选择，并避免把 Gleam 的 case 与双向合一混为一谈。
- **目标与范围** Gleam 附录第三项，静态类型之后，锚点 `3.5.3 作为程序的数据 `。一个 case、一个列表或元组的结构绑定、一个守卫；先讲可用匹配顺序再引出变体。 [docs/classic/3/5.md:84](../docs/classic/3/5.md)
- **前置与后续** 先掌握Gleam 函数和类型已读，经典复合值；与 4.5 合一对照可后读。为穷尽变体判断提供例子；不改变经典合一的位置。
- **排除重复** 不讲 Prolog 求解、反向变量赋值或搜索，不带入整套 Gleam 控制结构。
- **实施** 455 英文词（所选段落估算），中难度。涉及代码块 6、图片 0、视频 0、交互 0。

### 代数数据类型

`algebraic-data-types` · NEW · **APPEND / P2** · 证据 A · 置信度 高

- **经典覆盖** 有递归对象与变体式表示，未把封闭变体构造和穷尽匹配作为独立知识。 [docs/classic/2/9.md:200](../docs/classic/2/9.md) · [docs/classic/3/2.md:152](../docs/classic/3/2.md)
- **对照覆盖** 通过积类型与封闭变体 Contact 表达至少存在一种联系方式，case 检查各形状。 [docs/3ed/3/functional-programming.md:441](../docs/3ed/3/functional-programming.md)
- **教学判断** 不加入则缺少“数据只能取列举形状，分支应覆盖所有形状”的可运行例子。
- **目标与范围** Gleam 附录第四项，case 之后，锚点 `3.5.3 作为程序的数据 `。用积类型和和类型对照 User 的两个可空字段与 Contact 的三种互斥变体，说明把「至少一种联系方式」写进类型。 [docs/classic/3/5.md:84](../docs/classic/3/5.md)
- **前置与后续** 先掌握Gleam 静态类型、case、经典类或复合值。为下一项 Result 提供类型语义；以后可与解释器表达式变体对照。
- **排除重复** 不重复经典递归对象教程；Result 的失败路径另作一条。
- **实施** 448 英文词（所选段落估算），中难度。涉及代码块 4、图片 0、视频 0、交互 0。

### Result 基于值的错误处理

`value-errors` · NEW · **APPEND / P2** · 证据 A · 置信度 高

- **经典覆盖** 原有 Python 异常、传播、处理与异常对象。 [docs/classic/3/3.md:6](../docs/classic/3/3.md) · [docs/classic/3/3.md:77](../docs/classic/3/3.md)
- **对照覆盖** Result 以 Ok/Error 表示成败，允许 case 或带默认值的取值。 [docs/3ed/3/functional-programming.md:373](../docs/3ed/3/functional-programming.md)
- **教学判断** 可比较由调用者显式处理变体和异常控制流；保留经典异常作为前置对照。
- **目标与范围** Gleam 附录第五项；读完 3.3.1 后可回到此项，锚点 `3.5.3 作为程序的数据 `。以 list.first 的 Ok/Error 和 case 处理，比较经典异常；stdlib 默认值语义只作备查。 [docs/classic/3/5.md:84](../docs/classic/3/5.md)
- **前置与后续** 先掌握Gleam 变体与模式匹配，经典 3.3.1 异常对象。帮助识别失败是一个返回值还是非局部控制流；不影响原解释器教材。
- **排除重复** 不重复变体声明，不替掉 3.3 或加入异常模型移植。
- **实施** 225 英文词（所选段落估算），中难度。涉及代码块 3、图片 0、视频 0、交互 0。

### 不可变值

`immutable-data` · ALTERNATIVE · **KEEP / P1** · 证据 A · 置信度 高

- **经典覆盖** Scheme 子集只用不可变值，经典元组也给例。 [docs/classic/3/2.md:10](../docs/classic/3/2.md) · [docs/classic/3/2.md:152](../docs/classic/3/2.md)
- **对照覆盖** Gleam 不可变列表与元组仍以新值组成，不原地修改。 [docs/3ed/3/interpreting-computer-programs.md:18](../docs/3ed/3/interpreting-computer-programs.md) · [docs/3ed/3/functional-programming.md:331](../docs/3ed/3/functional-programming.md)
- **教学判断** 维持现有不可变性教学，Gleam 的数据构造由已有可选条目承载。

### Python 异常处理

`exceptions` · REMOVED · **KEEP / P0** · 证据 A · 置信度 高

- **经典覆盖** 异常控制流和异常对象有完整正文。 [docs/classic/3/3.md:6](../docs/classic/3/3.md) · [docs/classic/3/3.md:77](../docs/classic/3/3.md)
- **对照覆盖** Result 介绍不同的失败编码，无等价 Python 异常教程。 [docs/3ed/3/functional-programming.md:373](../docs/3ed/3/functional-programming.md)
- **教学判断** 保留异常检测与恢复，因为迭代和解释器还会用到。

### 解释器架构

`interpreter-architecture` · REDUCED · **KEEP / P0** · 证据 A · 置信度 高

- **经典覆盖** 由词法/读取、表达式树及环境、求值、应用递进，已有计算器和 Scheme 实现。 [docs/classic/3/4.md:53](../docs/classic/3/4.md) · [docs/classic/3/4.md:98](../docs/classic/3/4.md) · [docs/classic/3/5.md:12](../docs/classic/3/5.md) · [docs/classic/3/5.md:58](../docs/classic/3/5.md)
- **对照覆盖** 已发布正文概述架构，缺完整案例链；课程项目单独讲实现。 [docs/3ed/3/interpreting-computer-programs.md:20](../docs/3ed/3/interpreting-computer-programs.md)
- **教学判断** 经典是项目执行机制学习的核心，保留全部实现。

### Eval 和 Apply 互递归

`eval-apply` · REDUCED · **KEEP / P0** · 证据 A · 置信度 高

- **经典覆盖** 两类函数及原语停止条件、作用域/新帧在代码中可追踪。 [docs/classic/3/4.md:136](../docs/classic/3/4.md) · [docs/classic/3/5.md:54](../docs/classic/3/5.md)
- **对照覆盖** 概述互递归；Animator 作业有另一语言实现。 [docs/3ed/3/interpreting-computer-programs.md:20](../docs/3ed/3/interpreting-computer-programs.md)
- **教学判断** 保留完整经典推导，避免将课程作业误列为第三版正文。

## 第四章 · 经典保留项

### 经典版迭代器与流的 TODO

`iterators-and-streams` · UNCERTAIN · **NEEDS_REVIEW / P2** · 证据 A · 置信度 中

- **经典覆盖** 原作者在内置迭代器演示和 Streams 留 TODO，现有中文忠实保留；Python Streams 完整。 [docs/classic/4/2.md:138](../docs/classic/4/2.md) · [docs/classic/4/2.md:407](../docs/classic/4/2.md) · [docs/classic/4/2.md:411](../docs/classic/4/2.md)
- **对照覆盖** 同样提到 filter/zip/reversed，改写 map 示例；没有等价的 Stream 构造。 [docs/3ed/2/lazy-evaluation.md:150](../docs/3ed/2/lazy-evaluation.md) · [docs/3ed/2/lazy-evaluation.md:198](../docs/3ed/2/lazy-evaluation.md)
- **教学判断** 暂不自行填补；也不用生成器替代流，更不能把 TODO 当漏译。

### SQL、逻辑与合一

`classic-ch04-declarative` · REMOVED · **KEEP / P0** · 证据 A · 置信度 高

- **经典覆盖** 经典已有声明式查询、求值和证明搜索。 [docs/classic/4/3.md:14](../docs/classic/4/3.md) · [docs/classic/4/4.md:10](../docs/classic/4/4.md) · [docs/classic/4/5.md:53](../docs/classic/4/5.md)
- **对照覆盖** 前言保留 SQL 意向，当前教材目录没有对应的正文链。 [docs/3ed/index.md:7](../docs/3ed/index.md)
- **教学判断** 保留全部逻辑与 SQL 基础，不能用其他语言的一般模式分派替换合一。

### 分布式、MapReduce 与并行

`classic-ch04-distributed` · REMOVED · **KEEP / P0** · 证据 A · 置信度 高

- **经典覆盖** 经典保留消息、节点、MapReduce、共享状态同步与陷阱。 [docs/classic/4/6.md:12](../docs/classic/4/6.md) · [docs/classic/4/7.md:23](../docs/classic/4/7.md) · [docs/classic/4/8.md:68](../docs/classic/4/8.md)
- **对照覆盖** 没有对应已发布章节，Web 应用课程也不覆盖这些相同机制。 [docs/3ed/index.md:7](../docs/3ed/index.md)
- **教学判断** 完整保留四章原有学习路径。

## 第三版其他附录

### Gleam Functions and Control 参考页

`gleam-functions-reference` · REORGANIZED · **APPEND / P2** · 证据 A · 置信度 中

- **经典覆盖** 经典有 Scheme 路线和链接，未含 Gleam 语法参考。 [docs/classic/3/2.md:272](../docs/classic/3/2.md)
- **对照覆盖** 教材页是通往 Gleam Tour 的索引，细分标题不存在。 [docs/3ed/appendix/gleam-functions-and-control.md:6](../docs/3ed/appendix/gleam-functions-and-control.md)
- **教学判断** 可选 Gleam 附录末尾保留独立官方参考入口，解决依赖 3.2 的读者如何查询语法。
- **目标与范围** Gleam 附录尾首条参考链接，锚点 `3.5.3 作为程序的数据 `。指向原版 Functions and Control 和官方 Tour；现有断锚点留在完整性清单。 [docs/classic/3/5.md:84](../docs/classic/3/5.md)
- **前置与后续** 先掌握已读 Gleam 附录入口。便于按需查阅函数、类型和控制。
- **排除重复** 不把不存在的本地细分目标当正文，也不搬 Tour。
- **实施** 0 英文词（所选段落估算），低难度。涉及代码块 0、图片 0、视频 0、交互 0。

### Gleam Data Types 参考页

`gleam-data-reference` · REORGANIZED · **APPEND / P2** · 证据 A · 置信度 中

- **经典覆盖** 经典复合值及递归数据有自己的教程。 [docs/classic/3/2.md:272](../docs/classic/3/2.md)
- **对照覆盖** 同样是 Gleam Tour 索引，缺本地 HTML 目标片段。 [docs/3ed/appendix/gleam-lists-and-data.md:6](../docs/3ed/appendix/gleam-lists-and-data.md)
- **教学判断** 复用官方数据类型入口，既有断锚点另核，不按缺失锚点复制内容。
- **目标与范围** Gleam 附录尾第二条参考链接，锚点 `3.5.3 作为程序的数据 `。指向原版 Gleam Data Types 和官方 Tour；覆盖类型备查入口。 [docs/classic/3/5.md:84](../docs/classic/3/5.md)
- **前置与后续** 先掌握已读 Gleam 复合数据或变体小节。提供读案例时的官方参考。
- **排除重复** 不复制 ADT 和模式正文，也不把现存断链作为目标锚点。
- **实施** 0 英文词（所选段落估算），低难度。涉及代码块 0、图片 0、视频 0、交互 0。

### Examples 中的 Link 与 Tree

`companion-examples` · ALTERNATIVE · **SKIP / P2** · 证据 A · 置信度 高

- **经典覆盖** 经典有可运行的 Link 和 Tree 类及操作。 [docs/classic/2/9.md:10](../docs/classic/2/9.md) · [docs/classic/2/9.md:200](../docs/classic/2/9.md)
- **对照覆盖** 以独立文件、数据类和 doctest 包装。 [docs/3ed/appendix/examples.md:17](../docs/3ed/appendix/examples.md) · [docs/3ed/appendix/examples.md:74](../docs/3ed/appendix/examples.md)
- **教学判断** 同一结构的课内目标已达成；保留英文参考，避免引入第二套实现。

### Hog Two Ways 显式状态

`hog-state-passing` · ALTERNATIVE · **NEEDS_REVIEW / P2** · 证据 A · 置信度 中

- **经典覆盖** 经典提现闭包用封装状态与副作用讲局部状态。 [docs/classic/2/4.md:327](../docs/classic/2/4.md) · [docs/classic/2/4.md:494](../docs/classic/2/4.md)
- **对照覆盖** 示例项目用显式状态传递取代有状态骰子。 [docs/3ed/appendix/examples.md:11](../docs/3ed/appendix/examples.md)
- **教学判断** 教学对照有价值，但项目依赖及篇幅超过当前局部增补；确认只引用还是暂缓。

## 官方 CS 61A 课程扩展

### AI 辅助编程与代码验证

`ai-assisted` · NEW · **APPEND / P2** · 证据 course · 置信度 高

- **经典覆盖** 经典已有断言及 doctest，可用作人工验证基础。 [docs/classic/1/5.md:254](../docs/classic/1/5.md)
- **对照覆盖** 第三版前言仅交代背景；官方课程另设 AI 辅助应用单元。 [What’s New in CS 61A · 应用软件与 AI 辅助开发](https://cs61a.org/fa26/articles/whats-new/)
- **教学判断** 可选阅读要求读者先独立推理，再读、运行并核对生成代码的边界；不复制课程项目。
- **目标与范围** 1.5.6 最后加课程拓展指针，锚点 `1.5.6 测试 `。按课程修订说明链接，提示写预期、独立验算、核对边界和生成代码；中文编辑导语不计源文翻译。 [docs/classic/1/5.md:254](../docs/classic/1/5.md)
- **前置与后续** 先掌握经典断言、Doctest 和基本函数。链接用于后续验证练习；学习核心继续手写。
- **排除重复** 不引入付费工具、账户、配置、外部 API 或课堂作业。
- **实施** 0 英文词（所选段落估算），低难度。涉及代码块 0、图片 0、视频 0、交互 0。

### Coding agent 使用与工具配置

`coding-agents` · NEW · **SKIP / P2** · 证据 course · 置信度 高

- **经典覆盖** 经典测试思想可转用于审视生成代码。 [docs/classic/1/5.md:254](../docs/classic/1/5.md)
- **对照覆盖** 课程讲 agent 如何根据需求生成应用，Animator 分阶段使用，首阶段要求独立完成解释器。 [Lecture 33 · Applications](https://cs61a.org/fa26/lectures/33-applications/)
- **教学判断** 工具步骤容易变化且可能受账号或课程条件限制，仅保留课程链接与验证原则。

### 应用设计与模块边界

`application-design` · EXPANDED · **APPEND / P2** · 证据 course · 置信度 高

- **经典覆盖** 客户端/服务器讲请求和响应，已教函数和模块抽象。 [docs/classic/4/6.md:36](../docs/classic/4/6.md)
- **对照覆盖** 课程单列应用设计，案例把解析、执行、保存、渲染拆成模块。 [Lecture 33 · Applications](https://cs61a.org/fa26/lectures/33-applications/)
- **教学判断** 章末链接让读者观察需求分解如何落到模块接口；可作为 Animator 之前的阅读。
- **目标与范围** 4.6.2 客户端/服务器架构讲完后作为课程拓展，锚点 `4.6.2 客户端/服务器架构 `。给官方 Applications 讲义入口，阅读模块边界、状态及接口。 [docs/classic/4/6.md:36](../docs/classic/4/6.md)
- **前置与后续** 先掌握函数分解、对象协作、客户端/服务器术语。读者可在已有分布式概念之后对照不同的应用部署结构。
- **排除重复** 不把客户端独立运行的 Animator 误写为必须访问服务端，不建立 Web 课程。
- **实施** 0 英文词（所选段落估算），低难度。涉及代码块 0、图片 0、视频 0、交互 0。

### 浏览器、DOM 与 Web 技术

`browser-technologies` · NEW · **SKIP / P2** · 证据 course · 置信度 高

- **经典覆盖** 经典讲网络架构，未覆盖 DOM 或前端事件层。 [docs/classic/4/6.md:36](../docs/classic/4/6.md)
- **对照覆盖** 官方课有浏览器解释 HTML/CSS/JS 与事件更新 DOM。 [Lecture 32 · Browsers](https://cs61a.org/fa26/lectures/32-browsers/)
- **教学判断** 可以按需外读，独立前端教程不在个人教材主线。

### Animator 解释器与应用项目

`animator` · ALTERNATIVE · **APPEND / P2** · 证据 course · 置信度 高

- **经典覆盖** 已有 Scheme 互递归求值并讲客户端/服务器。 [docs/classic/3/5.md:54](../docs/classic/3/5.md) · [docs/classic/4/6.md:36](../docs/classic/4/6.md)
- **对照覆盖** 项目在浏览器内用 Gleam 解释 draw，解释器产物交给渲染模块，首阶段禁用 coding agent，之后才引入。 [Animator · Introduction / Interpreter / Now Use a Coding Agent](https://cs61a.org/fa26/projects/animator/)
- **教学判断** 给完成经典解释器的读者一个可迁移验证的目标；仅引用阶段与模块关系，无镜像、视频或源码。
- **目标与范围** 3.5.3 之后的章末课程拓展，锚点 `3.5.3 作为程序的数据 `。只提供作业链接，标示解释执行与渲染边界及分阶段工具规则。 [docs/classic/3/5.md:84](../docs/classic/3/5.md)
- **前置与后续** 先掌握3.4 计算器、3.5 eval/apply，可选 Gleam 模式与变体。让读者选择赴官方案例验证解释器知识；无需加入站点构建。
- **排除重复** 不复制项目、界面、代码或视频；不代做解释器任务。
- **实施** 0 英文词（所选段落估算），低难度。涉及代码块 0、图片 0、视频 0、交互 0。

## B 类核对限制

保留经核对的经典中文，不用跨版差异推断译文遗漏。26 个视频资源是可定位缺口；有理数 gcd 是已保留源版本说明的兼容修复；4.2 的两个占位在经典英文原文已有。本轮对候选对应的正文、例子和资产做了对照，未作 29 节逐句译校。
