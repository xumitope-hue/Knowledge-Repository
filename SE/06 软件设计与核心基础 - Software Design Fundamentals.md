---
domain: SE
type: concept
status: done
tags: [软件工程]
---

# 软件设计与核心基础/Software Design Fundamentals

假设你准备盖一栋两层小楼。如果刚聊完“要三间卧室、一个客厅”（这就是 [[SE/04 需求工程与需求获取 - Requirements Engineering and Elicitation|需求（Requirements）]]），就立刻买砖和水泥开始砌墙，结果很可能是：客厅盖到一半发现没留楼梯口、卫生间水管要穿过大门、承重墙位置不对不得不推倒重来。

写软件也是同样的道理。**软件设计（Software Design）** 就是“先画施工蓝图，再动工写代码”的思考过程。没有设计就直接埋头写几千行代码，程序很快就会变成一团“改一处、崩三处”的意大利面条（Spaghetti Code）。当你已经明确了系统要解决什么问题，准备决定“怎么把程序拆成模块、模块之间怎么协作”时，就进入了软件设计阶段。

---

## 什么是软件设计/What Is Software Design

在软件工程教材 *Software Engineering: Theory and Practice* 中，软件设计被定义为：**将问题转化为解决方案的创造性过程；产出的解决方案本身也称为设计（Design）**。

如果说 [[SE/04 需求工程与需求获取 - Requirements Engineering and Elicitation|需求分析（Requirements Analysis）]] 关注的是“**做什么（What）**”，那么软件设计关注的就是“**怎么做（How）**”。在真实项目中，软件设计通常分为两个互补的层面：

| 设计层面 | 核心关注点 | 常见负责角色 | 生活化类比（以微波炉为例） |
| :--- | :--- | :--- | :--- |
| **产品/外部设计（Product/External Design）** | 设计软件对用户呈现的外部行为与交互体验，确保满足用户需求 | 产品设计师、业务分析师、用户体验（UX）专家、用户代表 | 面板上有几个按钮、屏幕显示什么、开门时自动停止加热 |
| **实现/内部设计（Implementation/Internal Design）** | 设计软件内部如何组织代码、模块与数据，以支撑外部行为 | 软件架构师、软件工程师 | 内部磁控管、电路板、传感器和散热风扇如何布局与联动 |

本专题及后续的 [[SE/07 UML 静态结构建模 - UML Structural Modeling|UML 静态结构建模]]、[[SE/09 软件架构与架构风格 - Software Architecture and Architectural Styles|软件架构]] 与 [[SE/10 设计模式 - Design Patterns|设计模式]]，重点讲解的是软件工程师负责的**实现/内部设计（Implementation/Internal Design）**。

---

## 抽象/Abstraction

### 什么是抽象/What Is Abstraction

人的大脑一次能同时记住和处理的细节非常有限。现实中的软件动辄成千上万行代码，如果不加整理，根本无法同时在脑子里装下每一个变量和每一条指令。

**抽象（Abstraction）** 是应对复杂度的核心技术：**确定当前关心的复杂度层次，只保留与当前视角或当前任务相关的本质信息，隐藏（抑制）这一层次之下更繁琐的内部细节**。

开车时，你只需要知道“踩油门加速、踩刹车减速、打方向盘转弯”，而不需要在开车的同时计算发动机气缸的喷油量和齿轮转速。方向盘和踏板，就是汽车对复杂机械系统的**抽象**。

### 抽象的主要类型与层次/Types and Levels of Abstraction

在编程与软件设计中，抽象最常见的两种基础形式是：

1. **数据抽象（Data Abstraction）**：把底层的零散数据项打包隐藏起来，用更大、更有意义的实体来思考。
   - 例如：在开发“发送系统通知”的模块时，你只需要把对方看作一个 `User`（用户）对象，而不用时刻操心这个用户内部存了多少字段（如生日、密码哈希值、注册时间等）。这些细节对当前任务无关，因此被“抽象掉了”。
