---
domain: SE
type: concept
status: done
tags: [软件工程]
---

# 面向对象基础与类间关系/OOP Basics and Associations

假设你要写一个程序，统计一个社团里 4 位同学（Adam、Beth、Charlie、Daisy）的平均年龄，并记录他们各自借了哪些书。如果你用最原始的方式写代码：建一堆零散的数组——`names[]`、`birthYears[]`、`bookTitles[]`、`borrowerIndexes[]`——再写十几个全局函数去来回读写这些数组。刚开始也许还能应付，但只要再增加“会员等级”“逾期罚款”“归还日期”，或者某段代码不小心把 `names[2]` 删了却忘了同步删 `birthYears[2]`，整个程序的数据就会立刻错乱，牵一发而动全身。

有没有更贴近人类直觉的组织方式？有！在现实世界里，我们不会把世界拆成“一堆孤立的数据”和“一堆孤立的动作”，而是看成一个个**既有自身状态、又能执行动作的“对象”（Object）**——比如每一位同学、每一本书、借阅记录、计算器——彼此协作完成任务。这就是**面向对象编程（Object-Oriented Programming，简称 OOP）**的核心思想。

---

## 编程范式与面向对象思想/Programming Paradigms and OOP

**编程范式（Programming Paradigm）**是一种指导程序员如何分析问题、如何组织代码结构的思维风格。常见的编程范式包括：

| 编程范式 | 核心组织方式 | 代表语言 |
| :--- | :--- | :--- |
| 过程式编程（Procedural Programming） | 把世界分成“数据”和“操作数据的过程/函数”，按步骤依次执行 | C |
| 函数式编程（Functional Programming） | 把计算看作数学函数的组合，尽量避免修改共享状态 | F#、Haskell、Scala |
| 逻辑式编程（Logic Programming） | 声明事实与逻辑规则，让系统自动推理答案 | Prolog |
| 面向对象编程（Object-Oriented Programming） | 把相关的数据与操作打包成“对象”，通过对象网络协作完成任务 | Java、C#（以及多范式语言 Python、JavaScript） |

需要注意的是，**许多现代编程语言支持多种范式**。例如 Java 以面向对象为主，但也支持部分函数式特性（甚至也能硬写成过程式代码，尽管并不推荐）；Python 和 JavaScript 则同时支持过程式、函数式与面向对象编程。

### 对象网络：从现实世界到内存中的虚拟世界/Object Network: From Real World to Virtual World

**OOP 把软件看作一个“相互交互的对象网络”（a network of interacting objects）。**

回到开头“算 4 个人平均年龄”的例子：
- **现实世界场景**：你（`You`）拿上纸（`Paper`）和笔（`Pen`），依次去问 `Adam`、`Beth`、`Charlie`、`Daisy` 的年龄并记在纸上，再用计算器（`Calculator`）求和并除以 4。这里每一个参与者都是一个对象，彼此通过协作网络连在一起（例如你连着笔，所以你能用笔写字）。
- **程序中的虚拟世界**：OOP 在计算机内存中搭建一个类似的虚拟对象网络来模拟协作，但**并不要求和现实世界一比一照搬**。在程序里不需要真的模拟“物理纸笔”，你可以把 `Pen + Paper` 优化合并成一个 `AgeList` 对象，用 `Main` 对象扮演“你”的统筹角色。

| 对象 | 存在于现实世界？ | 存在于虚拟程序？ | 状态（数据）示例 | 行为（操作）示例 |
| :--- | :---: | :---: | :--- | :--- |
| `Adam` | 是 | 是 | 姓名、出生日期 | 根据出生日期计算年龄 |
| `Pen` | 是 | 否（已抽象替换） | 墨水颜色、剩余墨量 | 书写 |
| `AgeList` | 否（程序优化引入） | 是 | 已记录的年龄列表 | 添加一条年龄、返回记录条数 |
| `Calculator` | 是 | 是 | 当前已输入的累计和 | 执行加法、除法 |
| `You` / `Main` | 是 | 是 | 总年龄、平均年龄 | 协调其他对象完成统计 |

---

## 对象：状态、行为与消息传递/Objects: State, Behavior, and Message Passing

### 状态与行为/State and Behavior

