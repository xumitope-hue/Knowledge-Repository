# 独立游戏全栈知识库总览/Knowledge Library Home

本仓库是面向独立游戏开发者的**全栈自学与实战知识库**，覆盖从**编程与软件工程、制图建模、美术指导与穿搭视觉、垂类游戏设计**到**项目实战落地**的完整能力拼图。

> [!tip] 快捷入口与动态看板/Quick Entry and Native Bases
> - **全库笔记动态看板（Obsidian Bases）**：[[00 全库知识看板 - Vault Dashboard.base|打开全库知识看板（Vault Dashboard）]]
> - **391 款单机游戏动态数据库（Obsidian Bases）**：[[GameDesign/05 游戏档案库 - Game Archive/Games.base|打开游戏档案数据库（Games.base）]]
> - **全库通用维护规则**：[[00 知识仓库维护规则 - Knowledge Repository Guidelines|知识仓库维护规则]] · **指令路由入口**：[[AGENTS|AGENTS.md]]

## 跨学科知识地图/Cross-Domain Knowledge Map

```mermaid
flowchart LR
    GD["GameDesign<br/>玩法引擎 · 表达承载 · 科幻包装"]
    OP["Operations<br/>增长指标 · 小游戏与短剧出海商业化"]
    AD["ArtDirection<br/>视觉文法 · 科幻工业 · UI与手感"]
    FA["Fashion<br/>现实衣物结构 · 版型 · 面料工艺"]
    SE["SE<br/>软件工程 · UML · 架构与模式"]
    DR["Drawio<br/>流程图 · UML图 · 架构图实操"]
    CS["CSharp<br/>纯 C# 语法 · 集合 · 算法与事件"]
    UN["Unity<br/>Unity 2021.3 · 2D 瓦片 · 输入与交付"]
    CE["Crime Expansion 实战<br/>Unity + C# 棋盘回合项目课"]
    RS["RunAndSteal 实战<br/>角色/地图视觉落地与 30 天计划"]

    FA <--> AD
    GD <--> AD
    AD --> UN
    SE <--> DR
    SE <--> CS
    DR --> CS
    CS <--> UN
    CS --> CE
    UN --> CE
    GD --> RS
    GD <--> OP
    AD --> RS
```

## 一、程序与工程基础/Programming and Software Engineering

| 领域 | 定位 | 知识目录 | 领域规则 |
| --- | --- | --- | --- |
| **`CSharp/`** | 纯 C# 零基础自学（22 篇主线 + 2 篇杂谈） | [[CSharp/00 知识目录 - CSharp Topic Index\|C# 知识目录]] | [[CSharp/AGENTS\|CSharp/AGENTS.md]] |
| **`Unity/`** | Unity 2021.3 2D/Tilemap/输入/UI/测试与交付（34 篇主线 + 1 篇杂谈） | [[Unity/00 知识目录 - Unity Topic Index\|Unity 知识目录]] | [[Unity/AGENTS\|Unity/AGENTS.md]] |
| **`SE/`** | 软件工程全流程：OOP、需求、UML、架构、模式、测试与协作（21 篇） | [[SE/00 知识目录 - Software Engineering Topic Index\|软件工程目录]] | [[SE/AGENTS\|SE/AGENTS.md]] |
| **`Drawio/`** | Draw.io Desktop 程序设计制图 + 10 套双格式示例图（10 篇） | [[Drawio/00 知识目录 - Drawio Diagramming Topic Index\|Draw.io 制图目录]] | [[Drawio/AGENTS\|Drawio/AGENTS.md]] |

## 二、视觉、美术指导与服装/Visual Direction and Fashion

| 领域 | 定位 | 知识目录 | 领域规则 |
| --- | --- | --- | --- |
| **`ArtDirection/`** | 独立游戏通用视觉文法、角色阶层穿搭、科幻流派、UI 与外包沟通（41 篇） | [[ArtDirection/00 知识目录 - Art Direction Topic Index\|美术指导目录]] | [[ArtDirection/AGENTS\|ArtDirection/AGENTS.md]] |
| **`Fashion/`** | 现实服装结构、廓形松量、面料水洗标、工艺验收与单品拆解（8 篇） | [[Fashion/00 知识目录 - Fashion Topic Index\|服装基础目录]] | [[Fashion/AGENTS\|Fashion/AGENTS.md]] |

## 三、游戏设计垂类深研/Game Design Vertical Library

| 模块 | 定位 | 核心入口 | 领域规则 |
| --- | --- | --- | --- |
| **`GameDesign/`** | 2D 俯视、极简美术、策略战棋、模拟经营、搜抗撤、科幻与双循环深研 | [[GameDesign/00 知识目录 - Game Design Topic Index\|游戏设计总控目录]] | [[GameDesign/AGENTS\|GameDesign/AGENTS.md]] |
| **`05 游戏档案库`** | 391 款单机游戏原子卡片（45 已精析 / 154 核心待深挖 / 192 跨界占位） | [[GameDesign/05 游戏档案库 - Game Archive/Games.base\|Games.base 动态视图]] · [[GameDesign/05 游戏档案库 - Game Archive/01 游戏总目录 - Complete Game Directory\|游戏总目录]] | — |
| **`07 设计圣经`** | 跨时代不过时的第一性原理（17 条）与高频反模式避坑清单（14 条） | [[GameDesign/07 设计圣经与反模式 - Design Bible and Anti-Patterns/01 垂类游戏设计圣经：跨时代不过时的第一性原理 - Timeless Vertical Design Principles\|垂类设计圣经]] · [[GameDesign/07 设计圣经与反模式 - Design Bible and Anti-Patterns/02 垂类高频反模式与三层组合避坑清单 - Vertical Anti-Patterns and Combination Pitfalls\|反模式清单]] | — |

## 四、运营与商业化认知/Operations and Monetization

| 领域 | 定位 | 知识目录 | 领域规则 |
| --- | --- | --- | --- |
| **`Operations/`** | 增长模型、流量/留存/ROI 指标词典、数据诊断、小游戏与短剧出海实战拆解（12 篇） | [[Operations/00 知识目录 - Operations Topic Index\|运营认知知识目录]] | [[Operations/AGENTS\|Operations/AGENTS.md]] |

## 五、具体项目实战/Project Practical Tracks

| 项目目录 | 定位 | 实战目录 | 领域规则 |
| --- | --- | --- | --- |
| **`Crime Expansion 实战/`** | Unity + C# 等距棋盘地图、BFS 拖拽寻路与回合制移动手把手课程 | [[Crime Expansion 实战/00 实战目录 - Crime Expansion Lessons Index\|Crime Expansion 实战目录]] | [[Crime Expansion 实战/AGENTS\|Crime Expansion 实战/AGENTS.md]] |
| **`RunAndSteal 实战/`** | 《RunAndSteal》四大阶级角色、食品/养殖企业关卡视觉与 30 天审美计划 | [[RunAndSteal 实战/00 实战目录 - RunAndSteal Practical Index\|RunAndSteal 实战目录]] | [[RunAndSteal 实战/AGENTS\|RunAndSteal 实战/AGENTS.md]] |
