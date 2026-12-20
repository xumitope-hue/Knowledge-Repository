# Draw.io 制图领域维护指令/Draw.io Domain Instructions

维护 `Drawio/` 目录前，先确认已读取根目录 [[00 知识仓库维护规则 - Knowledge Repository Guidelines|知识仓库维护规则]]。

## 领域定位与内容边界/Scope and Boundaries

- **工具基线**：面向零基础初学者，以 **Draw.io Desktop（英文界面）** 为唯一操作标准；每篇专题须交代选图动机、核心图形与连线语义、完整桌面端手把手步骤、面向程序/游戏开发的实例与新手常见误区。
- **双格式示例图约定**：本目录 `examples/` 为每篇主线专题配有一对示例文件：
  - `.drawio`：Draw.io Desktop 原生可编辑工程文件；
  - `.drawio.svg`：内嵌完整图表数据的矢量图，既可在 Obsidian 中用 `![[Drawio/examples/...]]` 直接预览，也能在 Draw.io 中再次打开编辑。
  - 新增图表专题时须同步补齐成对的 `.drawio` 与 `.drawio.svg` 示例。
- **无裸链规范**：正文消化 diagrams.net 手册与 OMG UML 规范后不保留外部 URL。

## 目录组织与编号/Directory and Numbering

- 入口目录：[[Drawio/00 知识目录 - Drawio Diagramming Topic Index|Draw.io 制图目录]]（含按表达需求选图与按图形连线反查双表）。
- 主线专题从 `01` 连续编号；Frontmatter 统一标记 `domain: Drawio`。

## 跨领域联动/Cross-Domain Links

- UML 建模语义、多重性、架构风格与设计原则联动 [[SE/00 知识目录 - Software Engineering Topic Index|SE 软件工程]]（`SE` 讲理论语义，`Drawio` 讲画图落地）。
- 面向对象类结构、状态机与回合脚本流程实例联动 [[CSharp/00 知识目录 - CSharp Topic Index|CSharp]] 与 [[Unity/00 知识目录 - Unity Topic Index|Unity]]。
