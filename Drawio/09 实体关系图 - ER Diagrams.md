---
domain: Drawio
type: concept
status: done
tags: [制图建模, Drawio]
---

# 实体关系图/ER Diagrams

当程序需要长期保存数据时——无论是关系型数据库（MySQL、SQLite、PostgreSQL），还是游戏里的玩家存档、道具配置表与公会名单——初学者很容易把所有数据塞进一张超级大表里：例如在“玩家表”里建 `item1_name`、`item1_price`、`item2_name`、`item2_price`……很快就会遇到三大麻烦：
1. **容量写死**：玩家拿到第 20 件道具时表里根本没列可放；
2. **数据冗余与不一致**：如果把“生命药水”的价格从 `50` 改成 `80`，要跑去把所有玩家记录里的药水价格逐条改一遍，漏改一条数据就错了；
3. **关系说不清**：一个公会可以有很多玩家，一个玩家能拥有很多种道具，同一种道具也能被很多玩家同时拥有，靠脑子硬记表怎么关联很容易把主键外键连乱。

**实体关系图（Entity-Relationship Diagram，简称 ER 图 / ERD）** 是数据建模的标准工具。它把现实里的持久化数据拆成独立的**实体（Entity，对应一张数据表）**，列出每张表的**属性（Attribute，对应字段列）**、**主键（PK）与外键（FK）**，并用标准符号清楚标出表与表之间的数量对应关系（一对一、一对多、多对多）。

- **何时使用**：设计数据库表结构、规划游戏存档或 JSON/SQLite 数据模型、梳理配置表之间的 ID 关联。
- **何时不用**：如果你关心的是内存里带方法和继承层次的代码对象，用 [[Drawio/07 类图 - Class Diagrams|类图（Class Diagrams）]]（ER 图只画数据字段和表关系，**不画方法**）。

## 核心元素速查表/Core Elements Reference

在 Draw.io 桌面端点击 **`+ More Shapes...`**，勾选 **`Entity Relation`** 并点击 **`Apply`**，左侧就会出现全套 ER 图表模板与连线。

工程实践中最常用的是**乌鸦脚表示法（Crow's Foot Notation）**（比课本里的传统陈氏椭圆菱形图更紧凑、更贴近真实数据库表）：

| 元素中文名 | Draw.io 图形名（Entity Relation 库） | 视觉外观 | 语义与规则 |
| --- | --- | --- | --- |
| **实体（数据表）** | `Table 1` / `Table 2`（带两列或多列的数据表框） | 顶部标题栏写表名，下方按行列出字段 | 一张实体框代表一类持久化对象（对应一张表，如 `players`、`items`、`guilds`）。 |
| **主键（Primary Key, PK）** | 表格左列标 `PK`（通常有横线与普通列隔开） | 位于表顶部，常加粗或带下划线 | 用来**唯一标识**表中每一行记录的字段（如 `player_id`），不能为空且不能重复。 |
| **外键（Foreign Key, FK）** | 表格左列标 `FK` | 指向另一张表主键的关联字段 | 保存另一张表的主键值（如 `players` 表里的 `guild_id` 指向 `guilds.guild_id`），靠它把两张表连起来。 |
| **属性与类型（Attribute）** | 表格行文本 | 如 `username : VARCHAR(50)`、`gold : INT` | 描述实体的具体数据字段及数据类型。 |
| **关系连线（Relationship）** | 带乌鸦脚端点的正交连线（`Orthogonal`） | 实线（标识/强关系）或虚线，两端有竖杠/圆圈/三叉符号 | 精确表达两张表记录之间的最小和最大数量对应（称为**基数 Cardinality**）。 |

## 基数与乌鸦脚连线/Cardinality and Crow's Foot Notation

乌鸦脚符号看似复杂，其实只由 **3 个基础小零件**组合而成：
- **`|`（单竖杠）** = **1**（恰好一个，必填）
- **`o`（小圆圈）** = **0**（允许为零，可选）
- **`<`（三叉乌鸦脚）** = **多（Many）**

