# 时序图/Sequence Diagrams

当程序里有多个类、脚本或前后端服务一起配合完成一次操作（比如“玩家点登录按钮 → `LoginUI` 收集账号密码 → 调用 `AuthService.Login()` → `AuthService` 去查 `UserDatabase` → 根据结果把成功或失败消息一层层返回给界面”），光看单段代码很难看清全局脉络——你必须在三四个 `.cs` 文件之间不停跳转“转到定义”，跳着跳着就忘了刚才调用到哪一层、谁在等谁的返回值。

**时序图（Sequence Diagram）** 就像把这段跨对象交互拍成了一张“带时间轴的电影分镜表”：
- **横轴（从左到右）**：摆出参与本次交互的所有角色、界面、类或外部服务。
- **纵轴（从上到下）**：严格表示**时间的流逝**——越靠上的箭头发生得越早，越靠下的箭头发生得越晚。

- **何时使用**：梳理跨类/跨脚本的方法调用链、排查异步回调或网络请求的先后顺序、设计登录/支付/回合结算等多对象协作接口。
- **何时不用**：如果你只关心一个对象内部的状态切换，用 [[Gemini output/Drawio/05 状态机图 - State Machine Diagrams|状态机图（State Machine Diagrams）]]；如果你只关心类之间的继承和字段结构而不关心时间先后，用 [[Gemini output/Drawio/07 类图 - Class Diagrams|类图（Class Diagrams）]]。

## 核心元素速查表/Core Elements Reference

在 Draw.io 桌面端点击 **`+ More Shapes...`**，勾选 **`UML`** 并点击 **`Apply`**。时序图所需的所有专用图形都在 `UML` 分组里（也可以在顶部 `Search Shapes` 搜索 `lifeline`、`activation`、`frame`、`return`）。

| 元素中文名 | Draw.io 图形名与所在库 | 视觉外观 | 语义与规则 |
| --- | --- | --- | --- |
| **参与者 / 对象生命线** | `Object Lifeline` / `Actor Lifeline`（`UML` 库） | 顶部是一个矩形（类/对象）或火柴人（用户），下方垂下一条**长垂直虚线** | 顶部标注 `对象名 : 类名`（或简写类名如 `AuthService`）；垂直虚线叫做**生命线（Lifeline）**，代表该对象随时间推进一直存活。 |
| **激活条（执行期）** | `Activation`（`UML` 库） | 压在生命线上的**细长垂直矩形** | 表示该对象在这段时间内**正在执行某个方法或等待下级调用返回**。收到调用消息时开始，返回结果时结束。 |
| **同步调用消息** | 实线 + 实心箭头（`Straight` + `Classic` 或 `Block`） | 水平向右（或向左）的实线实心箭头 | 调用方发出调用后**停下来等待**被调方执行完并返回（对应普通 C# 同步方法调用，见 [[Gemini output/CSharp/09 方法 - Methods|方法（Methods）]]）。线上写方法名与参数，如 `Login(user, pwd)`。 |
| **异步消息** | 实线 + 开放折线箭头（`Straight` + `Open Arrow`） | 水平实线 + 非封闭 `>` 箭头 | 调用方发出消息或触发事件后**不等结果就继续做别的事**（例如发送网络请求、触发广播事件、启动协程）。 |
| **返回消息** | 虚线 + 开放箭头（`Dashed` + `Open Arrow`） | 水平虚线箭头（通常从右向左） | 表示被调用的方法执行完毕，把返回值交还给调用方（如 `return AuthResult`）。为了画面简洁，无返回值（`void`）且显而易见的返回线有时可省略，但关键返回建议画出来。 |
| **自调用消息** | 折回同一条生命线的短折线箭头 | 从自己激活条右侧伸出再折回自己 | 表示对象调用了**自身内部的方法**（例如 `AuthService` 内部调用 `VerifyHash()`）。 |
| **组合片段框** | `Frame`（`UML` 库，左上角带五边形小标签） | 框住一段交互区域的大矩形，左上角写操作符 | 用来在时序图里表达分支、循环或可选逻辑，最常用 3 个关键字：`alt`、`opt`、`loop`。 |

### 最常用的三种组合片段关键字/Common Combined Fragments

| 关键字 | 全称与含义 | 代码等价物 | 写法要点 |
| --- | --- | --- | --- |
| **`alt`** | Alternatives（多选一分支） | `if / else if / else` | 框内用**水平虚线**分成上下两块或多块，每块左上角用方括号写条件，如 `[Password Valid]` 与 `[else]`。 |
| **`opt`** | Optional（可选片段） | 单分支 `if` | 只有条件成立时才执行框内的消息，不成立则直接跳过。 |
| **`loop`** | Loop（循环片段） | `for` / `while` | 框内左上角标明循环条件或次数范围，如 `[Retry < 3]`、`[For each item]`。 |

## 消息箭头样式速记/Connector Styles at a Glance

在 Draw.io 右侧 `Format Panel → Style` 里，只需记清这三种水平直线的组合（Waypoints 全部设为 `Straight`）：

| 消息类型 | Line Pattern（线型） | Line End（终点箭头） | 典型标注示例 |
| --- | --- | --- | --- |
| **同步调用（Sync Call）** | 实线（Solid） | `Block` 或 `Classic`（实心箭头） | `FindUser(username)` |
| **异步消息（Async Message）** | 实线（Solid） | `Open Arrow`（开放折线箭头 `>`） | `SendLoginEvent()` |
| **返回消息（Return）** | 虚线（Dashed） | `Open Arrow`（开放折线箭头 `>`） | `UserRecord / null` |

