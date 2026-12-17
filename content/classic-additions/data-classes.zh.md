### 数据类

为了把地理位置表示成对象，可以定义一个新类 `Position`，把纬度和经度组合成一个**复合**对象。程序可以把这个对象作为一个整体来操作，也可以用点表达式访问其中的两个坐标。

也可以用只有两个元素的列表表示位置，但这样一来，每次访问坐标时都得记住纬度和经度哪一个在前。

另一种做法是给 `class` 语句加上 `dataclass` 装饰器，定义一个带有 `lat` 和 `lon` 属性的 `Position` 类型。`dataclass` 简化了复合数据的类定义。类头部下方缩进的两行声明了每个 `Position` 对象的两个属性 `lat` 和 `lon`，并标明它们预期是数值。

```python
>>> from dataclasses import dataclass

>>> @dataclass
    class Position:
        "一个地理位置。"
        lat: float
        lon: float
```

执行这条类定义语句后，传入两个数调用 `Position`，就可以创建新的位置对象。位置的两个坐标可用点表达式访问。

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

> 编者注：这里的 `@dataclass` 会生成给两个字段赋值的 `__init__` 方法。实例默认可变，字段的类型注解也不会在运行时强制检查。