就像现实中的水瓶有**状态（State，即数据）**（装了多少水、盖子开着还是关着、水温多高）和**行为（Behavior，即对数据的操作）**（倒水、拧开/拧紧盖子）一样，OOP 中的每个对象都同时包含：
- **状态（State）**：由对象内部保存的数据（在代码中常叫字段 Field 或属性 Attribute）表示；
- **行为（Behavior）**：由对象能执行的操作（在代码中常叫方法 Method）表示。

### 接口与实现/Interface and Implementation

每个对象都可以分成两个层面来看：
- **对外接口（Interface）**：外部对象能看到、能调用的交互方式。比如计算器的按键和屏幕；在代码中就是对象对外公开的方法，例如 `adam.getAge(currentYear)`。
- **内部实现（Implementation）**：支撑接口运作但对外部隐藏的内部细节。比如计算器外壳里的电路板；在代码中就是私有字段和方法的具体算法逻辑。

> [!NOTE] 术语区分提示
> 此处的“接口”是广义概念，指“对象对外暴露的操作集合”；在下一篇 [[SE/03 继承、接口与多态 - Inheritance, Interfaces, and Polymorphism|继承、接口与多态（Inheritance, Interfaces, and Polymorphism）]] 中，还会专门学习编程语言语法层面的 `interface` 关键字。

### 消息传递/Message Passing

**对象之间通过发送消息（Message Passing）进行交互**（在 Java 等语言里具体表现为“调用某个对象的方法”）。一次消息发送可能带来两种效果之一或兼而有之：
1. 发送者收到一个**返回值（Response）**；
2. 接收者的**内部状态发生变化（State Change）**。

即便发送完全相同的消息，不同接收对象也会给出各自不同的回应。例如向 `Adam` 对象发送 `getName()` 返回 `"Adam"`，向 `Beth` 对象发送 `getName()` 返回 `"Beth"`；向当前总计为 `50` 的 `Calculator` 发送 `add(23)`，它既会返回 `73`，也会把自己内部保存的总计更新为 `73`。

---

## 抽象与封装/Abstraction and Encapsulation

初学者经常把“抽象”和“封装”混为一谈，其实它们侧重点不同，是相辅相成的两大基石：

### 抽象/Abstraction

**抽象（Abstraction）是应对复杂度的核心手段：它选定我们当前关心的复杂度层次，并隐藏该层次之下的更底层细节。**

对象本身就是一种抽象机制。当你调用 `adam.getAge()` 获取年龄时，你只需要在“`Person` 对象”这个较高层次上思考，而不必关心他的出生日期是按 `YYYY-MM-DD` 字符串存的还是按时间戳存的，也不必关心计算年龄时怎么处理闰年。

### 封装/Encapsulation

**封装（Encapsulation）**把相关的数据和操作严密保护起来，防止外部无意间误用或篡改内部实现。SE-EDU 明确指出，封装包含**两个方面**：
1. **打包（Packaging）**：把数据和操作这些数据的行为捆绑在同一个自包含的单元（对象）里，而不是散落在程序各处。
2. **信息隐藏（Information Hiding）**：把对象的内部数据设为私有（如 Java 中的 `private`），隐藏于外部世界之外，外部只能通过对象公开的接口（如 `public` 方法）来访问或按规则修改它。

例如，银行账户 `BankAccount` 把余额 `balance` 设为 `private`，只提供 `deposit(amount)` 和 `withdraw(amount)` 方法：这样就能在方法里检查“金额不能为负数、取款不能超过余额”，从根本上杜绝外部代码直接写出 `account.balance = -99999;` 这种破坏数据一致性的操作。

| 维度 | 抽象（Abstraction） | 封装（Encapsulation） |
| :--- | :--- | :--- |
| 解决的核心问题 | **降低认知负担**：让你专注“它能做什么”，忽略“底层怎么做” | **保护内部安全与内聚**：把数据和行为绑在一起，并挡住不合法的直接访问 |
| 生活类比 | 开车时只需关心方向盘、油门和刹车，无需懂发动机燃烧原理 | 发动机盖锁起来，不让你在开车时伸手乱拔里面的电线和油管 |

---

## 类、实例、类级成员与枚举/Classes, Instances, Class-Level Members, and Enumerations

