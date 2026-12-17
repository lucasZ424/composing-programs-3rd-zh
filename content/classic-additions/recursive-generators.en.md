### Recursive Generators

**Yielding from an iterable.** A `yield from` statement yields all items in an iterable.

> Editor’s note. In this example, the caller only retrieves the yielded values one at a time. Both implementations of `range_twice` yield the same values in the same order.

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

A generator function can call itself. Every call to a generator function returns a generator, and so the result of the recursive call requires processing this generator, most often using a `for` statement.

The [`partitions` function in the Third Edition](https://composingprograms.com/3ed/compound-data#tree-recursive-functions) returns a list of partitions of `n` using parts of up to `m`. It computes all partitions eagerly. The version below computes the same partitions lazily.

> Editor’s note. The Classic [partition example](/en/1/7#section-1-7-5) counts partitions. This example enumerates them and uses the `Link` class from [the linked list class subsection](/en/2/9#section-2-9-1), where the empty tuple represents the end of a linked list.

```python
>>> def partitions_gen(n: int, m: int):
        """Yield partitions of n using parts of up to m.
        Each partition is represented as a linked list.
        """
        if n == 0:
            yield () # the empty partition
        elif n > 0 and m > 0:
            for p in partitions_gen(n-m, m):
                yield Link(m, p)
            yield from partitions_gen(n, m-1)
```

The `partitions_gen` function is both shorter and more efficient. Even when all partitions are needed, the generator function is more efficient because it does not copy the contents of shorter lists into longer lists (which is done in `partitions` using the expression `with_m + without_m`). However, the main efficiency advantage arises when only a subset of the partitions are needed. Instead of creating every possible partition, `partitions_gen` only creates the partitions needed.

> Editor’s note. Lazy generation avoids constructing a complete result collection in advance. Actual running time depends on the implementation and how the results are consumed.

> Editor’s example. Consume the first partition without building a list of all partitions.

```python
>>> partitions = partitions_gen(6, 4)
>>> p = next(partitions)
>>> p.first, p.rest.first
(4, 2)
```