靠近某张实体表边缘的两个小符号，合起来读作“**另一张表的 1 条记录，最少对应这边几条、最多对应这边几条**”：

| 端点符号 | 含义 | Draw.io `Style` 端点名（Line Start / Line End） | 读法示例 |
| --- | --- | --- | --- |
| **`\|\|`**（双竖杠） | **恰好 1 个（1..1）** | `ER Mandatory One`（或 `ER One`） | 每条背包格记录必须对应恰好 1 个玩家。 |
| **`o\|`**（圆圈 + 竖杠） | **0 个或 1 个（0..1）** | `ER Zero to One` | 每个玩家可能没加入公会（0），也可能加入了 1 个公会（1）。 |
| **`\|<`**（竖杠 + 乌鸦脚） | **1 个或多个（1..*）** | `ER One to Many` | 一个订单至少包含 1 条订单明细。 |
| **`o<`**（圆圈 + 乌鸦脚） | **0 个或多个（0..*）** | `ER Zero to Many` | 一个公会里可以有 0 名或多名玩家；一个玩家背包里可以有 0 个或多个道具格。 |

### 三种经典表关系怎么画（尤其是多对多！）/1:1, 1:N, and M:N

1. **一对一（One-to-One, `1:1`）**：例如 `players` ↔ `player_settings`（一个玩家恰好对应一套个人设置）。外键可放在其中一张表里并加唯一约束。
2. **一对多（One-to-Many, `1:N`）**：最常见！例如 `guilds`（公会）与 `players`（玩家）：
   - 1 个公会可以有 0 到多名玩家（`players` 端画 **`o<`**）；
   - 1 名玩家最多属于 0 或 1 个公会（`guilds` 端画 **`o|`**）。
   - **外键规律**：一对多关系中，**外键（`FK`）永远放在“多”的那一张表里**（所以在 `players` 里放 `guild_id`）。
3. **多对多（Many-to-Many, `M:N`）**：例如 `players`（玩家）与 `items`（道具定义）：
   - 1 名玩家可以拥有多种道具，同一种道具也可以被很多玩家拥有。
   - **在物理数据库 ER 图中，不能直接靠一条多对多连线建表**，标准解法是引入一张**中间关联表（Junction / Associative Table）**，比如 `inventory_slots`（背包格表）：
     - `players` **`||` ── `o<`** `inventory_slots`（一个玩家有 0 到多个背包格）
     - `items` **`||` ── `o<`** `inventory_slots`（一种道具可出现在 0 到多个背包格里）
   - 中间表正好还能顺带存放这段关系独有的属性，比如 **`quantity`（堆叠数量）** 和 **`acquired_at`（获得时间）**！

## Draw.io 手把手绘制步骤/Step-by-Step in Draw.io Desktop

下面我们在 Draw.io 桌面端画出**玩家背包与道具数据表 ER 图（Player Inventory ER Diagram）**，涵盖 4 张表：`guilds`、`players`、`inventory_slots`、`items`。

1. **开启 Entity Relation 图形库**
   - `File → New...` → `Blank Diagram` → 命名为 `09-er-game-inventory.drawio`。
   - 点击左侧底部 **`+ More Shapes...`** → 勾选 **`Entity Relation`** → 点击 `Apply`。
2. **拖入 4 张表并编辑表名与列**
   - 从 `Entity Relation` 库拖入 4 个带 `PK` 列的表格图形（`Table`），依次命名标题栏为：
     - `guilds`：`PK guild_id (INT)`、`name (VARCHAR)`、`level (INT)`
     - `players`：`PK player_id (INT)`、`FK guild_id (INT, NULL)`、`username (VARCHAR)`、`gold (INT)`
     - `inventory_slots`：`PK slot_id (INT)`、`FK player_id (INT)`、`FK item_id (INT)`、`quantity (INT)`
     - `items`：`PK item_id (INT)`、`name (VARCHAR)`、`category (VARCHAR)`、`base_price (INT)`
   - **增删表格行小技巧**：选中表格内部任意一行，按 `Ctrl + D` 即可在表内快速复制出新的一行字段；按 `Delete` 删除多余行。
