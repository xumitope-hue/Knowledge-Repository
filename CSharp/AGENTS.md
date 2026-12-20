# C# 领域维护指令/C# Domain Instructions

维护 `CSharp/` 目录前，先确认已读取根目录 [[00 知识仓库维护规则 - Knowledge Repository Guidelines|知识仓库维护规则]]。

## 领域定位与内容边界/Scope and Boundaries

- **只收纯 C# 与 .NET 基础库知识**：语法、类型系统、控制流、方法、面向对象封装、泛型、常用集合（`List`、`Queue`、`Dictionary`、`HashSet`）、迭代器、基础算法（如 BFS）、委托与事件、枚举与状态机、异常处理、文本文件读取等。
- **示例必须是纯 C# 控制台可运行代码**：不依赖 `UnityEngine`，复杂或易混淆处给出完整 `class Program` 与 `Main` 及预期输出；涉及 Unity 引擎 API 的内容归 `Unity/`。
- **权威核对口径**：技术事实与 API 行为优先核对 Microsoft Learn 官方 C# / .NET 文档；消化后正文不保留网页链接。

## 目录组织与编号/Directory and Numbering

- 入口目录：[[CSharp/00 知识目录 - CSharp Topic Index|C# 知识目录]]（含按语法/API 定位表与预留主题）。
- 主线专题按学习依赖顺序从 `01` 连续编号；工程习惯与代码组织类随笔使用 `杂谈 NN 中文 - English.md` 独立编号。
- 新增或重排专题时，同步更新 `00 知识目录` 与方法归属表，并将 Frontmatter 设为 `domain: CSharp`。

## 跨领域联动/Cross-Domain Links

- 面向对象、设计模式、异常处理与重构原则联动 [[SE/00 知识目录 - Software Engineering Topic Index|SE 软件工程]]。
- 类图、流程图与状态机图绘制联动 [[Drawio/00 知识目录 - Drawio Diagramming Topic Index|Draw.io 制图]]。
- Unity 序列化、协程、事件与实战用法联动 [[Unity/00 知识目录 - Unity Topic Index|Unity]] 与 [[Crime Expansion 实战/00 实战目录 - Crime Expansion Lessons Index|Crime Expansion 实战]]。
