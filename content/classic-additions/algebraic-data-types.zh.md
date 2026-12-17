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

对于仅包含一个变体的类型，可以使用点表达式访问其具名字段。例如，`user.contact` 是名为 `user` 的 `User` 的 `Contact`。在 `case` 模式中可以给每种变体的字段绑定局部名称，这些字段类似 Python 的属性。下例的备选模式 `EmailOnly(e) | Both(e, _)` 会把 `EmailOnly` 或 `Both` 的电子邮件地址绑定到 `e`。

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
