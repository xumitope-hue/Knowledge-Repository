---
domain: SE
type: concept
status: done
tags: [软件工程]
---

# 继承、接口与多态/Inheritance, Interfaces, and Polymorphism

在 [[SE/02 面向对象基础与类间关系 - OOP Basics and Associations|面向对象基础与类间关系（OOP Basics and Associations）]] 中，我们已经学会把现实实体封装成一个个类，并用关联和依赖把它们连接起来。现在想象一个新场景：学校要开发一套教职工管理系统，里面有授课教师（`AcademicStaff`）、行政人员（`AdminStaff`）、兼职助教（`TeachingAssistant`）。他们都有姓名、工号、基本薪资、调整薪资等共同属性和流程，但计算奖金和工作汇报的方式各不相同。

如果只用上一篇学到的基础类，你会遇到两个头疼的麻烦：
1. **大量复制粘贴**：每个类都要把 `name`、`id`、`getBasicInfo()` 抄一遍，日后想统一修改工号格式，就得挨个类去改，极易漏改。
2. **到处写 `if-else` 判断类型**：月底发工资时，你不得不写 `if (staff 是授课教师) ... else if (staff 是行政人员) ...`。每新招一种岗位，就得翻出全系统所有 `if-else` 挨个加分支。

**继承（Inheritance）、接口（Interfaces）与多态（Polymorphism）**正是为了解决“代码复用”和“统一处理不同类型对象”这两大难题而生的面向对象高级机制。

---

## 继承基础与类层次结构/Inheritance Basics and Class Hierarchies

### 什么是继承/What Is Inheritance

**继承（Inheritance）允许你基于一个已有的类来定义新类，从而自动复用已有类的数据和行为，并按需补充或改写特有功能。**

例如，已有一个通用的 `Report`（报告）类，包含 `wordCount` 属性和 `print()` 方法。现在需要写一个 `EvaluationReport`（评估报告）类，就可以让它继承 `Report`（在 Java 中使用 `extends` 关键字），不必再重复编写字数统计和打印代码。

行业中对继承双方有几组常见的等价叫法：
- **被继承的原有类**：基类（Base Class）、父类（Parent Class）、超类（Superclass）——含义**更通用（More General）**。
- **继承出来的新类**：派生类（Derived Class）、子类（Child Class / Subclass）、扩展类（Extended Class）——含义**更具体/更专门化（More Specialized）**。

继承不仅适合“基于旧类做新类”，也常用于**提取共性**：当你发现 `Man` 和 `Woman` 有大量相同行为但又不能合二为一时，可以把共同部分抽成一个更通用的父类 `Person`，再让 `Man` 和 `Woman` 共同继承 `Person`。

### 子类型与 `is-a` 关系/Subtypes and the "is-a" Relationship

从面向对象建模的角度来看，继承通常意味着**子类是父类的一种子类型（Subtype）**，父类是子类的**超类型（Supertype）**，二者满足 **`is-a`（是一种）** 关系：
- `EvaluationReport` **是一种** `Report`；
- `AcademicStaff` **是一种** `Staff`；
- `Parrot`（鹦鹉）**是一种** `Bird`（鸟），同时**也是一种** `Animal`（动物）。

当继承关系层层向下延伸时，就会形成**继承层次结构（Inheritance Hierarchy，又称继承树 Inheritance Tree）**，比如 `Animal → Bird → Parrot`。

### 单继承与多重继承/Single Inheritance vs. Multiple Inheritance

**多重继承（Multiple Inheritance）**是指一个类**直接**继承自多个父类。例如在概念上，“蜂蜜（`Honey`）”既是“食物（`Food`）”又是“药物（`Medicine`）”；“汽车（`Car`）”既是“交通工具（`Vehicle`）”，在财务上又是“资产（`Asset`）”和“负债（`Liability`）”。

