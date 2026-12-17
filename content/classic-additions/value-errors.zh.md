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
