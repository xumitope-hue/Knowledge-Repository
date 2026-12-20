---
domain: SE
type: concept
status: done
tags: [软件工程]
---

# UML 动态行为建模/UML Behavioral Modeling

在 [[SE/07 UML 静态结构建模 - UML Structural Modeling|UML 静态结构建模]] 中，我们用类图画出了软件的“静态骨架”——就像看一张话剧的演员表，你知道有哪些角色、谁和谁是父子或同事。但只看演员表，你依然不知道大幕拉开后，第一场谁先开口说话、遇到突发状况怎么应变、谁在什么时候退场。

**UML 动态行为建模（UML Behavioral Modeling）** 画的就是软件运行起来之后的“剧本”：业务流程怎么一步步推进、对象之间如何按时间先后互相发消息、以及单个对象在不同状态下会如何做出不同反应。当你准备理清复杂业务流程、在写代码前验证类的接口设计是否跑得通，或者排查状态切换逻辑时，就可以使用本专题的动态行为图。

---

## UML 活动图/UML Activity Diagrams

**UML 活动图（Activity Diagram, AD）** 用来对**工作流（Workflow，一组按特定顺序连接的任务或执行步骤）**建模——无论是现实中的业务流程（比如保险理赔审批），还是某段代码的算法逻辑，都可以用它画出来。你可以直接把它理解为 **UML 版本的流程图（Flowchart）**。

### 线性路径、条件分支与并行路径/Linear, Alternate, and Parallel Paths

掌握活动图只需要先认识三类最核心的路径控制结构：

1. **线性路径（Linear Paths）**：
   - **开始节点（Start Node）**：实心黑圆，标志活动起点。
   - **结束节点（End Node）**：实心黑圆外套一圈圆环（像靶心），标志活动终点。
   - **动作（Action）**：圆角矩形，表示流程中的单个步骤（例如“刷卡上车”）。
   - **控制流（Control Flow）**：带箭头的实线，指明从上一步到下一步的流向。

2. **条件分支（Alternate Paths）**：
   - **分支节点（Branch Node）** 与 **合并节点（Merge Node）** 都用**菱形（Diamond）**表示。
   - 从分支节点流出的每条箭头上，都应标明放在**方括号 `[ ]`** 内的**守卫条件（Guard Condition）**（一个布尔条件，为真时流程才走这条路）。
   - **核心规则**：在任意一个分支节点处，**有且仅有一条**守卫条件为真（Exactly one）。
   - **常见合法简化**：不会引起歧义时可省略合并节点；多条流出箭头可从菱形同一个角出发；若 `n` 条路径中已有 `n-1` 条写了条件，最后一条可省略 `[else]`。

3. **并行路径（Parallel Paths）**：
   - **分叉节点（Fork）** 与 **汇合节点（Join）** 都用一条**粗实线横条或竖条（Bar）**表示。
   - 分叉表示开启多条**并发（同时进行）**的控制流；汇合表示等待并行流结束。
   - **核心规则**：分叉出去的**所有并行路径必须全部执行完毕**，流程才能继续离开汇合节点往下走。

下面用一个“电商用户浏览与结账”的 Mermaid 流程图示意线性、条件分支和并行控制流（标准手绘 UML 中，分叉和汇合画作粗实线横条）：

```mermaid
flowchart TD
    Start(("● 开始")) --> Browse["打开商品页"]
    Browse --> Fork["=== 分叉 Fork ==="]
    Fork --> UserView["用户浏览商品详情"]
    Fork --> LogData["系统后台记录浏览日志"]
    UserView --> Join["=== 汇合 Join（两者均完成） ==="]
    LogData --> Join
    Join --> Decision{"是否下单？"}
    Decision -->|"[购买]"| Pay["支付订单"]
    Decision -->|"[放弃]"| ExitStep["退出页面"]
    Pay --> Merge{"合并"}
    ExitStep --> Merge
    Merge --> EndNode(("◉ 结束"))
```

### 泳道与耙符号/Swimlanes and Rakes

当业务流程变大、涉及多个角色时，基础活动图很容易乱成一团。UML 提供了两个中级工具帮你拆解复杂度：

1. **泳道（Swimlanes）**：
   - 把整张活动图划分为若干个并排的“泳道”分区，每个泳道顶部标明一个角色或组件（如“顾客”、“点单系统”、“后厨”）。
   - 把动作放进对应泳道里，读者一眼就能看出**“哪一步是谁负责执行的”**以及职责是在哪里交接的。

