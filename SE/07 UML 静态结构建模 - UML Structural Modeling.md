---
domain: SE
type: concept
status: done
tags: [软件工程]
---

# UML 静态结构建模/UML Structural Modeling

想象你要给朋友介绍一座商场的布局：如果只靠嘴说“一楼东边是奶茶店，奶茶店旁边是电梯，二楼正对电梯是书店……”，听的人很快就会晕头转向；但如果你拿出一张平面楼层图，对方三秒钟就能看懂。

在软件工程中，代码就像商场里的一砖一瓦，读几千行代码去猜“有哪些类、谁引用了谁”非常费劲。**UML（Unified Modeling Language，统一建模语言）** 就是软件界的“通用工程图纸”，而**静态结构建模（Structural Modeling）** 专门用来画软件的“骨架”——系统里有哪些类、对象、组件，以及它们彼此是怎么连接在一起的。

当你刚做完需求分析想理清业务概念，或者准备动手写代码前想和队友对齐类的划分与关系时，就可以用到本专题的静态结构图。

---

## 模型与 UML 概述/Models and UML Overview

### 什么是模型及其用途/What Is a Model and How It Is Used

**模型（Model）** 是对现实或软件中某个复杂事物的简化表示。它刻意省略了不重要的细节，只抓住当前关心的某一方面——因此，模型本质上就是一种 [[SE/06 软件设计与核心基础 - Software Design Fundamentals|抽象（Abstraction）]]。

因为一张图不可能装下软件的全部信息，我们通常需要**多张不同的模型**来从不同侧面描述同一个系统（例如：用类图看静态骨架，用时序图看运行时的消息交互）。在软件开发中，模型主要有三大用途：

1. **用于分析（Analysis）**：在写代码前理清复杂的**问题域（Problem Domain，即软件所处并要解决问题的真实业务环境）**，或推演软件解决方案该如何设计。
2. **用于沟通（Communication）**：作为团队讨论与技术文档的视觉工具，帮助架构师、开发者、业务分析师和客户达成一致。
3. **作为施工蓝图（Blueprint）**：资深工程师先画出设计模型，交由开发者照图实现，甚至由工具辅助生成代码。
   - 延伸概念：**模型驱动开发（Model-Driven Development, MDD）** 是一种把模型作为核心工程产物的开发方式，先建立表达力极强的模型，再借助自动化/半自动化工具生成不同平台或语言的代码。它很有前景，但工具链门槛较高，在日常项目中并不总是首选。

### UML 家族分类/UML Diagram Categories

**统一建模语言（Unified Modeling Language, UML）** 由软件建模领域的三位大师 James Rumbaugh、Grady Booch 和 Ivar Jacobson（合称“三友 Three Amigos”）将各自的方法统一而成，是目前软件行业最通用的图形化建模记法。

UML 图主要分为两大阵营：

- **结构图（Structure Diagrams）**：描述系统的**静态结构**（“有哪些零件、怎么拼装”），包括类图、对象图、包图、组件图、部署图、组合结构图等——这是**本专题**的重点。
- **行为图（Behavior Diagrams）**：描述系统的**动态行为**（“程序跑起来怎么流转、怎么交互”），包括活动图、时序图、用例图、状态机图等——详见 [[SE/08 UML 动态行为建模 - UML Behavioral Modeling|UML 动态行为建模]]。

---

## 概念类图与面向对象领域模型/Conceptual Class Diagrams (OODMs)

在真正设计软件代码里的类之前，你往往需要先搞清楚“现实业务世界里有哪些概念、它们是什么关系”。这种对问题域建立模型的过程叫做**领域建模（Domain Modeling）**。

在面向对象开发中，用来描绘问题域中概念及其静态关系的 UML 类图称为**概念类图（Conceptual Class Diagram, CCD）**，常被称为**面向对象领域模型（Object-Oriented Domain Model, OODM）**。

### 概念类图与软件设计类图的区别/CCD vs. Design Class Diagram

概念类图本质上是**轻量级的类图**，有三条必须牢记的边界：

1. **只包含问题域概念，不包含解决方案类**：例如在开发在线书店时，`Book`、`Customer`、`Order` 属于问题域，可以出现在概念类图里；但 `DatabaseConnection`、`HttpRequestParser` 属于软件实现技术，**不应**出现在概念类图中。
2. **只表达结构，不表达行为**：要展示流程或交互，应使用 [[SE/08 UML 动态行为建模 - UML Behavioral Modeling|活动图或时序图]]。
3. **记法更精简**：概念类图是类图记法的子集，通常**省略方法（Operations）和可导航性箭头（Navigability）**，只关注概念实体、核心属性和彼此关联。

