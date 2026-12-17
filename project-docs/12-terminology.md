# 核心术语对照

本表补充维护时容易混淆的语境。基础译法继续参照 [既有术语表](../GLOSSARY.md)，经典内容的技术用法以[经典英文版](https://composingprograms.com/pages/)为依据。

| 英文                                                        | 中文                                  | 语境                                                                                                                                   |
| ----------------------------------------------------------- | ------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------- |
| Expression / Statement                                      | 表达式 / 语句                         | 表达式求值，语句执行。表达式也可以作为表达式语句出现。                                                                                 |
| Evaluation / Execution                                      | 求值 / 执行                           | 解释器对表达式求值，并执行语句或程序。                                                                                                 |
| Argument / Parameter                                        | 实参 / 形参、形式参数                 | 调用时实参先求值，所得的值绑定到函数定义中的形参名称。「参数」可用于不会混淆两者的概述。                                               |
| Name / Binding                                              | 名称 / 绑定                           | 环境记录名称绑定到哪个值。绑定与对象本身的修改是两种操作。                                                                             |
| Environment / Frame                                         | 环境 / 帧                             | 环境由查找所经过的帧组成。全局帧、局部帧和父帧描述具体的运行结构。                                                                     |
| Scope / Closure                                             | 作用域 / 闭包                         | 词法作用域决定引用在哪些定义区域查找。闭包中的函数保留对定义环境的访问。                                                               |
| Mutation / Assignment                                       | 修改、突变 / 赋值                     | 修改改变对象内容，赋值绑定名称或设置赋值目标。属性与下标赋值可能产生修改。                                                             |
| Identity / Equality                                         | 同一性 / 相等性                       | Python 的 `is` 判断是否为同一个对象，`==` 检查相等关系。                                                                               |
| Iterable / Iterator / Generator                             | 可迭代对象 / 迭代器 / 生成器          | 可迭代对象可传给 `iter`。迭代器用 `next` 推进，生成器是由生成器函数产生的一种迭代器。                                                  |
| Abstraction / Representation                                | 抽象 / 表示                           | 数据抽象约定有哪些操作及其行为，数据表示决定具体如何存储。                                                                             |
| Instance / Class / Object                                   | 实例 / 类 / 对象                      | 实例是某个类的对象。讲类属性或实例属性时标明所属层级。                                                                                 |
| Order of Growth / Complexity                                | 增长阶 / 复杂度                       | 增长阶是资源随输入规模的渐近关系。复杂度应注明时间、空间及相应输入条件。                                                               |
| Concurrency / Parallelism                                   | 并发 / 并行                           | 并发任务可以交错推进，并行描述在同一时刻执行。                                                                                         |
| Type Hint / Type Variable / Generic Type                    | 类型注解 / 类型变量 / 泛型类型        | 同一类型变量在一次调用中表示相同类型，泛型允许不同调用选择不同的具体类型。Gleam 的静态检查与 Python 默认运行时注解行为各按其语境理解。 |
| Pattern Matching / Constructor / Variant                    | 模式匹配 / 构造器 / 变体              | Gleam 的 `case` 按结构和值匹配并建立名称绑定。构造器创建相应变体的值。                                                                 |
| Algebraic Data Type / Immutable Data                        | 代数数据类型 / 不可变数据             | 代数数据类型可以组合多个字段或表达多种变体。不可变数据描述值创建后的可改动性。                                                         |
| Value-Based Error Handling / Exception-Based Error Handling | 基于值的错误处理 / 基于异常的错误处理 | Gleam 的 `Ok`、`Error` 是普通返回值的变体，Python 异常通过引发、传播和处理子句改变控制流。                                             |
| Partition / Nondecreasing Order                             | 分割、分拆 / 非递减顺序               | 经典 1.7.5 保留章节用语「分割」，增补中的「分拆」常指枚举结果。非递减允许相同分量重复。                                                |

Gleam 术语与字段访问说明可参照官方文档。[Generic functions](https://tour.gleam.run/functions/generic-functions/) · [Record accessors](https://tour.gleam.run/data-types/record-accessors/) · [Custom types](https://tour.gleam.run/data-types/custom-types/)