2. **控制抽象（Control Abstraction）**：隐藏具体执行步骤与底层控制流程，让我们在更高的层次上表达“要做什么任务”。
   - 例如：在 Java 中调用 `System.out.println("Hello")` 时，你只需要表达“打印文字”，完全不用亲自控制操作系统的标准输出缓冲区、显卡渲染或字符编码转换。

更重要的是，**抽象可以一层一层反复叠加，形成越来越高的抽象层次（Higher Levels of Abstraction）**：

- **数据抽象的层次**：比特（Bit）→ 字节数组（Byte Array）→ 文件（`File`）→ 用户档案（`UserProfile`）。
- **控制抽象的层次**：汇编指令 `MOV` → 打印单个字符 `print(char)` → 打印一行文本 `println(String)` → 运行整局游戏 `execute(Game)`。

此外，抽象不仅限于数据和函数，它贯穿软件工程的各个角落：

- 面向对象中的**类（Class）**是对一组相关数据和行为的抽象（见 [[SE/02 面向对象基础与类间关系 - OOP Basics and Associations|面向对象基础与类间关系]]）。
- **软件架构（Software Architecture）**（即从最高层俯瞰整个系统由哪些大模块组成的蓝图，详见 [[SE/09 软件架构与架构风格 - Software Architecture and Architectural Styles|软件架构与架构风格]]）是对整个软件系统设计的高层次抽象。
- **模型（Model）**（例如用图形描述软件结构或流程的 UML 图，详见 [[SE/07 UML 静态结构建模 - UML Structural Modeling|UML 静态结构建模]]）是对现实或软件某一方面特征的抽象。

---

## 耦合/Coupling

### 什么是耦合/What Is Coupling

如果你家里的台灯插头不是插在插座上，而是直接把电线焊死在墙里的主干线上，那么每次想换一盏台灯，你都得砸墙断电——这就是**耦合太紧**。

**耦合（Coupling）** 衡量的是组件、类、方法或模块之间**相互依赖的程度（Degree of Dependence）**。用更精确的判断标准来说：

> **如果模块 X 依赖于模块 Y，以至于对 Y 的某些修改“可能”需要同时修改 X，那么就称 X 耦合于 Y（X is coupled to Y）。**

请注意关键词是“**可能（may）**”而不是“一定”。比如 `Foo` 类只调用了 `Bar` 类的 `read()` 方法：如果 `Bar.read()` 的参数列表改了，`Foo` 就必须跟着改；但如果只是修改了 `Bar.write()`，`Foo` 不需要改动。尽管如此，只要存在这种“改 Y 可能波及 X”的依赖，`Foo` 就是耦合于 `Bar` 的。

### 为什么应尽量避免高耦合/Why High Coupling Is Discouraged

**高耦合（High Coupling，又称紧耦合 Tight Coupling 或强耦合 Strong Coupling）** 会给软件带来三大麻烦：

1. **维护更困难**：修改一个模块时，会像多米诺骨牌一样触发**涟漪效应（Ripple Effect）**，迫使你去修改一大批依赖它的其他模块。
2. **集成更困难**：模块彼此缠绕在一起，无法分开拼装，必须把所有互相依赖的模块同时集成才能跑起来。
3. **测试与复用更困难**：你想单独验证某个模块是否正常工作（即 [[SE/17 软件测试与自动化测试 - Software Testing and Test Automation|单元测试（Unit Testing）]]，指隔离并测试单个方法或类），或者把它搬到新项目里复用，结果发现不连带搬来另外五个模块它根本编译不过。

下面的对比图直观展示了高耦合设计与低耦合设计的区别：

```mermaid
flowchart LR
    subgraph High["高耦合设计（网状互相依赖）"]
        A1["UI 界面"] <--> B1["游戏引擎"]
        A1 <--> C1["计分板"]
        A1 <--> D1["存档文件"]
        B1 <--> C1
        B1 <--> D1
        C1 <--> D1
    end

    subgraph Low["低耦合设计（清晰的单向协调）"]
        A2["UI 界面"] --> M["核心控制器"]
        M --> B2["游戏引擎"]
        M --> C2["计分板"]
        M --> D2["存档接口"]
    end
```

### 耦合是如何产生的/How Coupling Happens

