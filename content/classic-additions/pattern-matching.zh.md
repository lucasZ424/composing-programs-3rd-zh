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
