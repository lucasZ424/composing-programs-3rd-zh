### 类型注解

大多数函数都是为处理特定类型的值而设计的。可以给函数的形式参数（调用函数时绑定到实参值的名称）标注预期类型，也可以在 `->` 后标注返回值的类型。在 Python 中，这些标注称为**类型注解**（type hints）。下例将形式参数 `x` 和返回值都标注为 `int`。

```python
>>> def square(x: int) -> int:
        return x * x
>>> square(5)
25
```

类型注解用来说明函数的预期用法。Python 默认不会在运行时用注解限制传入值或返回值的类型。尽管写了 `int`，这个 `square` 函数仍能接受 `float`，并正常返回一个 `float`。

```python
>>> square(1.4142)
1.9999616399999998
```

也可以传入 `str`，例如调用 `square('three')`。调用本身会进入函数体，随后才引发 `TypeError`：此时 `x` 绑定的是字符串，解释器无法对两个字符串做 `x * x`。

**联合类型**。如果函数既可接受 `str`，也可接受 `float`，就可以用联合类型 `str | float` 标注。下面的 `double` 函数把数值加倍；如果实参是 `str`，就先将其转换为 `float`，计算后再转换回 `str`。

```python
>>> def double(x: str | float) -> str | float:
        if isinstance(x, str):
            return str(2 * float(x))
        else:
            return 2 * x
>>> double('3')
'6.0'
>>> double(3.5)
7.0
```
