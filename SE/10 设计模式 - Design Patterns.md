---
domain: SE
type: concept
status: done
tags: [软件工程]
---

# 设计模式/Design Patterns

下围棋时，高手遇到常见的局部局面，不需要每一步都从零穷举，而是会直接使出经过千百年检验的“定式”；盖房子时，建筑师也不会每次都重新发明楼梯和玄关的布局（事实上，“模式”这个概念正是从建筑学家 Christopher Alexander 的著作 *The Timeless Way of Building* 借鉴而来）。

写代码也一样。无论你做电商网站、图书馆系统还是小游戏，总会在不同项目里反复撞上同一批棘手的设计难题，比如：“后端数据改了，怎么通知多个界面同步刷新，又不让后端死死依赖界面？”前辈工程师们把这些反复验证过的好套路总结下来并起好名字，这就是**设计模式（Design Patterns）**。当你觉得某个类关系越写越别扭、改一处牵动全身，或者想用一句话向队友讲清一种经典类协作结构时，设计模式就是你的得力工具箱。

---

## 什么是设计模式及其描述格式/What Are Design Patterns and Their Format

**设计模式（Design Pattern）** 的定义是：**在特定上下文（Context）中，针对反复出现（Commonly Recurring）的软件设计问题的一套优雅、可复用的解决方案（Elegant Reusable Solution）。**

这一概念由被称为“四人帮（Gang of Four, GoF）”的四位作者（Erich Gamma、Richard Helm、Ralph Johnson、John Vlissides）在经典著作 *Design Patterns: Elements of Reusable Object-Oriented Software* 中推向了全球软件工程界。

为了让所有人都能准确理解一个模式什么时候该用、怎么用，软件工程通常按以下**标准格式**描述一个设计模式：

- **上下文（Context）**：在什么业务场景或设计处境下会遇到这个问题。
- **问题（Problem）**：需要解决的核心矛盾或痛点是什么。
- **解决方案（Solution）**：核心结构与协作思路（只给出最通用的骨架，落地时可按实际项目微调）。
- **反模式（Anti-Patterns，可选）**：人们常踩坑的错误或拙劣做法，用来反衬为什么需要该模式。
- **后果与权衡（Consequences，可选）**：套用这个模式带来的好处与代价。
- **其他有用信息（可选）**：代码示例、真实框架案例、相关联的其他模式等。

---

## 核心设计模式精讲/Core Design Patterns

下面逐一精讲 SE-EDU 精选的 6 个最实用、初学者最容易在真实项目中遇上的核心模式，每个模式都配有完整、可直接编译运行的 Java 示例。

### 1. 单例模式/Singleton Pattern

- **上下文（Context）**：系统里某些核心类（例如全局唯一的逻辑主控器 `Logic`、配置管理器），从头到尾最多只应该存在**一个实例**，这种唯一实例称为**单例（Singleton）**。
- **问题（Problem）**：普通类的构造方法是 `public` 的，任何代码都可以随手 `new` 出多个实例，导致状态分裂或资源冲突。
- **解决方案（Solution）**：
  1. 把构造方法设为 `private`，彻底堵死外部直接 `new` 的通道；
  2. 在类内部定义一个 `private static` 字段保存唯一实例；
  3. 对外提供一个 `public static getInstance()` 方法：第一次调用时创建该唯一实例，之后所有调用都直接返回同一个实例。
  - 在 [[SE/07 UML 静态结构建模 - UML Structural Modeling|UML 类图]] 中，可以用构造型 `<<Singleton>>` 标明该类扮演单例角色。

```java
class Logic {
    // 1. 私有静态字段：保存全局唯一实例
    private static Logic theOne = null;
    private int processedCount = 0;

    // 2. 私有构造方法：禁止外部 new Logic()
    private Logic() {
        System.out.println("Logic 唯一实例已初始化。");
    }

    // 3. 公有静态入口：首次调用时才创建（懒加载），后续直接复用
    public static Logic getInstance() {
        if (theOne == null) {
            theOne = new Logic();
        }
        return theOne;
    }

    public void executeTask(String taskName) {
        processedCount++;
        System.out.println("执行任务 #" + processedCount + "：" + taskName);
    }
}

public class SingletonDemo {
    public static void main(String[] args) {
        Logic firstRef = Logic.getInstance();
        firstRef.executeTask("加载存档");

        Logic secondRef = Logic.getInstance();
        secondRef.executeTask("保存进度");

        // 验证两次获取的是否为内存中完全相同的同一个对象
        System.out.println("firstRef == secondRef ? " + (firstRef == secondRef));
    }
}
```