### 类与实例化/Classes and Instantiation

在“平均年龄”的例子里，`Adam`、`Beth`、`Charlie`、`Daisy` 都是“人”，他们有相同种类的数据（姓名、出生年份）和相同种类的行为（查询姓名、计算年龄）。我们没必要为四个人各写四遍重复代码，只需要写一份**创建“人”对象的蓝图或说明书**——这就是**类（Class）**。

利用类创建具体对象的过程，叫做**实例化（Instantiation）**，创建出来的每一个具体对象叫做该类的一个**实例（Instance）**。
- `Person` 是**类**（只有一份定义）；
- `Adam`、`Beth`、`Charlie`、`Daisy` 是由 `Person` 类实例化出来的 4 个**对象/实例**，每个实例在内存中保存各自独立的属性副本（例如各自的 `name`）。

### 类级成员/Class-Level Members

通常每个实例都维护自己的一份属性值（称为**实例成员 Instance Members**）。但有些数据和行为并不适合放在某一个具体对象里，而应该由整个类集中维护、被所有实例共享：

- **类级属性（Class-Level Attributes）**：归整个类所有、被该类所有对象共享的变量。例如 `totalStudents`（已创建的 `Student` 对象总数），它不应该在每个学生身上都复制一份，而应该集中记录在 `Student` 类上。
- **类级方法（Class-Level Methods）**：与类相关、但不依赖某一个特定实例的方法。例如 `Student.getTotalStudents()`——让“张三”这个具体学生去回答“全校一共有几个学生对象”并不合理，直接问 `Student` 类本身才自然。

类级属性和类级方法统称为**类级成员（Class-Level Members）**。由于 Java、C# 等语言使用 `static` 关键字声明它们，因此也常称为**静态成员（Static Members）**。**规范做法是通过类名（如 `Student.getTotalStudents()`）而非某个实例变量来访问类级成员。**

### 枚举/Enumerations

**枚举（Enumeration，在 Java 中用 `enum` 关键字定义）是一种由固定集合的值构成的数据类型。**

为什么不直接用 `int` 或 `String`？假设任务优先级只有“高、中、低”三种：
- 如果用 `int`（`2` 表示高、`1` 表示中、`0` 表示低），万一有人手滑赋值成 `9`，编译器完全不会报错，程序直到运行出怪结果时才会暴露问题；
- 如果用 `String`（`"HIGH"`），有人拼错成 `"HGIH"` 同样逃过编译检查；
- 如果定义 `enum Priority { HIGH, MEDIUM, LOW }`，变量就**只能**取这三个合法值之一，任何非法赋值在编译期就会被立刻拦截。

---

## 类与对象间的关系/Associations and Relationships Between Classes

单个孤立的对象做不了大事，对象必须彼此连接成网络。在面向对象建模与编码中（后续在 [[SE/07 UML 静态结构建模 - UML Structural Modeling|UML 静态结构建模（UML Structural Modeling）]] 中会用 **UML，即统一建模语言——一种用图形表达软件结构的行业标准画法**来可视化这些关系），类与对象之间有以下几类核心关系：

### 1. 关联/Association

**关联（Association）**表示对象之间存在**长期的结构性连接**，从而能彼此交互。对象间的关联关系可以在运行时动态变化（例如学生选课、退课时，`Course` 对象与 `Student` 对象之间的连接会增减）；如果某两个类的对象之间可以存在关联，我们也可以将其概括为这两个类之间的关联。

**代码实现方式**：使用**实例级成员变量（Instance Variable）**来持有对另一个对象的引用。

### 2. 多重性/Multiplicity

**多重性（Multiplicity）**规定在一条关联关系中，每一端可以有**多少个对象**参与。常见的多重性与实现方式如下：

| 多重性记号 | 含义 | 常见 Java 实现方式 |
| :--- | :--- | :--- |
| `0..1` | 可选关联（Optional）：最多 1 个，也可以没有（`null`） | 普通引用变量（允许为 `null`），如 `Room assignedRoom;` |
| `1` | 强制关联（Compulsory）：必须恰好有 1 个 | 构造时即初始化且不允许置空的引用变量，如 `final ConfigGenerator cg = new ConfigGenerator();` |
| `0..*` 或 `*` | 零个或多个 | 集合或数组，如 `List<Student> students = new ArrayList<>();` |
| `1..*` | 至少一个 | 集合（并在构造或业务方法中校验非空） |
| `m..n` | 介于 `m` 到 `n` 个之间（如 `1..5`） | 集合或固定长度数组，并在添加/删除时检查数量边界 |

