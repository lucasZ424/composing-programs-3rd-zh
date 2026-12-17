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
