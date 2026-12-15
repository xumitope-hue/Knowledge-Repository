# 系统架构与模块图/Architecture and Component Diagrams

前面的图都聚焦在局部视角：流程图看单个函数、状态图看单个对象、类图看几个类、ER 图看数据表。但当你的项目长到几十个脚本、多个场景、还有配置文件与存档系统时，最致命的问题往往不是某一行代码写错，而是**架构失控**：
- UI 脚本里直接去改战斗血量、甚至直接读写硬盘存档；
- 战斗逻辑层反过来引用了具体的弹窗界面按钮；
- 改一个小界面，结果把底层寻路算法编挂了——整个项目变成一盘剪不断理还乱的“意大利面条代码”。

**系统架构与模块图（Architecture and Component Diagram）** 就是站在高空俯瞰整个软件的“城市规划图”。它不再纠结单个字段或循环语句，而是把系统切分成清晰的**分层（Layers）与模块（Modules / Components）**，明确标出：
1. **整个系统由哪几大块组成、每块只负责什么职责？**
2. **依赖方向是怎么流的？（谁可以调用谁，谁绝对不能反向依赖谁？）**
3. **数据和外部资源（配置文件、本地存档、服务器接口）从哪里进出？**

- **何时使用**：项目立项搭骨架、划分命名空间（见 [[Gemini output/CSharp/11 命名空间 - Namespaces|命名空间（Namespaces）]]）或文件夹结构、重构解耦、给新人做项目全景导览。
- **何时不用**：如果你要落实单个类的精确字段与继承关系，下钻去画 [[Gemini output/Drawio/07 类图 - Class Diagrams|类图（Class Diagrams）]]；如果你要追踪一次点击的精确调用先后，下钻去画 [[Gemini output/Drawio/06 时序图 - Sequence Diagrams|时序图（Sequence Diagrams）]]。

## 核心元素速查表/Core Elements Reference

架构图没有像 UML 类图那么死板的单一规定，但行业里有一套**大家一看就懂的视觉共识**。在 Draw.io 桌面端主要使用 **`General`**、**`Advanced`**（容器分组）和 **`UML`**（组件图标）三个库：

| 元素中文名 | Draw.io 图形名与所在库 | 视觉外观 | 语义与规则 |
| --- | --- | --- | --- |
| **逻辑分层 / 边界框** | `Container` / 带虚线或浅色背景的大圆角矩形（`General` / `Advanced`） | 浅色填充大框，顶部或左上角标出层级名称 | 把职责同属一层的模块包在一起（如表现层、控制层、核心逻辑层、数据层），视觉上立刻建立“上下级”秩序。 |
| **模块 / 组件框** | `Rounded Rectangle`（`General`）或 `Component`（`UML` 库，右上角带小插槽图标） | 清晰矩形/圆角矩形，写明模块名 + 一句话职责 | 代表一个独立子系统、程序集或核心脚本组（如 `Combat Rules`、`Grid Pathfinder`、`HUD Renderer`）。 |
| **外部系统 / 第三方服务** | 灰色虚线边框矩形或云朵（`General` / `Basic`） | 明显区别于内部模块的灰色系/虚线框 | 表示不受你代码控制的外部依赖（如引擎输入系统、操作系统文件系统、第三方支付/联机服务器）。 |
| **数据存储 / 数据库 / 配置文件** | `Cylinder`（`General` 或 `Flowchart` 库中的圆柱体） | 经典圆柱形罐子图标 | 表示持久化存储（SQLite 数据库、JSON 存档、ScriptableObject 配置表等）。 |
| **依赖箭头（Dependency）** | 实线或虚线单向箭头（`Orthogonal` + `Classic` 或 `Open Arrow`） | 带简短动词标签的单向折线箭头 | 标明**谁调用谁 / 谁依赖谁**（如 `calls`、`reads`、`publishes event`）。尽量使用**单向箭头**，警惕双向依赖！ |
| **图例（Legend）** | 角落的小矩形框（`General`） | 简明列出每种颜色和线型代表什么 | 架构图不像标准流程图那样图形唯一，**附一个 3~4 项的小图例**能让任何人零成本看懂你的配色和线型约定。 |

