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
