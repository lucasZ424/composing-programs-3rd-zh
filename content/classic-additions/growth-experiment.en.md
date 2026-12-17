### Measuring Time and Comparing Growth

> Editor’s note. Use `exp` from [the exponentiation example](#section-2-8-4). The Third Edition calls its successive-squaring implementation `exp_fast`; the corresponding function in this chapter is `fast_exp`.

The standard library’s `timeit` function calls a function with no arguments `number` times and returns the total number of seconds those calls took.

```python
from timeit import timeit

timeit(lambda: exp(2, 400), number=1)
```

A single measurement like this one is not very informative. Its value depends on the speed of the computer that ran it and on what else that computer was doing at the time, and running it repeatedly will produce different times. Most importantly, it says nothing about how the time changes as `n` changes.

A more informative experiment measures the time for many different values of `n` and graphs the result. The Third Edition uses `repeat`, a variant of `timeit` that returns a list of separate measurements, each the total time of `number` calls. The minimum is the measurement least affected by other work on the computer. Dividing it by `number` gives the average time per call in that run.

> Editor’s excerpt. The following keeps the timing step for one size and reports seconds per call. Repeat it for the sizes being compared. The three plots below are the Third Edition’s measurements.

```python
from timeit import repeat

n = 400
seconds = repeat(lambda: exp(2, n), number=100, repeat=15)
min(seconds) / 100
```

Graphing the time to compute `exp(2, n)` for values of `n` from 10 to 900 shows that the time grows in proportion to `n`: the points lie close to a straight line through the origin, so doubling `n` roughly doubles the time.

![Third Edition measurements of exp for increasing exponents](/3ed/img/exp_time-7e64282a59e2616ac1b5324f53a2ba1b.png)

The graph of the time to compute `exp_fast(2, n)` has a very different shape. It rises quickly for small values of `n` and then flattens out. The scale of the vertical axis is different as well: for `n` of 900, `exp_fast` is many times faster than `exp` in these measurements.

![Third Edition measurements of successive squaring for increasing exponents](/3ed/img/exp_fast_time-f36bf10bb576985464bfecd7fcc3d1f7.png)

The process evolved by `exp_fast` grows much more slowly than `n` because the recursive call often reduces the problem size by half, rather than by 1. The graph is jagged because the number of multiplications depends on more than just the size of `n`. Each odd exponent along the way involves an extra multiplication, so computing `exp_fast(b, 512)` requires 10 multiplications, while `exp_fast(b, 511)` requires 17.

**Nested processes.** When an inner computational process is repeated for each step of an outer process, the time required by the entire process is proportional to the product of the number of steps in the outer and inner processes. For example, the function `overlap` below counts the pairs of an item in list `a` and an item in list `b` that are equal.

> Editor’s note. When each outer iteration performs the same number of inner operations and each basic operation can be treated as constant cost, multiply the two iteration counts to determine the total work. This example makes $n^2$ element comparisons.

```python
def overlap(a, b):
    count = 0
    for item in a:
        for other in b:
            if item == other:
                count += 1
    return count

overlap([3, 5, 7, 6], [4, 5, 6, 5])
```

```text
3
```

> Editor’s note. This version counts every matching pair. The earlier version with `item in b` counts each item in `a` at most once. Duplicate values in `b` can therefore give different results.

If `a` and `b` both have length `n`, then the inner `for` statement is executed `n` times, once for each item in `a`, and each time it compares `n` pairs of items. So, the expression `item == other` is evaluated $n \cdot n = n^2$ times. Graphing the time to call `overlap` on two lists of length `n` shows that the time grows faster than `n`: the curve bends upward.

![Third Edition measurements of nested comparison on two lists of equal length](/3ed/img/overlap_time-a6907a36d85c099822cd1d49d30d0cf8.png)

> Editor’s note. The plots describe measured time over a range of inputs on one machine. Operation counts explain the trends. The bounds for an order of growth are established as in [the preceding analysis](#section-2-8-3).