### 示例：蛇梯棋领域模型/Example: Snakes and Ladders OODM

假设规则如下：2 名及以上玩家在一张包含 100 个格子的棋盘上玩蛇梯棋，共用 1 颗骰子；每位玩家拥有 1 枚棋子；棋盘上有若干条蛇（从蛇头滑到蛇尾）和梯子（从梯脚爬到梯顶）；最先到达第 100 格的玩家获胜。

```mermaid
classDiagram
    class Game
    class Player {
        name
    }
    class Board
    class Square {
        number
    }
    class Die
    class Piece
    class Snake
    class Ladder

    Game "1" -- "2..*" Player : played by
    Game "1" -- "1" Board : uses
    Game "1" -- "1" Die : uses
    Player "1" -- "1" Piece : owns
    Board "1" -- "100" Square : contains
    Piece "*" -- "1" Square : stands on
    Snake "*" -- "1" Square : head at
    Snake "*" -- "1" Square : tail at
    Ladder "*" -- "1" Square : foot at
    Ladder "*" -- "1" Square : top at
```

可以看到，图中没有任何 `GameController` 或 `ConsolePrinter` 这类代码实现类，也没有方法名和引用方向箭头，完全忠实于现实游戏规则。

---

## UML 类图基础/UML Class Diagrams - Basic

**UML 类图（Class Diagram）** 是软件行业使用频率最高的图，用来描述面向对象软件解决方案的**静态类结构**（哪些类存在、类里有什么成员、类与类之间如何关联）。注意：类图描述的是“规则与结构”，不描述运行时的先后执行顺序。

### 类的表示法/Class Notation

一个标准的 UML 类用三格矩形表示，从上到下依次为：

1. **类名栏（Class Name）**
2. **属性栏（Attributes）**：格式通常为 `[可见性] 名称: 类型 = 默认值`
3. **操作/方法栏（Operations）**：格式通常为 `[可见性] 方法名(参数名: 参数类型): 返回类型`

**关于省略与排列的规则**：
- 属性栏永远位于操作栏上方；所有属性放在同一个属性栏内，所有操作放在同一个操作栏内。
- 如果某些细节对当前图表目的不重要，可以省略部分属性/方法，甚至直接省略整个属性栏或操作栏（只画一个类名方框）。

**可见性（Visibility）符号与 Java 对照**：

| UML 符号 | 含义 | Java 关键字 |
| :---: | :--- | :--- |
| `+` | 公有（Public） | `public` |
| `-` | 私有（Private） | `private` |
| `#` | 受保护（Protected） | `protected` |
| `~` | 包私有（Package Private） | 省略修饰符（默认包访问权限） |

> [!WARNING]
> **UML 中没有“默认可见性”！** 如果类图里某个属性或方法前面没有写 `+`/`-`/`#`/`~`，并不代表它是 `public` 或 `private`，而是表示“**可见性未指定（Unspecified）**”（例如尚未决定或当前图不关心）。

**类级成员（静态成员，Class-Level Members）**：
- 在标准 UML 类图中，属于整个类而不是单个对象的静态属性和静态方法（Java 中的 `static` 成员），通过**加下划线（Underline）**来标识（在 Mermaid 类图中常用尾部 `$` 符号渲染下划线）。

**示例：带可见性与静态成员的 `Table` 类与对应 Java 代码**

```mermaid
classDiagram
    class Table {
        -int totalTables$
        -int number
        -Chair[] chairs
        +getTotalTables()$ int
        +getNumber() int
        +setNumber(n: int) void
    }
```

对应的 Java 代码如下（你可以将它放进任意 Java 项目中编译运行）：

```java
class Chair {
    private String color;

    public Chair(String color) {
        this.color = color;
    }
}

class Table {
    private static int totalTables = 0; // 静态属性（UML 中加下划线）
    private int number;
    private Chair[] chairs;

    public Table(int number, Chair[] chairs) {
        this.number = number;
        this.chairs = chairs;
        totalTables++;
    }

    public static int getTotalTables() { // 静态方法（UML 中加下划线）
        return totalTables;
    }

    public int getNumber() {
        return number;
    }

    public void setNumber(int n) {
        this.number = n;
    }
}
```

### 关联及其四种装饰/Associations and Decorations

