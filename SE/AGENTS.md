# 软件工程领域维护指令/Software Engineering Domain Instructions

维护 `SE/` 目录前，先确认已读取根目录 [[00 知识仓库维护规则 - Knowledge Repository Guidelines|知识仓库维护规则]]。

## 领域定位与内容边界/Scope and Boundaries

- **知识体系基线**：参考 **SE-EDU（Software Engineering for Self-Directed Learners, SEforSDL）**、IEEE SWEBOK 与 OMG UML 2.5.1 规范，面向初学者建立“OOP 建模 → 需求工程 → 设计与 UML/架构/模式 → 编码质量与重构 → 安全与测试 → 协作、流程与工程原则”的完整软件工程视野。
- **代码示例语言约定**：为与 SE-EDU 体系一致并清晰表达面向对象语义，本目录代码示例默认使用简洁、自包含的 **Java** 完整示例（附预期输出），并强调其设计原则可无障碍迁移至 C#、TypeScript、Python 等语言。
- **无裸链规范**：消化官方文档与教材内容后，正文以纯文本注明参考来源，不保留网页 URL。

## 目录组织与编号/Directory and Numbering

- 入口目录：[[SE/00 知识目录 - Software Engineering Topic Index|软件工程知识目录]]（含按工程问题定位与按术语反查双表）。
- 主线专题按开发生命周期与依赖顺序从 `01` 连续编号；Frontmatter 统一标记 `domain: SE`。

## 跨领域联动/Cross-Domain Links

- **UML 建模与架构图实操**：`07 UML 静态结构建模`、`08 UML 动态行为建模`、`09 软件架构` 务必与 [[Drawio/00 知识目录 - Drawio Diagramming Topic Index|Draw.io 制图]] 中的对应图种双向互链（理论规则在 `SE`，工具画法在 `Drawio`）。
- **C# 代码落地对照**：`02-03 OOP`、`10 设计模式`、`13 错误处理` 与 [[CSharp/00 知识目录 - CSharp Topic Index|CSharp]] 互链，帮助读者把工程原则直接映射回 Unity/C# 代码。
