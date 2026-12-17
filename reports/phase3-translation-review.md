# Phase 3.1 翻译审阅稿

本稿直接引用教材构建使用的中英文 Markdown 片段。代码和图仍在各自的正文位置，图的站内路径以预览站点根目录为基准。

## 1.1.2 安装 Python 3

替换经典版安装步骤。交互式会话及原安装视频入口保留。 [英文页面](http://localhost:5177/en/1/1#addition-python-install) · [中文页面](http://localhost:5177/1/1#addition-python-install)

编辑差异与理由：按 Python 官方现行安装管理器和 macOS 安装文档双语修订，核验命令的解释器路径，省略固定补丁版本和旧版安装界面。 [来源](https://composingprograms.com/3ed/getting-started/#installing-python-3)

代码块：0，随正文列出。

**实际采用的英文正文**

Install a stable release of Python 3 for your operating system.

**Windows.** Install the [Python Install Manager](https://docs.python.org/3/using/windows.html#python-install-manager) from python.org or the Microsoft Store. Open a new terminal and run `python --version` and `python -c "import sys; print(sys.executable)"` to check the version and the executable. If more than one Python is installed, `pymanager list` shows the available runtimes. Compare the executable reported by `python` with `py -3 -c "import sys; print(sys.executable)"`. If `python` uses another installation, use the verified launcher command or the intended executable’s full path. If a command opens the Store or resolves to an unexpected alias, see the [Windows troubleshooting guide](https://docs.python.org/3/using/windows.html#troubleshooting).

**macOS.** Download the [official Python 3 macOS installer](https://www.python.org/downloads/macos/), open the `.pkg` file, and follow the instructions. Run `Install Certificates.command` from the installed Python folder if prompted. Open a new terminal and check `python3 --version` and `python3 -c "import sys; print(sys.executable)"`. If several versions are installed, use the executable path of the installation you intend to use. [Python on macOS](https://docs.python.org/3/using/mac.html)

Julia Oh’s original videos remain available as historical references. Their installer screens may differ from the current ones. [Windows installation](https://www.youtube.com/watch?v=54-wuFsPi0w) · [Mac installation](https://www.youtube.com/watch?v=smHuBHxJdK8)

**对应的完整中文译文**

请为你的操作系统安装稳定版 Python 3。

**Windows**。从 python.org 或 Microsoft Store 安装 [Python 安装管理器](https://docs.python.org/3/using/windows.html#python-install-manager)。打开新的终端，运行 `python --version` 和 `python -c "import sys; print(sys.executable)"`，核对版本及可执行文件路径。如果机器上装有多个 Python，`pymanager list` 会列出可用的解释器。再用 `py -3 -c "import sys; print(sys.executable)"` 比较两个命令指向的路径。如果 `python` 调起了其他安装，请使用已核对的启动命令或目标解释器的完整路径。如果命令打开了商店或命中了意外的别名，请查阅 [Windows 故障排查说明](https://docs.python.org/3/using/windows.html#troubleshooting)。

**macOS**。下载 [官方 Python 3 macOS 安装包](https://www.python.org/downloads/macos/)，打开 `.pkg` 文件并按提示安装。如安装过程有提示，请在安装好的 Python 文件夹中运行 `Install Certificates.command`。打开新的终端，用 `python3 --version` 和 `python3 -c "import sys; print(sys.executable)"` 核对版本及路径。如果装有多个版本，请使用所需解释器的可执行文件路径。[Python 的 macOS 官方文档](https://docs.python.org/3/using/mac.html)

Julia Oh 制作的原教程仍可供参考，其中的安装界面可能与当前版本不同。[Windows 安装](https://www.youtube.com/watch?v=54-wuFsPi0w) · [Mac 安装](https://www.youtube.com/watch?v=smHuBHxJdK8)

## 1.1.3 交互式会话之前

完成 Python 安装后，读者可选择系统终端或编辑器。 [英文页面](http://localhost:5177/en/1/1#addition-vscode) · [中文页面](http://localhost:5177/1/1#addition-vscode)

编辑差异与理由：选译安装和扩展、集成终端与配图。按 VS Code 官方文档补选解释器；课程账户及 Copilot 设置超出范围。 [来源](https://composingprograms.com/3ed/getting-started/#installing-and-configuring-visual-studio-code)

代码块：0，随正文列出。

**实际采用的英文正文**

### Installing and Configuring Visual Studio Code

Editors are applications used to write and edit programs. Install Visual Studio Code using the official installer for your operating system, which is available from the [Visual Studio Code download page](https://code.visualstudio.com/download).

**Windows.** Download and run the user installer for your computer’s architecture.

**Mac.** Download the Universal archive, open it, and drag Visual Studio Code into Applications.

> Editor’s note. VS Code is optional. A system terminal is sufficient for the next subsection.

Add support for Python by clicking the Extensions icon ![Extensions icon](/3ed/img/vscode_extension-6e48208a51b452571a78165ec368c39a.png) in the left sidebar, searching for `python`, and installing the [Python extension](https://marketplace.visualstudio.com/items?itemName=ms-python.python) published by Microsoft.

Open the Command Palette and run **Python: Select Interpreter**, then select the installation you checked in the previous subsection. Open a new integrated terminal from **Terminal → New Terminal**. Run the same version and path checks there. You can start Python in that terminal as shown below. The screenshot illustrates an interactive session; the version banner will depend on your installation. [VS Code Python tutorial](https://code.visualstudio.com/docs/python/python-tutorial)

![A Python interactive session in the VS Code integrated terminal](/3ed/img/vscode_terminal-98f51557563a5065d45757cb3a2f9df1.png)

**对应的完整中文译文**

### 安装和配置 Visual Studio Code

编辑器是用来编写和修改程序的应用。请从 [Visual Studio Code 下载页面](https://code.visualstudio.com/download) 获取适合你的操作系统的官方安装包。

**Windows**。下载与你的计算机架构相符的用户安装程序并运行。

**macOS**。下载通用版压缩包，解压后把 Visual Studio Code 拖入「应用程序」文件夹。

> 编者注：VS Code 是可选工具，下一小节也可以直接在系统终端中操作。

要添加 Python 支持，请点击左侧栏的「扩展」图标 ![“扩展”图标](/3ed/img/vscode_extension-6e48208a51b452571a78165ec368c39a.png)，搜索 `python`，安装由 Microsoft 发布的 [Python 扩展](https://marketplace.visualstudio.com/items?itemName=ms-python.python)。

打开命令面板，运行 **Python: Select Interpreter**，选择上一小节已核对的解释器。再从「终端 → 新建终端」打开集成终端，重复核对版本及可执行文件路径。随后可以按下一小节的步骤直接在该终端启动 Python。下图演示的是一次交互式会话，版本信息取决于你的实际安装。[VS Code Python 官方教程](https://code.visualstudio.com/docs/python/python-tutorial)

![在 VS Code 集成终端中运行的 Python 交互式会话](/3ed/img/vscode_terminal-98f51557563a5065d45757cb3a2f9df1.png)

## 2.1.1 原生数据类型后

沿用上文的 type 例，转向根据类型选择打印方式。 [英文页面](http://localhost:5177/en/2/1#addition-type-inspection) · [中文页面](http://localhost:5177/2/1#addition-type-inspection)

编辑差异与理由：保留 show 的代码、输入和输出。 [来源](https://composingprograms.com/3ed/data/#type-inspection)

代码块：1（python），随正文列出。

**实际采用的英文正文**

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

**对应的完整中文译文**

### 运行时类型检查

内置函数 `isinstance` 接收一个值和一个类。如果该值是这个类的实例，它就返回 `True`。例如，`show` 对 `float` 值先舍入再打印，其他值则直接打印。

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

## 2.1.1 内，运行时类型检查后

辨别运行时检查、显式转换和混合算术。 [英文页面](http://localhost:5177/en/2/1#addition-type-coercion) · [中文页面](http://localhost:5177/2/1#addition-type-coercion)

编辑差异与理由：保留四组转换示例；用短编者注说明整数文本、ValueError 和浮点数向零截断。 [来源](https://composingprograms.com/3ed/data/#type-coercion)

代码块：1（python），随正文列出。

**实际采用的英文正文**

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

**对应的完整中文译文**

### 类型转换

将一种类型的值转换为另一种类型的等价值，这个过程称为**类型转换**（type coercion）。在某些情况下，一种原生类型的值可以转换为另一种类型。所有值都可以转换为 `str`。符合浮点数格式的字符串可以转换为 `float`，符合整数格式的字符串可以转换为 `int`。要进行转换，可以像调用函数一样调用目标类型，并将待转换的值作为参数。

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

> 编者注：混合算术可以隐式转换数值，例如将 `int` 与 `float` 相加。显式调用 `int` 转换字符串时，字符串必须表示整数，因此 `int('34.56')` 会引发 `ValueError`。如果对已有的 `float` 值调用 `int`，则向零截去小数部分。

## 2.1.1 末尾，类型转换后

复用函数定义和形式参数，最后用联合类型承接前面的类型检查。 [英文页面](http://localhost:5177/en/2/1#addition-type-hints) · [中文页面](http://localhost:5177/2/1#addition-type-hints)

编辑差异与理由：保留 square、double 和结果，核对 TypeError 在乘法处发生。类型别名和泛型语法留待后续。 [来源](https://composingprograms.com/3ed/data/#type-hints)

代码块：3（python、python、python），随正文列出。

**实际采用的英文正文**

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

**对应的完整中文译文**

### 类型注解

大多数函数都是为处理特定类型的值而设计的。可以给函数的形式参数（调用函数时绑定到实参值的名称）标注预期类型，也可以在 `->` 后标注返回值的类型。在 Python 中，这些标注称为**类型注解**（type hints）。下例将形式参数 `x` 和返回值都标注为 `int`。

```python
>>> def square(x: int) -> int:
        return x * x
>>> square(5)
25
```

类型注解用来说明函数的预期用法。Python 默认不会在运行时用注解限制传入值或返回值的类型。尽管写了 `int`，这个 `square` 函数仍能接受 `float`，并正常返回一个 `float`。

```python
>>> square(1.4142)
1.9999616399999998
```

也可以传入 `str`，例如调用 `square('three')`。调用本身会进入函数体，随后才引发 `TypeError`：此时 `x` 绑定的是字符串，解释器无法对两个字符串做 `x * x`。

**联合类型**。如果函数既可接受 `str`，也可接受 `float`，就可以用联合类型 `str | float` 标注。下面的 `double` 函数把数值加倍；如果实参是 `str`，就先将其转换为 `float`，计算后再转换回 `str`。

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

## 2.4.4 局部状态后、2.4.5 前

先观察经典版取款闭包。 [英文页面](http://localhost:5177/en/2/4#addition-hog-state-passing) · [中文页面](http://localhost:5177/2/4#addition-hog-state-passing)

编辑差异与理由：只引用官方对照实例，用短句说明由调用方传入和接回状态；不包含项目文件。 [来源](https://composingprograms.com/3ed/examples/#hog-two-ways)

代码块：0，随正文列出。

**实际采用的英文正文**

### Optional Reading: Explicit State

[Hog Two Ways](https://composingprograms.com/3ed/dice-example) replaces the mutable dice functions of a Python Hog game with explicit state handling and state passing. In the preceding withdrawal example, the closure retains the balance between calls. In the explicit-state version of a die, the caller passes a state value and receives the next state along with the roll.

**对应的完整中文译文**

### 选读：显式传递状态

[Hog Two Ways](https://composingprograms.com/3ed/dice-example) 将 Python Hog 游戏中内部维护可变状态的掷骰函数改写为显式处理和传递状态的版本。前面的取款示例由闭包在两次调用之间保存余额；在显式传递状态的版本中，调用者把状态传给掷骰函数，再从返回值中取出掷骰结果和下一状态。

## 2.5.2 定义类后、2.5.3 前

先完成经典版类和实例，读者已见装饰器与类型注解。 [英文页面](http://localhost:5177/en/2/5#addition-data-classes) · [中文页面](http://localhost:5177/2/5#addition-data-classes)

编辑差异与理由：省略已学 class 的前瞻说明；保留 Position、坐标与输出。编者注点明自动初始化、默认可变及注解行为。 [来源](https://composingprograms.com/3ed/compound-data/#data-classes)

代码块：2（python、python），随正文列出。

**实际采用的英文正文**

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

**对应的完整中文译文**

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

## 2.8.5 增长类别后

以经典版 exp、fast_exp 和增长阶为实验前置。 [英文页面](http://localhost:5177/en/2/8#addition-growth-experiment) · [中文页面](http://localhost:5177/2/8#addition-growth-experiment)

编辑差异与理由：保留三条第三版实测曲线和双层循环。节录标准库 repeat，移除绘图依赖，辨明两种 overlap 的重复元素语义。 [来源](https://composingprograms.com/3ed/efficiency/#comparing-efficiency)

代码块：4（python、python、python、text），随正文列出。

**实际采用的英文正文**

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

**对应的完整中文译文**

### 效率实测与增长趋势

> 编者注：这里沿用「[幂运算示例](#section-2-8-4)」中的 `exp`。第三版将连续求平方的方法命名为 `exp_fast`；本章中相应的函数是 `fast_exp`。

标准库中的 `timeit` 函数将一个无参数的函数调用 `number` 次，返回这些调用总共花费的秒数。

```python
from timeit import timeit

timeit(lambda: exp(2, 400), number=1)
```

只测量一次，能说明的问题很有限。这一数值取决于计算机的速度，也取决于计算机当时还在做什么，多次运行会得到不同的时间。更重要的是，单次测量无法说明时间如何随 `n` 变化。

更有参考价值的实验，是测量许多不同 `n` 值所对应的时间，再把结果画成图。第三版使用 `repeat`，它是 `timeit` 的一个变体，会返回一组测量值，每个值都是 `number` 次调用的总时间。最小值通常最少受到计算机上其他任务的影响，把它除以 `number`，可得该轮平均每次调用的时间。

> 编者节录：下面只保留测量一个输入规模的步骤，结果以每次调用的秒数表示。可以换用不同规模反复测量。下文三张曲线均来自第三版原书的实验。

```python
from timeit import repeat

n = 400
seconds = repeat(lambda: exp(2, n), number=100, repeat=15)
min(seconds) / 100
```

将 `n` 从 10 逐步增大到 900，绘制计算 `exp(2, n)` 的时间。图中的点接近一条穿过原点的直线，说明时间大致与 `n` 成正比：`n` 翻倍，时间也大致翻倍。

![第三版实测：exp 随指数增大的运行时间](/3ed/img/exp_time-7e64282a59e2616ac1b5324f53a2ba1b.png)

计算 `exp_fast(2, n)` 所需时间的曲线则呈现另一种形状。`n` 较小时，它上升得较快，随后趋于平缓。两张图的纵轴刻度也不同：在这组测量中，当 `n` 为 900 时，`exp_fast` 比 `exp` 快许多倍。

![第三版实测：连续求平方随指数增大的运行时间](/3ed/img/exp_fast_time-f36bf10bb576985464bfecd7fcc3d1f7.png)

`exp_fast` 所产生的计算过程增长得比 `n` 慢得多，因为递归调用经常把问题规模减半，`exp` 则每次只减 1。曲线出现锯齿，是因为乘法次数还取决于递归中遇到的奇偶情况。每遇到一个奇数指数，就要额外做一次乘法。因此，计算 `exp_fast(b, 512)` 需要 10 次乘法，计算 `exp_fast(b, 511)` 却需要 17 次。

**嵌套过程**。如果外层过程的每一步都要执行一次内层过程，总耗时与两层过程的步数之积成正比。下面的 `overlap` 函数计算相等的元素对数，其中一个元素取自列表 `a`，另一个取自列表 `b`。

> 编者注：当每次外层迭代执行的内层操作次数相同，且每个基本操作的成本可视为常数时，可以用两层的迭代次数之积分析总工作量。本例中的元素比较次数为 $n^2$。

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

> 编者注：这里会把每一对相等的元素都计入结果。前文用 `item in b` 的版本对 `a` 中每个元素至多计数一次，因此 `b` 中有重复值时，两者可能得到不同的结果。

如果 `a` 和 `b` 的长度都是 `n`，那么对 `a` 中的每个元素，都要执行一次内层 `for` 循环，共执行 `n` 次；每次又要比较 `n` 对元素。因此，表达式 `item == other` 一共求值 $n \cdot n = n^2$ 次。对两个长度均为 `n` 的列表调用 `overlap`，绘制运行时间后，可以看到时间随 `n` 增长得比线性快，曲线向上弯曲。

![第三版实测：两个等长列表的嵌套比较时间](/3ed/img/overlap_time-a6907a36d85c099822cd1d49d30d0cf8.png)

> 编者注：曲线反映的是一台机器在一段输入范围内的实测时间。运算次数可以解释趋势，增长阶的上下界仍按「[增长阶](#section-2-8-3)」中的方法确定。

## 4.2.3 内置迭代器末尾

已有原文示例占位，读者可接着阅读 for 语句。 [英文页面](http://localhost:5177/en/4/2#addition-iterators-todo) · [中文页面](http://localhost:5177/4/2#addition-iterators-todo)

编辑差异与理由：保留两版占位。这里只添加同义编者注。 [来源](https://www.composingprograms.com/pages/42-implicit-sequences.html#built-in-iterators)

代码块：0，随正文列出。

**实际采用的英文正文**

> Editor’s note. This placeholder appears in the original English Classic Edition.

**对应的完整中文译文**

> 编者注：此处是经典英文原版已有的占位。

## 4.2.7 后、4.2.8 前

复用 yield 和经典 Link，衔接经典版分割计数。 [英文页面](http://localhost:5177/en/4/2#addition-recursive-generators) · [中文页面](http://localhost:5177/4/2#addition-recursive-generators)

编辑差异与理由：保留 yield from 等价写法和 partitions_gen。加一句经典版 Link 对接和一个只取首解的可执行例；省略源书的大输入计时。 [来源](https://composingprograms.com/3ed/lazy-evaluation/#recursive-generators)

代码块：3（python、python、python），随正文列出。

**实际采用的英文正文**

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

**对应的完整中文译文**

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

## 4.2.9 流末尾

保留原作 Streams 占位，以下仍为经典版 Python 流。 [英文页面](http://localhost:5177/en/4/2#addition-streams-todo) · [中文页面](http://localhost:5177/4/2#addition-streams-todo)

编辑差异与理由：保留两版占位。这里只添加同义编者注。 [来源](https://www.composingprograms.com/pages/42-implicit-sequences.html#streams)

代码块：0，随正文列出。

**实际采用的英文正文**

> Editor’s note. This placeholder appears in the original English Classic Edition.

**对应的完整中文译文**

> 编者注：此处是经典英文原版已有的占位。