### 3. 导航性/Navigability

两个类之间存在关联，并不意味着双方对象都互相“认识”（都保存对方的引用）。**导航性（Navigability）**描述的是：能否从一个对象顺着引用“导航（访问）”到另一个对象。

- **单向导航（Unidirectional）**：例如 `Box` 能导航到 `Rope`，即 `Box` 内部持有 `Rope` 的引用，但 `Rope` 不知道自己被哪个 `Box` 绑着。
- **双向导航（Bidirectional）**：双方针对**同一条关联实例**互相持有引用。例如 `Person` 持有 `Cat pet`，同时这只 `Cat` 也持有 `Person owner` 指向同一个主人。

> [!WARNING] 极易混淆的边界：两条反向单向关联 ≠ 一条双向关联
> 如果 `Person` 有字段 `Cat pet`（表示“养的宠物”），而 `Cat` 有字段 `Person breeder`（表示“繁育者”），由于猫的繁育者未必是养它的主人，这是**两条语义不同的单向关联**，而不是一条双向关联！

### 4. 聚合与组合/Aggregation and Composition

聚合与组合都是特殊的关联关系，用来表达不同强度的“包含 / 整体与部分”语义：

- **聚合（Aggregation）**：较弱的**容器-被包含物（container-contained）**关系。被包含的对象可以脱离容器独立存在。
  - 例子：社团 `SportsClub` 包含成员 `Student`；即使社团解散了，这些 `Student` 对象依然存在，还可以加入别的社团。
  - 代码特征：通常由外部创建好“成员”对象后，通过方法或构造函数传入容器（如 `club.addMember(student)`）。
- **组合（Composition）**：强烈的**整体-部分（whole-part）**关系。它隐含两条硬性规则：
  1. **同生共死**：整体被销毁时，部分也随之销毁——部分不能脱离整体独立存在；
  2. **不能存在循环链接（No cyclical links）**：例如文件夹 `F` 包含子文件夹 `subF`，则 `F` 不能反过来成为 `subF` 的子文件夹。
  - 例子：棋盘 `Board` 由多个格子 `Square` 组成；在邮件发送应用中，`Email` 和它的标题 `EmailSubject` 是组合关系。
  - **依赖上下文判断**：同一个概念在不同系统里可能结论不同。在发邮件应用中，`EmailSubject` 离不开 `Email`（是组合）；但在做邮件标题词频统计的分析系统里，程序可能只单独采集并保存一堆标题做文本分析，此时就未必是组合。
  - **常见工程用途**：当一个类过于庞大时，常把内部子块拆成小类，通过组合由大类私密持有，不对外暴露，以简化内部设计。
  - **关键辨析：仅有“级联删除（Cascading Deletion）”不足以构成组合**。哪怕代码里写了“删掉 `Task` 时顺手把挂在上面的 `Person` 也删掉”，这也不算组合——因为在概念层面上，`Person` 并不是 `Task` 的固有组成部分。

### 5. 关联类/Association Class

当有些数据**既不专属于关联左边的类，也不专属于右边的类，而是属于“这条关联本身”**时，就需要引入**关联类（Association Class）**。

- 例子 1：`Man` 与 `Woman` 之间存在“结婚”关联，需要记录结婚日期 `marriageDate`，单独放哪一方都不自然，于是引入关联类 `Marriage`。
- 例子 2：买家 `Person` 和卖家 `Person` 发生交易，需要记录交易日期 `date` 和收据编号 `receiptNumber`，于是引入关联类 `Transaction`。
- 例子 3：学生 `Student` 借阅图书 `Book`，需要记录借出日期 `borrowDate` 和应还日期 `dueDate`，于是引入关联类 `LoanRecord`。

**代码实现**：在语法上没有特殊关键字，关联类就是一个普通类，内部持有关联两端的对象引用以及这条关联自身的属性。

