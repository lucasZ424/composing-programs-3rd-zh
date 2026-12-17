### Type Coercion

The process of converting a value of one type to an equivalent value of another type is called _type coercion_. A value of one native type can in some circumstances be converted to another. All values can be converted to a `str`. A string containing only a number can be converted to an `int` (if there is no decimal component) or `float`. Call a type on a value to perform the conversion.

```python
>>> str(12)
'12'
>>> float('34.56')
34.56
>>> int(78.0)
78
>>> int('9')
9
```

> Editor’s note. Mixed arithmetic can convert numbers implicitly, as when adding an `int` and a `float`. Calling `int` explicitly on a string requires an integer representation: `int('34.56')` raises `ValueError`. Converting an existing `float` with `int` discards its fractional part toward zero.
