### Data Classes

To represent positions as objects, we would like our programming language to have the capacity to introduce a new class, the `Position`, which couples together a latitude and longitude into a _compound_ object that our programs can manipulate as a single conceptual unit, but which also has two coordinates that can be accessed using dot expressions.

We could use a two-element list to represent a position, but then we would have to remember whether the latitude or longitude came first everywhere that we want to access its coordinates.

We can instead create a `Position` type that has attributes called `lat` and `lon` using a `class` statement with a `dataclass` decorator. The `dataclass` decorator simplifies the creation of classes for compound data. The lines indented below the `class` header declare that every `Position` object has two attributes `lat` and `lon` that are intended to be numbers.

```python
>>> from dataclasses import dataclass

>>> @dataclass
    class Position:
        "A geographic position."
        lat: float
        lon: float
```

Once this class statement is executed, new `Position` objects can be created by calling `Position` on a pair of numbers. The coordinates of a position are accessed using dot expressions.

```python
>>> sydney = Position(-33.87, 151.21)
>>> sydney.lat
-33.87
>>> sydney.lon
151.21
>>> sydney
Position(lat=-33.87, lon=151.21)
>>> type(sydney) == Position
True
>>> isinstance(sydney, Position)
True
```

> Editor’s note. Here `@dataclass` generates the `__init__` method that assigns the two fields. The instances are mutable by default, and the field annotations do not enforce the types at runtime.