3. **拉出正交连线并配置乌鸦脚端点**
   - 把 `guilds`、`players`、`inventory_slots`、`items` 从左到右（或呈田字格）排开。
   - 连接 **`guilds` → `players`**：
     - 选中连线，在右侧 `Format Panel → Style` 中将 Waypoints 设为 `Orthogonal`（实线）。
     - `Line Start`（靠近 `guilds` 一端）设为 **`ER Zero to One`**（`o|`，玩家可暂不加入公会）。
     - `Line End`（靠近 `players` 一端）设为 **`ER Zero to Many`**（`o<`，一个公会可有 0 到多个玩家）。
     - 双击连线输入关系动词 `has members`。
   - 连接 **`players` → `inventory_slots`**：
     - `Line Start`（靠近 `players`）设为 **`ER Mandatory One`**（`||`）。
     - `Line End`（靠近 `inventory_slots`）设为 **`ER Zero to Many`**（`o<`）。
     - 标签输入 `owns`。
   - 连接 **`items` → `inventory_slots`**：
     - `Line Start`（靠近 `items`）设为 **`ER Mandatory One`**（`||`）。
     - `Line End`（靠近 `inventory_slots`）设为 **`ER Zero to Many`**（`o<`）。
     - 标签输入 `stored in`。
4. **对齐排版与导出**
   - 尽量让连线的起点和终点直接对准对应的 `PK` 行和 `FK` 行，一眼就能看出哪两个字段相连。
   - 保存 `.drawio` 并通过 `File → Export as → SVG...`（勾选 `Include a copy of my diagram`）导出 `.drawio.svg`。

## 完整程序设计实例/Complete Programming Example

![[Drawio/examples/09-er-game-inventory.drawio.svg]]

- **可编辑 Draw.io 原文件**：`Drawio/examples/09-er-game-inventory.drawio`
- **可预览与编辑的 SVG 文件**：`Drawio/examples/09-er-game-inventory.drawio.svg`

**读图验收要点**：
- `items` 表只存“道具模板”（如药水名字和基础价格），全服只有一份；改价只需改 `items` 一行。
- `inventory_slots` 作为中间表，把 `players` 和 `items` 的多对多关系拆成两个清晰的一对多，并自然承载了“某玩家有几个该道具（`quantity`）”。

## 新手常见误区/Common Pitfalls

1. **把一对多关系里的外键放到了“一”那张表里**：
   例如想表达“一个公会有很多玩家”，却在 `guilds` 表里放了一个 `player_id` 字段——结果一个公会只能填一个玩家 ID！记住：**外键永远放在“多（乌鸦脚）”那一边**（`players.guild_id`）。
2. **乌鸦脚画反了方向**：
   记住检查法：**乌鸦脚 `o<` 指向谁，谁就是“数量可以有很多个”的那张表**。例如 1 个玩家有多个背包格，所以乌鸦脚必须紧贴 `inventory_slots` 而不是贴在 `players` 上。
3. **直接把多对多留着不拆中间表**：
   在概念草图阶段可以暂时画一条 `players >──< items`，但一旦进入落地设计，必须拆成 `inventory_slots` 中间表，否则写 SQL 或存档结构时根本无从建表，也没地方放 `quantity` 这类关系属性。
4. **在 ER 图里乱画“方法/函数”或临时运行态字段**：
   ER 图只描述**需要持久化存储的数据结构**。像“当前鼠标是否悬停”、“这帧的移动速度临时缓存”这类运行态内存数据，不应该出现在 ER 图的表字段里。
