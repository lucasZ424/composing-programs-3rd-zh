> 编者注：完全数等于其正真因数之和。原函数 `divisors(1)` 返回 `[1]`，因此实际输出多了一个 `1`。`1` 的正真因数之和为零，最小的完全数是 `6`。后面的矩形示例仍沿用原函数，因为它需要把 `1` 作为候选边长。

```python
def proper_divisors(n):
    return [x for x in range(1, n) if n % x == 0]

[n for n in range(1, 1000) if sum(proper_divisors(n)) == n]
```

```text
[6, 28, 496]
```