**预期输出**：

```text
Logic 唯一实例已初始化。
执行任务 #1：加载存档
执行任务 #2：保存进度
firstRef == secondRef ? true
```

**优缺点与审慎评估（Evaluation）**：

| 优点（Pros） | 弊端（Cons） |
| :--- | :--- |
| 实现简单，几行代码就能保证唯一性 | **本质上像一个全局变量**，会悄悄增加全项目的 [[SE/06 软件设计与核心基础 - Software Design Fundamentals\|耦合（Coupling）]] |
| 代码任何角落都能轻松拿到该实例 | **测试困难**：做 [[SE/17 软件测试与自动化测试 - Software Testing and Test Automation\|单元测试]] 时很难用测试替身（Stub，即返回固定假结果的简化替代对象）替换单例，因为 `static` 方法无法被重写 |
| 避免意外重复创建浪费资源 | **测试状态污染**：单例会把上一个测试留下的数据带到下一个测试中，破坏测试独立性 |

> [!WARNING]
> **何时才应该使用单例模式？** 仅仅因为“这个类我只打算建一个对象”并不足以成为用单例的理由（你在 `main()` 里只 `new` 一次并传参给需要的模块就行了）。**只有当“除了需要唯一实例外，还存在被误创建多个实例的风险，且重复创建会引发真实严重后果”时，才建议使用单例模式。**

---

### 2. 外观模式/Facade Pattern

- **上下文（Context）**：一个组件（如 `UI`）需要使用另一个组件内部深处多个类的能力（如 `Logic` 组件里的 `Book`、`Member`、`LoanRecord`）。
- **问题（Problem）**：希望外部能够顺利使用该组件的功能，同时**不暴露内部复杂的类结构**，避免外部与内部细节强耦合。
- **解决方案（Solution）**：在组件内部与外部调用方之间放一个“统一前台接待员”——**外观类（Façade，源自法语“建筑正面”）**，规定所有外部访问都只能通过这个外观类进行。

```mermaid
classDiagram
    class LibraryUi
    class LibraryFacade {
        <<Facade>>
        +borrowBook(memberName: String, bookTitle: String) void
    }
    class MemberRegistry
    class BookCatalog
    class LoanRecorder

    LibraryUi --> LibraryFacade
    LibraryFacade --> MemberRegistry
    LibraryFacade --> BookCatalog
    LibraryFacade --> LoanRecorder
```

```java
// 子系统内部类 1：会员校验
class MemberRegistry {
    public boolean isValidMember(String memberName) {
        System.out.println("[内部] 校验会员资格：" + memberName);
        return true;
    }
}

// 子系统内部类 2：图书库存
class BookCatalog {
    public boolean reserveBook(String bookTitle) {
        System.out.println("[内部] 锁定图书库存：《" + bookTitle + "》");
        return true;
    }
}

// 子系统内部类 3：借阅登记
class LoanRecorder {
    public void recordLoan(String memberName, String bookTitle) {
        System.out.println("[内部] 登记借阅记录：" + memberName + " 借出《" + bookTitle + "》");
    }
}

// 外观类（Facade）：对外提供简洁的一站式入口，屏蔽内部 3 个类的协作细节
class LibraryFacade {
    private final MemberRegistry memberRegistry = new MemberRegistry();
    private final BookCatalog bookCatalog = new BookCatalog();
    private final LoanRecorder loanRecorder = new LoanRecorder();

    public void borrowBook(String memberName, String bookTitle) {
        if (memberRegistry.isValidMember(memberName) && bookCatalog.reserveBook(bookTitle)) {
            loanRecorder.recordLoan(memberName, bookTitle);
            System.out.println("[结果] 借书成功！");
        }
    }
}

public class FacadeDemo {
    public static void main(String[] args) {
        // UI 客户端只需要认识 LibraryFacade，完全不知道内部还有 3 个类
        LibraryFacade library = new LibraryFacade();
        library.borrowBook("Alice", "Clean Code");
    }
}
```

**预期输出**：

```text
[内部] 校验会员资格：Alice
[内部] 锁定图书库存：《Clean Code》
[内部] 登记借阅记录：Alice 借出《Clean Code》
[结果] 借书成功！
```

