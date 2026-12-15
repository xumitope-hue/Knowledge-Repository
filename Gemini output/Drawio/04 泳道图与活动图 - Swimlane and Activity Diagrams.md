# 泳道图与活动图/Swimlane and Activity Diagrams

学会了 [[Gemini output/Drawio/03 流程图 - Flowchart|流程图（Flowchart）]] 之后，很快会遇到两个新麻烦：
1. **跨模块协作说不清“谁干了哪一步”**：比如“玩家按技能键 → UI 按钮变灰 → 战斗逻辑扣除法力并计算伤害 → 特效系统播动画 → 敌方血条刷新”。如果全画在一条普通流程图里，读者根本看不出哪一步归 UI 管、哪一步归逻辑层管，写代码时很容易把不该放一起的逻辑写进同一个脚本。
2. **同时发生的事情画不出来**：普通流程图默认一次只走一步，但现实程序里经常有**并行动作**——比如释放技能后，“扣除法力并结算伤害”和“播放技能特效与音效”是**同时触发**的，等两边都完成后才交还控制权。

**活动图（Activity Diagram）** 是 UML 中面向流程与并发的升级版流程图，它引入了**分叉（Fork）与汇合（Join）**来表达并行；当把活动图放进按角色或模块划分的栏位里时，就成了**泳道图（Swimlane Diagram）**——像游泳池里的泳道一样，每个角色/模块各占一条道，步骤落在谁的泳道里就归谁负责，跨泳道的箭头就是模块之间的调用或消息传递。

- **何时使用**：梳理跨角色业务流程（用户 / 前端 / 后端 / 数据库）、游戏跨系统协作（输入 / 逻辑 / 渲染）、含并行任务或异步等待的工作流。
- **何时不用**：如果你只关心单个函数内部的 `if`/`while` 逻辑，用 [[Gemini output/Drawio/03 流程图 - Flowchart|流程图（Flowchart）]] 更轻快；如果你要精确标出方法名、参数与返回值的时序对齐，用 [[Gemini output/Drawio/06 时序图 - Sequence Diagrams|时序图（Sequence Diagrams）]]。

## 核心元素速查表/Core Elements Reference

在 Draw.io 桌面端中，通过 **`+ More Shapes...`** 确认勾选 **`Advanced`**（泳道池容器）和 **`UML`**（活动图节点）两个图形库，然后点击 **`Apply`**。

| 元素中文名 | Draw.io 图形名与所在库 | 视觉外观 | 语义与规则 |
| --- | --- | --- | --- |
| **泳道池与泳道** | `Vertical Pool` / `Horizontal Pool` + `Swimlane`（`Advanced` 或 `UML` 库） | 带标题栏的并列长条容器 | 每条泳道代表一个**职责主体**（角色、部门、系统、脚本模块）。放在某条泳道内的节点，表示由该主体执行。 |
| **初始节点（起点）** | `Start` / 实心黑圆（`UML` 库） | 黑色实心小圆点 | 活动开始的位置（UML 活动图规范起点）。 |
| **结束节点（终点）** | `End` / 牛眼圆（`UML` 库） | 外圈空心、内圈实心的双层黑圆 | 整个活动彻底结束。 |
| **活动 / 动作框** | `Activity` / 圆角矩形（`UML` 或 `General` 库） | 大圆角矩形 | 表示一项具体动作（与传统流程图的直角矩形略有视觉区分，UML 活动图规范使用圆角矩形）。 |
| **判断 / 合并节点** | `Decision` / 菱形（`UML` 或 `Flowchart` 库） | 空心小菱形（可内写条件或在线上写 `[条件]`） | **判断（Decision）** 为 1 进多出，出口线上用方括号标注**监护条件（Guard）**，如 `[MP >= Cost]`、`[MP < Cost]`；**合并（Merge）** 为多进 1 出，把互斥分支重新合流。 |
| **分叉条（并行开始）** | `Fork/Join` / 黑色粗横杠或竖杠（`UML` 库 `Horizontal/Vertical Fork/Join`） | 粗实心黑条 | **1 条线进，多条线同时出**。表示接下来的多条路径**并行（同时）执行**，不分先后。 |
| **汇合条（并行同步）** | 同上黑色粗杠 | 粗实心黑条 | **多条线进，1 条线出**。表示**必须等所有进入的并行分支全部完成后**，流程才能继续往下走。 |

## 判断分支 vs 并行分叉：最关键的区别/Decision vs. Fork

初学者看活动图最容易把**菱形（Decision）**和**粗黑条（Fork/Join）**搞混，用一句话彻底区分：

| 对比维度 | 判断菱形（Decision / Merge） | 粗黑条（Fork / Join） |
| --- | --- | --- |
| 语义 | **“或”（二选一 / 多选一）** | **“与”（全部同时做）** |
| 条件标注 | 出口线上**必须**写条件（如 `[Yes]` / `[No]`） | 出口线上**不写**互斥条件 |
| 汇合行为 | 只需有一条分支到达，合并点就立刻往下走 | 必须等**全部**并行分支都到达，汇合条才放行 |
| 代码类比 | `if / else` 分支 | 多线程 / 协程并行 + `WaitAll` 等待全部完成 |

## Draw.io 手把手绘制步骤/Step-by-Step in Draw.io Desktop