## 好架构图背后的三条核心设计原则/Three Design Principles Behind Clean Architecture Diagrams

画架构图不仅是在画画，更是在帮你**检查架构设计有没有隐患**：

1. **严格单向依赖（防止循环依赖）**：
   在经典分层架构中，依赖箭头应该**整体朝同一个方向流动**（例如从上往下：表现层 → 控制层 → 核心领域层 → 数据层）。如果你在画图时发现不得不从底层拉一条实线箭头指回顶层 UI，立刻停下来思考——这通常是代码耦合的坏味道！底层需要通知上层刷新画面时，应通过**事件/回调（Event / Observer，图中可用虚线标 `notifies (event)`）**解耦，而不是直接持有 UI 引用。
2. **同一张图保持同一抽象层级**：
   不要在一个大框里一边画着宏观的“数据持久化子系统”，另一边却画了一个具体的工具方法 `Mathf.Clamp()`。顶层架构图只画模块和子系统，细节留给下一级的类图或流程图。
3. **写清“职责一句话”与“线上动词”**：
   光写一个 `Manager` 或 `Helper` 没有任何信息量；在模块名下方用小字补充一句核心职责（如 `Pathfinding & Turn Rules`），在每条箭头上写明交互方式（如 `Submit Command`、`Load / Save JSON`），图的可读性会立刻翻倍。

## Draw.io 手把手绘制步骤/Step-by-Step in Draw.io Desktop

下面我们在 Draw.io 桌面端画一个非常适用于 Unity / C# 游戏项目的**经典四层客户端架构图（Layered Game Client Architecture）**：

1. **准备画布与配色方案**
   - `File → New...` → `Blank Diagram` → 命名为 `10-architecture-layered-game.drawio`。
   - 先定好 4 种极浅的低饱和度背景色（每层一种浅色，避免高饱和度荧光色刺眼）：
     - 表现层（Presentation）：浅蓝
     - 输入控制层（Input & Controller）：浅紫
     - 核心领域逻辑层（Core Domain）：浅绿（强调它是纯 C#、不依赖具体界面的核心）
     - 数据与存储层（Data & Storage）：浅橙/浅灰
2. **从上到下摆放 4 个分层容器框**
   - 从 `General` 拖入 4 个宽约 `680 px`、高约 `100~115 px` 的大圆角矩形（或虚线容器框），垂直排成四层，用 `Format Panel → Arrange` 统一宽度、水平居中并垂直均匀分布。
   - 在每个大框左上角写清层名：
     - `Layer 1: Presentation (UI & Scene Rendering)`
     - `Layer 2: Application / Controller (Input & Flow)`
     - `Layer 3: Core Domain (Pure C# Game Rules)`
     - `Layer 4: Data & Persistence (Config & Save)`
3. **在每层内部放入核心模块框与存储圆柱**
   - Layer 1 内放：`HUD & Menus`（状态栏/按钮）、`Tilemap & Unit Renderer`（地图与角色渲染）。
   - Layer 2 内放：`Input Handler`（鼠标/键盘拾取）、`Turn & Session Controller`（回合调度与协调）。
   - Layer 3 内放：`Board & Grid State`（棋盘与单位数据）、`Pathfinder (BFS)`（寻路算法）、`Combat Rules`（伤害与技能规则）。
   - Layer 4 内放：`Config Loader`（静态配置读取）、`Save Repository`（本地存档读写），并在右侧或底部放两个 `Cylinder` 圆柱体：`Static Config (.asset / JSON)` 与 `Local Save File`。
   - 把四个大层容器按 `Ctrl + Shift + B` 放到底层，确认里面的小模块都清晰浮在上面。