---

### 3. 命令模式/Command Pattern

- **上下文（Context）**：系统需要执行多种截然不同的操作命令，比如 `Sort`（排序）、`List`（列出）、`Reset`（重置）、`Add`（新增）。
- **问题（Problem）**：希望调度方（例如命令队列 `CommandQueue` 或快捷键按钮）能够统一排队、执行甚至撤销这些命令，而**不需要用一长串 `if-else` 去识别每个命令的具体类型**。
- **解决方案（Solution）**：把每一个“请求/命令”封装成一个实现统一 `<<Command>>` 接口（或抽象类）的对象。借助 [[SE/03 继承、接口与多态 - Inheritance, Interfaces, and Polymorphism|多态（Polymorphism）]]，调用方只需要调用 `command.execute()`，完全无需关心里面装的是哪种具体命令；若支持撤销（Undo），具体命令对象还可以在执行前保存恢复所需的状态。

通用角色分工：
- **`<<Client>>`**：创建具体命令对象，并将其与实际干活的接收者（`<<Receiver>>`）关联起来，再交给调用者；
- **`<<Command>>`**：统一命令接口（声明 `execute()`、可选 `undo()`）；
- **`<<ConcreteCommand>>`**：具体命令实现，内部调用 `Receiver` 完成操作；
- **`<<Invoker>>`**：调用者/调度器（如 `CommandQueue`），只依赖 `Command` 接口；
- **`<<Receiver>>`**：真正执行底层数据修改的目标对象（如 `DataStore`）。

```mermaid
classDiagram
    class Command {
        <<interface>>
        +execute() void
        +undo() void
    }
    class AddItemCommand {
        -DataStore store
        -String item
        +execute() void
        +undo() void
    }
    class DataStore {
        +add(item: String) void
        +remove(item: String) void
    }
    class CommandQueue {
        +enqueue(cmd: Command) void
        +runAll() void
        +undoLast() void
    }

    Command <|.. AddItemCommand
    AddItemCommand --> DataStore : receiver
    CommandQueue o-- Command : invoker
```

```java
import java.util.ArrayList;
import java.util.List;
import java.util.Stack;

// Receiver（接收者）：真正存储数据的对象
class DataStore {
    private final List<String> items = new ArrayList<>();

    public void add(String item) {
        items.add(item);
        System.out.println("当前数据：" + items);
    }

    public void remove(String item) {
        items.remove(item);
        System.out.println("当前数据：" + items);
    }
}

// Command（抽象命令接口）
interface Command {
    void execute();
    void undo();
}

// ConcreteCommand（具体命令）：封装“添加一项”及其撤销逻辑
class AddItemCommand implements Command {
    private final DataStore store;
    private final String item;

    public AddItemCommand(DataStore store, String item) {
        this.store = store;
        this.item = item;
    }

    @Override
    public void execute() {
        System.out.println("执行命令：添加 " + item);
        store.add(item);
    }

    @Override
    public void undo() {
        System.out.println("撤销命令：移除 " + item);
        store.remove(item);
    }
}

// Invoker（调用者）：只认 Command 接口，不知道具体命令类型
class CommandRunner {
    private final Stack<Command> history = new Stack<>();

    public void run(Command command) {
        command.execute();
        history.push(command);
    }

    public void undoLast() {
        if (!history.isEmpty()) {
            history.pop().undo();
        }
    }
}

public class CommandDemo {
    public static void main(String[] args) {
        DataStore store = new DataStore();
        CommandRunner runner = new CommandRunner();

        // Client 创建具体命令并交给 Invoker 执行
        runner.run(new AddItemCommand(store, "任务A"));
        runner.run(new AddItemCommand(store, "任务B"));
        runner.undoLast();
    }
}
```

**预期输出**：

```text
执行命令：添加 任务A
当前数据：[任务A]
执行命令：添加 任务B
当前数据：[任务A, 任务B]
撤销命令：移除 任务B
当前数据：[任务A]
```

---

### 4. 观察者模式/Observer Pattern