```mermaid
flowchart LR
    subgraph Customer["顾客"]
        A1["提交订单"] --> A2["完成付款"]
    end
    subgraph System["点单系统"]
        B1["校验库存并锁单"] --> B2["生成出餐单"]
    end
    subgraph Kitchen["后厨"]
        C1["制作餐品"] --> C2["通知取餐"]
    end
    A1 --> B1
    B1 --> A2
    A2 --> B2
    B2 --> C1
```

2. **耙符号（Rakes）**：
   - 当某个动作内部其实包含一整套复杂子流程时，如果全部塞进主图会让主图过于臃肿。
   - 此时可以在该动作的圆角矩形右下角画一个三齿钉耙状的小符号（Rake），表示“**该动作的详细步骤另画在一张子活动图中**”。例如在“蛇梯棋”主活动图中，给 `Move piece`（移动棋子）动作标上耙符号，再单独画一张子活动图展开“掷骰子 → 前进 → 判断是否踩到蛇头或梯脚”。

---

## UML 时序图/UML Sequence Diagrams

**UML 时序图（Sequence Diagram, SD）** 用来捕捉在**某一个具体场景（Specific Scenario）**下，系统中的多个实体（用户、组件或对象）之间如何按时间先后顺序互相发送消息与协作。

### 基础记法：生命线、激活条与消息箭头/Lifelines, Activation Bars, and Arrows

先看一段简单的 Java 代码及其对应的时序图，感受“代码 → 时序图”的直观映射：

```java
class Step {
    public void init() {
        System.out.println("Step initialized.");
    }

    public boolean isValid() {
        return true;
    }

    public void execute() {
        System.out.println("Step executed!");
    }
}

class Workflow {
    public Step executeStep(Step step) {
        step.init();
        if (step.isValid()) {
            step.execute();
        }
        return step;
    }
}

public class SequenceDemo {
    public static void main(String[] args) {
        Workflow wf = new Workflow();
        Step s = new Step();
        wf.executeStep(s);
    }
}
```

**预期输出**：

```text
Step initialized.
Step executed!
```

对应的 UML 时序图如下（时间从上往下流逝）：

```mermaid
sequenceDiagram
    actor Caller as "调用方"
    participant wf as "wf:Workflow"
    participant s as "step:Step"

    Caller->>+wf: executeStep(step)
    wf->>+s: init()
    s-->>-wf: return
    wf->>+s: isValid()
    s-->>-wf: true
    opt [isValid == true]
        wf->>+s: execute()
        s-->>-wf: return
    end
    wf-->>-Caller: step
```

读图与画图时，必须记牢以下 5 条基础规则：

1. **参与者与生命线（Participant & Lifeline）**：
   - 顶部方框表示参与者（对象），命名格式为 `对象名:类名`（如 `wf:Workflow`），或者匿名实例 `:TextUi`；若同类型有多个实例，则需起名区分（如 `ui1:TextUi`、`ui2:TextUi`）。
   - **重要细节**：与 [[SE/07 UML 静态结构建模 - UML Structural Modeling|对象图]] 不同，**时序图顶部方框里的对象名和类名不加下划线**！
   - 方框下方垂直延伸的虚线称为**生命线（Lifeline）**，代表对象随时间推移而存在。
2. **调用箭头与返回箭头**：
   - **方法调用**用**实线箭头**；**方法返回**用**虚线箭头**。
   - **同步调用（Synchronous）**（调用方必须阻塞等待被调用方法返回，绝大多数 Java 普通方法调用均属此类）使用**实心三角箭头**；**异步调用（Asynchronous）**（调用方发出后不等待，继续往下走）使用开放线型箭头。
3. **激活条（Activation Bar）**：
   - 生命线上叠加的细长矩形条，表示该对象的某个方法正在执行。
   - **两大常见错误**：
     - **激活条过长**：激活条在调用箭头还没到达前就已经开始，或者方法都已经返回了激活条还在往下画。
     - **激活条断裂**：同一个方法在执行中途调用了别的方法，此时它自己仍在栈上等待返回，激活条必须保持完整连续，不能在中间断开。

### 进阶记法：对象创建、销毁、自调用与静态方法/Creation, Deletion, Self-Invocation, and Static Calls

1. **对象创建（Object Creation）**：
   - 表示调用构造方法 `new X()` 时，创建箭头直接指向新对象顶部方框的**左侧边**（该方框下移到创建发生的那一行，而不是排在图最顶行），随后紧跟构造函数的激活条。
