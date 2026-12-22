# 仓库指令入口/Repository Instructions

本仓库采用**“根目录通用规范 + 各领域独立 `AGENTS.md`”**两层指令结构，以降低上下文噪音并让各知识领域独立演进。

## 必读执行顺序/Mandatory Reading Order

1. 维护本仓库前，先读取根目录的 [[00 知识仓库维护规则 - Knowledge Repository Guidelines|知识仓库维护规则（Knowledge Repository Guidelines）]]。
2. 进入任意具体知识领域操作前，**先读取该文件夹内的 `AGENTS.md`**，遵守该领域的专属定位、示例语言、引用与格式约定。
3. 完成编辑后，在仓库根目录运行 `python tools/lint_vault.py`，确认 **0 错误**后再交付。

## 根目录建库与目录约定/Root-Level Domains and Directory Layout

- 本仓库**不按智能体身份划分写入权限**，也不再使用 `Codex output/`、`Gemini output/` 等中转输出目录。
- 所有新建的知识领域或实战子库一律直接在仓库根目录建立独立文件夹：
  - **通用学科/技术领域**：使用简洁的英文 PascalCase（如 `CSharp/`、`Unity/`、`SE/`、`Drawio/`、`ArtDirection/`、`Fashion/`、`GameDesign/`、`Operations/`）。
  - **具体项目实战目录**：使用 `<项目名> 实战/`（如 `Crime Expansion 实战/`、`RunAndSteal 实战/`），与通用学科库解耦。
- 每个新领域目录必须包含 `00` 目录页与专属 `AGENTS.md`，并同步登记到下表与 [[00 知识库总览 - Knowledge Library Home|知识库总览]]。
- 全库所有 Obsidian 双链统一从仓库根目录写起，以对应顶层文件夹名开头，禁止使用相对短链或 GitHub `#slug` 页内锚点。

## 领域提示词注册表/Domain Instructions Registry

| 顶层目录 | 类型 | 知识目录入口 | 领域专属指令 |
| --- | --- | --- | --- |
| `CSharp/` | 通用编程 | [[CSharp/00 知识目录 - CSharp Topic Index\|C# 知识目录]] | [[CSharp/AGENTS\|CSharp/AGENTS.md]] |
| `Unity/` | 通用引擎 | [[Unity/00 知识目录 - Unity Topic Index\|Unity 知识目录]] | [[Unity/AGENTS\|Unity/AGENTS.md]] |
| `SE/` | 软件工程 | [[SE/00 知识目录 - Software Engineering Topic Index\|软件工程目录]] | [[SE/AGENTS\|SE/AGENTS.md]] |
| `Drawio/` | 制图建模 | [[Drawio/00 知识目录 - Drawio Diagramming Topic Index\|Draw.io 制图目录]] | [[Drawio/AGENTS\|Drawio/AGENTS.md]] |
| `ArtDirection/` | 美术指导 | [[ArtDirection/00 知识目录 - Art Direction Topic Index\|美术指导目录]] | [[ArtDirection/AGENTS\|ArtDirection/AGENTS.md]] |
| `Fashion/` | 服装基础 | [[Fashion/00 知识目录 - Fashion Topic Index\|服装基础目录]] | [[Fashion/AGENTS\|Fashion/AGENTS.md]] |
| `GameDesign/` | 垂类策划 | [[GameDesign/00 知识目录 - Game Design Topic Index\|游戏设计目录]] | [[GameDesign/AGENTS\|GameDesign/AGENTS.md]] |
| `Operations/` | 运营认知 | [[Operations/00 知识目录 - Operations Topic Index\|运营认知目录]] | [[Operations/AGENTS\|Operations/AGENTS.md]] |
| `Crime Expansion 实战/` | 项目实战 | [[Crime Expansion 实战/00 实战目录 - Crime Expansion Lessons Index\|Crime Expansion 实战目录]] | [[Crime Expansion 实战/AGENTS\|Crime Expansion 实战/AGENTS.md]] |
| `RunAndSteal 实战/` | 项目实战 | [[RunAndSteal 实战/00 实战目录 - RunAndSteal Practical Index\|RunAndSteal 实战目录]] | [[RunAndSteal 实战/AGENTS\|RunAndSteal 实战/AGENTS.md]] |