## Draw.io 手把手绘制步骤/Step-by-Step in Draw.io Desktop

下面我们画一个完整的**客户端登录验证时序图（Login Verification Sequence）**，包含 4 条生命线：`Player`、`LoginUI`、`AuthService`、`UserDatabase`，以及 `loop` 重试与 `alt` 密码校验分支。

1. **开启 UML 库并排好四条生命线**
   - `File → New...` → `Blank Diagram` → 命名为 `06-sequence-login-flow.drawio`。
   - 从左侧 `UML` 库拖出 1 个 `Actor Lifeline`（最左侧，改名 `Player`）和 3 个 `Object Lifeline`（依次向右排列，改名为 `LoginUI`、`AuthService`、`UserDatabase`）。
   - 选中这 4 个生命线顶部，在右侧 `Format Panel → Arrange` 点击 **`Align → Top`** 和 **`Distribute → Horizontal`**，并把 4 条垂直虚线向下统一拉长到约 `520 px`。
2. **沿时间轴从上到下画主干调用消息**
   - 拖出第一条水平直线（按住 `Shift` 保持绝对水平），从 `Player` 连到 `LoginUI`，标签输入 `1. Enter credentials & click Login`。
   - 在 `LoginUI` 收到消息的纵向位置，从 `UML` 库拖一个 `Activation`（细长矩形，宽 `12~16 px`）压在生命线上。
   - 从 `LoginUI` 激活条连向 `AuthService`：`2. Login(username, password)`（实线实心箭头），并在 `AuthService` 上放置激活条。
   - 从 `AuthService` 连向 `UserDatabase`：`3. QueryUser(username)`，再画一条向左的**虚线开放箭头**返回 `4. Return UserRecord`。
   - 在 `AuthService` 生命线右侧画一条折回自己的自调用箭头：`5. VerifyPasswordHash()`。
3. **用 `alt` 组合片段框出“验证成功 vs 密码错误”**
   - 从 `UML` 库拖出一个 `Frame` 框，覆盖 `LoginUI` 和 `AuthService` 两条生命线的下半段区域，双击左上角五边形标签改为 `alt`。
   - 选中 `Frame`，按 `Ctrl + Shift + B`（或 `Arrange → To Back`）将其放到背景层，确保它不会遮挡里面的消息文字。
   - 在 `alt` 上半区左上角放一个纯文本 `[Password Valid]`：画返回虚线 `AuthService → LoginUI`（`6a. Return SuccessToken`），再画消息 `LoginUI → Player`（`Show Main Menu`）。
   - 在 `alt` 中间拖一条水平虚线隔开，下半区左上角放纯文本 `[else (Invalid)]`：画返回虚线 `AuthService → LoginUI`（`6b. Return AuthError`），再画消息 `LoginUI → Player`（`Show Error Hint`）。
4. **检查激活条对齐与时间顺序**
   - 确认所有调用消息严格从上往下递增，没有任何下方消息的时间比上方更早；每个激活条刚好覆盖“收到调用 → 返回结果”这段区间。
   - 保存 `.drawio` 并导出 `.drawio.svg`（勾选 `Include a copy of my diagram`）。

## 完整程序设计实例/Complete Programming Example

![[Gemini output/Drawio/examples/06-sequence-login-flow.drawio.svg]]

- **可编辑 Draw.io 原文件**：`Gemini output/Drawio/examples/06-sequence-login-flow.drawio`
- **可预览与编辑的 SVG 文件**：`Gemini output/Drawio/examples/06-sequence-login-flow.drawio.svg`

**读图验收要点**：
- 沿着纵轴从上往下看，正好对应程序运行时的调用栈（Call Stack）展开与逐层返回过程。
- `UserDatabase` 的激活条很短（查完立刻返回），而 `LoginUI` 和 `AuthService` 的激活条较长（因为它们要一直等到下级返回后才结束）。

## 新手常见误区/Common Pitfalls

1. **把斜线当消息线，导致时间顺序含糊不清**：
   常规同步/异步消息在时序图里应该画成**严格水平线**（拖动端点时按住 `Shift`）。斜线在 UML 中只用于表示存在明显网络传输延迟的异步信号，平时随便画斜线会让时间先后关系变得混乱。
2. **返回线画成实线实心箭头**：
   如果去程调用和回程返回全画成一样的实线实心箭头，一眼看过去分不清谁在主动调用谁、谁只是在交还结果。记住：**调用用实线实心，返回用虚线开放箭头**。
3. **在生命线上面塞进过多内部计算细节**：
   时序图重点展示**对象与对象之间的边界交互**。如果 `AuthService` 内部有 10 行字符串拼接和循环计算，别画 10 个自调用箭头，合并成一条简洁的 `VerifyPasswordHash()` 即可；真要细画内部算法，另开一张 [[Gemini output/Drawio/03 流程图 - Flowchart|流程图（Flowchart）]]。
4. **把 `alt` 框放得太靠前遮挡了连线选中**：
   在 Draw.io 中放置 `Frame` 容器后，务必用 `Ctrl + Shift + B` 将它置于底层（`To Back`），否则后续鼠标点击里面的箭头和文字时总会误选中外面的大框。