2. **对象销毁（Object Deletion）**：
   - 在生命线末端画一个大写的 **`X`**，表示对象在此处停止存在。
   - 即使在 Java 这样没有 `delete` 关键字、依靠自动垃圾回收（Garbage Collection）的语言中，也可以用 `X` 标注**对象不再被任何变量引用、已经准备好被垃圾回收的时刻**（例如方法内的局部变量在方法返回时）。
3. **自调用（Self-Invocation）与回调（Callback）**：
   - 当对象的 `markCellAt()` 调用它自己的 `updateState()` 时，画一条从自己激活条出发、绕一小圈再指回自己生命线的箭头，并在右侧略微错位叠加一个子激活条。
   - 当 `Book.write()` 调用 `Chapter.getText()`，`Chapter` 在执行过程中又反过来调用 `Book.getAuthor()` 时，这就是**回调（Callback）**，同样在 `Book` 的原激活条右侧叠加一个嵌套激活条。
4. **调用静态方法（Static Method Calls）**：
   - `static`（类级）方法的接收者是**类本身**，而不是某个对象实例。因此顶部参与者框里不写 `:Person`，而是用 `<<class>>` 标注为类本身（如 `<<class>> Person`）。

```mermaid
sequenceDiagram
    participant main as "m:Main"
    participant PersonClass as "<<class>> Person"
    participant p as "p:Person"

    main->>+PersonClass: getMaxAge()
    PersonClass-->>-main: 120
    create participant d as "d:Dish"
    main->>+d: new Dish()
    d-->>-main: d
    main->>+p: markReady()
    p->>+p: updateState()
    p-->>-p: return
    p-->>-main: return
    destroy d
    main-x d: 不再引用（可被 GC 回收）
```

> [!TIP]
> **画链式/复合调用前的黄金技巧——先展开（Unroll）！**
> 遇到 `new Book().add(new Chapter());` 或 `person.getAddress().printStreet();` 这种写在一行里的嵌套/链式调用，新手很容易画错谁调了谁。正确做法是**先在草稿纸上把它拆成带临时变量的普通语句**，再逐行画成时序图：
> ```java
> // 原句：person.getAddress().printStreet();
> // 展开后：
> Address a = person.getAddress(); // 1. 当前调用者向 person 调用 getAddress()，拿回 a
> a.printStreet();                 // 2. 当前调用者再向 a 调用 printStreet()
> ```
> 注意：调用 `printStreet()` 的发起方是**当前代码所在对象**，而不是 `person`！

### 组合片段与最小记法/Combined Fragments and Minimal Notation

为了在时序图里表达循环、条件分支、并发或子图复用，UML 提供了带左上角标签的矩形框——**组合片段（Combined Fragments）**：

| 片段标签 | 含义与对应逻辑 | 关键规则与提示 |
| :---: | :--- | :--- |
| **`loop`** | 循环（`for` / `while`） | 标注循环条件，例如 `[until game won or lost]` |
| **`alt`** | 互斥多分支（`if / else if / else`） | 用虚线分隔各分支；**核心规则：每次最多只能执行 1 个分支**（可以 0 个执行，绝不允许同时执行多个） |
| **`opt`** | 可选分支（单分支 `if`） | 满足守卫条件时执行内部交互，否则跳过 |
| **`par`** | 并行执行（并发路径） | 多块交互同时进行；在 Java 中通常意味着需要**多线程**实现 |
| **`ref`** | 引用框（Reference Frame） | 把一段复杂交互抽成另一张独立时序图，在主图中只放一个写着子图标题的 `ref` 框，避免主图爆炸 |

下面演示 `loop`、`alt`、`opt` 和 `ref` 的综合用法：

```mermaid
sequenceDiagram
    participant Logic as ":Logic"
    participant Minefield as ":Minefield"
    participant Cell as ":Cell"
    participant Timer as ":Timer"

    loop [for each cell position]
        Logic->>+Minefield: setupCell(x, y, hasMine)
        alt [hasMine == true]
            Minefield->>+Cell: setMine()
            Cell-->>-Minefield: return
        else [else]
            Minefield->>+Cell: setAdjacentCount(n)
            Cell-->>-Minefield: return
        end
        Minefield-->>-Logic: return
    end

    opt [isFirstMove]
        Logic->>+Timer: start()
        Timer-->>-Logic: return
    end

    ref over Logic, Minefield: get minefield appearance（详见子时序图）
```

**最小记法（Minimal Notation）**：
- 画时序图不是为了考美术，而是为了**高效传达设计**。
- 在不会造成歧义、不丢失当前关心信息的前提下，可以省略激活条和返回箭头，可以把不关心的参数缩写为 `foo(...)`，甚至用简短的自然语言描述操作，让图形干净利落。

