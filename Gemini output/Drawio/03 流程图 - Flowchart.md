# 流程图/Flowchart

当你准备写一段包含多层条件判断和循环的逻辑（比如“玩家左键点地图 → 看看有没有点到棋盘内 → 看看格子里有没有己方单位 → 有就选中并算可走范围，没有就继续等下一次点击”），如果直接敲代码，很容易写着写着就把 `else` 配错层，或者漏掉“点空了怎么办”的退出路径。

**流程图（Flowchart）** 是程序设计中最基础、使用频率最高的一张图。它把一段程序或算法的执行过程拆成一个个标准几何图形，用带箭头的线连起来，让你在写代码之前一眼看清：**从哪里开始、每一步做什么、在哪个判断点分叉、哪里会循环回去、最终从哪里结束**。

- **何时使用**：设计单个函数、业务校验流程、算法步骤，或者梳理含多层 [[Gemini output/CSharp/07 条件分支 - Conditional Statements|条件分支（Conditional Statements）]] 与 [[Gemini output/CSharp/08 循环语句 - Loops|循环语句（Loops）]] 的代码逻辑时。
- **何时不用**：如果你要重点区分“多个角色/模块各自负责哪一步”，改用 [[Gemini output/Drawio/04 泳道图与活动图 - Swimlane and Activity Diagrams|泳道图与活动图（Swimlane and Activity Diagrams）]]；如果你要表达一个对象的各种持续状态（待机、移动、死亡）如何响应事件，改用 [[Gemini output/Drawio/05 状态机图 - State Machine Diagrams|状态机图（State Machine Diagrams）]]。

## 核心元素速查表/Core Elements Reference

在 Draw.io 桌面端左侧点击 **`+ More Shapes...`**，勾选 **`Flowchart`** 并点击 **`Apply`**，即可看到标准流程图图形库。初学程序设计，先掌握最核心的 7 个元素就足以应对 95% 的场景：

| 元素中文名 | Draw.io 图形名（Flowchart 库） | 视觉外观 | 语义与规则 |
| --- | --- | --- | --- |
| **起止框（端点）** | `Start` / `Terminator` | 两端半圆的胶囊形（或大圆角矩形） | 标记流程的**开始（Start）**或**结束（End）**。一张主流程通常只有一个入口，结束可以有一个或多个（如成功结束、提前取消）。 |
| **处理框（步骤）** | `Process` | 标准直角矩形 | 表示具体的**操作、计算或赋值**（如“选中单位”“扣除体力”）。只能有 1 条出口线（入口可以有多条汇入）。 |
| **判断框（分支）** | `Decision` | 菱形 | 表示一个**是/否条件判断**（对应 `if`、`while` 条件）或多值选择（对应 `switch`）。**每条出口线都必须标明条件结果**（如 `Yes` / `No`）。 |
| **输入 / 输出框** | `Data` | 平行四边形 | 表示数据从外部进入程序（如“读取鼠标点击”“用户输入密码”）或向外部输出（如“打印错误信息”“高亮显示路径”）。 |
| **预定义子流程** | `Predefined Process` | 左右各多一条竖线的矩形 | 表示“这里调用了一个已经封装好的独立方法/子流程”（如 `FindWalkablePath()`），具体细节另画一张图展开，避免主图过长。 |
| **连接流向线** | `Directional Connector` | 带实心箭头的正交折线（`Orthogonal` + `Classic`） | 表示控制流方向。遵循**从上到下、从左到右**的主阅读方向。 |
| **注释框** | `Annotation`（在 `General` 或 `Flowchart` 中） | 开口括号加虚线/说明文字 | 给某个复杂节点补充说明或公式，不参与实际执行流向。 |

## 程序三大结构怎么画成流程图/Mapping Code Control Flow to Flowcharts

任何结构化代码都可以拆成三种基本结构，它们在流程图里有固定画法：

1. **顺序结构（Sequence）**：多个处理框（`Process`）从上到下依次用箭头串联。
2. **分支结构（Branching / `if-else`）**：
   - 先画一个判断菱形（`Decision`），里面写简短疑问句或布尔表达式（如 `Is inside board?`）。
   - 引出两条箭头，分别双击连线标上 `Yes` 和 `No`。
   - 两条支路执行完各自的处理框后，通常在下方**重新汇合**到后续步骤（除非某条分支直接走到 `End`）。
3. **循环结构（Loop / `while` 或 `for`）**：
   - 画一个判断菱形作为循环条件检查（如 `Has next tile?`）。
   - `Yes` 分支向下执行循环体，循环体末尾的箭头**折返连回判断菱形的上方入口**。
   - `No` 分支跳出循环，继续向下走到后续步骤或 `End`。

> **怎么让循环回折线不乱撞图形？** 选中从下方折回上方的正交连线（`Orthogonal`），拖动线中段的蓝色小圆点，把回折线统一贴着主流程的左侧或右侧外缘绕回去，视觉上最干净。

## Draw.io 手把手绘制步骤/Step-by-Step in Draw.io Desktop

下面我们以一个贴近游戏开发的真实逻辑——**“回合制棋盘左键点击选中单位”**为例，在 Draw.io 桌面端从零画出完整流程图：

1. **新建画布并开启图形库**
   - 点击 `File → New...` → 选择 `Blank Diagram` → 命名为 `03-flowchart-turn-click.drawio`。
   - 若左侧面板没有 `Flowchart`，点击底部 **`+ More Shapes...`** → 勾选 `Flowchart` → 点击 `Apply`。
   - 取消勾选右侧 `Format Panel → Diagram → Page View`（可选，方便自由排版），确认 `Grid` 和 `Guides` 处于勾选状态。
