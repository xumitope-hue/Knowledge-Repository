---
domain: SE
type: concept
status: done
tags: [软件工程]
---

# 软件工程核心原则/Software Engineering Principles

初学者学完语法和面向对象后，最容易碰到的瓶颈是：程序明明能跑起来，但只要老师或客户说“这里稍微加个新功能”或“把这里改一下”，你就发现牵一发而动全身——改一个类，十个文件跟着报红；修一个 Bug，另一个看似毫不相干的模块突然崩溃。这就像电工把整栋楼的照明、空调、电梯和门禁全都拧在一根电线上：刚通电时确实全亮了，可只要换个灯泡就得让整栋楼断电。

**软件工程原则（Software Engineering Principles）** 是几十年来无数工程师踩坑后提炼出的“好设计指南针”。它们不是死板的语法铁律，而是帮你把代码写得**高内聚、低耦合、易扩展、好测试**（回顾 [[SE/06 软件设计与核心基础 - Software Design Fundamentals|软件设计与核心基础]]）的思维工具。每当你设计类与接口、重构坏味道代码（参见 [[SE/12 重构与开发工具 - Refactoring and Developer Tools|重构与开发工具]]）或在项目排期中做权衡决策时，这些原则都能帮你避开最昂贵的弯路。

## SOLID 五大面向对象设计原则/The SOLID Principles

**SOLID** 是五条经典面向对象设计原则英文首字母的缩写，它们共同目标是让软件更易维护、更易适应需求变化。

### S：单一职责原则/Single Responsibility Principle (SRP)

> **定义（Robert C. Martin）**：一个类应该**有且只有一个**引起它变化的原因。换言之：“把因相同原因变化的东西聚在一起，把因不同原因变化的东西分开。”

如果一个类身兼数职，就会因为多种互不相关的需求频繁被修改，每次改动都可能误伤同一类里的另一项功能。

**违反 vs 遵守（Java 完整对比）**：假设一个 `TextUi` 类既负责命令行界面排版输出，又负责解析用户输入的命令语法——界面样式改了要动它，命令格式改了也要动它：

```java
// 违反 SRP：一个类同时承担“界面交互显示”与“命令语法解析”两个变化原因
class BadTextUi {
    public String formatGreeting(String user) {
        return "=== Welcome, " + user + " ===";
    }

    public String[] parseCommand(String rawInput) {
        // 如果将来命令分隔符从空格改成逗号，不得不修改 UI 类
        return rawInput.trim().split("\\s+");
    }
}

// 遵守 SRP：按变化原因拆成两个职责纯粹的类
class TextUi {
    public String formatGreeting(String user) {
        return "=== Welcome, " + user + " ===";
    }

    public void showMessage(String message) {
        System.out.println(message);
    }
}

class CommandParser {
    public String[] parseCommand(String rawInput) {
        return rawInput.trim().split("\\s+");
    }
}
```

**拆解效果**：将来无论界面从控制台换成图形界面，还是命令语法增加新参数，两个类互不干扰，各自只在所属职责变化时才需修改。

### O：开闭原则/Open-Closed Principle (OCP)

> **定义（Bertrand Meyer）**：软件模块应当**对扩展开放（Open for Extension），对修改关闭（Closed for Modification）**——也就是在不改动已有稳定代码的前提下，就能为系统增添新行为。

在面向对象语言里，落实 OCP 通常依靠**接口/抽象类与多态**（回顾 [[SE/03 继承、接口与多态 - Inheritance, Interfaces, and Polymorphism|继承、接口与多态]]），或者借助**泛型**（例如 Java 的 `ArrayList<Student>` 和 `ArrayList<Admin>` 无需改动 `ArrayList` 源码就能适配任意类型）。

**违反 vs 遵守（Java 完整对比）**：