---

## 用类图与时序图协同推演设计/Modeling a Solution Together

在实际开发中，[[SE/07 UML 静态结构建模 - UML Structural Modeling|类图]] 和**时序图**是一对形影不离的搭档。在真正敲代码之前，你可以用它们反复互相校验设计方案。

以 SE-EDU 经典的**扫雷游戏（Minesweeper）**为例：假设你初步构想了四个类：`TextUi`（命令行界面）、`Logic`（游戏核心逻辑）、`Minefield`（雷区）和 `Cell`（单个格子）。动工前，你有三个疑问：

1. 这套类结构真的能跑通所有游戏功能吗？
2. 每个类究竟需要对外提供哪些方法（API）？
3. 还需不需要增加新的辅助类？

**推演过程**：
- **第一步**：画“玩家输入 `newgame` → `TextUi` → `Logic` → `Minefield`”的时序图。画到一半你立刻发现：`TextUi` 要把雷区打印出来，必须知道雷区的宽 `W` 和高 `H`，以及每个格子的显示外观——于是自然推导出 `Logic` 需要提供 `newGame()`、`getWidth()`、`getHeight()`、`getAppearanceOfCellAt(x, y)` 等方法，且 `TextUi` 不必直接碰到底层的 `Cell` 对象（降低了 [[SE/06 软件设计与核心基础 - Software Design Fundamentals|耦合（Coupling）]]）。
- **第二步**：画“玩家反复输入 `mark` / `clear` 直到胜负已分”的时序图，推导出 `Logic` 还需要 `markCellAt(x, y)`、`clearCellAt(x, y)` 和 `getGameState()`。
- **第三步**：比较备选方案。比如 `getGameState()` 有两种实现思路：① 每次查询时 `Logic` 现去问 `Minefield`；② 每次操作后 `Logic` 自己调用 `updateState()` 缓存状态。画两张小草图一对比，优劣一目了然。
- **第四步**：发现“随机布雷配置”太复杂或需要新增“计时器”功能时，在时序图中引入 `ConfigGenerator` 和 `Timer`，再同步更新回类图。

> [!TIP]
> 在做组件设计时，完全不需要给每个细节都画一套精雕细琢的 UML 大图。把图当成**草稿纸上的思维工具**：当你不确定类该定义什么方法，或者不确定对象之间能不能顺畅协作时，随手画几笔时序图草图验证一下即可。

---

## 用例图、状态机图与其他行为图/Use Case, State Machine, and Other Behavior Diagrams

除了活动图和时序图，还有两种极其常见的行为图和三种进阶行为图需要了解核心用途。

### 用例图/Use Case Diagrams

**用例图（Use Case Diagram）** 从宏观视角展示了**系统的功能（用例，Use Cases）与外部用户角色（参与者，Actors）之间的映射关系**——即“谁能用这个软件干哪些事”。（关于如何用文字详写每个用例的主流程与异常扩展，见 [[SE/05 需求规格说明 - Specifying Requirements|需求规格说明]]。）

标准记法要点：
- **小人图标**：参与者（Actor），代表与系统交互的人类角色或外部系统（如 `Customer`、`Staff`）。
- **矩形框**：系统边界（System Boundary），框内是系统提供的功能。
- **椭圆**：用例（Use Case），用动词短语命名（如 `Buy ticket`、`Set price`）。
- **`<<include>>` 虚线箭头**：表示某个用例必然包含另一个公共子用例（例如 `Set schedule` 和 `Set price` 都会包含 `Upload` 上传操作）。

```mermaid
flowchart LR
    Customer(["顾客 Customer"])
    Staff(["管理员 Staff"])

    subgraph TicketMachine["售票机系统 Ticket Machine"]
        UC1(("买票 Buy ticket"))
        UC2(("设置班次 Set schedule"))
        UC3(("设置票价 Set price"))
        UC4(("上传数据 Upload"))
    end

    Customer --- UC1
    Staff --- UC2
    Staff --- UC3
    UC2 -.->|"<<include>>"| UC4
    UC3 -.->|"<<include>>"| UC4
```

### 状态机图/State Machine Diagrams

当一个对象对**同一个事件**的反应，取决于它**当前正处于什么状态**时，这种行为就叫做**状态依赖行为（State-Dependent Behavior）**。

