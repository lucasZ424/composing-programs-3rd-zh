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