不同语言对此采取了不同策略：
- **允许类多重继承的语言**：如 Python、C++。
- **禁止类多重继承的语言**：如 Java、C#（每个类最多只能 `extends` 一个父类）。原因是当两个父类恰好有同名但实现不同的方法时，容易引发歧义（经典的菱形继承问题）。Java 与 C# 选择用后文将讲到的**接口（Interface）**来安全地实现“同时具备多种身份/能力”。

---

## 可替代性/Substitutability

继承带来的一个核心性质叫做**可替代性（Substitutability）**：**子类的每一个实例都是父类的实例，但反过来不成立。因此，在任何期待父类对象的地方，都可以直接用子类对象来替代。**

举个直白的例子：所有 `AcademicStaff`（授课教师）都是 `Staff`（教职工），但一个 `Staff` 未必是 `AcademicStaff`（他可能是行政人员 `AdminStaff`）。因此：

```java
Staff staff = new AcademicStaff(); // 合法：子类对象可以替代父类对象
```

但反过来直接赋值是不合法的，编译器会直接报错：

```java
Staff staff = getSomeStaff();
AcademicStaff academic = staff;    // 编译报错：staff 未必真的是 AcademicStaff！
```

在更严格的软件设计中，这条规则进一步提炼为**里氏替换原则（Liskov Substitution Principle，简称 LSP——要求子类不仅语法上能替换父类，在运行行为上也不能破坏调用方对父类的合理预期）**，我们会在 [[SE/21 软件工程核心原则 - Software Engineering Principles|软件工程核心原则（Software Engineering Principles）]] 中深入展开。

---

## 方法重写与方法重载/Method Overriding and Method Overloading

这两个词只差一个字，却是初学者面试和写代码最容易搞混的一对概念。先记住一个前提概念——**类型签名（Type Signature）**：

> **类型签名（Type Signature）**指的是一个方法**参数类型的有序序列**。**返回值类型**和**参数名字**都**不属于**类型签名，但**参数顺序**属于类型签名。

| 方法声明 | 类型签名 |
| :--- | :--- |
| `int add(int x, int y)` | `(int, int)` |
| `void add(int a, int b)` | `(int, int)`（与上一行签名完全相同！） |
| `void show(int x, double y)` | `(int, double)` |
| `void show(double x, int y)` | `(double, int)`（参数顺序不同，签名不同） |

明确了类型签名，再看重写与重载就一目了然：

### 方法重写/Method Overriding

**方法重写（Method Overriding）**是指**子类重新实现从父类继承来的方法**，以改变其具体行为。构成重写的硬性条件是：
1. 发生在**父子类（或接口实现类）**之间；
2. **方法名相同**；
3. **类型签名完全相同**；
4. **返回值类型相同**（或者是父类方法返回值类型的子类型）。

在 Java 中，强烈建议在重写的方法上方加上 `@Override` 注解——万一你不小心拼错方法名或写错参数类型，编译器会立刻提醒你“这并没有真正重写父类方法”。

### 方法重载/Method Overloading

**方法重载（Method Overloading）**是指在**同一个类**（或继承体系）中定义了**多个方法名相同、但类型签名不同**的方法，用来表示“做类似的事情，但接受不同种类的输入参数”。

常见例子：
- **重载构造函数**：`Account()`（无参构造）和 `Account(String name, String number, double balance)`（带参构造）；
- **重载普通方法**：`calculateGrade(int[] averages)` 与 `calculateGrade(String studentId)`。

### 重写与重载对比表/Overriding vs. Overloading Comparison

| 对比维度 | 方法重写（Overriding） | 方法重载（Overloading） |
| :--- | :--- | :--- |
| 核心目的 | 子类定制/替换父类已有的行为 | 提供多种参数组合来执行相似操作 |
| 发生位置 | 父类与子类之间 | 通常在同一个类内（也可跨父子类） |
| 方法名 | 必须相同 | 必须相同 |
| 类型签名（参数列表） | **必须完全相同** | **必须不同** |
| 返回值类型 | 必须相同（或其子类型） | 可以相同，也可以不同（但仅靠返回值不同不能构成重载！） |
| 绑定时机 | 运行时决定（动态绑定） | 编译时决定（静态绑定） |

---