举个 SE-EDU 的经典生活例子：你按下 CD 播放机的“弹出（Eject）”按钮，机器会怎么反应？
- 如果托盘已经打开 → 什么都不做；
- 如果托盘正在打开中途 → 继续把它完全打开；
- 如果托盘关着且正在放歌 → 先停止播放，再打开托盘；
- 如果托盘关着且没放歌 → 直接打开托盘；
- 如果托盘正在关闭中途 → 等它完全关上后立刻再打开。

如果这类状态切换逻辑很复杂，就可以用 **UML 状态机图（State Machine Diagram, SMD，又称状态图 State Diagram）** 来刻画。它把单个对象的生命周期建模为有限个状态，标明触发状态转换的事件与动作。

**状态机图 vs 时序图的核心区别**：
- **时序图**：每次只描述**一个具体场景**里，**多个对象**之间的交互。
- **状态机图**：描述**单个对象**在**完整生命周期**内的所有状态以及响应事件的迁移规律。

下面用 Mermaid 状态图展示扫雷游戏的生命周期状态机：

```mermaid
stateDiagram-v2
    [*] --> READY : 初始化完成
    READY --> IN_PLAY : newGame()
    IN_PLAY --> WON : 挖开所有非雷格
    IN_PLAY --> LOST : 踩到地雷
    WON --> IN_PLAY : newGame()
    LOST --> IN_PLAY : newGame()
    WON --> [*] : 退出游戏
    LOST --> [*] : 退出游戏
```

### 其他行为图速览/Other Behavior Diagrams Overview

1. **通信图（Communication Diagram）**：与时序图表达等价的交互信息，但弱化了从上到下的时间轴，转而用节点连线加序号（`1:`、`2:`）**突出参与者之间的数据连接关系**。
2. **交互概览图（Interaction Overview Diagram）**：活动图与时序图的结合体——用活动图的分支/循环框架串联起一个个小型的时序图片段。
3. **定时图（Timing Diagram）**：专门聚焦**精确的时间约束**（例如某个状态至少持续 50ms、必须在 200ms 内完成响应），常见于嵌入式或实时系统。

---

## 新手常见误区/Common Pitfalls

1. **在时序图顶部给对象名加下划线，或把激活条画得过长/中途断开**
   - 记住对比口诀：**对象图有下划线，时序图无下划线**。激活条必须精准始于调用箭头到达的那一点，连续覆盖整个方法执行期，并在返回箭头发出时立刻结束。
2. **混淆活动图里的“分支/合并（菱形）”与“分叉/汇合（粗横条）”**
   - 菱形表示**多选一**（互斥条件，有且仅有一条成立）；粗横条表示**同时做**（并行执行，且汇合处必须等所有并行分支全部完成才能继续）。
3. **误以为时序图的 `alt` 框可以同时命中多个分支**
   - `alt` 框对应编程语言中的 `if / else if / else`，**每次最多只能执行 1 个分区**（所有条件都不满足时可以 0 个执行，但绝不能同时执行两个分区）。
4. **画链式调用时序图时，直接把调用箭头从中间对象发出去**
   - 例如执行 `person.getAddress().printStreet()`，并不是 `person` 去调用 `printStreet()`，而是当前调用方先拿到返回的 `Address` 对象 `a`，再由**当前调用方**去调用 `a.printStreet()`。养成先展开（Unroll）代码的习惯就能彻底避开这个坑。
5. **在 Java 项目里以为永远用不到时序图的对象销毁符号 `X`**
   - 虽然 Java 有自动垃圾回收机制、没有显式 `delete`，但当你需要清晰表达“某对象此时已失去所有引用、进入可回收状态”时，依然可以在生命线末端使用 `X`。

## 跨领域实操联动/Cross-Domain Practice Links

- **Draw.io 手把手画动态行为图**：[[Drawio/04 泳道图与活动图 - Swimlane and Activity Diagrams|04 泳道图与活动图]] · [[Drawio/05 状态机图 - State Machine Diagrams|05 状态机图]] · [[Drawio/06 时序图 - Sequence Diagrams|06 时序图]] · [[Drawio/08 用例图 - Use Case Diagrams|08 用例图]]
- **C# 枚举状态机代码落地**：[[CSharp/19 枚举与状态机 - Enums and State Machines|CSharp 19：枚举与状态机（Enums and State Machines）]]

---

参考资料：SE-EDU（Software Engineering for Self-Directed Learners）动态行为建模章节（Modeling Behaviors、Modeling a Solution、UML Activity Diagrams、UML Sequence Diagrams、Use Case Diagrams、State Machine Diagrams）；Martin Fowler, *UML Distilled*。