- **上下文（Context）**：当一个对象（例如学生名册 `StudentList`）的数据发生变化时，一个或多个其他对象（例如学生列表界面 `StudentListUi`、人数统计界面 `StudentStatsUi`）希望能自动收到通知并更新。
- **问题（Problem）**：被观察的对象（`StudentList`）**不希望耦合于**这些具体的界面类——否则每新增一个新图表或新窗口，都得回头修改 `StudentList` 的源码。
- **解决方案（Solution）**：引入双方都认识的中间接口 `<<Observer>>`。
  1. 所有想接收通知的界面类都实现 `Observer` 接口的 `update()` 方法；
  2. 被观察者（`<<Observable>>`）内部维护一份 `List<Observer>` 订阅名单，并提供 `addObserver(Observer)` 注册方法；
  3. 一旦数据变动，被观察者遍历名单，利用多态逐一调用 `o.update()`，完全无需知道它们具体是谁。
  - 这也是 JavaFX、Swing 等主流 GUI 框架处理按钮点击监听的底层基石，并与 [[SE/09 软件架构与架构风格 - Software Architecture and Architectural Styles|事件驱动架构]] 紧密呼应。

```mermaid
classDiagram
    class Observer {
        <<interface>>
        +update() void
    }
    class StudentList {
        -List~Observer~ observers
        -List~String~ students
        +addObserver(o: Observer) void
        +addStudent(name: String) void
        -notifyObservers() void
    }
    class StudentListUi {
        +update() void
    }
    class StudentStatsUi {
        +update() void
    }

    StudentList --> "*" Observer : notifies
    Observer <|.. StudentListUi
    Observer <|.. StudentStatsUi
```

```java
import java.util.ArrayList;
import java.util.List;

// 1. 双方共同依赖的抽象观察者接口
interface Observer {
    void update();
}

// 2. 被观察者（Observable）：只知道 Observer 接口，不认识任何具体 UI 类
class StudentList {
    private final List<String> students = new ArrayList<>();
    private final List<Observer> observers = new ArrayList<>();

    public void addObserver(Observer o) {
        observers.add(o);
    }

    public void addStudent(String name) {
        students.add(name);
        notifyObservers(); // 数据变动，自动广播通知
    }

    public List<String> getStudents() {
        return students;
    }

    private void notifyObservers() {
        for (Observer o : observers) {
            o.update();
        }
    }
}

// 3. 具体观察者 A：展示学生名单
class StudentListUi implements Observer {
    private final StudentList studentList;

    public StudentListUi(StudentList studentList) {
        this.studentList = studentList;
    }

    @Override
    public void update() {
        System.out.println("[列表界面刷新] 当前名单：" + studentList.getStudents());
    }
}

// 4. 具体观察者 B：展示人数统计
class StudentStatsUi implements Observer {
    private final StudentList studentList;

    public StudentStatsUi(StudentList studentList) {
        this.studentList = studentList;
    }

    @Override
    public void update() {
        System.out.println("[统计界面刷新] 学生总数：" + studentList.getStudents().size());
    }
}

public class ObserverDemo {
    public static void main(String[] args) {
        StudentList model = new StudentList();
        StudentListUi listUi = new StudentListUi(model);
        StudentStatsUi statsUi = new StudentStatsUi(model);

        // 初始化阶段订阅更新
        model.addObserver(listUi);
        model.addObserver(statsUi);

        // 新增学生时，两个界面自动收到通知
        model.addStudent("Alice");
        model.addStudent("Bob");
    }
}
```

**预期输出**：

```text
[列表界面刷新] 当前名单：[Alice]
[统计界面刷新] 学生总数：1
[列表界面刷新] 当前名单：[Alice, Bob]
[统计界面刷新] 学生总数：2
```

---

### 5. 模型-视图-控制器模式/Model-View-Controller (MVC) Pattern

- **上下文（Context）**：绝大多数交互式应用都需要同时做三件事：保存与维护业务数据、把数据以不同形式展示给用户（往往有多个界面）、响应用户的点击或输入来修改数据。
- **问题（Problem）**：如果把数据逻辑、界面渲染和输入处理全写在一起，三者会纠缠成严重的高耦合，换一个界面或改一条业务规则都牵一发而动全身。
- **解决方案（Solution）**：将应用解耦为三个各司其职的组件：
  1. **模型（Model）**：负责维护应用状态与核心业务规则，状态变化时可通知关注它的组件（常结合观察者模式）。
  2. **视图（View）**：负责向用户呈现信息并提供交互界面，从模型或控制器提供的数据中获取要展示的内容。
  3. **控制器（Controller）**：负责接收和解析用户输入（如按钮点击、命令提交），并协调后续动作——调用 Model 执行业务操作，或触发 View 刷新。