## 抽象类、抽象方法与接口/Abstract Classes, Abstract Methods, and Interfaces

### 抽象类与抽象方法/Abstract Classes and Abstract Methods

有时候，我们提取出一个通用父类（例如 `Animal` 或 `Staff`），只是为了归纳所有子类的共同属性和行为规范——在现实逻辑中，你不可能在院子里养一只“既不是猫也不是狗、仅仅是抽象动物”的生物，也不可能给一个“没有具体岗位的抽象教职工”发工资。这时就应该把它声明为**抽象类（Abstract Class）**。

- **抽象类（Abstract Class）**：用 `abstract class` 声明的类，**不能直接 `new` 实例化，只能被子类继承**。它可以包含普通字段、具体已实现的方法，也可以包含抽象方法。
- **抽象方法（Abstract Method）**：只有方法签名、**没有方法体实现**的方法（例如 `abstract void move();`）。因为每一种动物的移动方式各不相同，父类无法写出放之四海而皆准的实现，所以强迫所有具体子类必须自己实现它。
- **硬性规则**：**只要一个类包含至少一个抽象方法，这个类本身就必须声明为抽象类**（因为类定义不完整，无法据此直接构造对象）。

### 接口/Interfaces

**接口（Interface）是一份纯粹的行为规范（Behavior Specification）或“契约（Contract）”**，它列出一组方法声明，规定“凡是宣称实现了这个接口的类，都必须具备这些能力”，而不关心你内部怎么写。

例如，定义一个 `SalariedStaff`（领薪人员）接口，规定必须支持 `setSalary(double)` 和 `getSalary()` 两个方法。`AcademicStaff` 声明 `implements SalariedStaff` 后，就必须把这两个方法全部实现出来。

接口带来的两大好处：
1. **同样建立 `is-a` 关系与可替代性**：`AcademicStaff` 实现了 `SalariedStaff`，那么 `AcademicStaff` 就是一种 `SalariedStaff`，可以写出 `SalariedStaff ss = new AcademicStaff();`。
2. **突破单继承限制**：在 Java 中，一个类只能 `extends` 一个父类，但可以同时 `implements` 多个接口（例如既实现 `Payable` 可发薪，又实现 `Notifiable` 可接收通知）。

> [!NOTE] Java 8+ 补充说明
> 概念上接口代表“纯行为规范，不含实现”。从 Java 8 开始，语法上允许接口包含 `default` 默认方法和 `static` 静态方法以便平滑演进旧接口，但接口依然不能保存实例状态字段（只能有 `public static final` 常量），且不能直接实例化。

### 具体类、抽象类与接口的本质区别/Class vs. Abstract Class vs. Interface

SE-EDU 用三句极精炼的话概括了三者的核心差异：

| 类型 | 本质定义 | 能否实例化 | 典型适用场景 |
| :--- | :--- | :---: | :--- |
| **具体类（Class）** | 行为规范 + **完整实现** | 能 | 明确存在且可直接创建对象的实体（如 `AcademicStaff`、`Book`） |
| **抽象类（Abstract Class）** | 行为规范 + **可能不完整的实现** | 不能 | 多个紧密相关的子类共享字段、构造逻辑和部分通用代码，同时留出若干差异方法让子类填空（如 `Staff`、`Animal`） |
| **接口（Interface）** | **纯行为规范**（无实例状态） | 不能 | 定义跨继承树的通用能力契约（如 `Payable`、`Comparable`、`Notifiable`），或让多个团队先约定接口再并行开发 |

---

## 静态绑定与动态绑定/Static Binding and Dynamic Binding

当你写下一行方法调用代码时，编译器和运行时环境需要确定“到底执行哪一份方法体”，这个过程称为**绑定（Binding）**：

### 静态绑定（早绑定）/Static Binding (Early Binding)

**静态绑定（Static Binding，又称早绑定 Early Binding）**是指在**编译阶段**就已经唯一确定要调用哪一个方法实现。

