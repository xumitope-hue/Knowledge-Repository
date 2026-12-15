# 状态机图/State Machine Diagrams

写游戏角色、UI 界面、网络请求或订单系统时，初学者最常踩的一个大坑就是用一堆布尔标志（Boolean Flags）拼凑状态：

```csharp
bool isIdle;
bool isMoving;
bool isAttacking;
bool isStunned;
bool isDead;
```

很快你就会发现灾难降临了：角色一边处于 `isDead == true`，一边又被某个按键改成了 `isAttacking = true`，于是“死掉的角色还在原地挥刀”——这类 Bug 根源在于**没有明确界定“同一时刻只能处于哪一种合法状态，以及在哪些条件下才允许切换”**。

**状态机图（State Machine Diagram，又称状态图 / 状态转换图）** 就是专门解决“单一主体随事件切换状态”的利器。它把一个对象的生命周期画成有限个**状态（State）**，再用带标签的箭头清楚标出：**在什么状态下、收到什么事件、满足什么条件时，才能切到下一个状态，并顺带执行什么动作**。

- **何时使用**：设计角色行为（待机/移动/攻击/受击/死亡）、游戏回合阶段（玩家选择/预览路线/移动动画/敌方回合）、UI 弹窗状态、网络连接状态（断开/连接中/已连接/重连中）、订单流转等。
- **何时不用**：如果你关心的是“一步接一步算结果”的一次性算法，用 [[Gemini output/Drawio/03 流程图 - Flowchart|流程图（Flowchart）]]；如果你关心“多个不同对象之间谁先调谁”，用 [[Gemini output/Drawio/06 时序图 - Sequence Diagrams|时序图（Sequence Diagrams）]]。

## 核心元素速查表/Core Elements Reference

在 Draw.io 桌面端点击 **`+ More Shapes...`**，勾选 **`UML`** 并点击 **`Apply`**（部分状态框位于 `UML` 或 `General` 圆角矩形中）。

| 元素中文名 | Draw.io 图形名与所在库 | 视觉外观 | 语义与规则 |
| --- | --- | --- | --- |
| **初始伪状态（初态）** | `Start`（`UML` 库） | 黑色实心小圆点 | 表示对象刚创建或刚进入状态机时的起始入口，**只能有 1 条无条件出边**指向默认初始状态（如 `Idle`）。 |
| **终止状态（终态）** | `End`（`UML` 库） | 外圈空心、内圈实心的双层黑圆（牛眼圆） | 表示该对象的生命周期或本状态机彻底结束（如进入 `Dead` 并清理完毕后到达终态）。 |
| **状态（简单状态）** | `Rounded Rectangle`（`General`）或 `State`（`UML`） | 大圆角矩形（可选带横线分隔内部行为） | 表示对象持续处于的一种**稳定情况或阶段**。命名应使用**状态词/形容词/进行态**（如 `Idle`、`Moving`、`Stunned`、`Dead`），而不是瞬时动作。 |
| **带内部行为的状态** | 带分栏的圆角容器（`UML` 库 `State` 或 `Swimlane` 设圆角） | 上栏写状态名，下栏写内部事件 | 可选写明三种标准内部行为：`entry / ...`（进入时执行一次）、`do / ...`（停留期间持续执行）、`exit / ...`（离开时执行一次）。 |
| **状态转换（Transition）** | 实线带箭头连线（`Orthogonal` 或 `Curved` + `Classic` 或 `Open Arrow`） | 带文字标签的有向实线箭头 | 表示从源状态切换到目标状态的合法路径。允许**自转换（Self-Transition）**——箭头从某状态出发再指回自己（例如在 `Stunned` 状态下再次受击时刷新晕眩计时器）。 |
| **复合状态（Composite State）** | 较大的圆角容器框（`Rounded` + 浅色背景） | 一个大圆角框内部嵌套多个子状态 | 当多个子状态共享同一条外部转换时使用。例如把 `Idle`、`Moving`、`Attacking` 框进一个 `Alive` 复合状态里，只需画一条箭头从 `Alive` 指向 `Dead`，表示“活着时的任何状态只要 `HP <= 0` 都会直接死亡”，极大减少蜘蛛网连线。 |

## 转换箭头的标准标注公式/Transition Label Syntax

状态机图最核心、也最容易写乱的部分，就是转换箭头上的文字。UML 规范给了一个清晰好记的三段式公式：

> **`事件（Event） [监护条件（Guard）] / 动作（Action）`**

这三部分都是可选的，按需填写即可，但**符号格式不要写错**：

| 部分 | 格式 | 含义 | 示例 |
| --- | --- | --- | --- |
| **事件（Event）** | 纯文字，位于最前 | 是什么**外部输入或信号**触发了这次检查？ | `MoveInput`、`AttackPressed`、`OnHit`、`TimerExpired` |
| **监护条件（Guard）** | 放在**方括号 `[]`** 内 | 必须满足什么**布尔条件**才允许真正切换？条件不成立时忽略该事件。 | `[HasStamina]`、`[HP <= 0]`、`[HP > 0]` |
| **动作（Action）** | 放在**斜杠 `/`** 后面 | 切换瞬间顺带执行的**简短瞬时动作**。 | `/ StartMove()`、`/ ResetTimer()`、`/ PlayDeathVFX()` |

**组合读法示例**：
- `AttackPressed [HasStamina] / ConsumeStamina()`
  读作：“当收到按下攻击键事件，**且**满足体力足够条件时，执行扣除体力动作，并切换到 `Attacking` 状态。”
- `OnHit [HP <= 0] / PlayDeathVFX()`
  读作：“当受到伤害，**且**生命值小于等于 0 时，播放死亡特效并切换到 `Dead` 状态。”