在日常写代码时，只要满足以下任意一条，类 `A` 就与类 `B` 产生了耦合：

- `A` 直接访问或修改 `B` 的内部结构（例如直接读写 `B` 的非私有字段，这会导致极高的耦合）。
- `A` 和 `B` 共同读写同一个全局变量（Global Variable）。
- `A` 调用了 `B` 的方法。
- `A` 的方法接收 `B` 类型的对象作为参数，或者返回 `B` 类型的对象。
- `A` 继承了 `B`。
- `A` 和 `B` 必须遵守同一种外部数据格式或通信协议（例如双方都按特定 CSV 列顺序读写同一个文件）。

### 耦合的常见类型/Types of Coupling

SE-EDU 总结了软件设计中最常见的 7 种耦合类型。大致按耦合从“极强/危险”到“较弱/可控”的常见认识整理如下：

| 耦合类型 | 核心特征 | 典型例子 |
| :--- | :--- | :--- |
| **内容耦合（Content Coupling）** | 一个模块直接修改或依赖另一个模块的内部实现细节 | 直接访问另一个类的内部私有逻辑或直接篡改其内部状态字段 |
| **公共/全局耦合（Common/Global Coupling）** | 两个模块共享并读写同一份全局数据 | 模块 A 和模块 B 都直接读写同一个公开静态变量 `AppConfig.currentUser` |
| **控制耦合（Control Coupling）** | 一个模块通过传递“控制指令”来决定另一个模块内部的执行分支 | 向方法传入布尔标志位 `printReport(true)` 控制其走完全不同的逻辑分支 |
| **外部耦合（External Coupling）** | 两个模块共享由外部强加的约定 | 共同依赖特定的 JSON/XML 文件格式、网络协议或硬件设备接口 |
| **数据耦合（Data Coupling）** | 模块之间仅通过方法参数传递必要的纯数据 | `calculateTax(double income)` 只传入一个数值，不依赖对方内部结构 |
| **子类耦合（Subclass Coupling）** | 一个类继承自另一个类 | `Dog extends Animal`。**注意方向**：子类耦合于父类，但父类并不耦合于子类 |
| **时间耦合（Temporal Coupling）** | 两个本质上无关的操作，仅仅因为“刚好同时发生”而被绑在一起 | 把一段恰好挨着写的无关语句强行抽成同一个方法，或强迫调用者必须严格按隐含顺序先调 A 再调 B |

> [!TIP]
> 零耦合的系统是不存在的——如果模块之间完全不通信，它们就无法协作完成任何功能。软件设计的目标不是消灭所有耦合，而是把**危险的紧耦合（如内容耦合、全局耦合）**降级为**清晰可控的松耦合（如数据耦合、面向接口依赖）**。

### 如何降低耦合（Java 实战对比）/Reducing Coupling with a Java Example

下面通过一个“订单发送通知”的完整 Java 示例，对比高耦合写法与低耦合写法的区别。

**高耦合版本**：`OrderService` 直接在内部 `new` 出具体的 `EmailSender`，并且直接修改它的公开字段（内容耦合 + 具体类强依赖）。如果以后要改发短信通知，`OrderService` 的代码必须大改。

**低耦合版本**：引入抽象接口 `Notifier`（见 [[SE/03 继承、接口与多态 - Inheritance, Interfaces, and Polymorphism|继承、接口与多态]]），通过构造方法把通知器传进来。`OrderService` 只关心“能发消息”这件事，不关心底层是发邮件还是发短信。

