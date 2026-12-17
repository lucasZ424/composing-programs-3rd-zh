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
