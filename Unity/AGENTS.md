# Unity 领域维护指令/Unity Domain Instructions

维护 `Unity/` 目录前，先确认已读取根目录 [[00 知识仓库维护规则 - Knowledge Repository Guidelines|知识仓库维护规则]]。

## 领域定位与内容边界/Scope and Boundaries

- **引擎版本基线**：以 **Unity 2021.3 LTS** 为主要参考口径；若涉及扩展包（如新版 Input System）或更高版本差异，须在正文显式标明包名与适用版本。
- **按组件与工作流归类**：只收通用 Unity 编辑器界面、场景、组件、生命周期、2D 渲染与瓦片地图、输入、射线、协程、UI、音效、编辑器自动化、测试与构建等可跨项目复用知识。
- **操作可复现**：所有编辑器操作写清完整菜单路径（中英双语）、Inspector 面板字段、所需组件/包依赖与可观察的运行验收结果。
- **与实战课解耦**：具体练习工程的场景名、资源名、脚本业务代码与逐步课堂演练归入 `<项目名> 实战/`，不混入通用 `Unity/` 条目。
- **权威核对口径**：优先核对对应版本 Unity 官方手册与脚本 API；正文消化后不保留网页链接。

## 目录组织与编号/Directory and Numbering

- 入口目录：[[Unity/00 知识目录 - Unity Topic Index|Unity 知识目录]]（含按 API 与操作定位表）。
- 主线专题按零基础自学顺序从 `01` 连续编号；成熟资产模板与工程随笔使用 `杂谈 NN 中文 - English.md`。
- Frontmatter 统一标记 `domain: Unity`。

## 跨领域联动/Cross-Domain Links

- 纯 C# 语法、集合、迭代器、委托与事件通过双链指向 [[CSharp/00 知识目录 - CSharp Topic Index|CSharp]]。
- 2D 像素/风格化渲染、PPU 统一、URP 2D 灯光、HUD 层级与 Game Juice 联动 [[ArtDirection/00 知识目录 - Art Direction Topic Index|ArtDirection]]。
- 项目脚本落地演练联动 [[Crime Expansion 实战/00 实战目录 - Crime Expansion Lessons Index|Crime Expansion 实战]]。