下面我们画一个游戏开发里非常经典的跨模块泳道活动图：**“玩家按下技能键释放技能”**，涉及三条泳道：`Player Input`（玩家输入）、`Combat Logic`（战斗逻辑）、`UI & VFX`（界面与特效）。

1. **开启图形库并拖出垂直泳道池**
   - 确认左侧面板已打开 **`Advanced`** 和 **`UML`** 库。
   - 在 `Advanced` 中找到 **`Pool`**（或直接在顶部 `Search Shapes` 搜索 `vertical pool`），拖入画布。
   - 默认泳道池通常自带 2 到 3 条垂直泳道（Vertical Swimlanes）；如果泳道数量不够，选中泳道池后再从左侧拖一个 `Vertical Swimlane` 到池内边缘高亮处松手即可新增一列。
   - 双击最顶部总标题输入 `Skill Cast Activity (Swimlane)`，依次双击三条泳道标题栏，改为 `Player Input`、`Combat Logic`、`UI & VFX`。
   - 拖拽泳道池底部和右侧控制点，把总宽度拉到约 `780 px`、总高度拉到约 `560 px`，留出充足的留白空间。
2. **放置初始节点与第一步动作**
   - 从 `UML` 库拖一个实心黑圆（初始节点）放进 `Player Input` 泳道顶部。
   - 在它下方拖入圆角矩形（活动框），输入 `Press Skill Key (Q)`。
3. **跨泳道交给战斗逻辑校验**
   - 在 `Combat Logic` 泳道拖入动作框 `Check Cooldown & MP`，下方拖入菱形判断节点。
   - 从 `Press Skill Key (Q)` 拉一条正交箭头跨泳道连到 `Check Cooldown & MP`，再连到菱形。
   - 菱形的 **`[Not Ready]`** 分支跨泳道连到右侧 `UI & VFX` 里的 `Show "Cannot Cast" Toast`，然后连向结束节点（或回退到结束）。
4. **使用分叉条（Fork）与汇合条（Join）表达并行**
   - 在 `Combat Logic` 泳道菱形正下方拖入一条黑色粗横杠（`Fork/Join`），从菱形向下连到黑杠并标上 `[Ready]`。
   - 从黑杠同时拉出**两条并行箭头**：
     - 留在 `Combat Logic` 泳道的一条：连向 `Deduct MP & Start Cooldown` → `Calculate & Apply Damage`。
     - 跨到 `UI & VFX` 泳道的一条：连向 `Play Skill Animation & VFX` → `Update HP/MP Bar & Cooldown UI`。
   - 在下方再拖入一条横跨（或位于逻辑泳道的）黑色粗横杠作为 **Join 汇合条**，把两条并行路径的末尾都连到这条黑杠上。
5. **收尾与对齐**
   - 从汇合条向下连出一个 `Return Control to Turn Loop` 动作框，最后连向牛眼结束节点（Final Node）。
   - 检查每条跨泳道连线都采用 `Orthogonal`（直角正交折线）与 `Classic`（实心箭头），把文字标签移到不压泳道分割线的位置。
   - 保存 `.drawio`，并通过 `File → Export as → SVG...`（勾选 `Include a copy of my diagram`）导出 `.drawio.svg`。

## 完整程序设计实例/Complete Programming Example

![[Gemini output/Drawio/examples/04-swimlane-skill-cast.drawio.svg]]

- **可编辑 Draw.io 原文件**：`Gemini output/Drawio/examples/04-swimlane-skill-cast.drawio`
- **可预览与编辑的 SVG 文件**：`Gemini output/Drawio/examples/04-swimlane-skill-cast.drawio.svg`

**读图验收要点**：
- 站在纵向看：每个模块只干自己的活——输入层不管伤害计算，UI 层不管法力校验，职责边界一目了然。
- 站在横向看：从 `Press Skill Key (Q)` 触发，校验通过后在黑杠处一分为二，逻辑结算与特效刷新并行执行，最后在下方黑杠处全部汇合再收尾。

## 新手常见误区/Common Pitfalls

1. **把动作框摆在泳道分割线正中间**：
   新手有时觉得“这个步骤两个模块都沾边”，就把方框骑在两条泳道中间。这样会彻底破坏泳道图“明确单一责任人”的价值。遇到跨模块动作，应该拆成“A 发起请求”和“B 执行处理”两个节点，分别放进各自泳道。
2. **泳道划得太细，一张图摆了七八条泳道**：
   泳道越多，跨线越长，线条交叉越难看。一般一张泳道图控制在 **2 到 5 条泳道**效果最好；按逻辑职责分组（如输入、逻辑、表现、存储），而不是给每个小类都单开一条泳道。
3. **分叉（Fork）后忘了配对汇合（Join），或把菱形当成汇合条**：
   如果前面用粗黑条分出了两条并行线，后面却直接接到一个普通菱形或普通动作框，语义上会变成“谁先到就先往下走”，可能引发逻辑误解。需要等待全部并行任务完成时，务必配对使用粗黑条 `Join`。
4. **把图里的节点直接拖到泳道上方，但没有真正放进容器里**：
   判断节点是否真的放进了泳道：把图形拖进泳道时，泳道边框会亮起高亮提示；放好后试着拖动整个泳道池，里面的节点跟着一起动才算归属成功。
