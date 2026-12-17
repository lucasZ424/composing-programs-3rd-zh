# Phase 4.2 修订与裁决审阅稿

只列实际修订和待外审裁决的项目。正文扫描、范围和已接受差异见结构化报告。

## A41-01 · Gleam 泛型 · P1 · 已修复

明示这是类型变量，并保留同一次调用中的类型约束。 [原文或技术依据](https://tour.gleam.run/functions/generic-functions/)

位置 `content/classic-additions/static-typing.zh.md` · `#addition-static-typing`

**修订前**

同一个小写类型名可以在函数签名中出现多次。它表示这些位置的类型相同，具体是什么类型可以由调用决定。

**修订后或建议**

在函数签名中，可以使用小写字母表示类型变量（type variable）。同一个类型变量在一次调用中代表相同的类型，具体类型可由调用决定。

逐段核对来源，构建及锚点检查见验证记录

## A41-02 · Gleam 代数数据类型 · P1 · 已修复

补充跨变体访问与编译器已确定变体的两种条件，保留原书的单变体示例。 [原文或技术依据](https://tour.gleam.run/data-types/record-accessors/)

位置 `content/classic-additions/algebraic-data-types.en.md` · `#addition-algebraic-data-types`

**修订前**

The fields of a type with only one variant can be accessed using dot expressions. For example, `user.contact` is the `Contact` of a `User` named `user`. A case pattern gives local names to the fields (similar to Python _attributes_) of each variant. In the `contact` function below, the alternative pattern `EmailOnly(e) | Both(e, _)` gives the name `e` to the email address of either an `EmailOnly` or a `Both` contact.

**修订后或建议**

The fields of a type with only one variant can be accessed using dot expressions. For example, `user.contact` is the `Contact` of a `User` named `user`. A case pattern gives local names to the fields (similar to Python _attributes_) of each variant. In the `contact` function below, the alternative pattern `EmailOnly(e) | Both(e, _)` gives the name `e` to the email address of either an `EmailOnly` or a `Both` contact.

> Editor’s note. A dot expression also works for a field shared by every variant when its name, position, and type are the same. When the compiler can determine the variant, for example after a `case` match, its variant-specific fields are accessible as well. [Gleam Record accessors](https://tour.gleam.run/data-types/record-accessors/)

逐段核对来源，构建及锚点检查见验证记录

位置 `content/classic-additions/algebraic-data-types.zh.md` · `#addition-algebraic-data-types`

**修订前**

只有一个变体的类型可以用点表达式访问字段。例如，`user.contact` 是名为 `user` 的 `User` 的 `Contact`。在 `case` 模式中可以给每种变体的字段绑定局部名称，这些字段类似 Python 的属性。下例的备选模式 `EmailOnly(e) | Both(e, _)` 会把 `EmailOnly` 或 `Both` 的电子邮件地址绑定到 `e`。

**修订后或建议**

只有一个变体的类型可以用点表达式访问字段。例如，`user.contact` 是名为 `user` 的 `User` 的 `Contact`。在 `case` 模式中可以给每种变体的字段绑定局部名称，这些字段类似 Python 的属性。下例的备选模式 `EmailOnly(e) | Both(e, _)` 会把 `EmailOnly` 或 `Both` 的电子邮件地址绑定到 `e`。

> 编者注：如果所有变体都有一个名称、位置和类型均相同的字段，该字段也可以通过点表达式访问。编译器能够确定具体变体时，例如通过 `case` 匹配后，也可以访问该变体特有的字段。 [Gleam Record accessors](https://tour.gleam.run/data-types/record-accessors/)

逐段核对来源，构建及锚点检查见验证记录

## A41-03 · Gleam Result · P1 · 已修复

统一术语并保留旧标题片段及 addition-value-errors。 [原文或技术依据](https://composingprograms.com/3ed/functional-programming/#results)

位置 `content/classic-additions/value-errors.zh.md` · `#addition-value-errors`

**修订前**

## Result 与值式错误处理

**修订后或建议**

<span id="result-与值式错误处理"></span>

## Result 与基于值的错误处理

逐段核对来源，构建及锚点检查见验证记录

位置 `content/classic-additions/value-errors.zh.md` · `#addition-value-errors`

**修订前**

便可以将错误作为值来处理。Go、Rust 等语言也常采用这种方式。Python 的异常是另一种机制。

**修订后或建议**

便可以采用基于值的错误处理。Go、Rust 等语言也常采用这种方式。Python 则支持基于异常的错误处理。

正文、目录和审阅稿术语一致，永久标记和旧标题片段仍可访问。

## A41-04 · 1.7.5 · P1 · 已修复

原文同段允许 1+1+4 等重复项；非递减准确表达相同分量可以相邻。 [原文或技术依据](https://www.composingprograms.com/pages/17-recursive-functions.html#example-partitions)

位置 `docs/classic/1/7.md` · `#section-1-7-5`

**修订前**

按递增顺序排列

**修订后或建议**

按非递减顺序排列

边界例复算、静态双语回归和构建

## A41-05 · 2.3.3 · P0 · 已修复

中文脚注明确复现程序结果；就地解释边界，保留代码和输出。英文原作的同类问题另提请裁决。 [原文或技术依据](https://mathworld.wolfram.com/PerfectNumber.html)

位置 `docs/classic/2/3.md` · `#section-2-3-3`

**修订前**

借助 `divisors`，我们可以再用一个列表推导式求出 1 到 1000 之间的所有完全数。（1 通常也被视为完全数，不过按我们对 `divisors` 的定义，它并不符合条件。）[^perfect-nums]

**修订后或建议**

借助 `divisors`，下面的列表推导式检查 1 到 999 中哪些数等于程序算出的约数之和。输出还包含 `1`，因为这里的 `divisors(1)` 返回了 `[1]`。按前文的定义，`1` 没有小于自身的正约数，约数之和为 `0`。[^perfect-nums]

边界例复算、静态双语回归和构建

## A41-06 · 2.4.3 · P1 · 已修复

保持原有现代 Python 输出，正文与既有适配一致。 [原文或技术依据](https://docs.python.org/3/library/stdtypes.html#mapping-types-dict)

位置 `docs/classic/2/4.md` · `#section-2-4-3`

**修订前**

注意在上面的输出中，`'L'` 并没有被添加到末尾。字典是键值对的无序集合。打印字典时，键和值会按某种顺序呈现，但作为语言的使用者，我们无法预测那会是什么顺序；多次运行同一个程序时，这个顺序也可能发生变化。[^dict-order]

**修订后或建议**

在 Python 3.7 及更新版本中，字典按键的插入顺序显示和迭代。上例先为已有的键 `'I'` 重新赋值，其位置不变；然后插入新键 `'L'`，它出现在末尾。[^dict-order]

同处脚注移除「，故本段亦据此讨论 `'L'` 的位置」。脚注保留历史输出，删去和现行正文冲突的指代。

边界例复算、静态双语回归和构建

## A41-07 · 4.2.2 · P1 · 已修复

正文与既有 Python 3.7 兼容修复及代码输出保持一致。 [原文或技术依据](https://docs.python.org/3/library/stdtypes.html#mapping-types-dict)

位置 `docs/classic/4/2.md` · `#section-4-2-2`

**修订前**

即使是字典这样的无序集合，在产生迭代器时也必须为其内容确定一种顺序。说字典和集合是无序的，是因为程序员无法控制它们的迭代顺序；不过 Python 确实在其语言规范中对这种顺序的某些性质作出了保证[^dict-order]。

**修订后或建议**

字典的迭代器会按键的插入顺序产生内容，这个顺序在 Python 3.7 及更新版本中由语言规范保证。集合的迭代顺序没有这项保证。[^dict-order]

边界例复算、静态双语回归和构建

## A41-08 · 4.2.2 · P1 · 已修复

保留异常示例，将任意顺序与必然失效的历史表述限定在现行文档支持的范围内。 [原文或技术依据](https://docs.python.org/3/library/stdtypes.html#dictionary-view-objects)

位置 `docs/classic/4/2.md` · `#section-4-2-2`

**修订前**

如果因为添加或删除键而改变了字典的结构，那么原有的所有迭代器都会失效，后续新建的迭代器中内容的顺序也可能会发生任意变化。另一方面，仅修改已有键对应的值并不会改变内容的顺序，也不会使迭代器失效[^reversed-traceback]。

**修订后或建议**

在迭代时添加或删除字典的键，可能引发 `RuntimeError` 或导致迭代漏过条目。以下示例展示了删除键后继续使用原迭代器所引发的异常。新建的迭代器仍按当前的键插入顺序迭代。仅修改已有键的值不影响键的顺序。[^reversed-traceback]

边界例复算、静态双语回归和构建

## A41-09 · 4.5.4 · P1 · 已修复

中文读者可打开同一演示查看三组指派。自动候选实际为英文页面插入的两条备用入口，正文没有漏译。 [原文或技术依据](https://composingprograms.com/pages/45-unification.html#Coding-JS-formal-proof)

位置 `docs/classic/4/5.md` · `#section-4-5-4`

**修订前**

结果中展示的三组指派，各自对应在给定事实下证明该查询为真的一条更完整证明的轨迹。

**修订后或建议**

在[原站的 Logic 示例](https://composingprograms.com/pages/45-unification.html#Coding-JS-formal-proof)中可以运行这条查询。示例结果中的三组指派，各自对应在给定事实下证明该查询为真的一条更完整证明的轨迹。

缓存中存在 Coding-JS-formal-proof，官方页面可访问。Logic 未本地执行。

## A41-10 · 2.3.3 · P0 · 已修复

原程序的 divisors(1) 实际返回 [1]，原书所列输出与程序不符；按真因数和定义，1 的真因数和为 0。 [原文或技术依据](https://www.composingprograms.com/pages/23-sequences.html#sequence-processing)

位置 `docs/classic/2/3.md` · `#section-2-3-3`

**修订前**

示例代码保留了 [1] 初始化和包含 1 的历史输出。

**修订后或建议**

明确历史程序实际输出 [1, 6, 28, 496]，用双语编者注说明真因数定义，另给出 proper_divisors 得到 [6, 28, 496]。

隔离运行验证了两种输出、后续高阶函数的四处边界和 minimum_perimeter(1) == 4。

位置 `docs/en/2/3.md` · `#section-2-3-3`

**修订前**

英文缓存把 1 视为完全数，并列出与实际程序不符的 [6, 28, 496]。

**修订后或建议**

原 divisors 保留，历史实际输出改为 [1, 6, 28, 496]。新增独立正确例，并在高阶版本标明同一边界。

隔离运行验证了两种输出、后续高阶函数的四处边界和 minimum_perimeter(1) == 4。

## A41-11 · 2.8.3 · P1 · 已修复

前一个上界不能单独推出所有正整数都满足后一个上界。所需处理的是证明的输入阈值，增长阶结论仍成立。 [原文或技术依据](https://www.composingprograms.com/pages/28-efficiency.html#orders-of-growth)

位置 `docs/classic/2/8.md` · `#section-2-8-3`

**修订前**

给定 p(5 + 4√n) 后称步数总小于 5p√n。

**修订后或建议**

在编者注给出 n > 25 的严格不等式和 m = 25，保留 k₂ = 5p 和 Θ(√n)。

在 n = 25 验证等号，在 n = 26 验证严格不等式。生产预览实测两版公式。

位置 `docs/en/2/8.md` · `#section-2-8-3`

**修订前**

Original upper-bound step used the stronger inequality without its threshold.

**修订后或建议**

Added the threshold n > 25 and m = 25. The strict estimate implies the non-strict bound in the definition.

在 n = 25 验证等号，在 n = 26 验证严格不等式。生产预览实测两版公式。

## A41-12 · 4.8.5 · P1 · 已修复

原文把释放动作归给取得锁的线程，紧接着举 threading.Lock 为例，容易把基本锁误解为有线程所有权的锁。 [原文或技术依据](https://docs.python.org/3/library/threading.html#lock-objects)

位置 `docs/classic/4/8.md` · `#section-4-8-5`

**修订前**

锁只有由取得它的线程释放，其他线程才可再获取。

**修订后或建议**

释放前不能再次成功获取。编者注说明 Lock 无线程所有权，RLock 仅由取得线程释放并支持重复获取。

隔离线程测试验证基础锁重复获取失败、跨线程释放成功、RLock 重入及跨线程释放报错。

位置 `docs/en/4/8.md` · `#section-4-8-5`

**修订前**

The original attributed release of the lock to the acquiring thread.

**修订后或建议**

A primitive lock cannot be acquired again before release. The editor distinguishes Lock from the owned, reentrant RLock.

隔离线程测试验证基础锁重复获取失败、跨线程释放成功、RLock 重入及跨线程释放报错。

## A41-13 · 第三版 3.2 · P1 · 已修复

新附录采用可达的官方入口；第三版独立页面在本轮充当来源，历史缺口与经典阅读主线分开处理。 [原文或技术依据](https://composingprograms.com/3ed/functional-programming/#functions)

位置 `docs/3ed/3/functional-programming.md` · `#functions`

**修订前**

28 处历史 Gleam 站内片段链接找不到目标。

**修订后或建议**

逐项改为现有站内主题锚点或官方 Gleam Language Tour 精确主题页。逐条证据见下表。

生产构建对第三版教材扫描得到 0 条失效站内链接。官方精确主题从官方目录逐一确认。

| 源码行 | 原地址                                                  | 新地址                                                   | 映射依据                                                         |
| ------ | ------------------------------------------------------- | -------------------------------------------------------- | ---------------------------------------------------------------- |
| 20     | `/3ed/gleam-functions-and-control#modules`              | `/en/appendices/gleam#addition-gleam-tour-intro`         | Local English appendix covers module files                       |
| 20     | `/3ed/gleam-functions-and-control#functions`            | `/en/appendices/gleam#addition-gleam-tour-intro`         | Local English appendix covers fn definitions                     |
| 29     | `/3ed/gleam-functions-and-control#type-annotations`     | `/en/appendices/gleam#addition-static-typing`            | Local English appendix covers parameter and return annotations   |
| 29     | `/3ed/gleam-functions-and-control#ints`                 | `https://tour.gleam.run/basics/ints/`                    | Exact topic verified in official Gleam Language Tour             |
| 33     | `/3ed/gleam-functions-and-control#type-checking`        | `/en/appendices/gleam#addition-static-typing`            | Local English appendix covers compile-time type checks           |
| 35     | `/3ed/gleam-functions-and-control#assignments`          | `https://tour.gleam.run/basics/assignments/`             | Exact topic verified in official Gleam Language Tour             |
| 46     | `/3ed/gleam-functions-and-control#blocks`               | `/en/appendices/gleam#addition-gleam-tour-intro`         | Local English appendix covers block values                       |
| 110    | `/3ed/gleam-functions-and-control#anonymous-functions`  | `https://tour.gleam.run/functions/anonymous-functions/`  | Exact topic verified in official Gleam Language Tour             |
| 131    | `/3ed/gleam-functions-and-control#generic-functions`    | `/en/appendices/gleam#addition-static-typing`            | Local English appendix covers type variables and twice           |
| 151    | `/3ed/gleam-functions-and-control#case-expressions`     | `/en/appendices/gleam#addition-pattern-matching`         | Local English appendix covers case evaluation                    |
| 153    | `/3ed/gleam-functions-and-control#bools`                | `https://tour.gleam.run/basics/bools/`                   | Exact topic verified in official Gleam Language Tour             |
| 165    | `/3ed/gleam-functions-and-control#alternative-patterns` | `/en/appendices/gleam#addition-pattern-matching`         | Local English appendix covers alternative patterns               |
| 165    | `/3ed/gleam-functions-and-control#discard-patterns`     | `/en/appendices/gleam#addition-pattern-matching`         | Local English appendix covers wildcard pattern                   |
| 177    | `/3ed/gleam-lists-and-data#guards`                      | `/en/appendices/gleam#addition-pattern-matching`         | Local English appendix covers guard evaluation                   |
| 191    | `/3ed/gleam-functions-and-control#multiple-subjects`    | `https://tour.gleam.run/flow-control/multiple-subjects/` | Exact topic verified in official Gleam Language Tour             |
| 208    | `/3ed/gleam-functions-and-control#recursion`            | `https://tour.gleam.run/flow-control/recursion/`         | Exact topic verified in official Gleam Language Tour             |
| 242    | `/3ed/gleam-lists-and-data#custom-types`                | `/en/appendices/gleam#addition-algebraic-data-types`     | Local English appendix covers custom type declarations           |
| 263    | `/3ed/gleam-lists-and-data#list-patterns`               | `/en/appendices/gleam#addition-pattern-matching`         | Local English appendix covers list structure and coverage        |
| 304    | `/3ed/gleam-lists-and-data#pipelines`                   | `https://tour.gleam.run/functions/pipelines/`            | Exact topic verified in official Gleam Language Tour             |
| 319    | `/3ed/gleam-functions-and-control#generic-functions`    | `/en/appendices/gleam#addition-static-typing`            | Local English appendix covers type variables and twice           |
| 375    | `/3ed/gleam-lists-and-data#results`                     | `/en/appendices/gleam#addition-value-errors`             | Local English appendix covers Result constructors and matching   |
| 375    | `/3ed/gleam-lists-and-data#nil`                         | `/en/appendices/gleam#addition-value-errors`             | Local English appendix covers Nil as a Result payload            |
| 445    | `/3ed/gleam-lists-and-data#custom-types`                | `/en/appendices/gleam#addition-algebraic-data-types`     | Local English appendix covers custom type declarations           |
| 445    | `/3ed/gleam-lists-and-data#records`                     | `/en/appendices/gleam#addition-algebraic-data-types`     | Local English appendix covers record values                      |
| 473    | `/3ed/gleam-lists-and-data#record-accessors`            | `/en/appendices/gleam#addition-algebraic-data-types`     | Local English appendix covers dot expressions and compiler rules |
| 473    | `/3ed/gleam-lists-and-data#record-pattern-matching`     | `/en/appendices/gleam#addition-algebraic-data-types`     | Local English appendix covers field binding in case              |
| 473    | `/3ed/gleam-functions-and-control#alternative-patterns` | `/en/appendices/gleam#addition-pattern-matching`         | Local English appendix covers alternative patterns               |
| 492    | `/3ed/gleam-lists-and-data#pattern-aliases`             | `https://tour.gleam.run/flow-control/pattern-aliases/`   | Exact topic verified in official Gleam Language Tour             |

## A42-01 · Gleam 附录 · P1 · 已修复

使单变体类型的具名字段表述与官方规则一致。 [原文或技术依据](https://tour.gleam.run/data-types/record-accessors/)

位置 `content/classic-additions/algebraic-data-types.zh.md` · `#addition-algebraic-data-types`

**修订前**

只有一个变体的类型可以用点表达式访问字段。

**修订后或建议**

对于仅包含一个变体的类型，可以使用点表达式访问其具名字段。原多变体编者注延续。

两版附录与稳定锚点均通过构建验证。

## A42-02 · 4.5.4 · P1 · 已修复

中文版可从正文查阅运行论证查询所用的事实和规则。 [原文或技术依据](https://composingprograms.com/pages/45-unification.html#Coding-JS-formal-proof)

位置 `docs/classic/4/5.md` · `#section-4-5-4`

**修订前**

原站查询链接及查询表达式，页面无完整事实和规则。

**修订后或建议**

在查询与外部入口之间增加折叠块，复用英文导入页已经收录的 17 条事实和规则。

据英文原页静态对比逐条复核。Logic 实际执行未验证。

## A42-03 · 1.7.1、2.8.3–2.8.5 · P1 · 已修复

英文独立公式的 HTML 直接输出 LaTeX 源码。 [原文或技术依据](https://www.composingprograms.com/pages/28-efficiency.html)

位置 `.vitepress/markdown/classic.ts` · `#section-2-8-4`

**修订前**

只渲染 rawlatex 行内 span。

**修订后或建议**

对经典导入的 equation* 和 align* 复用现有 MathJax 独立公式渲染。

生产静态核对原公式数量，浏览器四种视口浅深色验证 2.8 七个独立公式。

## A42-04 · 经典英文教学图 · P1 · 已修复

英文导入沿用原图缺失的替代文本，图片懒加载时没有提前预留固有尺寸。 [原文或技术依据](https://composingprograms.com/pages/)

位置 `tools/audit/import_classic.py` · `#FIGURE_ALT`

**修订前**

17 个本地英文教学图没有非空 alt，实际尺寸未标注。

**修订后或建议**

根据对应经典中文图注补充英文描述，从 PNG 文件头读取尺寸。

60 个正文和附录页静态扫描，22 个不同本地图像文件完整，空 alt 为 0。浏览器抽看英文 2.8 的两棵树具有实际尺寸和描述。