4. **绘制依赖箭头与事件通知虚线**
   - **主依赖流（实线正交箭头 `Orthogonal` + `Classic`）**：
     - `Input Handler` → `Turn & Session Controller`（`Commands`）
     - `Turn & Session Controller` → `Board & Grid State` / `Pathfinder (BFS)` / `Combat Rules`（`Executes rules`）
     - `Turn & Session Controller` → `Config Loader` / `Save Repository`（`Load / Save`）
     - `Config Loader` / `Save Repository` → 两个圆柱存储（`Read / Write`）
   - **表现层刷新流（虚线箭头 `Dashed` + `Open Arrow`）**：
     - 从 `Board & Grid State`（核心层）画一条虚线箭头绕外侧连向 `HUD & Menus` / `Tilemap & Unit Renderer`，标上 `State Changed Events`——明确体现“核心层不直接引用 UI，而是通过事件通知表现层刷新”。
5. **在角落添加图例（Legend）并导出**
   - 在画布左下或右下角放一个简洁小框 `Legend`，标明：实线箭头 = 直接调用/依赖、虚线箭头 = 事件通知（解耦）、圆柱 = 持久化存储。
   - 保存 `.drawio` 并通过 `File → Export as → SVG...`（勾选 `Include a copy of my diagram`）导出 `.drawio.svg`。

## 完整程序设计实例/Complete Programming Example

![[Gemini output/Drawio/examples/10-architecture-layered-game.drawio.svg]]

- **可编辑 Draw.io 原文件**：`Gemini output/Drawio/examples/10-architecture-layered-game.drawio`
- **可预览与编辑的 SVG 文件**：`Gemini output/Drawio/examples/10-architecture-layered-game.drawio.svg`

**读图验收要点**：
- 依赖方向极其清晰：`Core Domain`（第 3 层）不依赖任何 UI 或输入脚本，哪怕换一套界面或脱离 Unity 在纯 C# 控制台里跑单元测试，这一层也能原封不动运行。
- 表现层通过“读取状态 + 订阅事件”来刷新画面，彻底避免了核心逻辑反向耦合界面控件的问题。

## 通用排版与视觉避坑清单/Universal Layout and Visual Hygiene

画完上面 8 种任何一种程序图，交付或放进笔记前都可以用这 5 条快速自检：
1. **统一主阅读方向**：要么自上而下，要么自左向右，不要让主干一会向右一会向左折腾读者眼球。
2. **控制配色克制**：整张图不超过 **3~4 种浅色填充**，同一种角色/层级用同一种颜色；文字一律深灰或纯黑保证对比度。
3. **线条少交叉，交叉必跳线**：先挪动图形位置消除交叉；实在消不掉时开启 `Format Panel → Style → Line jumps: Arc`。
4. **字号与留白统一**：同级方框统一宽高、统一字体字号（建议 `12 pt`~`14 pt`），文字与边框之间留足呼吸感，不挤成一团。
5. **随时附带图例与明确标题**：画布最上方留一行标题说清“这张图画的是什么系统的哪个视角”，自定义线型或颜色务必在角落附小图例。

## 新手常见误区/Common Pitfalls

1. **出现大量双向实线箭头（`A <---> B`）**：
   画架构图时如果到处都是双向箭头，说明你只是画出了“它们有关联”，完全没理清**到底谁依赖谁**。试着把双向箭头拆成“谁发起调用（实线）”和“谁发事件通知或仅返回数据（虚线）”，如果拆不开，说明这两个模块可能耦合过紧需要重新划分职责。
2. **把“文件夹目录树”直接照抄成架构图**：
   文件夹里可能有 `Utils`、`Scripts`、`Common` 这种杂物兜底目录，把它们画进架构图只会让所有箭头都指向 `Utils`，看不出真实业务逻辑分层。架构图应该按**运行时职责和依赖方向**组织，而不是照抄磁盘目录。
3. **缺少图例导致颜色和线型变成“只有作者自己懂的密码”**：
   今天你用红色表示“网络通信”、绿色表示“本地缓存”，过一个月连你自己都会忘。花 30 秒在右下角补一个 `Legend` 框，以后省下大量回想时间。
4. **把几十个类全塞进架构图里**：
   一张架构图里的顶层模块数量建议控制在 **5 到 12 个**。如果超过 15 个方框，请把相近小模块合并成一个大子系统框，再为复杂子系统单开一张二级模块图或类图。