```java
// 1. 定义抽象接口：只约定“发送消息”这一能力，隐藏实现细节
interface Notifier {
    void send(String message);
}

// 2. 具体实现 A：邮件通知
class EmailNotifier implements Notifier {
    @Override
    public void send(String message) {
        System.out.println("[邮件] " + message);
    }
}

// 3. 具体实现 B：短信通知
class SmsNotifier implements Notifier {
    @Override
    public void send(String message) {
        System.out.println("[短信] " + message);
    }
}

// 4. 订单服务：只依赖 Notifier 接口，不依赖具体通知类
class OrderService {
    private final Notifier notifier;

    // 通过构造方法传入依赖（依赖注入），避免在内部写死 new EmailNotifier()
    public OrderService(Notifier notifier) {
        this.notifier = notifier;
    }

    public void placeOrder(String orderId) {
        System.out.println("订单已创建：" + orderId);
        notifier.send("您的订单 " + orderId + " 已确认！");
    }
}

public class CouplingDemo {
    public static void main(String[] args) {
        // 使用邮件通知
        OrderService emailOrderService = new OrderService(new EmailNotifier());
        emailOrderService.placeOrder("ORD-1001");

        // 切换到短信通知：完全不需要修改 OrderService 的任何一行代码！
        OrderService smsOrderService = new OrderService(new SmsNotifier());
        smsOrderService.placeOrder("ORD-1002");
    }
}
```

**预期输出**：

```text
订单已创建：ORD-1001
[邮件] 您的订单 ORD-1001 已确认！
订单已创建：ORD-1002
[短信] 您的订单 ORD-1002 已确认！
```

**代码解析**：通过封装内部字段（避免内容耦合）和依赖 `Notifier` 接口（把依赖固定在稳定的抽象上），我们既可以轻松切换通知渠道，也能在测试 `OrderService` 时传入一个假的 `Notifier` 而不必真的发邮件。这背后也体现了后续将学到的 [[SE/21 软件工程核心原则 - Software Engineering Principles|依赖倒置原则（DIP）]]。

---

## 内聚/Cohesion

### 什么是内聚/What Is Cohesion

想象一下厨房里的收纳盒：如果一个盒子里只放调味料（盐、糖、酱油），你需要调味时一眼就能找到，这就是**高内聚**；如果一个大箱子里同时塞着酱油、袜子、螺丝刀和耳机，找东西和整理都会变成一场灾难，这就是**低内聚**。

**内聚（Cohesion）** 衡量的是**一个组件或类内部各项职责之间的关联紧密程度与专注程度**。高内聚的组件会把紧密相关的功能聚集在一起，同时把不相关的功能坚决挡在外面。

### 为什么需要高内聚/Why Higher Cohesion Is Better

**低内聚（Low Cohesion，又称弱内聚 Weak Cohesion）** 会导致三个直接后果：

1. **降低可读性与可理解性**：因为一个模块里混杂了毫不相干的功能，你很难用一句话概括“这个模块到底是干什么的”。
2. **降低可维护性**：体现在两方面——一方面，一个模块可能因为完全无关的原因被反复修改（比如改 UI 界面要改它，改数据库表结构也要改它）；另一方面，想要实现一个很小的行为改动，却不得不同时去改好几个分散的模块（因为相关代码没有集中在一个地方）。
3. **降低可复用性**：一个大杂烩模块不代表任何单一的逻辑功能单元，别的项目想借用其中一小段功能时，只能被迫把整堆无用代码一起拖过来。

### 高内聚的常见表现形式/Forms of Cohesion

在软件设计中，内聚可以体现在多个维度：

- **按单一概念聚合**：把与同一业务概念相关的代码放在一起，例如 `Student` 组件负责与学生相关的所有数据与行为。
- **按执行时机聚合**：把在时间上紧挨着触发的代码放在一起，例如把系统启动初始化相关的代码集中管理。
- **按数据结构聚合**：把操作同一份核心数据结构的代码放在一起，例如 `GameArchive` 组件统一负责游戏存档的保存与读取。

**SE-EDU 经典反例**：假设在一个薪资管理（Payroll）应用中，有一个类负责把薪资数据写入数据库。如果这个类里还顺手写了“当数据库连不上时，弹出一个错误提示对话框给用户看”的代码，那么这个类就是**低内聚**的——因为它既在和数据库打交道，又在和用户界面（UI）打交道，承担了两个完全不同的职责。

### 如何提升内聚（Java 实战重构）/Increasing Cohesion with a Java Example

下面把刚才的“薪资数据库写入 + 弹窗提示”反例写成代码，并演示如何拆分成高内聚的设计：

