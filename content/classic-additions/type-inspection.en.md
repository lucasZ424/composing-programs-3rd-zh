### Type Inspection

The built-in function `isinstance` takes a value and a class. It returns true if the value is an instance of the class. For example, `show` rounds `float` values before printing them, but prints all other values as they are.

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