- **典型场景**：**方法重载（Overloading）**采用静态绑定。例如你调用 `calculateGrade("A1213232")`，编译器一看实参是 `String`，编译时就直接锁定了 `calculateGrade(String)` 这一份实现；调用 `new Account()` 也直接在编译期绑定到无参构造函数。

### 动态绑定（晚绑定）/Dynamic Binding (Late Binding)

**动态绑定（Dynamic Binding，又称晚绑定 Late Binding）**是指方法调用在**程序运行时**才根据对象的**实际类型（Actual Type）**决定执行哪一份实现，而不是在编译期按变量的声明类型（Declared Type）写死。

- **典型场景**：**方法重写（Overriding）**采用动态绑定。看下面这段经典循环：

```java
void adjustAllSalaries(List<Staff> staffList, double percent) {
    for (Staff s : staffList) {
        s.adjustSalary(percent); // s 的声明类型是 Staff，但运行时实际对象可能是 AcademicStaff 或 AdminStaff
    }
}
```

表面上看代码调用的是 `Staff` 的 `adjustSalary`，但在程序运行到这一行时，Java 虚拟机（JVM）会检查 `s` 实际指向的对象是谁：
- 如果 `s` 实际是 `AcademicStaff` 且重写了 `adjustSalary`，就执行 `AcademicStaff` 的版本；
- 如果 `s` 实际是 `AdminStaff` 且没有重写该方法，则回退执行父类 `Staff` 中的版本。

---

## 多态的原理与实战价值/How Polymorphism Works and Why It Matters

**多态（Polymorphism）**字面意思是“呈现多种形态的能力”。在 OOP 中，它指的是：**不同类的对象接收到完全相同的消息（方法调用）时，能够各自按照自己的方式作出不同回应。**

换句话说，你可以**只针对父类或接口编写一套通用代码**，把各种子类对象放进同一个集合或传给同一个方法，运行时却能自动触发每个对象的专属行为——例如对 `Animal` 类型的变量 `a` 调用 `a.speak()`，当 `a` 实际是 `Cat` 时返回 `"Meow"`，实际是 `Dog` 时返回 `"Woof"`。

### 成就多态的三大机制/Three Concepts That Combine to Achieve Polymorphism

SE-EDU 清晰地指出了多态背后的“三驾马车”，缺一不可：

1. **可替代性（Substitutability）**：让你能把不同子类的对象统一当成父类/接口类型来存放和传递（“把不同类型当作同一种类型看待”）。
2. **方法重写（Method Overriding）**：让不同子类能够为同一个方法名提供各自的差异化实现（“面对同一请求，各有各的做法”）。
3. **动态绑定（Dynamic Binding）**：让调用父类/接口方法的代码在运行时自动路由到实际子类的重写版本（“按声明类型调用，按实际类型执行”）。

### 多态带来的工程红利/Engineering Benefit of Polymorphism

多态让你彻底告别满屏的 `if-else` 类型判断。日后学校新增一种 `ResearchFellow`（研究员）岗位时，只需要新建一个继承 `Staff` 的类并重写算薪方法，**原来的发薪循环代码一行都不用改**——这正是后续 [[SE/21 软件工程核心原则 - Software Engineering Principles|软件工程核心原则（Software Engineering Principles）]] 中**开闭原则（Open-Closed Principle，即“对扩展开放、对修改关闭”）**的经典体现。

---

## 完整可运行 Java 示例：校园教职工薪资与通知系统/Complete Runnable Java Example: Campus Staff Payroll and Notification System

下面的完整单文件示例同时演示了：继承、抽象类与抽象方法、多接口实现、方法重写（`@Override`）、方法重载（静态绑定）、可替代性以及基于动态绑定的多态。将代码保存为 `Main.java` 后运行 `javac Main.java && java Main` 即可验证。