> [!NOTE]
> 在实际项目中，UI 通常是 View 和 Controller 的组合；若程序非常简单且只有一个视图，View 和 Controller 甚至可以合并。此外，桌面端 GUI 的 MVC 与 Web 后端框架（如 Spring MVC）中的 MVC 存在不同变体。从粒度来看，MVC 更偏向一种**架构模式（Architectural Pattern）**。

```mermaid
flowchart LR
    User(["用户"]) -->|"点击/输入"| Controller["Controller（控制器）"]
    Controller -->|"调用业务方法"| Model["Model（模型）"]
    Controller -->|"驱动更新"| View["View（视图）"]
    Model -.->|"状态变更通知 / 提供数据"| View
    View -->|"展示界面"| User
```

```java
// Model：只管数据和业务规则
class StudentModel {
    private String name;
    private int score;

    public StudentModel(String name, int score) {
        this.name = name;
        this.score = score;
    }

    public String getName() { return name; }
    public int getScore() { return score; }

    public void updateScore(int newScore) {
        if (newScore >= 0 && newScore <= 100) {
            this.score = newScore;
        }
    }
}

// View：只管把信息展示给用户
class StudentView {
    public void render(String name, int score) {
        System.out.println("=== 学生成绩卡 === 姓名：" + name + " | 成绩：" + score);
    }
}

// Controller：接收外部动作，协调 Model 和 View
class StudentController {
    private final StudentModel model;
    private final StudentView view;

    public StudentController(StudentModel model, StudentView view) {
        this.model = model;
        this.view = view;
    }

    public void onScoreChangeRequest(int newScore) {
        model.updateScore(newScore);
        view.render(model.getName(), model.getScore());
    }
}

public class MvcDemo {
    public static void main(String[] args) {
        StudentModel model = new StudentModel("Charlie", 80);
        StudentView view = new StudentView();
        StudentController controller = new StudentController(model, view);

        // 模拟用户在界面提交修改分数的操作
        controller.onScoreChangeRequest(95);
    }
}
```

**预期输出**：

```text
=== 学生成绩卡 === 姓名：Charlie | 成绩：95
```

---

### 6. 抽象-实例模式/Abstraction-Occurrence Pattern

- **上下文（Context）**：系统中存在一批高度相似的实体，它们像同一个东西的多个“副本/单品”，共享大量公共信息，但每个个体又有自己的独特属性。例如：
  - 图书馆里同一书名的 10 本馆藏书（共享书名、作者、ISBN；每本有不同的条码号、购入日期）；
  - 同一部电视剧的多集（共享剧名、导演；每集有不同集数、播出日期）；
  - 同型号电视机的多台库存机（共享型号、规格；每台有唯一序列号）。
- **问题（Problem）**：如果只建一个 `Book` 类，每本副本都把书名、作者、ISBN 抄一遍，不仅浪费内存/存储，更会造成**数据不一致风险**——万一发现作者名字拼错了，必须翻出所有副本逐一修改，漏改一本数据就乱了。
- **反模式（Anti-Pattern）**：把每一种书名都写成继承自 `Book` 的子类（比如 `class CleanCodeBook extends Book`）。这样图书馆藏一万种书就得写一万个类，每次新进一本书还得修改并重新编译源代码，完全不可行！
- **解决方案（Solution）**：把原来 1 个对象拆成 **2 个关联对象**：
  - `<<Abstraction>>` 角色类（如 `BookTitle`）：保存所有副本共享的公共信息；
  - `<<Occurrence>>` 角色类（如 `BookCopy`）：保存单个副本独有的信息，并持有指向 `BookTitle` 的关联。
  - 注意：`Abstraction` 和 `Occurrence` 是**角色标签（元模型 Meta-Model）**，写代码时请起符合业务的类名（如 `BookTitle` 与 `BookCopy`）。从性质上讲，该模式更偏向**分析模式（Analysis Pattern）**。

```mermaid
classDiagram
    class BookTitle {
        <<Abstraction>>
        -String title
        -String author
        -String isbn
    }
    class BookCopy {
        <<Occurrence>>
        -String barcode
        -String purchaseDate
    }

    BookTitle "1" <-- "*" BookCopy : is a copy of
```