### 6. 依赖/Dependency

在 OOP 类关系语境中，**依赖（Dependency）**特指：**一个类需要用到另一个类，但二者在同方向上并不存在长期的直接关联**（如果 `Foo` 已经长期关联 `Bar`，那 `Foo` 显然依赖 `Bar`，无需单独强调；我们这里重点标注的是“非显而易见的临时依赖”）。

两种最常见的依赖来源：
1. **访问另一个类的类级成员（`static` 成员）**：例如 `Course` 在检查人数上限时读取 `AcademicConfig.MAX_COURSE_CAPACITY`。
2. **短暂交互（Transient Interaction）**：例如 `FeeCalculator` 的方法 `calculateLateFee(LoanRecord record)` 只是把 `LoanRecord` 当作参数临时用一下，算完就丢，并不会把它存成自己的实例字段。

### 类间关系速查对比表/Quick Comparison of Class Relationships

| 关系类型 | 核心语义 | 生命周期绑定？ | 典型 Java 写法特征 |
| :--- | :--- | :--- | :--- |
| 关联（Association） | 长期认识、能互相调用 | 否 | 实例字段持有对方引用或集合 |
| 聚合（Aggregation） | 弱包含（容器-成员） | 否（容器毁，成员仍在） | 实例字段保存外部传入的对象引用 |
| 组合（Composition） | 强整体-部分 | 是（整体毁，部分随之毁，且无环） | `private` 字段，在整体内部创建且不对外泄露 |
| 关联类（Association Class） | 描述关联本身的附加信息 | 随关联建立与结束 | 普通类，同时持有两端对象引用和关联属性 |
| 依赖（Dependency） | 临时借用，无长期引用 | 否 | 方法参数、局部变量、或访问对方 `static` 成员 |

---

## 完整可运行 Java 示例：校园选课与图书借阅模型/Complete Runnable Java Example: Campus Course and Lending Model

下面这份代码把本专题所有核心概念串联进一个完整可运行的单文件 Java 程序。你可以将全部代码保存为 `Main.java`，在终端执行 `javac Main.java` 和 `java Main` 直接看到运行结果（需安装 JDK 11 及以上版本）。