```java
import java.util.List;

// 违反 OCP：每新增一种命令（如 "delete"），都必须回来修改 BadCommandQueue 的核心分支
class BadCommandQueue {
    public void executeAll(List<String> commandNames) {
        for (String name : commandNames) {
            if ("list".equals(name)) {
                System.out.println("Listing items...");
            } else if ("sort".equals(name)) {
                System.out.println("Sorting items...");
            } else if ("reset".equals(name)) {
                System.out.println("Resetting items...");
            }
            // 新增 delete 命令时，必须修改这个已被测试通过的类！
        }
    }
}

// 遵守 OCP：将变化抽象为 Command 接口，新增命令只需添加新实现类
interface Command {
    void execute();
}

class ListCommand implements Command {
    @Override
    public void execute() { System.out.println("Listing items..."); }
}

class SortCommand implements Command {
    @Override
    public void execute() { System.out.println("Sorting items..."); }
}

class DeleteCommand implements Command { // 新增扩展，零修改已有代码
    @Override
    public void execute() { System.out.println("Deleting item..."); }
}

class CommandQueue {
    public void executeAll(List<Command> commands) {
        for (Command cmd : commands) {
            cmd.execute();
        }
    }
}
```

**拆解效果**：`CommandQueue` 对修改关闭，却可以通过不断实现 `Command` 接口自由扩展出 `DeleteCommand`、`ExportCommand` 等无数新命令（这也是 [[SE/10 设计模式 - Design Patterns|设计模式]] 中命令模式与策略模式背后的核心思想）。

### L：里氏替换原则/Liskov Substitution Principle (LSP)

> **定义（Barbara Liskov）**：子类对象必须能够完全替换其父类对象出现在程序中，而不会破坏程序原有的正确性。

Java 语法天生允许把子类对象赋给父类引用（称为语法上的可替换性），但 **LSP 要求的是行为契约上的可替换性：子类绝不能比父类声明的契约更严格**，否则调用方按父类规则使用时就会出乎意料地崩溃。

**示例 1（薪资调整契约）**：父类 `Staff#adjustSalary(int percent)` 约定接受**所有正整数百分比**。
- 子类 `Admin` 同时支持正数和负数 → **遵守 LSP**（比父类更宽容，所有正数都能正常工作）；
- 子类 `Academic` 只接受 `1..100` 之间的数值，超过 `100` 就抛异常 → **违反 LSP**（比父类更苛刻，把 `Academic` 当作 `Staff` 传给调薪系统时可能炸掉）。

**示例 2（经典的矩形与正方形陷阱，Java 完整对比）**：数学上“正方形是特殊的矩形”，但在可变对象的代码世界里，让 `Square` 继承 `Rectangle` 往往会破坏 LSP：

```java
// 违反 LSP：Square 重写 resize 后附加了“高必须等于宽”的更严格前置条件
class BadRectangle {
    protected int height;
    protected int width;

    public void resize(int height, int width) {
        this.height = height;
        this.width = width;
    }

    public int getArea() { return height * width; }
}

class BadSquare extends BadRectangle {
    @Override
    public void resize(int height, int width) {
        if (height != width) {
            throw new IllegalArgumentException("正方形的长宽必须相等！");
        }
        super.resize(height, width);
    }
}

// 面向 BadRectangle 编写的通用方法：传入 new BadSquare() 会直接抛出异常！
class LayoutTool {
    public static void makeSameSize(BadRectangle target, int h, int w) {
        target.resize(h, w); // 当 target 是 BadSquare 且 h=12, w=8 时崩盘
    }
}
```

```java
// 遵守 LSP：如果 Square 无法履行“独立修改长宽”的契约，就不要强行继承可变 Rectangle，
// 而是共同实现只承诺“计算面积”的抽象接口 Shape
interface Shape {
    int getArea();
}

class Rectangle implements Shape {
    private int height;
    private int width;

    public Rectangle(int height, int width) { this.height = height; this.width = width; }
    public void resize(int height, int width) { this.height = height; this.width = width; }

    @Override
    public int getArea() { return height * width; }
}

class Square implements Shape {
    private int side;

    public Square(int side) { this.side = side; }
    public void resizeSide(int side) { this.side = side; }

    @Override
    public int getArea() { return side * side; }
}
```

### I：接口隔离原则/Interface Segregation Principle (ISP)

> **定义**：任何客户端都不应该被迫依赖它**用不到**的方法。

如果把所有方法都塞进一个庞大的“胖接口”或“胖类”里，那么只想调用其中一个方法的客户端，也会被牵连到无关方法的变动中。