在面向对象系统中，最基本的类间关系是**关联（Association）**（详见 [[SE/02 面向对象基础与类间关系 - OOP Basics and Associations|面向对象基础与类间关系]]），在类图中用一条**实线（Solid Line）**连接两个类。为了表达更丰富的信息，可以在关联线上添加四种可选装饰：

1. **关联标签（Association Labels）**：写在连线中段，说明关系的业务含义（例如 `uses`、`manages`）。标准 UML 常在文字旁加一个小实心三角（`▶` 或 `◀`）指明阅读方向，例如 `Admin —— uses ▶ —— Student` 读作“Admin 使用 Student”。
2. **关联角色（Association Roles）**：写在连线贴近某一端的位置，标明该端对象在这段关系中扮演的角色，往往直接对应代码中的**字段/变量名**。当同一对类之间存在**多条不同关联**时，角色名尤其关键（例如 `Flight` 与 `Airport` 之间可以有 `departureAirport`、`arrivalAirport`、`backupAirport` 三条关联）。
3. **可导航性（Navigability）**：用实线端部的**普通箭头头部（Arrowhead）**表示引用方向。
   - 单向 `Logic --> Minefield`：`Logic` 对象持有 `Minefield` 对象的引用，但 `Minefield` 不认识 `Logic`。
   - 双向 `Man <--> Dog`（或在两边都画箭头）：双方互相持有对方的引用。
   - **细节辨析**：决定“这是关联”的是**实线**，而**箭头头部本身**只是附加在关联上的可导航性标注。
4. **多重性（Multiplicity）**：标在关联线两端，表示“本端的 1 个对象，最多和最少可以关联到**另一端**的多少个对象”。
   - `0..1`：可选（0 个或 1 个）
   - `1`：必选且唯一（任何时候都必须恰好关联 1 个）
   - `*` 或 `0..*`：任意数量（0 个或多个）
   - `n..m`：闭区间范围，如 `2..5`、`1..*`（至少 1 个）、`0..5`（最多 5 个）

> [!WARNING]
> **UML 同样没有“默认多重性”！** 关联线两端如果没有写数字，表示“多重性未指定”，**绝不等于默认为 1**。

下面用 Mermaid 类图综合展示这四种装饰：

```mermaid
classDiagram
    class Admin {
        -List~Student~ charges
    }
    class Professor
    class Student

    Professor "1 supervisor" <-- "0..5" Student : supervised by
    Admin "0..*" -- "0..*" Professor : handles
    Admin "1" --> "*" Student : manages
```

读法检查（注意从一端读向另一端）：
- 1 名 `Student` 必须由恰好 `1` 名 `Professor`（角色 `supervisor`）指导，且 `Student` 持有对 `Professor` 的引用。
- 1 名 `Professor` 最多指导 `5` 名 `Student`，也可以指导 `0` 名（`0..5`）。
- 1 名 `Admin` 可以管理任意数量（`*`）的 `Student`，并持有指向 `Student` 的引用。

### 关联改写为属性/Associations as Attributes

除了画连线之外，UML 还允许把关联直接写成类框里的**属性**，格式为：

`name: type [multiplicity] = default value`

例如，`Piece` 到 `Square` 的 `0..1` 关联可以写成 `Piece` 的一条属性：`isOn: Square [0..1] = null`；`Board` 包含 `100` 个 `Square` 可以写成 `squares: Square [100]`。

> [!CAUTION]
> **核心红线：同一条关联只能“画成连线”或“写成属性”二选一，绝对不能既画了关联线又在类框里重复写出对应属性！** 实战中通常**优先画成关联线**，因为一眼就能看出类与类之间的连接关系。

---

## UML 类图进阶与高级/UML Class Diagrams - Intermediate and Advanced

除了普通关联，类图还需要精确区分继承、整体-部分关系、临时依赖，以及接口、抽象类、枚举和关联类。这部分与 [[SE/02 面向对象基础与类间关系 - OOP Basics and Associations|OOP 类间关系]] 和 [[SE/03 继承、接口与多态 - Inheritance, Interfaces, and Polymorphism|继承、接口与多态]] 一一对应。

### 类间核心关系记法总览/Core Class Relationship Notations

