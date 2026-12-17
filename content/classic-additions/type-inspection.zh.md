### 运行时类型检查

内置函数 `isinstance` 接收一个值和一个类。如果该值是这个类的实例，它就返回 `True`。例如，`show` 对 `float` 值先舍入再打印，其他值则直接打印。

```python
>>> def show(n):
        if isinstance(n, float):
            print(round(n, 2))
        else:
            print(n)
>>> show(100 / 3)
33.33
>>> show(100 > 5)
True
```
