### 递归生成器

**从可迭代对象产出元素**。`yield from` 语句产出一个可迭代对象中的所有元素。

> 编者注：本例只逐项获取产出的值。两种 `range_twice` 写法按相同的顺序产出相同的值。

```python
>>> def range_twice(a, b):
        yield from range(a, b)
        yield from range(a, b)
>>> list(range_twice(2, 6))
[2, 3, 4, 5, 2, 3, 4, 5]
>>> def range_twice(a, b):
        for x in range(a, b):
            yield x
        for x in range(a, b):
            yield x
>>> list(range_twice(2, 6))
[2, 3, 4, 5, 2, 3, 4, 5]
```

生成器函数也可以调用自身。每次调用生成器函数都会返回一个生成器，因此递归调用所得的生成器还要继续消费，通常用 `for` 语句逐项取值。

[第三版的 `partitions` 函数](https://composingprograms.com/3ed/compound-data#tree-recursive-functions)返回由不超过 `m` 的部分组成的 `n` 的分拆列表。它会预先算出所有分拆。下面的版本以惰性方式计算同一组分拆。

> 编者注：经典版「[分割示例](/1/7#section-1-7-5)」计算分拆数。这里枚举各个分拆，使用「[链表类](/2/9#section-2-9-1)」中的 `Link`，用空元组表示链表的末尾。

```python
>>> def partitions_gen(n: int, m: int):
        """产出由不超过 m 的部分组成的 n 的分拆。
        每个分拆用一个链表表示。
        """
        if n == 0:
            yield () # 空分拆
        elif n > 0 and m > 0:
            for p in partitions_gen(n-m, m):
                yield Link(m, p)
            yield from partitions_gen(n, m-1)
```

`partitions_gen` 更短，也更高效。即使需要全部分拆，生成器函数也更高效，因为它不会把短列表的内容复制到长列表中；`partitions` 中的 `with_m + without_m` 则会进行这样的复制。不过，主要的效率优势体现在只需要一部分分拆时：`partitions_gen` 只生成所需的结果。

> 编者注：惰性生成可以避免预先构造完整的结果集合。实际运行时间仍取决于实现和结果的消费方式。

> 编者示例：只取第一个分拆，无需先构造包含全部分拆的列表。

```python
>>> partitions = partitions_gen(6, 4)
>>> p = next(partitions)
>>> p.first, p.rest.first
(4, 2)
```
