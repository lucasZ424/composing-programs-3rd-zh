# Extended Edition 目录草案

保留经典版四章 29 节。用户已确认清单和原优先级，Phase 3.1 已实施经典 1.1、2.1、2.4、2.5、2.8、4.2 中标记的核心项，Phase 3.2 已完成全部 11 项获批选读。P0 为运行或先修所必需，P1 为推荐补充，P2 为选读。Phase 2 的中英文路由对应及视频恢复已经实施；既有正文编号沿用原版。完整取舍见 [逐项审计](06-knowledge-delta-audit.md) 和 [已审核整合清单](../reports/integration-manifest.json)。

## 第一章：使用函数构建抽象

- [1.1 开始](../docs/classic/1/1.md)
  - **已实施 · 替换 · P0** 1.1.2 Python 安装与解释器选择。来源 第三版 1.1 Installing Python 3，按官方现行安装方式核对。
  - **已实施 · 新增 · P1** 1.1.3 前加入可选 VS Code 配置和终端核验。来源 第三版 1.1 Installing and Configuring Visual Studio Code、Interactive Sessions 配图。
- [1.2 编程要素](../docs/classic/1/2.md)
- [1.3 定义新的函数](../docs/classic/1/3.md)
- [1.4 设计函数](../docs/classic/1/4.md)
- [1.5 控制](../docs/classic/1/5.md)
  - **已实施 · 课程外读 · P2** 1.5.6 后加代码验证与 AI 辅助编程外读。来源 CS 61A Fall 2026 课程修订说明。
- [1.6 高阶函数](../docs/classic/1/6.md)
- [1.7 递归函数](../docs/classic/1/7.md)
  - **已实施 · 章末参考 · P2** 函数参考索引。来源 第三版 Functions Reference。

Phase 2 已在 1.2–1.7 的中英文教学位置恢复 26 个视频入口，各节依次为 4、3、1、2、9、7。

## 第二章：使用数据构建抽象

- [2.1 引言](../docs/classic/2/1.md)
  - **已实施 · 新增 · P1** 2.1.1 后依次补运行时类型检查、类型转换与失败边界、Python 类型注解。来源 第三版 2.1 Working with Types。
- [2.2 数据抽象](../docs/classic/2/2.md)
- [2.3 序列](../docs/classic/2/3.md)
- [2.4 可变数据](../docs/classic/2/4.md)
  - **已实施 · P2** 在 2.4.4 结束后加 Hog Two Ways 选读链接，提示显式状态传递与闭包状态管理的对照。来源 第三版 Examples。
- [2.5 面向对象编程](../docs/classic/2/5.md)
  - **已实施 · 新增 · P1** 2.5.2 后加入数据类字段与自动初始化。来源 第三版 2.3 Data Classes。
- [2.6 实现类和对象](../docs/classic/2/6.md)
- [2.7 对象抽象](../docs/classic/2/7.md)
- [2.8 效率](../docs/classic/2/8.md)
  - **已实施 · 新增 · P1** 2.8.5 后比较线性、对数与二次实测趋势。来源 第三版 2.9 Comparing Efficiency、Orders of Growth。
- [2.9 递归对象](../docs/classic/2/9.md)

## 第三章：计算机程序的解释

- [3.1 引言](../docs/classic/3/1.md)
- [3.2 函数式编程](../docs/classic/3/2.md)
- [3.3 异常](../docs/classic/3/3.md)
- [3.4 组合语言的解释器](../docs/classic/3/4.md)
- [3.5 抽象语言的解释器](../docs/classic/3/5.md)
  - **已实施 · 章末附录 · P2** [Gleam 对照中文版](../docs/appendices/gleam.md) · [英文版](../docs/en/appendices/gleam.md)。按最小函数写法、静态类型、结构模式、代数数据类型和 Result 基于值的错误处理阅读。来源 第三版 3.2 Functions、Control、Data。
  - **已实施 · 附录参考 · P2** 按需查阅 Gleam 函数与控制、Gleam 数据类型的官方参考入口。来源 第三版两篇 Gleam 参考页。
  - **已实施 · 课程外读 · P2** Animator 解释器与渲染模块。来源 CS 61A Fall 2026 Animator 项目页面。

## 第四章：数据处理

- [4.1 引言](../docs/classic/4/1.md)
- [4.2 隐式序列](../docs/classic/4/2.md)
  - **已实施 · P2** 保留两个原作 TODO，各加简短编者注说明英文原版已有占位。
  - **已实施 · 新增 · P1** 4.2.7 后、4.2.8 前补 `yield from` 和按需枚举分拆的递归生成器。来源 第三版 2.8 Generators and Yield Statements、Recursive Generators。
- [4.3 声明式编程](../docs/classic/4/3.md)
- [4.4 逻辑编程](../docs/classic/4/4.md)
- [4.5 合一](../docs/classic/4/5.md)
- [4.6 分布式计算](../docs/classic/4/6.md)
  - **已实施 · 课程外读 · P2** 4.6.2 后附应用设计与模块边界入口。来源 CS 61A Fall 2026 Lecture 33 Applications。
- [4.7 分布式数据处理](../docs/classic/4/7.md)
- [4.8 并行计算](../docs/classic/4/8.md)

经典版 Scheme、异常、解释器及第四章属于主体。Gleam 和课程项目均可独立跳过。