## Draw.io 手把手绘制步骤/Step-by-Step in Draw.io Desktop

下面我们在 Draw.io 桌面端画一个经典的游戏**角色行为状态机（Character State Machine）**：包含 `Alive` 复合状态（内含 `Idle`、`Moving`、`Attacking`、`Stunned`）以及 `Dead` 和终态。

1. **准备画布与图形库**
   - `File → New...` → `Blank Diagram` → 命名为 `05-state-machine-character.drawio`。
   - 确认左侧面板已勾选 **`General`** 和 **`UML`**。
2. **先画外层复合状态 `Alive` 与外部的 `Dead`**
   - 拖入一个较大圆角矩形（或带标题栏的圆角容器），宽高约 `560 × 380`，作为 `Alive` 复合状态容器；填充色设为极浅灰蓝，边框设为实线。
   - 在 `Alive` 容器右侧画布空白处，拖入 `Dead` 状态框（圆角矩形，浅红底色），并在其下方拖入 `UML` 库的牛眼终态圆点（`End`）。
3. **在 `Alive` 内部放入初态与四个子状态**
   - 在 `Alive` 左上角放入黑色实心初态圆点（`Start`）。
   - 在 `Alive` 内部放四个圆角矩形状态框，建议开启下栏或双行文字标出内部行为：
     - `Idle`（`do / PlayIdleAnim`）
     - `Moving`（`do / MoveByInput`）
     - `Attacking`（`entry / StartSwing`）
     - `Stunned`（`entry / StartStunTimer`）
   - 用 `Format Panel → Arrange` 将两行两列的四个状态框对齐整齐，留出足够间距供双向箭头走线。
4. **连接转换箭头并写三段式标签**
   - 初态圆点 → `Idle`（无标签）。
   - `Idle` ↔ `Moving`：注意双向转换**不要画一条双头箭头**！应画**两条独立的单向箭头**（上方向右标 `MoveInput`，下方向左标 `StopInput`），在右侧 `Style` 中把 Waypoints 设为 `Orthogonal` 或微弯的 `Curved`，防止两条线重叠。
   - `Idle` → `Attacking`（`AttackPressed [HasStamina]`），`Attacking` → `Idle`（`AnimFinished`）。
   - `Moving` → `Attacking`（`AttackPressed [HasStamina]`）。
   - `Idle` / `Moving` / `Attacking` → `Stunned`（`OnHit [HP > 0]`）；`Stunned` → `Idle`（`StunExpired`）。
   - 从外层 **`Alive` 容器边界**直接拉一条箭头连到 `Dead`，标上 `OnHit [HP <= 0] / PlayDeathVFX()`。这样无需从四个子状态分别拉四条红线到 `Dead`！
   - 最后从 `Dead` 连向终态牛眼圆点（`CleanupDone`）。
5. **验收保存与导出**
   - 检查每个状态框里是否都有清楚的“进入方式”和“离开方式”（除终态和不可复活的死亡状态外不应有死锁）。
   - 保存 `.drawio` 并通过 `File → Export as → SVG...`（勾选 `Include a copy of my diagram`）导出 `.drawio.svg`。

## 完整程序设计实例/Complete Programming Example

![[Gemini output/Drawio/examples/05-state-machine-character.drawio.svg]]

- **可编辑 Draw.io 原文件**：`Gemini output/Drawio/examples/05-state-machine-character.drawio`
- **可预览与编辑的 SVG 文件**：`Gemini output/Drawio/examples/05-state-machine-character.drawio.svg`

**与 C# 状态枚举的直接对应**：
把上面这张图落到代码里时，原本容易互相打架的 5 个 `bool` 标志，会立刻收敛成一个清晰的 `enum` 状态变量与受控的转换方法（见 [[Gemini output/CSharp/07 条件分支 - Conditional Statements#多分支选择/switch|多分支选择（switch）]]）：

```csharp
enum CharacterState { Idle, Moving, Attacking, Stunned, Dead }
```

每条画在图上的转换箭头，就对应代码里一条合法的状态迁移分支；图上没画的连线（例如从 `Stunned` 直接到 `Attacking`，或从 `Dead` 回到 `Idle`），代码里就应该明确禁止。

## 新手常见误区/Common Pitfalls

1. **把“瞬时动作”写成了“状态”**：
   例如画一个状态框叫 `Deduct HP`（扣除生命值）或 `Press Space`（按空格键）。这两者都是一瞬间发生的动作或事件，不是对象会“停留在里面等待下一个事件”的持续状态。**检验方法**：试着问一句“角色能在这个框里待上 1 秒钟吗？”能待住的才是状态（如 `Stunned`、`Idle`），一闪而过的应该写在箭头标签上。
2. **用一条双头箭头（`<--->`）代替来回转换**：
   双向切换的条件几乎永远不一样（`Idle → Moving` 是“按下移动键”，`Moving → Idle` 是“松开移动键”）。画双头箭头根本写不清哪个条件对应哪个方向，必须拆成两条独立单向箭头。
3. **不善用复合状态，导致全图都是交叉红线**：
   当遇到“任何活着的状态被秒杀都要进 `Dead`”或“任何游玩状态按 `Esc` 都要进 `Paused`”时，别从 8 个状态各自拉 8 条线，用一个复合状态大框把它们包起来，只需从大框外缘拉 1 条线即可。
4. **存在无法离开的“黑洞状态”或无法到达的“孤岛状态”**：
   画完图后逐一检查：除了终态或明确的永久状态（如 `Dead`），每个状态至少应该有 1 条入边和 1 条出边；如果某个状态进了就永远出不来，写进程序里就是卡死 Bug。