**违反 vs 遵守（Java 完整对比）**：工资系统 `Payroll` 只需要给员工发薪，却被迫依赖了还负责安排会议的 `AdminStaff`：

```java
// 违反 ISP：胖接口把“薪资”和“行政会议”绑在一起
interface FatAdminStaff {
    double getSalary();
    void setSalary(double amount);
    void arrangeMeeting(String room);
}

class BadPayroll {
    // BadPayroll 根本不管开会，却被迫依赖整个 FatAdminStaff
    public void giveRaise(FatAdminStaff staff, double bonus) {
        staff.setSalary(staff.getSalary() + bonus);
    }
}

// 遵守 ISP：按角色拆分成小而精的接口
interface SalariedStaff {
    double getSalary();
    void setSalary(double amount);
}

interface MeetingOrganizer {
    void arrangeMeeting(String room);
}

class AdminStaff implements SalariedStaff, MeetingOrganizer {
    private double salary;
    public AdminStaff(double salary) { this.salary = salary; }

    @Override public double getSalary() { return salary; }
    @Override public void setSalary(double amount) { this.salary = amount; }
    @Override public void arrangeMeeting(String room) { System.out.println("Booked " + room); }
}

class Payroll {
    // 只依赖它真正需要的 SalariedStaff 接口，不再受会议功能变更牵连
    public void giveRaise(SalariedStaff staff, double bonus) {
        staff.setSalary(staff.getSalary() + bonus);
    }
}
```

### D：依赖倒置原则/Dependency Inversion Principle (DIP)

> **定义**：
> 1. 高层模块不应依赖低层模块，**两者都应依赖抽象（接口）**；
> 2. 抽象不应依赖具体细节，**具体细节应依赖抽象**。

为什么叫“倒置”？传统直觉里，高层业务（如工资发放 `Payroll`）直接调用并依赖底层实体（如具体员工 `Employee`）；应用 DIP 后，中间插入一层抽象接口 `Payee`（收款人），变成 `Payroll` 依赖 `Payee`，底层实现 `Employee` 也转而实现（依赖）`Payee`——底层指向抽象，依赖箭头被“倒置”了过来！

**违反 vs 遵守（Java 完整对比）**：

```java
// 违反 DIP：高层 Payroll 直接硬依赖具体底层类 ConcreteEmployee
class ConcreteEmployee {
    public String getBankAccount() { return "ACC-001"; }
    public double calculatePay() { return 5000.0; }
}

class BadPayrollService {
    public void pay(ConcreteEmployee emp) {
        // 如果以后要给外包顾问 Contractor 发钱，或测试时想注入假对象，都要改这里
        System.out.println("Transfer " + emp.calculatePay() + " to " + emp.getBankAccount());
    }
}

// 遵守 DIP：高层与低层共同依赖抽象接口 Payee
interface Payee {
    String getBankAccount();
    double calculatePay();
}

class Employee implements Payee {
    @Override public String getBankAccount() { return "ACC-001"; }
    @Override public double calculatePay() { return 5000.0; }
}

class Contractor implements Payee {
    @Override public String getBankAccount() { return "ACC-999"; }
    @Override public double calculatePay() { return 3200.0; }
}

class PayrollService {
    public void pay(Payee payee) {
        System.out.println("Transfer " + payee.calculatePay() + " to " + payee.getBankAccount());
    }
}
```

**额外红利**：遵守 DIP 后，我们在单元测试中就能轻松通过**依赖注入**传入一个 `PayeeStub`（回看 [[SE/17 软件测试与自动化测试 - Software Testing and Test Automation|软件测试与自动化测试]]），完全摆脱对具体底层实现的绑定。

## 五大经典软件工程核心原则/Five Additional Core SE Principles

除了 SOLID，还有五条在架构设计、编码实践与团队管理中无处不在的经典原则。

### 关注点分离/Separation of Concerns (SoC)

> **定义（Edsger W. Dijkstra）**：为了实现更好的模块化，将代码拆分成彼此清晰独立的区域，使每个区域专注于解决一个单独的**关注点（Concern）**。

