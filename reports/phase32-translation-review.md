# Phase 3.2 翻译审阅稿

双语正文和示例来自入站 Markdown 片段。Gleam 示例的预期结果以源代码注释或断言为准。

## 1.5.6 后的代码验证选读

经典第一章的测试小节末。 [英文页面](http://localhost:5177/en/1/5#addition-ai-assisted) · [中文页面](http://localhost:5177/1/5#addition-ai-assisted)

编辑差异与理由：双语编辑导语依据课程修订说明，衔接现有断言和边界测试。 [来源](https://cs61a.org/fa26/articles/whats-new/)

代码块：0，随正文列出。

**实际采用的英文正文**

### AI-Assisted Programming · Optional

Work out the intended behavior before writing code. Check generated code with assertions, tests, and boundary cases. Trace how it runs and identify where it can fail. [CS 61A Fall 2026 course update](https://cs61a.org/fa26/articles/whats-new/)

**对应的完整中文译文**

### AI 辅助编程与代码验证（选读）

编写代码前，先独立确定程序的预期行为。用断言、测试和边界条件验证生成结果，并追踪代码的执行过程，找出可能出错的位置。[CS 61A 2026 年秋季课程修订说明](https://cs61a.org/fa26/articles/whats-new/)

## 1.7.5 后的函数参考

经典第一章章末。 [英文页面](http://localhost:5177/en/1/7#addition-functions-reference) · [中文页面](http://localhost:5177/1/7#addition-functions-reference)

编辑差异与理由：双语查阅说明指向已有第三版页面。 [来源](https://composingprograms.com/3ed/functions/)

代码块：0，随正文列出。

**实际采用的英文正文**

### Functions Reference · Optional

Use the third-edition reference to look up names, call expressions, and Python built-in functions. [Functions Reference](/3ed/functions)

**对应的完整中文译文**

### 函数参考（选读）

第三版的函数参考可用于查阅名称、调用表达式和 Python 内置函数。[Functions Reference](/3ed/functions)

## 第三章章末 Animator

经典 3.5.3 后的课程选读。 [英文页面](http://localhost:5177/en/3/5#addition-animator) · [中文页面](http://localhost:5177/3/5#addition-animator)

编辑差异与理由：双语编辑导语介绍按路径交接解释器和渲染器，保留官方作业入口。 [来源](https://cs61a.org/fa26/projects/animator/)

代码块：0，随正文列出。

**实际采用的英文正文**

### Animator · Optional Project

This browser-based project uses Gleam for the interpreter and application and JavaScript for canvas animation. The interpreter evaluates the program’s `draw` function and returns drawing paths for the rendering module. Review the calculator in §3.4, the `eval`/`apply` cycle in §3.5, and the Gleam appendix’s cases and variants before reading the project. Follow the course’s rules on coding-agent use at each stage. [CS 61A Fall 2026 Animator project](https://cs61a.org/fa26/projects/animator/)

**对应的完整中文译文**

### Animator（选读项目）

这个浏览器端项目用 Gleam 编写解释器和应用，用 JavaScript 驱动画布动画。解释器求值程序中的 `draw` 函数，将得到的绘图路径交给渲染模块。阅读项目前，可以先复习 3.4 的计算器、3.5 的 `eval` 与 `apply` 循环，以及 Gleam 附录的模式匹配与变体。各阶段对编程智能体的使用要求以课程说明为准。[CS 61A 2026 年秋季 Animator 项目](https://cs61a.org/fa26/projects/animator/)

## 4.6.2 后的应用设计

经典 4.6.3 之前。 [英文页面](http://localhost:5177/en/4/6#addition-application-design) · [中文页面](http://localhost:5177/4/6#addition-application-design)

编辑差异与理由：依据课程材料概述需求分解、边界、状态归属和模块接口。 [来源](https://cs61a.org/fa26/lectures/33-applications/)

代码块：0，随正文列出。

**实际采用的英文正文**

### Application Design · Optional

Break application requirements into responsibilities that can be tested separately. When drawing module boundaries, ask which module owns each piece of state and what operations the other modules need from it. Those operations define the interfaces between modules. [CS 61A Fall 2026 Lecture 33 · Applications](https://cs61a.org/fa26/lectures/33-applications/)

**对应的完整中文译文**

### 应用设计（选读）

把应用需求拆成可以分别测试的职责。划分模块时，先确定每份状态由哪个模块管理，再明确其他模块需要它提供哪些操作。这些操作构成模块之间的接口。[CS 61A 2026 年秋季第 33 讲 · Applications](https://cs61a.org/fa26/lectures/33-applications/)

## Gleam 最小阅读入口

附录第一节。 [英文页面](http://localhost:5177/en/appendices/gleam#addition-gleam-tour-intro) · [中文页面](http://localhost:5177/appendices/gleam#addition-gleam-tour-intro)

编辑差异与理由：节选模块、triple、块与尾表达式，附官方 Playground 入口，移去原页失效的细分链接。 [来源](https://composingprograms.com/3ed/functional-programming/#functions)

代码块：1（gleam），随正文列出。

**实际采用的英文正文**

## Reading a Gleam Function

Each Gleam function definition appears in a `.gleam` module file such as this [`examples.gleam`](https://composingprograms.com/3ed/examples/functional-programming/examples.gleam) which contains all of the examples from this section. Functions are introduced using `fn` and can be marked `pub` to indicate that they are _public_, which means that they can be imported by other modules. Comments in Gleam begin with `//` and docstrings for functions begin with `///`.

```gleam
/// Triple an integer
pub fn triple(x: Int) -> Int {
  3 * x
}
```

Unlike Python, there is no `return` keyword or equivalent statement. Instead, function bodies end with an expression that determines the return value.

**Blocks.** Gleam uses braces to create _blocks_ of code, which end in an expression that provides the value of the block.

[Try the examples in the Gleam Playground](https://playground.gleam.run/).

**对应的完整中文译文**

## 读懂一个 Gleam 函数

Gleam 的函数定义写在 `.gleam` 模块文件中。本节的例子可见 [examples.gleam](https://composingprograms.com/3ed/examples/functional-programming/examples.gleam)。函数由 `fn` 引入。加上 `pub` 后，其他模块就可以导入该函数。普通注释以 `//` 开头，函数的文档注释以 `///` 开头。

```gleam
/// Triple an integer
pub fn triple(x: Int) -> Int {
  3 * x
}
```

Gleam 的函数体以表达式结束，表达式的值就是函数的返回值。Gleam 没有 Python 的 `return` 语句。花括号围成的代码块也以表达式结束，最后这个表达式决定整个块的值。

[在 Gleam Playground 试读示例](https://playground.gleam.run/)。

## 静态类型、类型推断与泛型

附录第二节。 [英文页面](http://localhost:5177/en/appendices/gleam#addition-static-typing) · [中文页面](http://localhost:5177/appendices/gleam#addition-static-typing)

编辑差异与理由：衔接 triple 的类型检查和 twice 的类型参数约束，再用编者注关联经典版 Python 注解。 [来源](https://composingprograms.com/3ed/functional-programming/#higher-order-functions)

代码块：1（gleam），随正文列出。

**实际采用的英文正文**

## Static Typing, Inference, and Generics

As with Python type hints, each formal parameter and the return value can be annotated with a type. Specific types are always capitalized, and `Int` is Gleam’s built-in integer type.

Also unlike Python, this `triple` function can only be called on an `Int` value and must return an `Int`. A Gleam program cannot run without first confirming that all implicit and explicit type annotations are respected.

**Generic functions.** A lowercase type name is used to express that the same type appears multiple times in a function’s signature but can be any type, which makes the function generic. For example, this `twice` function can take any function that takes and returns the same type. The name `t` refers to that type each time it appears. It returns a value of that same type. It can be used on functions that take and return integers or strings.

```gleam
/// Call a function f twice on x.
fn twice(f: fn(t) -> t, x: t) -> t {
  f(f(x))
}

/// Echoes 12 and then "Hello!!", each after its line number.
pub fn test_twice() {
  let add_one = fn(x) { x + 1 }
  let exclaim = fn(x) { x <> "!" }

  echo twice(add_one, 10)
  echo twice(exclaim, "Hello")
}
```

> Editor’s note. The compiler infers the type of `x` in each anonymous function. Each occurrence of `t` must agree within a call to `twice`, so the function’s result must have its input type. Review [Python type hints](/en/2/1#addition-type-hints) for the contrast in enforcement.

**对应的完整中文译文**

## 静态类型、类型推断与泛型

与书写 Python 类型注解时一样，可以给形式参数和返回值标注类型。具体类型的名称以大写字母开头，`Int` 是 Gleam 的内置整数类型。

上一节的 `triple` 只能接收一个 `Int`，也必须返回一个 `Int`。Gleam 程序只有通过类型检查才能运行，显式标注的类型和推断出的类型都必须一致。

**泛型函数**。在函数签名中，可以使用小写字母表示类型变量（type variable）。同一个类型变量在一次调用中代表相同的类型，具体类型可由调用决定。例如，`twice` 接收一个输入与输出类型相同的函数。签名中每个 `t` 都指同一个类型，`twice` 的返回值也是该类型。这个例子既能重复调用接受整数并返回整数的函数，也能重复调用接受字符串并返回字符串的函数。

```gleam
/// Call a function f twice on x.
fn twice(f: fn(t) -> t, x: t) -> t {
  f(f(x))
}

/// Echoes 12 and then "Hello!!", each after its line number.
pub fn test_twice() {
  let add_one = fn(x) { x + 1 }
  let exclaim = fn(x) { x <> "!" }

  echo twice(add_one, 10)
  echo twice(exclaim, "Hello")
}
```

> 编者注：编译器会推断两个匿名函数各自的 `x` 类型。同一次调用中的所有 `t` 必须一致，因此传给 `twice` 的函数必须返回与其输入同类型的值。可对照[第二章的 Python 类型注解](/2/1#addition-type-hints)，回顾 Python 运行时如何处理注解。

## 结构模式匹配

附录第三节。 [英文页面](http://localhost:5177/en/appendices/gleam#addition-pattern-matching) · [中文页面](http://localhost:5177/appendices/gleam#addition-pattern-matching)

编辑差异与理由：保留值匹配和守卫，以及 last_two 完整的结构匹配和覆盖。 [来源](https://composingprograms.com/3ed/functional-programming/#control)

代码块：3（gleam、gleam、gleam），随正文列出。

**实际采用的英文正文**

## Structural Pattern Matching

A means of control in a programming language determines what expressions are evaluated and when. Defining and calling functions is the most common way to control the flow of execution of a program, and some sort of `if` statement or expression, called a _conditional_, is the second most common means of control. Gleam has the `case` expression, which matches the value of a header expression against patterns and evaluates to the value of one of several alternatives: the one for the first pattern that matches the value of the header expression.

The header can evaluate to any type of value, and the patterns can match specific values or alternatives. The `_` discard pattern matches any value. In this example, `"Few"` is returned for inputs 2, 3, and 4.

```gleam
pub fn describe_positive(n: Int) -> String {
  case n {
    1 -> "One"
    2 | 3 | 4 -> "Few"
    _ -> "Many"
  }
}
```

A guard is an `if` following a pattern that specifies a condition under which the pattern is matched. If a guard condition is not met, then evaluation continues to the next pattern in search of a match. For example, `"Negative"` is returned only for negative inputs even though the pattern `_` matches any number.

```gleam
pub fn describe(n: Int) -> String {
  case n {
    _ if n < 0 -> "Negative"
    0 -> "None"
    1 -> "One"
    2 | 3 | 4 -> "Few"
    _ -> "Many"
  }
}
```

The built-in `List` type in Gleam is a linked list of items that all have the same type. A list can be created using a list literal: an expression starting and ending with brackets that contains expressions. Two lists are equal if they have the same length and all corresponding elements are equal.

The items of a list cannot be accessed without first checking that they exist, typically using a `case` expression. The patterns of the `case` expression must together describe all possible lists. As a result, any program that attempts to access an item at a particular index must also describe what to do in the event that the list does not contain enough elements to have an item at that index.

List patterns use the same syntax as list literals. However, they have an opposite purpose: a list literal creates a list out of items and (optionally) the rest of the list, while a list pattern gives names to the items and (optionally) the rest of existing lists. In the `last_two` example below, `[a, b]` matches any list with exactly two items and gives the name `a` to the first item and `b` to the second. The pattern `[a]` matches lists with exactly one item and gives the name `a` to the first (and only) item. The pattern `[_, ..rest]` gives the name `rest` to the rest of the list following the first item, which is not named.

```gleam
/// Return the sum of the last two items of a list of integers.
/// If either of those items doesn't exist, use default in their place.
fn last_two(s: List(Int), default: Int) -> Int {
  case s {
    [a, b] -> a + b
    [a] -> a + default
    [] -> default + default
    [_, ..rest] -> last_two(rest, default)
  }
}
```

**对应的完整中文译文**

## 结构模式匹配

控制结构决定哪些表达式会在什么时候求值。函数定义与调用是最常见的控制方式，另一类常见方式是条件语句或条件表达式。Gleam 的 `case` 对头部表达式求值，再依次用模式匹配所得的值。第一个匹配的分支决定整个 `case` 表达式的值。

头部的值可以是任意类型，模式可以匹配某个指定值，也可以匹配几个备选值。`_` 是丢弃模式，可以匹配任意值。在下例中，输入 2、3 或 4 时返回 `"Few"`。

```gleam
pub fn describe_positive(n: Int) -> String {
  case n {
    1 -> "One"
    2 | 3 | 4 -> "Few"
    _ -> "Many"
  }
}
```

模式后面可以跟一个由 `if` 引入的守卫，为该分支加上条件。守卫条件不成立时，继续尝试下一个模式。下例的 `_` 虽然可以匹配任意数字，但带守卫的第一条分支只对负数返回 `"Negative"`。

```gleam
pub fn describe(n: Int) -> String {
  case n {
    _ if n < 0 -> "Negative"
    0 -> "None"
    1 -> "One"
    2 | 3 | 4 -> "Few"
    _ -> "Many"
  }
}
```

Gleam 的内置 `List` 是链表，其中所有元素的类型都相同。列表字面值用方括号括住元素表达式。两个列表只有长度相同，且对应的元素都相等时，才相等。

访问元素之前要先确认它存在，通常用 `case`。各分支的模式合在一起必须覆盖所有可能的列表，因此在访问某个位置时，也要说明列表不够长该如何处理。

列表模式和列表字面值采用相同语法。字面值用元素和可选的尾部构造列表，模式则给已有列表的元素和可选的尾部绑定名称。下面的 `last_two` 中，`[a, b]` 匹配恰有两个元素的列表，并将 `a` 和 `b` 绑定到这两个元素。`[a]` 匹配恰有一个元素的列表。`[_, ..rest]` 丢弃第一个元素，把余下的列表绑定到 `rest`。

```gleam
/// Return the sum of the last two items of a list of integers.
/// If either of those items doesn't exist, use default in their place.
fn last_two(s: List(Int), default: Int) -> Int {
  case s {
    [a, b] -> a + b
    [a] -> a + default
    [] -> default + default
    [_, ..rest] -> last_two(rest, default)
  }
}
```

## 代数数据类型

附录第四节。 [英文页面](http://localhost:5177/en/appendices/gleam#addition-algebraic-data-types) · [中文页面](http://localhost:5177/appendices/gleam#addition-algebraic-data-types)

编辑差异与理由：保留两种 User 表示、Contact 与 contact_example，说明替代声明应分开使用。 [来源](https://composingprograms.com/3ed/functional-programming/#algebraic-data-types)

代码块：3（gleam、gleam、gleam），随正文列出。

**实际采用的英文正文**

## Algebraic Data Types

A _product type_ builds a new type by combining values of other types. A tuple type such as `#(Int, Int)` is a product type: each of its values contains an integer and another integer. A _sum type_ builds a new type by choosing among alternatives. `Result` is a sum type: each of its values is either an `Ok` or an `Error`. An _algebraic data type_ is a type formed using these two methods.

A user-defined type is created by a `type` statement that lists one or more variants. Each variant has a capitalized name and (optionally) fields, each with a type and optionally a name. A _field_ in Gleam is similar to an _instance attribute_ in Python. The name of a variant is also a constructor: a function that takes the fields as arguments and returns a value of the type. Each value of a user-defined type is called a record.

For example, let’s say a user of a system needs either an email address or a phone number (or both). The `User` type below describes a user with a name, an email address, and a phone number. The [`Option` type](https://hexdocs.pm/gleam_stdlib/gleam/option.html) from the standard library is a sum type with two variants: `Some(value)` when there is a value and `None` when there is not.

```gleam
import gleam/option.{type Option}

pub type User {
  User(name: String, email: Option(String), phone: Option(Int))
}
```

> Editor’s note. The two `User` declarations are alternatives. Use the first by itself when trying `User("Oski", None, None)`, and import the `None` constructor from `gleam/option`. For `contact_example`, use the second declaration with `Contact` and put `import gleam/int` at the top of the module.

However, this type doesn’t enforce the constraint that a user should have either an email address or phone number (or both). The expression `User("Oski", None, None)` creates a user with neither.

Using both product and sum types together makes a user with no email or phone a type checking violation: an error that is caught before the program runs. Below, `Contact` is a sum type with three variants, and each variant is a product of its fields. A `User` combines a name and a `Contact`, and every `Contact` includes an email address, a phone number, or both.

```gleam
pub type Contact {
  EmailOnly(email: String)
  PhoneOnly(phone: Int)
  Both(email: String, phone: Int)
}

pub type User {
  User(name: String, contact: Contact)
}
```

The fields of a type with only one variant can be accessed using dot expressions. For example, `user.contact` is the `Contact` of a `User` named `user`. A case pattern gives local names to the fields (similar to Python _attributes_) of each variant. In the `contact` function below, the alternative pattern `EmailOnly(e) | Both(e, _)` gives the name `e` to the email address of either an `EmailOnly` or a `Both` contact.

> Editor’s note. A dot expression also works for a field shared by every variant when its name, position, and type are the same. When the compiler can determine the variant, for example after a `case` match, its variant-specific fields are accessible as well. [Gleam Record accessors](https://tour.gleam.run/data-types/record-accessors/)

```gleam
import gleam/int

/// Return a link that can be used to contact a user.
pub fn contact(user: User) -> String {
  case user.contact {
    EmailOnly(e) | Both(e, _) -> "mailto:" <> e
    PhoneOnly(n) -> "tel:" <> int.to_string(n)
  }
}

pub fn contact_example() {
  let oski = User("Oski", EmailOnly("oski@berkeley.edu"))
  assert contact(oski) == "mailto:oski@berkeley.edu"
}
```

**对应的完整中文译文**

## 代数数据类型

**积类型**把其他类型的值组合起来。例如，元组类型 `#(Int, Int)` 的每个值都包含两个整数。**和类型**从若干备选项中选取其一。例如，`Result` 的值可以是 `Ok`，也可以是 `Error`。用这两种方式构成的类型称为**代数数据类型**。

用 `type` 声明自定义类型时，可以列出一个或多个变体。变体名以大写字母开头，也可以带若干有类型的字段，字段名可选。Gleam 的字段类似于 Python 的实例属性。变体名同时也是构造器，接收字段值作为实参，返回该类型的一个值。自定义类型的这种值称为记录。

假设系统中的用户需要提供电子邮件地址、电话号码，或同时提供两者。下面的 `User` 有姓名、电子邮件地址和电话号码。标准库中的 [Option](https://hexdocs.pm/gleam_stdlib/gleam/option.html) 有两个变体：`Some(value)` 表示有值，`None` 表示没有值。

```gleam
import gleam/option.{type Option}

pub type User {
  User(name: String, email: Option(String), phone: Option(Int))
}
```

> 编者注：上下两种 `User` 声明应分别使用。试写 `User("Oski", None, None)` 时使用第一种声明，并从 `gleam/option` 导入 `None` 构造器。使用 `contact_example` 时采用带 `Contact` 的第二种声明，并将 `import gleam/int` 放在模块顶部。

这种类型无法约束用户必须提供至少一种联系方式。`User("Oski", None, None)` 会构造出一个两者都没有的用户。

把积类型与和类型结合起来，就能在程序运行前发现这种缺少联系方式的值。下例的 `Contact` 是一个有三个变体的和类型，每个变体由其字段组成一个积。`User` 由姓名和 `Contact` 组成，而每种 `Contact` 都携带电子邮件地址、电话号码，或同时携带两者。

```gleam
pub type Contact {
  EmailOnly(email: String)
  PhoneOnly(phone: Int)
  Both(email: String, phone: Int)
}

pub type User {
  User(name: String, contact: Contact)
}
```

只有一个变体的类型可以用点表达式访问字段。例如，`user.contact` 是名为 `user` 的 `User` 的 `Contact`。在 `case` 模式中可以给每种变体的字段绑定局部名称，这些字段类似 Python 的属性。下例的备选模式 `EmailOnly(e) | Both(e, _)` 会把 `EmailOnly` 或 `Both` 的电子邮件地址绑定到 `e`。

> 编者注：如果所有变体都有一个名称、位置和类型均相同的字段，该字段也可以通过点表达式访问。编译器能够确定具体变体时，例如通过 `case` 匹配后，也可以访问该变体特有的字段。 [Gleam Record accessors](https://tour.gleam.run/data-types/record-accessors/)

```gleam
import gleam/int

/// Return a link that can be used to contact a user.
pub fn contact(user: User) -> String {
  case user.contact {
    EmailOnly(e) | Both(e, _) -> "mailto:" <> e
    PhoneOnly(n) -> "tel:" <> int.to_string(n)
  }
}

pub fn contact_example() {
  let oski = User("Oski", EmailOnly("oski@berkeley.edu"))
  assert contact(oski) == "mailto:oski@berkeley.edu"
}
```

## Result 与基于值的错误处理

附录第五节。 [英文页面](http://localhost:5177/en/appendices/gleam#addition-value-errors) · [中文页面](http://localhost:5177/appendices/gleam#addition-value-errors)

编辑差异与理由：保留库签名、Ok/Error、value_or 和 first_two；标明所需导入与管道参数位置。 [来源](https://composingprograms.com/3ed/functional-programming/#results)

代码块：3（gleam、gleam、gleam），随正文列出。

**实际采用的英文正文**

## Result and Value-Based Error Handling

The built-in `Result` type has two variants: `Ok` and `Error`. It is used to represent the result of a process that might produce a value (the `Ok` variant) or might fail to produce a value (the `Error` variant). The `Ok` and `Error` variants each have a field: the value that resulted, or a value representing the error that occurred. If there is no data associated with the error, then its field has type `Nil`.

Many standard library functions return a result. For example, the [`list.first`](https://hexdocs.pm/gleam_stdlib/gleam/list.html#first) function returns the first item in a list, but since the list may be empty, it returns a `Result`.

```gleam
pub fn first(list: List(a)) -> Result(a, Nil)
```

A case expression can pattern match the two variants of this `Result`, determining what to do if there is a first element and if there is not.

```gleam
/// Return the value in result if there is one, or else default.
fn value_or(result: Result(Int, Nil), default: Int) -> Int {
  case result {
    Ok(value) -> value
    Error(Nil) -> default
  }
}
```

`first_two` uses `value_or` to supply the default for each of the first two items, which are the first item of `s` and the first item after dropping one item from `s`.

```gleam
fn first_two(s: List(Int), default: Int) -> Int {
  let a = s |> list.first |> value_or(default)
  let b = s |> list.drop(1) |> list.first |> value_or(default)
  a + b
}
```

The standard library function [`result.unwrap`](https://hexdocs.pm/gleam_stdlib/gleam/result.html#unwrap) behaves just like `value_or`, but it works for any `Result`.

Returning `Result` values for every function that may not succeed is how Gleam implements a general programming approach called value-based error handling, which is also standard practice in Go, Rust, and many other languages. It contrasts with exception-based error handling in Python, which allows operations that may fail, such as `s[0]` (since `s` could be empty), and does not require error handling.

> Editor’s note. The first code block shows the library function’s signature. To use `first_two`, import `gleam/list` and include `value_or` in the same module. The pipeline passes the result on its left as the first argument of the next function. The Classic Edition discusses [exception objects](/en/3/3#section-3-3-1).

**对应的完整中文译文**

<span id="result-与值式错误处理"></span>

## Result 与基于值的错误处理

Gleam 内置的 `Result` 有两个变体：`Ok` 表示计算得到一个值，`Error` 表示计算失败。这两个变体都带一个字段，分别保存计算结果和表示错误的值。如果错误没有附带数据，该字段的类型就是 `Nil`。

许多标准库函数返回 `Result`。例如，[list.first](https://hexdocs.pm/gleam_stdlib/gleam/list.html#first) 取列表中的第一项。由于列表可能为空，它返回的是一个 `Result`。

```gleam
pub fn first(list: List(a)) -> Result(a, Nil)
```

用 `case` 对这个 `Result` 的两个变体做模式匹配，就能决定有第一项时和没有第一项时分别怎么做。

```gleam
/// Return the value in result if there is one, or else default.
fn value_or(result: Result(Int, Nil), default: Int) -> Int {
  case result {
    Ok(value) -> value
    Error(Nil) -> default
  }
}
```

`first_two` 用 `value_or` 为前两项分别提供默认值。第一项直接取自 `s`，第二项从去掉一项之后的 `s` 中取第一项。

```gleam
fn first_two(s: List(Int), default: Int) -> Int {
  let a = s |> list.first |> value_or(default)
  let b = s |> list.drop(1) |> list.first |> value_or(default)
  a + b
}
```

标准库的 [result.unwrap](https://hexdocs.pm/gleam_stdlib/gleam/result.html#unwrap) 也能提取成功值或返回默认值，而且可以用于任意 `Result`。

对可能失败的操作返回 `Result`，便可以采用基于值的错误处理。Go、Rust 等语言也常采用这种方式。Python 则支持基于异常的错误处理。例如，对可能为空的列表求值 `s[0]` 时可以引发异常，Python 不要求调用方在写出该表达式时处理失败。

> 编者注：第一段代码展示库函数的签名。使用 `first_two` 时，在同一模块中导入 `gleam/list` 并定义 `value_or`。管道把左侧结果作为下一个函数的第一个实参传入。可参照经典版的[异常对象](/3/3#section-3-3-1)。

## Gleam Functions and Control

附录官方参考资料第一项。 [英文页面](http://localhost:5177/en/appendices/gleam#addition-gleam-functions-reference) · [中文页面](http://localhost:5177/appendices/gleam#addition-gleam-functions-reference)

编辑差异与理由：提供第三版页面及官方导览链接。 [来源](https://composingprograms.com/3ed/gleam-functions-and-control/)

代码块：0，随正文列出。

**实际采用的英文正文**

## Official References

Look up function definitions, parameter annotations, and control flow in the Third Edition’s [Gleam Functions and Control](https://composingprograms.com/3ed/gleam-functions-and-control/) and the [Gleam Language Tour](https://tour.gleam.run/).

**对应的完整中文译文**

## 官方参考资料

第三版的 [Gleam 函数与控制](https://composingprograms.com/3ed/gleam-functions-and-control/)和 [Gleam 官方语言导览](https://tour.gleam.run/)可用于查阅函数定义、参数注解和控制流程。

## Gleam Data Types

附录官方参考资料第二项。 [英文页面](http://localhost:5177/en/appendices/gleam#addition-gleam-data-reference) · [中文页面](http://localhost:5177/appendices/gleam#addition-gleam-data-reference)

编辑差异与理由：提供第三版页面及官方自定义类型链接。 [来源](https://composingprograms.com/3ed/gleam-lists-and-data/)

代码块：0，随正文列出。

**实际采用的英文正文**

For lists, records, and custom types, use the Third Edition’s [Gleam Data Types](https://composingprograms.com/3ed/gleam-lists-and-data/) and the official tour’s [Custom Types](https://tour.gleam.run/data-types/custom-types/).

**对应的完整中文译文**

列表、记录和自定义类型可查阅第三版的 [Gleam 数据类型](https://composingprograms.com/3ed/gleam-lists-and-data/)和官方导览的[自定义类型](https://tour.gleam.run/data-types/custom-types/)。

## Phase 3.1 外部审核修订对照

### type-coercion · zh

**修订前**

将一种类型的值转换为另一种类型的等价值，这个过程称为**类型转换**（type coercion）。在某些情况下，一种原生类型的值可以转换为另一种类型。所有值都可以转换为 `str`。只包含数字的字符串可以转换为 `float`；如果它采用整数写法，也可以转换为 `int`。要进行转换，可以像调用函数一样调用目标类型，并将待转换的值作为参数。

**实际入站**

将一种类型的值转换为另一种类型的等价值，这个过程称为**类型转换**（type coercion）。在某些情况下，一种原生类型的值可以转换为另一种类型。所有值都可以转换为 `str`。符合浮点数格式的字符串可以转换为 `float`，符合整数格式的字符串可以转换为 `int`。要进行转换，可以像调用函数一样调用目标类型，并将待转换的值作为参数。

### type-hints · zh

**修订前**

大多数函数都是为处理特定类型的值而设计的。可以给函数的形式参数（实参所绑定的名称）标注预期类型，也可以在 `->` 后标注返回值的类型。在 Python 中，这些标注称为**类型注解**（type hints）。下例将形式参数 `x` 和返回值都标注为 `int`。

**实际入站**

大多数函数都是为处理特定类型的值而设计的。可以给函数的形式参数（调用函数时绑定到实参值的名称）标注预期类型，也可以在 `->` 后标注返回值的类型。在 Python 中，这些标注称为**类型注解**（type hints）。下例将形式参数 `x` 和返回值都标注为 `int`。

### hog-state-passing · zh

**修订前**

[Hog Two Ways](https://composingprograms.com/3ed/dice-example) 将 Python Hog 游戏中的可变骰子函数改写为显式处理和传递状态的版本。前面的取款示例由闭包在两次调用之间保存余额；显式传递状态的骰子由调用者传入状态，并和掷骰结果一起取回下一状态。

**实际入站**

[Hog Two Ways](https://composingprograms.com/3ed/dice-example) 将 Python Hog 游戏中内部维护可变状态的掷骰函数改写为显式处理和传递状态的版本。前面的取款示例由闭包在两次调用之间保存余额；在显式传递状态的版本中，调用者把状态传给掷骰函数，再从返回值中取出掷骰结果和下一状态。

### growth-experiment · en

**修订前**

**Nested processes.** When an inner computational process is repeated for each step of an outer process, the time required by the entire process is proportional to the product of the number of steps in the outer and inner processes. For example, the function `overlap` below counts the pairs of an item in list `a` and an item in list `b` that are equal.

**实际入站**

**Nested processes.** When an inner computational process is repeated for each step of an outer process, the time required by the entire process is proportional to the product of the number of steps in the outer and inner processes. For example, the function `overlap` below counts the pairs of an item in list `a` and an item in list `b` that are equal.

> Editor’s note. When each outer iteration performs the same number of inner operations and each basic operation can be treated as constant cost, multiply the two iteration counts to determine the total work. This example makes $n^2$ element comparisons.

### growth-experiment · zh

**修订前**

**嵌套过程**。如果外层过程的每一步都要执行一次内层过程，总耗时与两层过程的步数之积成正比。下面的 `overlap` 函数计算相等的元素对数，其中一个元素取自列表 `a`，另一个取自列表 `b`。

**实际入站**

**嵌套过程**。如果外层过程的每一步都要执行一次内层过程，总耗时与两层过程的步数之积成正比。下面的 `overlap` 函数计算相等的元素对数，其中一个元素取自列表 `a`，另一个取自列表 `b`。

> 编者注：当每次外层迭代执行的内层操作次数相同，且每个基本操作的成本可视为常数时，可以用两层的迭代次数之积分析总工作量。本例中的元素比较次数为 $n^2$。

### recursive-generators · en

**修订前**

**Yielding from an iterable.** A `yield from` statement yields all items in an iterable. It is equivalent to iterating over the iterable and yielding each one. The following two implementations of `range_twice` are equivalent.

**实际入站**

**Yielding from an iterable.** A `yield from` statement yields all items in an iterable.

> Editor’s note. In this example, the caller only retrieves the yielded values one at a time. Both implementations of `range_twice` yield the same values in the same order.

### recursive-generators · zh

**修订前**

**从可迭代对象产出元素**。`yield from` 语句产出一个可迭代对象中的所有元素，效果等同于遍历该对象并逐项执行 `yield`。下列两种 `range_twice` 的实现等价。

**实际入站**

**从可迭代对象产出元素**。`yield from` 语句产出一个可迭代对象中的所有元素。

> 编者注：本例只逐项获取产出的值。两种 `range_twice` 写法按相同的顺序产出相同的值。

### recursive-generators · en

**修订前**

The `partitions_gen` function is both shorter and more efficient. Even when all partitions are needed, the generator function is more efficient because it does not copy the contents of shorter lists into longer lists (which is done in `partitions` using the expression `with_m + without_m`). However, the main efficiency advantage arises when only a subset of the partitions are needed. Instead of creating every possible partition, `partitions_gen` only creates the partitions needed.

**实际入站**

The `partitions_gen` function is both shorter and more efficient. Even when all partitions are needed, the generator function is more efficient because it does not copy the contents of shorter lists into longer lists (which is done in `partitions` using the expression `with_m + without_m`). However, the main efficiency advantage arises when only a subset of the partitions are needed. Instead of creating every possible partition, `partitions_gen` only creates the partitions needed.

> Editor’s note. Lazy generation avoids constructing a complete result collection in advance. Actual running time depends on the implementation and how the results are consumed.

### recursive-generators · zh

**修订前**

`partitions_gen` 更短，也更高效。即使需要全部分拆，生成器函数也更高效，因为它不会把短列表的内容复制到长列表中；`partitions` 中的 `with_m + without_m` 则会进行这样的复制。不过，主要的效率优势体现在只需要一部分分拆时：`partitions_gen` 只生成所需的结果。

**实际入站**

`partitions_gen` 更短，也更高效。即使需要全部分拆，生成器函数也更高效，因为它不会把短列表的内容复制到长列表中；`partitions` 中的 `with_m + without_m` 则会进行这样的复制。不过，主要的效率优势体现在只需要一部分分拆时：`partitions_gen` 只生成所需的结果。

> 编者注：惰性生成可以避免预先构造完整的结果集合。实际运行时间仍取决于实现和结果的消费方式。