| 关系类型 | UML 线型与箭头 | Mermaid 语法 | 核心含义与注意事项 |
| :--- | :--- | :--- | :--- |
| **继承（Inheritance）** | 实线 + 空心三角指向父类 | `Parent <\|-- Child` | `is-a` 关系；SE-EDU 注：三角空心/实心不改变语义，但惯例用空心三角 |
| **接口实现（Realization）** | 虚线 + 空心三角指向接口 | `Interface <\|.. Impl` | 类承诺实现接口定义的全部方法 |
| **组合（Composition）** | 实线 + **实心菱形（`◆`）**在整体端 | `Whole *-- Part` | 强“整体-部分”关系，生命周期绑定（如 `Book` 销毁时 `Chapter` 一并销毁） |
| **聚合（Aggregation）** | 实线 + **空心菱形（`◇`）**在整体端 | `Whole o-- Part` | 弱“整体-部分”关系，部分可独立存在（如 `Club` 与 `Person`） |
| **依赖（Dependency）** | 虚线 + 普通箭头指向被依赖类 | `Client ..> Supplier` | 临时使用关系（如局部变量、参数、静态常量） |

> [!TIP]
> **组合 vs 聚合的实战建议**：组合（`◆`）与聚合（`◇`）在很多业务场景中界限非常模糊。经典教材 *UML Distilled*（Martin Fowler 著）甚至建议直接省略空心菱形的聚合符号，用普通关联替代，因为滥用聚合符号往往带来更多争议而非清晰度。

> [!IMPORTANT]
> **避免冗余的依赖箭头**：因为“关联”和“继承”本身就已经天然隐含了依赖关系，所以**如果 A 和 B 之间已经画了实线关联（A 指向 B）或继承（A 继承 B），绝对不要再多此一举补画一条 A 指向 B 的虚线依赖箭头**。只有在依赖关系未被其他连线表达时（例如 `ScoreBoard` 的某个方法临时把 `Player` 当参数传进来，但并不将其保存为成员变量），才画虚线依赖箭头。

### 特殊类实体与关联类/Special Classifiers and Association Classes

1. **抽象类与抽象方法（Abstract Classes & Methods）**：
   - 使用*斜体*，或更推荐直接标注 `{abstract}` 关键字（手绘或普通字体下斜体容易看漏）。
2. **接口（Interfaces）**：
   - 在类名上方标注 `<<interface>>`。实现该接口的类用虚线空心三角指向接口。
3. **枚举（Enumerations）**：
   - 在类名上方标注 `<<enumeration>>`，下方直接列出枚举常量（如 `RED`、`GREEN`、`BLUE`）。
4. **泛型类（Generic Classes）**：
   - 在标准 UML 中通过在类框右上角加虚线小框写类型参数（如 `T`）表示；绑定具体类型（如 `Goo extends Foo<String>`）时，可用带 `<<bind>>` 和 `<T -> String>` 的依赖箭头说明。
5. **关联类（Association Classes）**：
   - 当两个类之间的“关联本身”需要保存属性或行为时使用。例如 `User` 借阅 `Book` 时，“借出日期 `borrowDate`”和“应还日期 `dueDate`”既不属于人本身，也不属于书本身，而是属于“这次借阅关系”。
   - 在标准 UML 中，关联类通过一条**虚线**挂接在两个类的关联线中点上。（在 Mermaid 中可通过说明或中继类示意，标准手绘/PlantUML 中直接虚线连到关联线中点。）

下面用一张综合 Mermaid 类图演示上述所有进阶元素：

```mermaid
classDiagram
    class SalariedStaff {
        <<interface>>
        +calculatePay() double
    }

    class Staff {
        <<abstract>>
        -String name
        +getName() String
        +getRole()* String
    }

    class AcademicStaff {
        +calculatePay() double
        +getRole() String
    }

    class Department
    class Book
    class Chapter

    class MembershipStatus {
        <<enumeration>>
        ACTIVE
        SUSPENDED
    }

    class SalaryPrinter {
        +printSlip(staff: SalariedStaff) void
    }

    SalariedStaff <|.. AcademicStaff : implements
    Staff <|-- AcademicStaff : extends
    Department o-- AcademicStaff : aggregation
    Book "1" *-- "1..*" Chapter : composition
    AcademicStaff --> MembershipStatus
    SalaryPrinter ..> SalariedStaff : depends on
```

---

## 注释、约束与构造型/Notes, Constraints, and Stereotypes

当标准图形符号不足以表达某条业务规则或设计意图时，UML 提供了三种灵活的补充机制：

1. **UML 注释（UML Notes）**：
   - 外观是一个右上角折角的矩形，用来补充文字解释。它可以单独放在图的一角说明全局背景，也可以用虚线连接到某个具体的类或连线上。
