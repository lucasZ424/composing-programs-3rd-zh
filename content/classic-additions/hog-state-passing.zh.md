### 选读：显式传递状态

[Hog Two Ways](https://composingprograms.com/3ed/dice-example) 将 Python Hog 游戏中内部维护可变状态的掷骰函数改写为显式处理和传递状态的版本。前面的取款示例由闭包在两次调用之间保存余额；在显式传递状态的版本中，调用者把状态传给掷骰函数，再从返回值中取出掷骰结果和下一状态。