```java
// 低内聚反例（示意）：数据库操作与界面展示混在一起
class BadPayrollStorage {
    public void saveSalary(String employeeName, double amount, boolean dbOnline) {
        if (!dbOnline) {
            // 坏味道：数据存储类直接负责 UI 提示！
            System.out.println("[弹窗错误] 无法连接数据库，请稍后重试！");
            return;
        }
        System.out.println("[数据库] 已保存 " + employeeName + " 的薪资：" + amount);
    }
}

// 高内聚改进：拆分“数据存储”与“界面提示”两个专注的组件
class PayrollRepository {
    // 只负责与数据库交互，不关心怎么向用户展示错误
    public boolean saveSalary(String employeeName, double amount, boolean dbOnline) {
        if (!dbOnline) {
            return false; // 用返回值或异常把失败信息交给调用方
        }
        System.out.println("[数据库] 已保存 " + employeeName + " 的薪资：" + amount);
        return true;
    }
}

class PayrollUi {
    // 只负责与用户交互
    public void showDatabaseError() {
        System.out.println("[弹窗错误] 无法连接数据库，请稍后重试！");
    }

    public void showSaveSuccess(String employeeName) {
        System.out.println("[界面提示] " + employeeName + " 的薪资已保存成功。");
    }
}

public class CohesionDemo {
    public static void main(String[] args) {
        PayrollRepository repository = new PayrollRepository();
        PayrollUi ui = new PayrollUi();

        // 场景 1：数据库正常
        if (repository.saveSalary("Alice", 8500.0, true)) {
            ui.showSaveSuccess("Alice");
        } else {
            ui.showDatabaseError();
        }

        // 场景 2：数据库离线
        if (repository.saveSalary("Bob", 9200.0, false)) {
            ui.showSaveSuccess("Bob");
        } else {
            ui.showDatabaseError();
        }
    }
}
```

**预期输出**：

```text
[数据库] 已保存 Alice 的薪资：8500.0
[界面提示] Alice 的薪资已保存成功。
[弹窗错误] 无法连接数据库，请稍后重试！
```

**代码解析**：拆分后，`PayrollRepository` 专注于数据持久化，`PayrollUi` 专注于界面反馈。哪怕将来把桌面弹窗换成网页提示或者命令行日志，`PayrollRepository` 一行代码都不用动。这种“各司其职”的思想，与后续将深入学习的 [[SE/21 软件工程核心原则 - Software Engineering Principles|单一职责原则（SRP）与关注点分离（SoC）]] 一脉相承。

### 高内聚与低耦合的关系/High Cohesion and Low Coupling Together

软件设计的黄金法则之一就是**高内聚、低耦合（High Cohesion, Low Coupling）**：

- **内聚看模块内部**：模块里面的东西是不是彼此紧密相关、目标一致？
- **耦合看模块外部**：模块和模块之间的连线是不是尽可能少、尽可能松散？

两者常常相辅相成：当你把原本塞在一个类里的无关职责拆出去后（提升内聚），原本指向这个“万能类”的外部依赖也会被合理分流到更纯粹的小接口上，往往同时降低了耦合。

---

## 软件设计方法/Design Approaches

知道了“抽象、低耦合、高内聚”这些好设计的标准后，还有一个很现实的问题：**面对一个完整的软件项目，应该按什么顺序、什么节奏去设计它？**

### 自顶向下、自底向上与混合设计/Top-Down, Bottom-Up, and Mixed Design

大中型软件通常包含多层结构（系统架构 → 子系统/组件 → 类 → 方法），即**多层设计（Multi-level Design）**。开展多层设计有三种经典路线：

```mermaid
flowchart TD
    subgraph TD_Style["自顶向下（Top-Down）"]
        T1["1. 整体系统架构"] --> T2["2. 拆分子系统/组件"]
        T2 --> T3["3. 设计具体类与方法"]
    end

    subgraph BU_Style["自底向上（Bottom-Up）"]
        B3["1. 先构建底层基础组件"] --> B2["2. 组装成中等模块"]
        B2 --> B1["3. 拼装出完整系统"]
    end
```