```java
import java.util.ArrayList;
import java.util.List;

// 1. 枚举（Enumeration）：限定借阅记录只能处于这三种合法状态
enum LoanStatus {
    ACTIVE,
    RETURNED,
    OVERDUE
}

// 2. 用于演示“依赖（访问类级成员）”的配置类
class AcademicConfig {
    public static final int MAX_COURSE_CAPACITY = 2;
    public static final double DAILY_FINE_YUAN = 1.5;
}

// 3. 封装 + 类级成员（static）：图书类
class Book {
    private static int totalBooksCreated = 0; // 类级属性：所有 Book 实例共享

    private final String isbn;
    private final String title;
    private boolean borrowed;

    public Book(String isbn, String title) {
        this.isbn = isbn;
        this.title = title;
        this.borrowed = false;
        totalBooksCreated++;
    }

    // 类级方法：通过类名 Book.getTotalBooksCreated() 调用
    public static int getTotalBooksCreated() {
        return totalBooksCreated;
    }

    public String getTitle() {
        return title;
    }

    public boolean isBorrowed() {
        return borrowed;
    }

    // 通过公开接口受控修改内部状态，体现信息隐藏
    public void markBorrowed() {
        if (borrowed) {
            throw new IllegalStateException("该书已被借出: " + title);
        }
        this.borrowed = true;
    }

    public void markReturned() {
        this.borrowed = false;
    }

    @Override
    public String toString() {
        return "《" + title + "》(" + isbn + ")";
    }
}

// 4. 组合（Composition）中的“部分”类：学生证
// 在本系统中，学生证隶属于特定学生，由学生对象内部创建并随其存在
class StudentCard {
    private final String cardNumber;

    StudentCard(String cardNumber) {
        this.cardNumber = cardNumber;
    }

    public String getCardNumber() {
        return cardNumber;
    }
}

// 5. 学生类：演示封装 + 组合（Student -> StudentCard）
class Student {
    private final String name;
    private final StudentCard card; // 组合：由 Student 内部创建且不对外暴露替换入口

    public Student(String name, String cardNumber) {
        this.name = name;
        this.card = new StudentCard(cardNumber);
    }

    public String getName() {
        return name;
    }

    // 抽象：调用方只需获取卡号，不必直接操作内部 StudentCard 对象
    public String getCardNumber() {
        return card.getCardNumber();
    }
}

// 6. 课程类：演示聚合（Course 包含外部传入的 Student）+ 多重性（0..*）+ 依赖（读取 AcademicConfig 静态常量）
class Course {
    private final String courseName;
    private final List<Student> enrolledStudents = new ArrayList<>(); // 聚合 + 单向导航（Course -> Student）

    public Course(String courseName) {
        this.courseName = courseName;
    }

    public boolean enroll(Student student) {
        // 依赖：临时访问 AcademicConfig 的类级常量，未持有 AcademicConfig 实例
        if (enrolledStudents.size() >= AcademicConfig.MAX_COURSE_CAPACITY) {
            System.out.println("选课失败：" + courseName + " 已满员，无法加入 " + student.getName());
            return false;
        }
        enrolledStudents.add(student);
        return true;
    }

    public void printRoster() {
        System.out.print(courseName + " 选课名单（共 " + enrolledStudents.size() + " 人）：");
        for (int i = 0; i < enrolledStudents.size(); i++) {
            System.out.print(enrolledStudents.get(i).getName());
            if (i < enrolledStudents.size() - 1) {
                System.out.print("、");
            }
        }
        System.out.println();
    }
}

// 7. 关联类（Association Class）：借阅记录，保存 Student 与 Book 关联本身的数据
class LoanRecord {
    private final Student borrower;
    private final Book book;
    private final int overdueDays;
    private LoanStatus status;

    public LoanRecord(Student borrower, Book book, int overdueDays) {
        this.borrower = borrower;
        this.book = book;
        this.overdueDays = overdueDays;
        this.book.markBorrowed();
        this.status = overdueDays > 0 ? LoanStatus.OVERDUE : LoanStatus.ACTIVE;
    }

    public Student getBorrower() {
        return borrower;
    }

    public Book getBook() {
        return book;
    }

    public int getOverdueDays() {
        return overdueDays;
    }

    public LoanStatus getStatus() {
        return status;
    }

    public void finishReturn() {
        this.book.markReturned();
        this.status = LoanStatus.RETURNED;
    }
}

// 8. 依赖（短暂交互）：费用计算器不长期保存 LoanRecord，只在方法调用时临时使用
class FeeCalculator {
    public double calculateFine(LoanRecord record) {
        if (record.getStatus() != LoanStatus.OVERDUE) {
            return 0.0;
        }
        return record.getOverdueDays() * AcademicConfig.DAILY_FINE_YUAN;
    }
}

public class Main {
    public static void main(String[] args) {
        // 创建图书实例，观察类级成员统计总数
        Book seBook = new Book("ISBN-001", "软件工程导论");
        Book javaBook = new Book("ISBN-002", "Java 核心技术");
        System.out.println("馆藏图书总数（类级方法）: " + Book.getTotalBooksCreated());

        // 创建学生实例（内部自动组合创建各自的 StudentCard）
        Student alice = new Student("Alice", "CARD-2026-01");
        Student bob = new Student("Bob", "CARD-2026-02");
        Student charlie = new Student("Charlie", "CARD-2026-03");
        System.out.println(alice.getName() + " 的校园卡号: " + alice.getCardNumber());

        // 演示聚合、多重性与依赖（人数上限来自 AcademicConfig）
        Course seCourse = new Course("CS2103 软件工程");
        seCourse.enroll(alice);
        seCourse.enroll(bob);
        seCourse.enroll(charlie); // 超过上限 2，预期提示满员
        seCourse.printRoster();

        // 演示关联类 LoanRecord 与枚举 LoanStatus
        LoanRecord loan = new LoanRecord(alice, seBook, 3);
        System.out.println("借阅记录: " + loan.getBorrower().getName()
                + " 借阅了 " + loan.getBook()
                + "，当前状态: " + loan.getStatus());

        // 演示短暂依赖：FeeCalculator 临时接收 LoanRecord 计算罚款
        FeeCalculator calculator = new FeeCalculator();
        double fine = calculator.calculateFine(loan);
        System.out.println("应付逾期罚款: " + fine + " 元");

        // 归还图书后状态切换
        loan.finishReturn();
        System.out.println("归还后状态: " + loan.getStatus()
                + "，图书是否仍在借出中: " + seBook.isBorrowed());
    }
}
```