2. **自上而下摆出主干节点**
   - 拖入 `Terminator`（起止框），双击输入 `Start (Player Turn)`。
   - 下方拖入 `Data`（平行四边形输入框），输入 `Wait for Left Mouse Click`。
   - 继续向下拖入两个 `Decision`（菱形）：
     - 第一个输入 `TryGetMouseCell() valid?`（是否点在棋盘格内）
     - 第二个输入 `Own unit on this cell?`（该格是否有己方单位）
   - 在第二个菱形下方拖入 `Process`（处理框）输入 `Select Unit`；再下方拖入 `Predefined Process`（子流程框）输入 `Calculate Walkable Range`；接着拖入 `Data`（输出框）输入 `Highlight Reachable Tiles`；最后接 `Terminator` 输入 `End (Ready to Move)`。
3. **补上“否”分支节点**
   - 在第一个菱形右侧空白处不新增框，而是稍后直接把 `No` 折返连回 `Wait for Left Mouse Click`（形成循环等待有效点击）。
   - 在第二个菱形右侧拖入一个 `Process` 框，输入 `Ignore Click (No Selection)`，再从它连回 `Wait for Left Mouse Click`（或指向一个提示输出框）。
4. **连线并统一箭头与折线样式**
   - 用鼠标悬停连接点把所有节点按逻辑连起来。
   - 按 `Ctrl + A` 选中全部，或按住 `Shift` 选中所有连线，在右侧 `Format Panel → Style` 中确认：
     - Waypoints 设为 `Orthogonal`（直角正交折线）
     - Line End 设为 `Classic`（实心箭头）
   - 分别双击每个菱形出去的连线，输入 `Yes` 和 `No`，把文字标签拖到紧邻菱形出口的位置。
5. **对齐与配色区分角色**
   - 框选主干垂直一列图形，在右侧 `Format Panel → Arrange` 点击 **`Align → Center`**（水平居中对齐）和 **`Distribute → Vertical`**（垂直等距分布）。
   - 用浅色系区分元素类别（例如起止框用浅灰/浅蓝、输入输出用浅紫、判断菱形用浅黄、主流程处理用浅绿），保持文字为深色确保清晰易读。
6. **保存与导出**
   - 按 `Ctrl + S` 保存 `.drawio` 源文件。
   - 点击 `File → Export as → SVG...`，勾选 **`Include a copy of my diagram`**，保存为 `03-flowchart-turn-click.drawio.svg`。

## 完整程序设计实例与代码对照/Complete Example and Code Mapping

下面这张图就是上面步骤的完整成品，展示了一次鼠标点击如何经过两次判断、循环等待或成功选中并调用寻路子流程：

![[Gemini output/Drawio/examples/03-flowchart-turn-click.drawio.svg]]

- **可编辑 Draw.io 原文件**：`Gemini output/Drawio/examples/03-flowchart-turn-click.drawio`
- **可预览与编辑的 SVG 文件**：`Gemini output/Drawio/examples/03-flowchart-turn-click.drawio.svg`

把这张流程图翻译成纯 C# 逻辑，结构和图里的节点一一对应：

```csharp
// 对应流程图里的循环等待与两层条件判断
while (true)
{
    // Data: Wait for Left Mouse Click
    var click = WaitForLeftClick();

    // Decision 1: TryGetMouseCell() valid?
    if (!TryGetMouseCell(click, out Cell cell))
    {
        continue; // No -> 回到 Wait for Left Mouse Click
    }

    // Decision 2: Own unit on this cell?
    if (!HasOwnUnit(cell, out Unit unit))
    {
        // Process: Ignore Click (No Selection)
        IgnoreClick();
        continue; // 回到等待点击
    }

    // Process: Select Unit
    SelectUnit(unit);
    // Predefined Process: Calculate Walkable Range
    var tiles = CalculateWalkableRange(unit);
    // Data: Highlight Reachable Tiles
    HighlightTiles(tiles);
    break; // End (Ready to Move)
}
```

## 新手常见误区/Common Pitfalls

1. **判断菱形的出口不标条件（漏写 `Yes` / `No`）**：
   只画了两条箭头从菱形伸出来，却没写哪条是条件成立、哪条是不成立。别人看图根本不知道往哪走。**铁律：判断框的每一条出口线都必须有明确标签。**
2. **把普通处理框（矩形）当判断框用，或者从处理框引出两条箭头**：
   一个 `Process` 矩形只能干一件事，并且只能有一条出口；只要出现“分两条路走”，就必须换用 `Decision` 菱形。
3. **箭头方向逆流、交叉满天飞**：
   一会往下画、一会往左画、一会又往上穿插，读者视线不断打结。尽量固定**主成功路径（Happy Path）笔直向下**，异常分支或重试循环统一放到右侧或左侧。
4. **把一整行复杂代码原样贴进小方框里**：
   流程图是给人快速看懂逻辑的，方框里应该写简洁的“动宾短语”或“简短条件”（如 `Select Unit`、`Balance >= Cost?`），而不是塞进三行带大括号的 C# 源码。
5. **流程有死胡同（悬空节点）**：
   某个分支画完一个处理框就断掉了，既没连回主流程，也没连到 `End` 起止框。画完后沿着每一条分支走一遍，确认每条路最终都有明确去处。