1. **自顶向下设计（Top-Down Design）**：
   - **做法**：先设计最高层的整体结构和主要模块，再逐层细化底层的类与实现细节。
   - **适用场景**：非常适合设计**大型且全新的系统**。因为这类系统必须先确立稳定的顶层框架，后续各个子模块的细节设计才能有章可循。
2. **自底向上设计（Bottom-Up Design）**：
   - **做法**：先设计和实现底层的通用组件，再把它们一层层拼装组合成高层系统。
   - **局限与适用场景**：对于大型复杂系统，纯自底向上通常**难以扩展（Not Scalable）**，因为拼到最后可能发现底层零件和顶层需求对不上号。但它非常适合**基于现有系统做变体改造**，或者**复用一批现成组件来拼装新系统**的场景。
3. **混合设计（Mixed Design）**：
   - **做法**：在工程实践中最常用——高层先采用**自顶向下**把主干框架定下来，到了底层具体实现时再切换到**自底向上**，先把可复用的小工具或基础数据结构搭好再向上集成。

### 敏捷设计与完全前期设计/Agile Design vs. Full Upfront Design

除了“从上到下还是从下到上”，团队还需要决定：**是先把全部设计画完再写代码，还是边写边演进设计？**

- **完全前期设计（Full Upfront Design）**：在编写第一行代码之前，试图把系统的每一个模块、接口、类图和细节文档全部设计完毕并冻结。这种方式适合需求极其稳定、返工成本极高的领域，但在需求频繁变化的现代软件项目中，前期花费数月画出的详尽蓝图往往在开发到一半时就过时了。
- **敏捷设计（Agile Design）**：核心理念是**设计是涌现式（Emergent）的，而不是一次性预先定义死的**。
  - 在项目最开始，团队依然会做**适量的初始架构建模（Initial Architectural Modeling）**——只要足够让团队看清方向、能够开工即可，不会在写代码前产出厚重的全套设计文档。
  - 随着迭代推进、新需求出现或引入新技术，系统设计会通过持续的 [[SE/12 重构与开发工具 - Refactoring and Developer Tools|重构（Refactoring）]]（指在不改变软件外部行为的前提下改善内部代码结构）不断演进和完善。

> [!IMPORTANT]
> **敏捷设计绝不等于“不做设计”！** 它反对的是“在信息还严重不足时就把未来一年的所有细节设计死”，提倡的是“前期够用就好，开发过程中持续做高质量设计”。

---

## 新手常见误区/Common Pitfalls

1. **误以为“把一个大类拆成很多小类”就一定更好**
   - 过度拆分会导致类之间为了完成一个简单任务而互相来回调用，反而引入了更多耦合和阅读跳转成本。拆分的标准不是“文件越多越好”，而是看是否符合高内聚、低耦合。
2. **把“耦合”理解成绝对不能有任何依赖**
   - 只要两个类需要合作，就必然存在某种程度的耦合。正确的做法是消除不合理的紧耦合（如全局变量、直接访问内部字段），并尽量依赖稳定的抽象（如接口）而非易变的具体实现。
3. **搞反子类耦合的方向**
   - 很多初学者以为 `Dog extends Animal` 会让 `Animal` 和 `Dog` 双向耦合。实际上，**子类耦合于父类**（改 `Animal` 可能影响 `Dog`），但父类 `Animal` 并不知道 `Dog` 的存在，因此父类不耦合于子类。
4. **把“敏捷设计”当成“不画图、直接硬写代码”的借口**
   - 敏捷设计依然需要前期的轻量化架构规划，以及每个迭代中的持续设计与重构。完全不做设计只会导致代码迅速腐化，后期寸步难行。
5. **混淆内聚和耦合**
   - 记住一个口诀：**内聚看“里面”（一个模块内部的事是不是一家人），耦合看“外面”（两个模块之间牵扯有多深）**。好的设计永远追求“内部团结（高内聚）、外部松散（低耦合）”。

---

参考资料：SE-EDU（Software Engineering for Self-Directed Learners）软件设计章节（Design、Design Fundamentals、Design Approaches）；Shari Lawrence Pfleeger & Joanne M. Atlee, *Software Engineering: Theory and Practice*。