### 代码要点解析/Step-by-Step Code Walkthrough

1. **封装与信息隐藏**：`Book.borrowed` 是 `private` 字段，外部只能通过 `markBorrowed()` 和 `markReturned()` 修改，防止重复借出同一本书。
2. **类级成员**：`Book.totalBooksCreated` 与 `Book.getTotalBooksCreated()` 属于 `Book` 类本身，通过类名调用，统计系统里一共实例化了多少本书。
3. **枚举防护**：`LoanStatus` 限定了借阅状态只能是 `ACTIVE`、`RETURNED`、`OVERDUE`，杜绝拼写错误的魔法字符串。
4. **组合 vs 聚合**：`Student` 内部自己 `new StudentCard(...)` 且不把 `StudentCard` 引用暴露给外界，体现强整体的组合关系；而 `Course` 只是通过 `enroll(student)` 接收外部已存在的 `Student` 对象，课程结束后学生依然存在，属于聚合。
5. **关联类与依赖**：`LoanRecord` 把“谁借了哪本书、逾期几天、状态如何”这类属于借阅关系本身的信息封装成独立类；`FeeCalculator` 仅在 `calculateFine(LoanRecord)` 参数里短暂使用它，属于依赖而非长期关联。

### 预期运行输出/Expected Output

```text
馆藏图书总数（类级方法）: 2
Alice 的校园卡号: CARD-2026-01
选课失败：CS2103 软件工程 已满员，无法加入 Charlie
CS2103 软件工程 选课名单（共 2 人）：Alice、Bob
借阅记录: Alice 借阅了 《软件工程导论》(ISBN-001)，当前状态: OVERDUE
应付逾期罚款: 4.5 元
归还后状态: RETURNED，图书是否仍在借出中: false
```

---

## 新手常见误区/Common Pitfalls

1. **误区一：把所有字段都写成 `public`，觉得写 getter/setter 太麻烦**
   - **纠正**：直接暴露内部字段会破坏封装的信息隐藏原则。一旦外部代码到处直接改 `book.borrowed = true`，日后你想加“检查库存”或“记录借阅日志”的逻辑时，不得不翻遍整个项目修改几十处调用点。
2. **误区二：通过具体对象变量调用 `static` 类级方法（如 `seBook.getTotalBooksCreated()`）**
   - **纠正**：虽然 Java 语法勉强允许这样做，但它极具误导性——会让读代码的人误以为结果取决于 `seBook` 这本书。始终通过类名 `Book.getTotalBooksCreated()` 调用类级成员。
3. **误区三：把“两条方向相反的单向关联”误当成“一条双向关联”**
   - **纠正**：判断是否是双向关联，要看两个方向的引用是不是在描述**同一段关系**。`Person.pet` 与 `Cat.owner` 是双向关联；`Person.pet` 与 `Cat.breeder`（繁育者）则是两条各自独立的单向关联。
4. **误区四：以为只要代码里做了“删 A 时顺带删 B”，A 和 B 就是组合关系**
   - **纠正**：级联删除只是实现手段，组合必须先在**业务概念上**成立“强整体-部分”关系，且不存在循环包含。例如“删除项目任务时顺带删除负责人账号”显然违背常识，不能仅仅因为写了级联删除就把它建模成组合。
5. **误区五：分不清依赖（Dependency）和关联（Association）**
   - **纠正**：看对象是不是**长期保存了对方的引用**。如果存成了类的成员变量（字段），那就是关联；如果只是在某个方法里作为参数传进来、当局部变量临时用完就扔，或者只是读取对方的 `static` 常量/方法，那就是依赖。

---

参考资料：SE-EDU（Software Engineering for Self-Directed Learners）教材 `oop/introduction`、`oop/objects`、`oop/classes`、`oop/associations` 章节；Apple《Object-Oriented Programming with Objective-C》概念引用。