所谓“关注点”，就是影响程序代码的一组相关信息——它可以是一个具体功能（如“添加员工”）、一个横切方面（如“数据持久化”或“安全校验”）、或一个业务实体（如 `Employee`）。把“持久化存储”与“安全权限检查”彻底分开后，更换数据库方案绝不会波及权限逻辑。SoC 既适用于类级别（此时与 SRP 高度呼应），也适用于整个系统的**分层架构**（参见 [[SE/09 软件架构与架构风格 - Software Architecture and Architectural Styles|软件架构与架构风格]]），最终导向**高内聚、低耦合**。

### 不重复自己/Don't Repeat Yourself (DRY)

> **定义（Andy Hunt & Dave Thomas，《程序员修炼之道》）**：系统中的**每一份知识**都应当拥有唯一、无歧义、权威的表达。

初学者常以为 DRY 只是“别复制粘贴代码”，其实它的格局更大——它防范的是**知识的重复**。就算两段代码写法完全不同，只要它们在做同一件事，或者一个全局超时时间在三个类里分别写死了 `3000`，都属于违反 DRY。一旦规则变更，你很容易只改了一处而漏掉另一处，立刻制造隐蔽 Bug。

```java
// 违反 DRY：税率 0.08 与含税价公式分散在两处，将来税率涨到 0.09 极易漏改
class BadOrderCalculator {
    double calcItemTotal(double price) { return price * 1.08; }
    double calcInvoiceTotal(double subtotal) { return subtotal + subtotal * 0.08; }
}

// 遵守 DRY：税率与计算规则只有唯一权威来源
class OrderCalculator {
    private static final double TAX_RATE = 0.08;

    double applyTax(double amount) {
        return amount * (1.0 + TAX_RATE);
    }
}
```

### 你不会需要它/You Aren't Gonna Need It (YAGNI)

> **定义**：不要仅仅因为“将来可能会用到”，就提前编写当前并不需要的功能或复杂框架。

我们对未来的信息永远是不完整的。花三天提前写好“支持十种未来可能接入的支付渠道的插件系统”，往往最后业务方向一变，那些代码一行都没派上用场，反而成了日后每次修改都要顺带维护的沉重包袱。**先把当前真实需求简洁、清晰地做对**，等真正需要扩展时再动手。

### 迪米特法则（最少知识原则）/Law of Demeter (LoD)

> **定义（又称最少知识原则 Principle of Least Knowledge）**：一个对象应当对其他对象的内部结构了解越少越好——通俗地说，**“只和直接朋友交谈，不要和陌生人（朋友的朋友）说话”**。

更具体地，对象 `O` 的方法 `m` 只能调用以下**四类对象**的方法：
1. 对象 `O` 自身（`this`）；
2. 作为参数直接传给 `m` 的对象；
3. 在 `m` 内部创建出来的对象；
4. `O` 的直接成员变量（直接关联对象）。

**生活类比**：如果社交平台严格遵守迪米特法则，Jake 是你的好友，Adam 是 Jake 的好友（但不是你的好友），那么你不能绕过 Jake 直接去翻 Adam 的动态。

**违反 vs 遵守（Java 完整对比）**：

```java
class Goo {
    public void doSomething() { System.out.println("Goo did work"); }
}

class Bar {
    private final Goo goo = new Goo();
    public Goo getGoo() { return goo; }

    // 遵守 LoD：对外提供封装好的委托方法，隐藏内部拥有 Goo 的结构细节
    public void performTask() {
        goo.doSomething();
    }
}

class Client {
    // 违反 LoD：b 是参数（直接朋友），但 b.getGoo() 拿到的 g 是“朋友的朋友”（陌生人）
    // 一旦 Bar 内部改用别的类替换 Goo，Client 也会跟着编译报错！
    void badFoo(Bar b) {
        Goo g = b.getGoo();
        g.doSomething();
    }

    // 遵守 LoD：只向直接朋友 b 发指令，不管 b 内部如何实现
    void goodFoo(Bar b) {
        b.performTask();
    }
}
```

### 布鲁克斯法则/Brooks's Law

> **定义（Fred Brooks，《人月神话》）**：**向一个已经延期的软件项目增加人手，只会让它更加延期。**