2. **约束（Constraints）**：
   - 写在花括号 `{ }` 内的规则条件（通常放在注释框内或紧挨着相关元素），用来限定模型必须满足的条件。约束可以用自然语言写（例如 `{age >= 18}`、`{playerCount <= 4}`），也可以用形式化的 **OCL（Object Constraint Language，对象约束语言）** 书写。
3. **构造型（Stereotypes）**：
   - 用双尖括号 `<< >>` 包裹的轻量级扩展标签（如 `<<entity>>`、`<<create>>`、`<<facade>>`），用来在不改变 UML 核心语法的前提下，给类、对象或连线贴上领域或架构角色标签，让读者一眼看懂意图。

> [!IMPORTANT]
> **构造型 vs 内置关键字的细微差别**：`<<interface>>` 和 `<<enumeration>>` 虽然表面上也用了 `<< >>` 符号，但它们在语义上是**内置分类符关键字（Built-in Classifier Kinds）**，决定了元素的真实类型。如果你把一个类上的构造型 `<<entity>>` 删掉，它依然是一个普通类；但如果你把 `<<interface>>` 或 `<<enumeration>>` 删掉，这个元素在语义上就会退化成普通类。

---

## UML 对象图及与类图对比/UML Object Diagrams vs. Class Diagrams

### 什么是对象图/What Is an Object Diagram

如果说类图是“建筑设计蓝图”，那么**对象图（Object Diagram）** 就是大楼盖好投入使用后，在**某一瞬间拍下的一张照片（Runtime Snapshot）**。

它展示的是软件运行到某个具体时刻时，内存里实际存在哪些具体对象、它们的属性当前是什么值，以及它们彼此怎么连着。换句话说，**对象图是类图的实例化（Instantiation）**，因此**同一张类图可以对应许多张不同时刻的对象图**。

### 对象图记法规则/Object Diagram Notation Rules

对象图与类图长得很像，但有非常严格的记法差异：

1. **对象标题必须加下划线并带冒号**：
   - 具名对象：<u>`car1:Car`</u>（表示“名为 `car1` 的 `Car` 类实例”）。
   - 匿名对象：<u>`:Car`</u>（表示“一个未命名的 `Car` 类实例”）。
2. **属性只写当前取值**：
   - 格式为 `属性名 = 当前值`（例如 `size = 3`），**省略可见性符号和类型**（不要写 `+size: int = 3`），因为类型和可见性在类图里已经定义过了。
   - **省略静态（类级）属性**，因为静态属性属于类，不属于单个实例。
   - 若不关心属性值，可省略整个属性栏。
3. **完全省略方法栏**：对象图关注的是“某一瞬间的状态”，不关注操作。
4. **不画多重性、继承、抽象类、接口和依赖**：
   - 对象图里的一条实线代表**两个具体对象之间的一条实际链接**（数量恒为 1），所以绝不写 `*` 或 `0..1` 等多重性。
   - 抽象类和接口不能被实例化，因此不会出现在对象图中。
   - 可导航性箭头（`-->`）依然可以在对象图中保留。
   - 关联标签/角色通常可以省略，除非同一对对象之间存在多种易混淆的关联（例如学生和学科之间同时有“主修 `major`”和“辅修 `minor`”两条关系，此时必须标出角色名或标签）。

### 继承关系在对象图中的关键规则/Inheritance in Object Diagrams

假设类图里 `Employee` 继承自 `Person`。现在要在对象图里画一个名叫 `jake` 的员工对象：

- **错误画法**：画两个方框 <u>`jake:Person`</u> 和 <u>`jake:Employee`</u> 并连起来——错！内存中 `jake` 只是**一个**对象，不是两个对象。
- **正确画法 1**：只画一个方框 <u>`jake:Employee`</u>。
- **正确画法 2**：如果当前图表不关心他具体是不是员工，只把他当普通人看，也可以只画一个方框 <u>`jake:Person`</u>（因为员工本身“就是”一个人）。

### 类图与对象图全面对比/Class Diagram vs. Object Diagram

| 对比维度 | 类图（Class Diagram） | 对象图（Object Diagram） |
| :--- | :--- | :--- |
| **描述视角** | 静态类型定义与通用规则 | 某一具体时刻的运行时对象快照 |
| **节点标题** | 类名（不加下划线、无冒号），如 `Student` | `对象名:类名` 或 `:类名`（**加下划线**），如 <u>`s1:Student`</u> |
| **属性栏** | 可见性 + 名称 + 类型（可含静态属性） | 仅 `名称 = 值`（无可见性、无类型、无静态属性） |
| **方法栏** | 可展示 | **完全省略** |
| **多重性** | 可标注（如 `1`、`0..5`、`*`） | **不标注**（每条连线只连向单个具体对象） |
| **继承/接口/抽象类/依赖** | 可以展示 | **不展示** |
| **对应关系** | 1 张类图定义规则 | 可对应**多张**不同时刻的对象图 |

