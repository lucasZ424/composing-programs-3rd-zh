> Editor’s note. A perfect number equals the sum of its positive proper divisors. The original `divisors(1)` returns `[1]`, which explains the extra `1` in the program’s actual output. The sum of the proper divisors of `1` is zero, so the first perfect number is `6`. The rectangle example keeps the original `divisors` function because it uses `1` as a possible side length.

```python
def proper_divisors(n):
    return [x for x in range(1, n) if n % x == 0]

[n for n in range(1, 1000) if sum(proper_divisors(n)) == n]
```

```text
[6, 28, 496]
```