```java
// <<Abstraction>> 角色：保存公共信息（只存一份）
class BookTitle {
    private String title;
    private String author;
    private final String isbn;

    public BookTitle(String title, String author, String isbn) {
        this.title = title;
        this.author = author;
        this.isbn = isbn;
    }

    public void setAuthor(String author) {
        this.author = author; // 只需改一处，所有关联副本自动同步！
    }

    public String getTitle() { return title; }
    public String getAuthor() { return author; }
    public String getIsbn() { return isbn; }
}

// <<Occurrence>> 角色：保存每本实体书独有的信息，并引用 BookTitle
class BookCopy {
    private final String barcode;
    private final BookTitle bookTitle;

    public BookCopy(String barcode, BookTitle bookTitle) {
        this.barcode = barcode;
        this.bookTitle = bookTitle;
    }

    public void printInfo() {
        System.out.println("条码：" + barcode + " | 书名：《" + bookTitle.getTitle()
                + "》 | 作者：" + bookTitle.getAuthor() + " | ISBN：" + bookTitle.getIsbn());
    }
}

public class AbstractionOccurrenceDemo {
    public static void main(String[] args) {
        BookTitle cleanCode = new BookTitle("Clean Code", "Robert Martn", "978-0132350884");
        BookCopy copy1 = new BookCopy("BC-001", cleanCode);
        BookCopy copy2 = new BookCopy("BC-002", cleanCode);

        // 发现作者名字拼错了：只需修改 BookTitle 一处
        cleanCode.setAuthor("Robert C. Martin");

        copy1.printInfo();
        copy2.printInfo();
    }
}
```

**预期输出**：

```text
条码：BC-001 | 书名：《Clean Code》 | 作者：Robert C. Martin | ISBN：978-0132350884
条码：BC-002 | 书名：《Clean Code》 | 作者：Robert C. Martin | ISBN：978-0132350884
```

---

## 模式组合、理性使用与原则辨析/Combining Patterns, Practical Usage, and Principles

### 在真实项目中组合使用多个模式/Combining Multiple Design Patterns

设计模式很少孤零零地单独出现，而是常常镶嵌在更大的设计中彼此配合。以 SE-EDU 的**商店库存系统（Stock Inventory System, SIS）**为例（商店销售电器与配件，支持店员终端和经理实时监控终端）：

1. 用 **抽象-实例模式（Abstraction-Occurrence）** 把“商品规格信息”与“具体库存单品”拆开，消除重复数据；
2. 用 **外观模式（Facade）** 在库存核心逻辑外加一层门面类，把内部商品、配件列表细节与前端 UI 彻底隔离；
3. 因为存在多个不同的终端界面，用 **MVC 模式** 分离数据模型、控制逻辑与多套视图；
4. 为了让经理终端在店员修改库存时自动实时刷新，在模型和经理视图之间套用 **观察者模式（Observer）**；
5. 若全系统确需保证全局仅有一个库存门面实例且误创建会引发冲突，还可以给该外观类套上 **单例模式（Singleton）**。

### 如何理性使用设计模式/Using Design Patterns Wisely

- **核心价值 1——高效沟通词汇**：在代码评审或设计讨论时，一句“这里我们用观察者模式解耦”就能让团队瞬间理解整体结构，不必从头解释接口和回调机制。
- **核心价值 2——积累经验的捷径**：学习设计模式时，不必死背类图细节，**首要记住每个模式的“上下文”和“解决的问题”**——将来遇到对应痛点时，你自然知道去查哪个模式。
- **警惕过度使用（Over-Engineering）**：每一个设计模式都会带来额外成本（增加类文件数量、拉长调用跳转链、提高阅读门槛）。**切忌拿着锤子看什么都像钉子！** 在套用模式前，务必问自己两个问题：
  1. 用了这个模式，设计是不是获得了**实质性的改善**，还是仅仅为了“看起来很高级”？
  2. 它引入的复杂度代价，在当前项目规模下真的划算吗？

### 设计模式与设计原则的区别/Design Patterns vs. Design Principles

你很快会在 [[SE/21 软件工程核心原则 - Software Engineering Principles|软件工程核心原则]] 中系统学习 SOLID、DRY、迪米特法则等**设计原则（Design Principles）**。它们和设计模式的关系可以这样理解：

