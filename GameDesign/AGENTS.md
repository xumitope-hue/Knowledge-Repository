# 游戏设计垂类领域维护指令/Game Design Domain Instructions

维护 `GameDesign/` 目录前，先确认已读取根目录 [[00 知识仓库维护规则 - Knowledge Repository Guidelines|知识仓库维护规则]]。本文件完整承接游戏设计垂类知识库的架构、元数据、案例实证与评测留链专属规范。

## 垂类七层解耦架构/Seven-Layer Decoupled Architecture

本目录专注深挖特定单机游戏品类与正交设计组合（2D 俯视角、简单美术风格、策略与战棋、模拟经营、搜索/对抗阻力/撤退、科幻题材与双循环），不重复编写泛游戏设计教材：

- `01 游戏设计基类 - Game Design Fundamentals/`：**受保护空占位目录**，未经用户明确指示严禁生成内容（供后续迁入《Game Design Workshop》等通用基类）。
- `02 玩法引擎 - Gameplay Engines/`：L1-玩法引擎理论专题（策略与战棋、模拟经营、搜索对抗阻力与撤退、多引擎融合与双循环）。
- `03 表达与承载 - Presentation and Affordance/`：L1-表达与承载理论专题（2D 俯视角、简单美术风格）。
- `04 题材与包装 - Theme and Framing/`：L1-题材与包装理论专题（科幻）。
- `05 游戏档案库 - Game Archive/`：**原子化单游戏数据层**（一游一档、扁平无序号、标准 YAML + 原生 `Games.base` 视图聚合）。
- `06 横向专题精析 - Comparative Case Studies/`：多游戏横向对比与时代演进专题，通过双链引用 `05 游戏档案库/Games/` 原子档案。
- `07 设计圣经与反模式 - Design Bible and Anti-Patterns/`：跨时代第一性原理与高频反模式（标题与文件名避免写死法则总数，方便持续演进）。

## 原子游戏档案命名与 YAML 规范/Atomic Game Archive Schema

所有单游戏档案放在 `05 游戏档案库 - Game Archive/Games/` 下，不按品类建子目录、不编序号：

- **命名规范**：有中文译名时使用 `中文名 - English Name.md`；无中文译名时直接使用 `English Name.md`（避免 `X - X.md` 重复）；禁止英文半区重复附带中文，禁止以 `.` 开头或 `..md` 结尾。
- **必填 11 个 YAML Frontmatter 字段**：
  - `title_cn`、`title_en`、`year`（整数）
  - `list_source`（数组）、`list_awards`（数组）
  - `L1_玩法引擎`（规范 L2 标签数组）、`L1_表达与承载`（数组）、`L1_题材与包装`（数组）
  - `dev_cost_tier`：`微型独立（1-2人）` / `小型独立（3-10人）` / `中型独立（10-30人）` / `AA级（30人+）`
  - `focus_tier`：`核心垂类` / `跨界参考`
  - `analysis_status`：`已精析` / `待深挖` / `基础建档`
- **动态视图优先**：优先使用原生 [[GameDesign/05 游戏档案库 - Game Archive/Games.base|Games.base]] 进行筛选、分组与统计；如需同步更新静态总目录与视图统计数字，务必保持与 `Games/` 实际文件完全一致。

## 案例分析与中外评测留链例外/Case Analysis and Verified Review Links Exception

- **评论内容大于评分**：优先选取高话题度、引发媒体深度剖析或鲜明设计争议的标志性单机作品。每篇精析贯通四层追问：① 时代语境与真实评论焦点；② 核心机制拆解；③ 跨时代保质期检验；④ 可迁移的第一性原理与反模式。
- **中外评测媒体并重（用户明确要求）**：在 `GameDesign/` 内进行任何游戏案例精析时，必须同时覆盖：
  - **英文深度媒体**：Rock Paper Shotgun、PC Gamer、Eurogamer、GMTK、GDC/Game Developer、Turn Based Lovers、Rogueliker 等；
  - **中文深度媒体及玩家社区**：机核 GCORES、游研社、触乐、indienova、篝火营地/游民深度评、**小黑盒 Heybox**、知乎与 Steam 中文高赞长评。
- **尾部观点站台汇总与留链（本领域专属例外）**：每个已精析单游戏档案尾部必须附带精简的「媒体与玩家评测观点站台与溯源/Critic & Community Consensus and Links」板块——先统计“核心观点 + 站台家数与来源明细”，再以规范 Markdown 链接 `[来源名 - 评测主题](真实直达链接)` **保留真实可验证的原始评测链接**，严禁编造虚假 URL。

## 跨领域联动/Cross-Domain Links

- 2D 俯视可读性、极简美术、科幻叙事界面与视听反馈（Juice）双向联动 [[ArtDirection/00 知识目录 - Art Direction Topic Index|ArtDirection]]。
- 项目实战案例参考联动 [[RunAndSteal 实战/00 实战目录 - RunAndSteal Practical Index|RunAndSteal 实战]]。