下面用示意图直观对比一张小型类图和它对应的某一时刻对象快照（注：Mermaid 原生不支持标准 UML 对象图下划线样式，这里用 `flowchart` 模拟对象图框体，手绘或正式文档中请务必给标题加下划线）：

```mermaid
flowchart LR
    subgraph CD["类图（规则）"]
        C1["Professor"] ---|"1 .. 0..5"| C2["Student"]
    end

    subgraph OD["对象图（某时刻快照，标题应加下划线）"]
        O1["p1:Professor\n---\nname = 'Dr. Lin'"] --> O2["s1:Student\n---\nname = 'Alice'"]
        O1 --> O3["s2:Student\n---\nname = 'Bob'"]
    end
```

---

## 其他常见 UML 静态结构图简介/Other UML Structure Diagrams

除了最常用的类图和对象图，UML 还提供了几种面向更高层组织或物理部署的静态结构图（它们常与 [[SE/09 软件架构与架构风格 - Software Architecture and Architectural Styles|软件架构]] 结合使用）：

1. **包图（Package Diagram）**：
   - 用于展示**包（Package，把相关的类、用例等 UML 元素打成一组的容器）**以及包与包之间的依赖关系。当你面对包含上百个类的大型项目时，包图能帮你从宏观上管理模块边界。
2. **组件图（Component Diagram）**：
   - 用于展示系统如何划分为高层次的可替换**组件（Components）**，以及组件之间如何通过提供接口（Provided Interface）和需求接口（Required Interface）彼此连接。
3. **部署图（Deployment Diagram）**：
   - 用于展示系统的**物理拓扑布局**，说清楚“哪一段软件部署并运行在哪一台硬件设备/服务器节点上”（例如浏览器端运行前端页面，应用服务器运行后端服务，独立数据库服务器运行 MySQL）。
4. **组合结构图（Composite Structure Diagram）**：
   - 用于将一个复杂类或组件按层级拆解，展示它内部的部件是如何连接和协作的（例如把 `Car` 拆解为内部相连的 `Engine`、`Transmission` 和 `Wheel` 部件）。

---

## 新手常见误区/Common Pitfalls

1. **同一条关联既画了连线，又在类框里重复写成了属性**
   - 例如画了 `Book ——> Person`（角色 `author`），同时又在 `Book` 的属性栏里写上 `-author: Person`。这是 SE-EDU 明确指出的典型错误：二选一即可，优先画连线。
2. **把“没写多重性”当成默认 1，把“没写可见性”当成默认 public/private**
   - UML 规范里**既没有默认多重性，也没有默认可见性**。没写就仅仅代表“未指定”。
3. **在已经画了关联或继承的两个类之间，再叠加一条虚线依赖箭头**
   - 关联和继承本身就已经蕴含了依赖关系，叠加虚线箭头属于视觉噪音。只有当两个类没有关联也没有继承（例如仅在方法参数或常量中使用对方）时，才画虚线依赖箭头。
4. **把概念类图（OODM）画成代码设计类图**
   - 在概念类图中混入 `DatabaseHelper`、`UIController`、方法列表或箭头方向，会模糊问题域分析与技术实现的界限。
5. **在对象图里为继承关系画出两个对象，或把方法栏和多重性带进对象图**
   - 记住：`Employee extends Person` 的实例 `jake` 在内存中只有一个对象；对象图里不画方法、不画多重性、不写属性类型和可见性，且对象名与类名必须加下划线并带冒号。

## 跨领域实操联动/Cross-Domain Practice Links

- **Draw.io 手把手画类图与六种连线**：[[Drawio/07 类图 - Class Diagrams|Drawio 07：类图（Class Diagrams）]]
- **C# 封装、访问修饰符与属性代码对照**：[[CSharp/10 类与封装 - Classes and Encapsulation|CSharp 10：类与封装（Classes and Encapsulation）]]

---

参考资料：SE-EDU（Software Engineering for Self-Directed Learners）建模与 UML 静态结构章节（Modeling Introduction、Modeling Structures、UML Class Diagrams、UML Object Diagrams、UML Notes、UML Stereotypes、Object vs Class Diagrams）；Martin Fowler, *UML Distilled*；Ian Sommerville, *Software Engineering*。