| 对比维度 | 设计原则（Design Principles） | 设计模式（Design Patterns） |
| :--- | :--- | :--- |
| **抽象程度** | 更一般、更抽象的指导思想、经验法则或公理 | 针对特定上下文高频问题的具体结构化套路 |
| **适用范围** | 适用面极广，贯穿所有模块与代码 | 适用于匹配特定上下文和痛点的局部场景 |
| **彼此关系** | 原则之间往往存在较大重叠（如高内聚、单一职责、关注点分离） | 模式通常是多条设计原则在具体场景中的落地体现（如观察者模式体现了依赖倒置与开闭原则） |

### GoF 23 种设计模式与其他模式家族概览/Overview of GoF and Other Pattern Families

经典的“四人帮（GoF）”共总结了 **23 种**面向对象设计模式，按解决问题的侧重点分为三大类：

1. **创建型模式（Creational Patterns）**——关注对象的创建机制，将系统使用对象与如何创建对象解耦：
   - 抽象工厂（Abstract Factory）、建造者（Builder）、工厂方法（Factory Method）、原型（Prototype）、**单例（Singleton）**。
2. **结构型模式（Structural Patterns）**——关注类与对象如何组合成更大结构，并保留未来扩展弹性：
   - 适配器（Adapter）、桥接（Bridge）、组合（Composite）、装饰器（Decorator）、**外观（Façade）**、享元（Flyweight）、代理（Proxy）。
3. **行为型模式（Behavioral Patterns）**——关注对象之间如何交互以及职责如何分配：
   - 责任链（Chain of Responsibility）、**命令（Command）**、解释器（Interpreter）、模板方法（Template Method）、迭代器（Iterator）、中介者（Mediator）、备忘录（Memento）、**观察者（Observer）**、状态（State）、策略（Strategy）、访问者（Visitor）。

此外，“模式”本身是一个跨领域通用概念：除了代码级的设计模式，软件工程中还存在**分析模式（Analysis Patterns）**、**架构模式（Architectural Patterns）**、**测试模式（Testing Patterns）**和**项目管理模式**等。团队在实践中遇到反复出现的新难题并沉淀出优雅解法时，也可以归纳为企业内部模式，但前提是先确认不要重复造轮子。

---

## 新手常见误区/Common Pitfalls

1. **为了炫技而硬套设计模式（过度设计）**
   - 给一个总共不到 200 行的小脚本强行套上工厂 + 外观 + 命令 + 观察者，只会把原本一眼看懂的代码搞得支离破碎。记住：**先写简单清晰的代码，等真正感受到变化痛点时，再按需引入模式或通过 [[SE/12 重构与开发工具 - Refactoring and Developer Tools|重构]] 演进出来。**
2. **滥用单例模式，把一堆全局变量全塞进单例里**
   - 很多初学者最先学会单例模式，于是把数据库、用户状态、配置、界面全做成单例，结果导致全局高耦合、单元测试互相污染且无法替换 Stub。优先考虑通过构造方法传递依赖对象。
3. **照搬模式教科书里的类名，死板不肯变通**
   - 把类真的命名为 `Abstraction`、`Occurrence`、`Subject`、`ConcreteCommandA`。模式图里的 `<<Abstraction>>`、`<<Invoker>>` 只是**角色**，代码里应该起贴合业务的名字（如 `BookTitle`、`BookCopy`、`CommandQueue`）。
4. **把观察者模式和直接硬编码调用混为一谈**
   - 如果 `StudentList` 里直接持有 `StudentListUi` 和 `StudentStatsUi` 两个具体类的成员变量并逐个调用它们的刷新方法，这就**不是**观察者模式——观察者模式的精髓在于被观察者只依赖抽象的 `Observer` 接口，从而彻底解耦具体观察者。
5. **在“抽象-实例”场景中用继承代替组合（踩中反模式）**
   - 面对“同一类商品有多个单品”或“同一本书有多个副本”，试图为每一种商品/每一种书新建一个子类，会导致类数量爆炸且无法动态录入新品。正确解法是把公共数据抽成独立对象并通过关联引用。

---

参考资料：SE-EDU（Software Engineering for Self-Directed Learners）设计模式章节（Design Patterns Introduction、Singleton、Abstraction Occurrence、Facade、Command、Model View Controller、Observer、Combining and Using Design Patterns）；Erich Gamma, Richard Helm, Ralph Johnson & John Vlissides, *Design Patterns: Elements of Reusable Object-Oriented Software*；Christopher Alexander, *The Timeless Way of Building*。