这条管理学原则揭示了软件开发与搬砖的本质区别——1 个人 10 个月能写完的软件，绝不等于 10 个人 1 个月就能写完。临近截止日期临时拉来新人，会同时引发两大副作用：第一，新人熟悉代码库与业务需要时间，而且必须占用原本就捉襟见肘的老员工时间来带教；第二，团队成员之间的沟通通道数量随人数呈平方级增长（`n × (n - 1) / 2`，5 人有 10 条通道，10 人暴增到 45 条）。新增的培训与沟通开销远超新增人手带来的产出，结果项目反而更晚交付（结合 [[SE/19 版本控制与团队协作 - Revision Control and Teamwork|版本控制与团队协作]] 与 [[SE/20 项目规划与开发流程模型 - Project Planning and SDLC Process Models|项目规划与开发流程模型]] 思考尤为深刻）。

## 原则之间的联系与工程权衡/Relationships and Trade-Offs Among Principles

把这十条原则放在一张全局视角下看，你会发现它们并非各自孤立，而是彼此呼应、也彼此制衡：

| 维度 | 原则组合 | 协同或权衡关系 |
|---|---|---|
| **模块边界清晰** | SoC + SRP + ISP + LoD | 共同降低耦合、提升内聚：按关注点切分职责、瘦身接口、禁止跨层深挖内部细节。 |
| **面向变化扩展** | OCP + LSP + DIP | **DIP** 让高层面向抽象编程，**LSP** 保证新子类能安全替换旧抽象，两者合力撑起 **OCP**。 |
| **防过度设计** | **OCP vs YAGNI** | 最经典的工程权衡！为了虚无缥缈的未来变化给每个类硬加接口（滥用 OCP）会严重违反 YAGNI。实用经验是**“三次法则”**：第一次直接写简单实现，当同类变化真正第二次、第三次出现时，再通过重构提炼抽象满足 OCP。 |
| **防错误复用** | **DRY vs SRP/SoC** | 切忌把“表面代码凑巧长得像、但属于不同业务概念”的逻辑硬合并（例如“订单超时 30 秒”和“短信冷却 30 秒”只是碰巧同为 30，强行共用一个常量反而制造错误耦合）。 |
| **防过度封装** | **LoD vs 简洁性** | 极端教条地遵守 LoD 会产生满屏无意义的透传包装方法。注意区分真正的“深挖内部结构”与**流式接口/数据管道**（如 `list.stream().filter(...).map(...)` 返回的始终是流抽象本身，并非违反 LoD）。 |

## 新手常见误区/Common Pitfalls

1. **把原则当成教条，一上手就给两百行小作业套满接口和工厂（违反 YAGNI）**：原则的目的是降低复杂度，如果在毫无变化需求的地方强行引入五六层抽象，反而把简单代码写得晦涩难懂。
2. **只按字面“行数少”拆类，误解单一职责原则（SRP）**：SRP 说的是“单一变化原因”，不是“每个类只能写一个方法”。把原本因同一原因变化的三个紧密方法硬拆到三个类里，只会制造碎片化和更高的理解成本。
3. **仅因为现实世界里“A 是一种 B”就随手用继承，踩进 LSP 陷阱**：就像 `Square extends Rectangle` 一样，面向对象继承考验的是**方法行为契约是否完全兼容**，而非日常语言分类。只要子类需要禁用父类方法或抛更严苛异常，就该改用组合或拆分接口。
4. **把 DRY 误解成“只要代码长一样就必须抽公共函数”**：两段代码碰巧结构相同但归属完全不同的业务域（各自独立演化），强行合并会在未来一方改需求时把另一方改坏。DRY 消除的是“同一份业务知识的重复”，而不是“巧合的字面相似”。
5. **项目快延期时幻想“多找几个同学/外包通宵赶工就能按时交差”（无视布鲁克斯法则）**：面对延期，更理性的做法往往是优先**缩减次要功能范围（砍需求）** 或调整发布计划，而不是盲目加人把老成员拖进无休止的沟通与合并冲突中。

---

参考资料：SE-EDU（Software Engineering for Self-Directed Learners）教材 `principles` 专题，以及 Robert C. Martin《敏捷软件开发：原则、模式与实践》、Andy Hunt & Dave Thomas《程序员修炼之道》与 Fred Brooks《人月神话》相关概念。