```java
import java.util.ArrayList;
import java.util.List;

// 1. 接口一（行为契约）：可计算月薪
interface Payable {
    double calculateMonthlyPay();
    String getPaySummary();
}

// 2. 接口二（行为契约）：可接收校园通知（演示一个类可实现多个接口）
interface Notifiable {
    void sendNotice(String message);
}

// 3. 抽象父类：提取所有教职工的共同状态与通用方法，禁止直接 new Staff()
abstract class Staff implements Payable, Notifiable {
    private final String id;
    private final String name;
    protected double baseSalary; // protected 允许子类直接读取

    public Staff(String id, String name, double baseSalary) {
        this.id = id;
        this.name = name;
        this.baseSalary = baseSalary;
    }

    public String getName() {
        return name;
    }

    public String getBasicInfo() {
        return "[" + id + "] " + name + "（" + getRoleTitle() + "）";
    }

    // 抽象方法：不同岗位职称不同，强制子类自行实现
    public abstract String getRoleTitle();

    // 默认实现（子类可选择重写，也可直接沿用）
    @Override
    public void sendNotice(String message) {
        System.out.println("  -> 发送校内邮件给 " + name + "：" + message);
    }

    @Override
    public String getPaySummary() {
        return getBasicInfo() + " 本月应发：" + formatAmount(calculateMonthlyPay());
    }

    // 4. 方法重载（Overloading，静态绑定）：同名但类型签名不同
    public static String formatAmount(double amount) {
        return formatAmount(amount, "元");
    }

    public static String formatAmount(double amount, String currency) {
        return String.format("%.2f %s", amount, currency);
    }
}

// 5. 子类一：授课教师（基本工资 + 课时补贴）
class AcademicStaff extends Staff {
    private final int teachingHours;
    private final double hourlyAllowance;

    public AcademicStaff(String id, String name, double baseSalary,
                         int teachingHours, double hourlyAllowance) {
        super(id, name, baseSalary);
        this.teachingHours = teachingHours;
        this.hourlyAllowance = hourlyAllowance;
    }

    @Override
    public String getRoleTitle() {
        return "授课教师";
    }

    // 方法重写（Overriding，动态绑定）
    @Override
    public double calculateMonthlyPay() {
        return baseSalary + teachingHours * hourlyAllowance;
    }
}

// 6. 子类二：行政人员（基本工资 + 固定绩效奖金，并定制通知渠道）
class AdminStaff extends Staff {
    private final double performanceBonus;

    public AdminStaff(String id, String name, double baseSalary, double performanceBonus) {
        super(id, name, baseSalary);
        this.performanceBonus = performanceBonus;
    }

    @Override
    public String getRoleTitle() {
        return "行政人员";
    }

    @Override
    public double calculateMonthlyPay() {
        return baseSalary + performanceBonus;
    }

    // 重写父类的通知方式：除邮件外额外推短信
    @Override
    public void sendNotice(String message) {
        super.sendNotice(message);
        System.out.println("  -> 同步推送行政工作短信给 " + getName());
    }
}

public class Main {
    // 多态方法：只依赖 Payable 接口，不关心底层是哪种具体岗位
    private static void runPayroll(List<Payable> payables) {
        double total = 0.0;
        System.out.println("=== 月度薪资结算 ===");
        for (Payable p : payables) {
            // 动态绑定：运行时自动调用各自子类的 calculateMonthlyPay()
            System.out.println(p.getPaySummary());
            total += p.calculateMonthlyPay();
        }
        // 静态绑定：编译期根据参数类型 (double, String) 选择第二个重载版本
        System.out.println("本月薪资总支出：" + Staff.formatAmount(total, "RMB"));
    }

    private static void broadcast(List<Notifiable> targets, String message) {
        System.out.println("\n=== 群发发薪通知 ===");
        for (Notifiable target : targets) {
            target.sendNotice(message);
        }
    }

    public static void main(String[] args) {
        // 可替代性：用抽象父类 Staff 引用指向具体子类对象
        Staff profLin = new AcademicStaff("T001", "林教授", 12000.0, 20, 150.0);
        Staff msChen = new AdminStaff("A002", "陈老师", 8500.0, 1200.0);

        // Staff invalid = new Staff("X", "测试", 0); // 若取消注释会编译报错：抽象类不能实例化

        // 同样通过可替代性，把不同子类放进接口集合
        List<Payable> payrollList = new ArrayList<>();
        payrollList.add(profLin);
        payrollList.add(msChen);

        List<Notifiable> notifyList = new ArrayList<>();
        notifyList.add(profLin);
        notifyList.add(msChen);

        runPayroll(payrollList);
        broadcast(notifyList, "本月工资条已生成，请及时查收。");
    }
}
```

