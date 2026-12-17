### Type Hints

Most functions are designed to be called on values of a particular type. A function can be annotated with the intended types of its formal parameters (the names of its arguments), as well as its return value following a `->` symbol. These annotations are called _type hints_ in Python. In the example below, the formal parameter `x` and the return value are annotated as `int` values.

```python
>>> def square(x: int) -> int:
        return x * x
>>> square(5)
25
```

Type hints are not restrictions on what the function can take and return, but instead documentation of the function’s intended use. This `square` function could take and return `float` values, despite the type hints, and it would return successfully.

```python
>>> square(1.4142)
1.9999616399999998
```

The `square` function could also be called on `str` arguments, such as `square('three')`, which would cause a `TypeError`, but not because of the type hints. Instead, the call to `square` would be allowed, then an error would occur when the Python interpreter attempted to evaluate `x * x` with `x` bound to a `str` value.

**Union types.** A function that can take either a `str` or a `float` can be annotated with the union type `str | float`. This `double` function doubles a number, converting a `str` argument to a `float` and back.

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