### 代码要点解析/Step-by-Step Code Walkthrough

1. **抽象类 + 多接口**：`Staff` 同时实现 `Payable` 和 `Notifiable`，把共享的 `id`、`name`、`baseSalary` 和 `getPaySummary()` 沉淀在父类，而把各岗位不同的 `getRoleTitle()` 和 `calculateMonthlyPay()` 留给子类完成。
2. **重写与动态绑定**：`runPayroll` 只知道 `Payable` 接口，却能在循环中自动算出林教授的“基本工资 + 课时费（15000.00）”和陈老师的“基本工资 + 绩效奖（9700.00）”；`broadcast` 对林教授只发邮件，对陈老师则会额外发短信。
3. **重载与静态绑定**：`Staff.formatAmount(double)` 和 `Staff.formatAmount(double, String)` 名字相同但签名不同，编译期就确定了每次调用匹配哪一个版本。

### 预期运行输出/Expected Output

```text
=== 月度薪资结算 ===
[T001] 林教授（授课教师） 本月应发：15000.00 元
[A002] 陈老师（行政人员） 本月应发：9700.00 元
本月薪资总支出：24700.00 RMB

=== 群发发薪通知 ===
  -> 发送校内邮件给 林教授：本月工资条已生成，请及时查收。
  -> 发送校内邮件给 陈老师：本月工资条已生成，请及时查收。
  -> 同步推送行政工作短信给 陈老师
```

---

## 新手常见误区/Common Pitfalls

1. **误区一：忘了加 `@Override`，不小心把“重写”写成了“重载”**
   - **纠正**：比如父类是 `calculate(double rate)`，子类手误写成 `calculate(int rate)`。如果不加 `@Override`，编译器以为你在定义新的重载方法，不会报错，结果多态调用时永远进不去子类方法。**凡是意图重写父类或接口的方法，一律加上 `@Override`。**
2. **误区二：以为只要返回值类型不同，就能构成方法重载**
   - **纠正**：返回值类型**不属于**类型签名！在同一个类里同时写 `int getScore()` 和 `String getScore()` 会直接导致编译错误，因为调用 `getScore()` 时编译器根本无法判断你想调哪一个。
3. **误区三：试图直接 `new` 一个抽象类或接口**
   - **纠正**：抽象类和接口本身定义不完整，只能作为变量类型或参数类型使用（借助可替代性），必须实例化实现了它们的具体子类。
4. **误区四：为了图省事复用几行代码，乱用继承，违背 `is-a` 关系**
   - **纠正**：比如为了复用 `ArrayList` 的几个方法，让 `Stack`（栈）直接 `extends ArrayList`，结果调用方居然能直接从栈中间 `remove(2)`，彻底破坏了栈的语义。如果两个类只是“拥有/使用”关系（`has-a`），请使用 [[SE/02 面向对象基础与类间关系 - OOP Basics and Associations|组合或关联（OOP Basics and Associations）]]，而不是继承。
5. **误区五：误把“父类引用能指向子类对象”当成“能直接通过父类引用调用子类独有方法”**
   - **纠正**：`Staff s = new AcademicStaff(...);` 之后，编译器只允许你通过 `s` 调用 `Staff` 类中声明过的方法（这是编译期的类型安全检查）。只有当该方法定义在父类/接口中并被子类重写时，才能通过多态自动执行子类实现。

---

参考资料：SE-EDU（Software Engineering for Self-Directed Learners）教材 `oop/inheritance`、`oop/polymorphism`、`oop/more` 章节；Oracle Java Tutorials（Interfaces & Inheritance）；Apple《Object-Oriented Programming with Objective-C》概念引用。
