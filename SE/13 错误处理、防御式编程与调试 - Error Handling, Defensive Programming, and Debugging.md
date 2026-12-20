---
domain: SE
type: concept
status: done
tags: [软件工程]
---

# 错误处理、防御式编程与调试/Error Handling, Defensive Programming, and Debugging

哪怕是最有经验的工程师，也写不出永远不出错、且用户永远乖乖按规则操作的程序：硬盘可能突然满了、网络可能中途断开、用户可能把字母输进年龄框，或者你自己不小心把循环边界少写了个 `1`。如果程序毫无准备，轻则直接崩溃丢失用户数据，重则默默算出错误结果还毫无察觉。

把软件开发想象成造一辆要上路的汽车：
- **异常处理（Exceptions）**是安全气囊与应急预案，用来优雅应对路况突发状况；
- **断言（Assertions）**是车内的硬件自检报警，一旦发现本不该坏的内部零件失灵就立刻停车；
- **日志（Logging）**是行车记录仪和飞机黑匣子，平时默默记账，出事后帮你还原现场；
- **防御式编程（Defensive Programming）**与**契约式设计（Design by Contract）**决定如何防止模块之间互相“误操作”；
- **调试（Debugging）**则是车辆出现异响后，像专业技师一样科学定位并根治故障的方法。

本专题系统梳理这五大保障程序可靠性的核心技能，并用完整可运行的 Java 代码带你逐一上手。

## 异常、断言与日志/Exceptions, Assertions, and Logging

### 异常/Exceptions

**异常（Exception）用于处理程序在运行时可能遇到的“不寻常，但并非完全意料之外”的情况**，例如：
- 网络请求因服务器响应过慢而超时；
- 尝试读取硬盘上的配置文件，但文件被删除或损坏；
- 用户在要求输入整数的地方敲入了文字 `"abc"`。

#### 异常的抛出与捕获机制/Throwing and Catching Exceptions

当某段代码遇到无法就地解决的异常状况时，它可以把错误类型和现场信息打包成一个**异常对象（Exception Object）**并交由运行时系统处理——这个动作称为**抛出异常（Throw / Raise）**。

随后，运行时系统会沿着**调用栈（Call Stack，即到达当前出错方法所依次经历的方法调用链）**从当前方法开始，**由内向外、逆向逐层**查找能够匹配该异常类型的处理代码块——称为**异常处理器（Exception Handler，即 `catch` 块）**。找到后就将异常对象交给它处理，称为**捕获异常（Catch）**；如果整条调用栈直到 `main` 方法都没有捕获，程序就会终止并打印堆栈跟踪。

这种机制有两大核心优势：
1. **自动跨层传递错误**：底层工具方法不必硬着头皮瞎猜怎么提示用户，只需抛出异常，由高层界面层统一决定弹窗、重试还是退出。
2. **分离正常逻辑与异常处理**：主流程代码留在 `try` 块中清晰连贯，出错处理集中在 `catch` 块里，不会和业务代码搅成一团。

#### 何时使用异常/When to Use Exceptions

- **只用于“异常”情况，绝不拿异常控制正常业务流程**。例如“在列表里查不到某位用户”往往属于正常业务结果，应该用返回值（如 `Optional` 或布尔值）通过 `return` 告知调用方，而不是抛出异常。
- **切忌写出空的 `catch` 块**（呼应 [[SE/11 代码质量与编码规范 - Code Quality and Coding Standards|代码质量与编码规范（Code Quality and Coding Standards）]]），静默吞掉异常只会让后续错得更离谱。

下面是一段完整可运行的 Java 异常处理示例，展示如何定义异常、在底层抛出并在高层捕获恢复：

```java
// 完整示例：自定义异常、沿调用栈向上传播并由顶层统一处理
public class ExceptionDemo {
    // 自定义受检异常：余额不足属于运行时可能遇到的业务异常
    static class InsufficientFundsException extends Exception {
        public InsufficientFundsException(String message) {
            super(message);
        }
    }

    static double withdraw(double balance, double amount) throws InsufficientFundsException {
        if (amount <= 0) {
            throw new IllegalArgumentException("Withdrawal amount must be positive: " + amount);
        }
        if (amount > balance) {
            throw new InsufficientFundsException(
                    "Insufficient balance: tried to withdraw " + amount + ", available " + balance);
        }
        return balance - amount;
    }

    static void processAtmRequest(double balance, double amount) {
        try {
            double remaining = withdraw(balance, amount);
            System.out.printf("Withdrawal succeeded! Remaining balance: %.2f%n", remaining);
        } catch (InsufficientFundsException e) {
            System.out.println("Transaction declined: " + e.getMessage());
        } catch (IllegalArgumentException e) {
            System.out.println("Invalid input: " + e.getMessage());
        }
    }

    public static void main(String[] args) {
        processAtmRequest(500.0, 120.0);
        processAtmRequest(500.0, 800.0);
        processAtmRequest(500.0, -50.0);
    }
}
```

**预期输出**：
```text
Withdrawal succeeded! Remaining balance: 380.00
Transaction declined: Insufficient balance: tried to withdraw 800.0, available 500.0
Invalid input: Withdrawal amount must be positive: -50.0
```

### 断言/Assertions

**断言（Assertion）用于在代码中声明开发者对程序内部状态的“确定假设”，并让运行时帮你自动核验。** 例如：“执行到这里时，变量 `timeout` 一定大于 `0`。”

一旦运行时发现条件为 `false`，就会触发**断言失败（Assertion Failure）**，并立刻采取严厉动作（在 Java 中抛出 `AssertionError` 终止程序）。因为断言失败意味着**程序员自己的代码里很可能存在 Bug**，越早停下来暴露现场，就越安全（即**快速失败，Fail Fast**）。

#### 如何在 Java 中使用断言/How to Use Assertions in Java

Java 使用 `assert` 关键字书写断言：
```java
assert 布尔条件 : "断言失败时打印的诊断信息";
```

> **极其关键的注意事项**：
> 1. **Java 默认关闭断言！** 直接运行 `java MyApp` 时，所有 `assert` 语句会被完全跳过。必须在启动命令中加上 `-ea`（或 `-enableassertions`），如 `java -ea AssertionDemo`（或是在 IDE 的运行配置 VM Options 中填入 `-ea`），断言才会真正生效；需要关闭时无需改代码，使用 `-da`（`-disableassertions`）或去掉 `-ea` 即可。为了确认配置成功，开发时可以临时写一句 `assert false;` 测试是否真的报错。
> 2. **绝不要在 `assert` 里执行有副作用的业务工作！** 例如 `assert writeFile();`——一旦运行时关闭了断言，`writeFile()` 根本不会被调用，导致程序功能残缺！正确做法是先把结果存进变量：`boolean isWritten = writeFile(); assert isWritten : "File write failed";`。
> 3. **区分 Java `assert` 与测试框架（如 JUnit）断言**：Java `assert` 写在**生产/功能代码**里用于自检内部假设（默认关闭）；JUnit 断言写在**测试代码**里用于校验测试结果（始终开启，且提供更丰富的比对方法，详见 [[SE/17 软件测试与自动化测试 - Software Testing and Test Automation|软件测试与自动化测试（Software Testing and Test Automation）]]）。

```java
// 完整示例：使用断言验证内部假设（请用 java -ea AssertionDemo 运行）
public class AssertionDemo {
    static int calculateDiscountedPrice(int originalPrice, int discountPercent) {
        // 假设调用内部私有逻辑前，价格和折扣已通过外部校验
        assert originalPrice >= 0 : "originalPrice should not be negative: " + originalPrice;
        assert discountPercent >= 0 && discountPercent <= 100 : "invalid discount: " + discountPercent;

        int result = originalPrice * (100 - discountPercent) / 100;
        assert result <= originalPrice : "discounted price cannot exceed original price";
        return result;
    }

    public static void main(String[] args) {
        System.out.println("Valid price: " + calculateDiscountedPrice(200, 20));
        // 下面这行若开启 -ea，将立刻抛出 AssertionError 暴露内部调用 Bug
        System.out.println("Invalid price: " + calculateDiscountedPrice(200, 150));
    }
}
```

**预期输出（使用 `java -ea AssertionDemo` 运行）**：
```text
Valid price: 160
Exception in thread "main" java.lang.AssertionError: invalid discount: 150
    at AssertionDemo.calculateDiscountedPrice(AssertionDemo.java:6)
    at AssertionDemo.main(AssertionDemo.java:16)
```

断言非常适合验证五类假设：**内部不变式（Internal Invariants）**、**控制流不变式（Control-Flow Invariants，如理论上不可能走到的 `default` 分支写 `assert false;`）**、**前置条件（Preconditions）**、**后置条件（Postconditions）**与**类不变式（Class Invariants）**。由于开销极低，SE-EDU 建议在代码中积极、充分地使用断言。

#### 异常与断言的核心区别/Exceptions vs. Assertions

异常和断言是**互补**而非替代关系，成熟项目中应当同时使用：

| 对比维度 | 异常（Exceptions） | 断言（Assertions） |
| :--- | :--- | :--- |
| **出错根源** | **用户**或**外部环境**引起的非常规状况（输错参数、断网、缺文件） | **程序员自己**写出的代码缺陷（违反了本应始终成立的内部假设） |
| **典型处理** | 捕获并优雅恢复、提示用户或重试 | 立即暴露并中止执行，方便开发者尽早定位 Bug |
| **生产环境能否关闭** | 不能关闭，属于正常功能契约的一部分 | 可以通过启动参数随时开启或关闭 |

### 日志/Logging

**日志（Logging）是在程序运行期间，有计划地将关键状态、事件与错误信息记录下来（通常写入日志文件、数据库或远程日志服务器），供事后排查参考的机制。**

日志文件就像飞机的**黑匣子（Black Box）**：它不能阻止故障发生，但当线上系统在凌晨三点出现难以复现的故障时，日志往往是还原案发现场的唯一线索。相比随手写的 `System.out.println`，专业日志系统支持**统一开关、输出到文件**以及按**日志级别（Logging Level）**动态过滤（例如生产环境将级别调为 `WARNING`，所有更低级别的 `INFO` 信息就会自动不输出，无需删除代码）。

Java 标准库内置了 `java.util.logging` 日志工具，下面给出一个完整可运行示例：

```java
import java.util.logging.Level;
import java.util.logging.Logger;

public class LoggingDemo {
    private static final Logger LOGGER = Logger.getLogger(LoggingDemo.class.getName());

    static void processOrder(String orderId, int quantity) {
        LOGGER.log(Level.INFO, "Start processing order: {0}", orderId);

        if (quantity <= 0) {
            LOGGER.log(Level.WARNING, "Invalid quantity {0} for order {1}",
                    new Object[]{quantity, orderId});
            return;
        }

        LOGGER.log(Level.INFO, "Order {0} completed with quantity {1}",
                new Object[]{orderId, quantity});
    }

    public static void main(String[] args) {
        System.out.println("--- Default level (INFO and above) ---");
        LOGGER.setLevel(Level.INFO);
        processOrder("ORD-101", 3);
        processOrder("ORD-102", -1);

        System.out.println("--- Raising level to WARNING (INFO messages hidden) ---");
        LOGGER.setLevel(Level.WARNING);
        processOrder("ORD-103", 5);
        processOrder("ORD-104", 0);
    }
}
```

**预期输出（时间戳随运行时刻变化）**：
```text
--- Default level (INFO and above) ---
... INFO: Start processing order: ORD-101
... INFO: Order ORD-101 completed with quantity 3
... INFO: Start processing order: ORD-102
... WARNING: Invalid quantity -1 for order ORD-102
--- Raising level to WARNING (INFO messages hidden) ---
... WARNING: Invalid quantity 0 for order ORD-104
```

## 防御式编程与契约式设计/Defensive Programming and Design by Contract

### 防御式编程/Defensive Programming

**防御式编程（Defensive Programming）的核心信念是：“只要你留出了出错的空子，它迟早就会出错。”** 因此，防御式程序员会主动消除一切可能被误用、滥用或破坏数据一致性的缝隙。

最基础的防御手段之一是返回**防御性副本（Defensive Copy）**：如果 `MainApp.getConfig()` 不希望调用方篡改内部配置，就不要直接 `return config;`，而是 `return config.copy();`——即使调用方改了拿到的对象，内部状态依然安然无恙。

在面向对象的类间关联（详见 [[SE/02 面向对象基础与类间关系 - OOP Basics and Associations|面向对象基础与类间关系（OOP Basics and Associations）]] 与 [[SE/07 UML 静态结构建模 - UML Structural Modeling|UML 静态结构建模（UML Structural Modeling）]]）中，防御式编程尤为重要，典型体现在三大关联约束上：

#### 1. 强制关联约束/Enforcing Compulsory Associations

当设计规定关联的多重性（Multiplicity）为 `1`（即“必须关联一个对象，绝不允许为空”），例如银行账户 `Account` 必须始终绑定一位担保人 `Guarantor`，普通写法允许调用 `account.setGuarantor(null)`，从而制造出没有担保人的非法账户。防御式写法会在构造函数和修改方法中主动拦截 `null`：

```java
class Guarantor {
    private final String name;

    public Guarantor(String name) {
        this.name = name;
    }

    public String getName() {
        return name;
    }
}

class Account {
    private Guarantor guarantor;

    public Account(Guarantor g) {
        if (g == null) {
            throw new IllegalArgumentException("Multiplicity violated: Guarantor cannot be null.");
        }
        this.guarantor = g;
    }

    public void setGuarantor(Guarantor g) {
        if (g == null) {
            throw new IllegalArgumentException("Multiplicity violated: Guarantor cannot be null.");
        }
        this.guarantor = g;
    }
}
```

#### 2. 强制 1 对 1 关联/Enforcing 1-to-1 Associations

假设扫雷游戏里设计了严格的 1 对 1 关联：`MinedCell`（地雷格）不能没有 `Mine`（地雷），反之亦然。理论上两者应同时诞生，但 Java 每次只能 `new` 一个对象：
- **方案 A**：外部先 `Mine m = new Mine();`，再传给 `new MinedCell(m)`。在 `MinedCell` 创建前，`m` 会短暂处于“没有所属格子”的状态，且外部还保留着 `m` 的引用。
- **方案 B（更防御）**：由 `MinedCell` 的构造函数内部直接执行 `this.mine = new Mine();`。这样 `Mine` 一诞生就立刻绑定到所属 `MinedCell`，外部无法制造游离的 `Mine`。

#### 3. 维护双向关联的引用完整性/Enforcing Referential Integrity

双向关联在代码中通常用两个互相指向的引用字段来模拟。如果没有防御保护，调用方先后执行 `james.setGirlfriend(jean)` 和 `jean.setBoyfriend(yong)`，就会出现“James 的女友是 Jean，但 Jean 的男友却是 Yong”的对象引用不一致——这称为破坏了**引用完整性（Referential Integrity）**。

防御式实现会在建立新关系前，自动通知双方与旧对象解除关联，并同步更新另一端的引用（注意 `breakUp()` 中**必须先把自身引用置为 `null` 再调用对方 `breakUp()`**，否则两人会互相来回调用引发栈溢出无限递归！）：

```java
// 完整示例：防御式维护双向关联的引用完整性
public class ReferentialIntegrityDemo {
    static class Man {
        private final String name;
        private Woman girlfriend;

        public Man(String name) {
            this.name = name;
        }

        public void setGirlfriend(Woman w) {
            if (girlfriend == w) {
                return;
            }
            if (girlfriend != null) {
                girlfriend.breakUp();
            }
            girlfriend = w;
            if (w != null) {
                w.setBoyfriend(this);
            }
        }

        public void breakUp() {
            if (girlfriend == null) {
                return; // 提前返回，防止递归终止不了
            }
            Woman ex = girlfriend;
            girlfriend = null; // 先清零自身引用，再通知对方，避免无限互调
            ex.breakUp();
        }

        public String partnerName() {
            return girlfriend == null ? "None" : girlfriend.name;
        }
    }

    static class Woman {
        private final String name;
        private Man boyfriend;

        public Woman(String name) {
            this.name = name;
        }

        public void setBoyfriend(Man m) {
            if (boyfriend == m) {
                return;
            }
            if (boyfriend != null) {
                boyfriend.breakUp();
            }
            boyfriend = m;
            if (m != null) {
                m.setGirlfriend(this);
            }
        }

        public void breakUp() {
            if (boyfriend == null) {
                return;
            }
            Man ex = boyfriend;
            boyfriend = null;
            ex.breakUp();
        }

        public String partnerName() {
            return boyfriend == null ? "None" : boyfriend.name;
        }
    }

    public static void main(String[] args) {
        Man james = new Man("James");
        Man yong = new Man("Yong");
        Woman jean = new Woman("Jean");

        james.setGirlfriend(jean);
        System.out.println("Step 1 -> James: " + james.partnerName() + ", Jean: " + jean.partnerName());

        // Jean 转而与 Yong 交往：系统自动维护一致性，同步清空 James 的引用
        jean.setBoyfriend(yong);
        System.out.println("Step 2 -> James: " + james.partnerName()
                + ", Jean: " + jean.partnerName()
                + ", Yong: " + yong.partnerName());
    }
}
```

**预期输出**：
```text
Step 1 -> James: Jean, Jean: James
Step 2 -> James: None, Jean: Yong, Yong: Jean
```

#### 何时不必过度防御/When Not to Over-Defend

**没有必要在任何地方都做到 100% 防御。** 防御代码会增加逻辑复杂度与运行时开销（例如反复深拷贝大对象会明显变慢）。合适的防御强度取决于四个因素：系统有多关键（金融/医疗 vs 个人小脚本）、代码是否会暴露给他人调用、编程语言本身提供了多少类型与安全保障、以及防御带来的性能与维护成本。

### 契约式设计/Design by Contract (DbC)

**契约式设计（Design by Contract，简称 DbC）**由计算机科学家伯特兰·迈耶（Bertrand Meyer）提出，主张像签订法律合同一样，为每个软件组件定义**形式化、精确、可验证的接口规约**：
- **前置条件（Precondition）**：调用方法前，**调用方**必须保证满足的条件（例如“除数不能为 `0`”“列表非空”）。
- **后置条件（Postcondition）**：只要调用方守约满足了前置条件，方法执行完后**被调用方**保证成立的结果状态（例如“返回值一定大于等于 `0`”）。
- **类不变式（Class Invariant）**：对象在构造完成后、每次公共方法执行前后都始终必须成立的约束（例如“账户余额永远大于等于 `0`”）。

**防御式编程与契约式设计的核心区别**：
- **防御式编程**假设调用方不可信，在方法内部主动检查前置条件，若违约通常抛出明确异常；
- **契约式设计**明确把“满足前置条件”的责任交给**调用方**：只要前置条件满足，方法就兑现后置条件；若调用方违约，方法的行为是“未定义（Unspecified）”的，无需在方法内层层兜底。

像 Eiffel 这样的语言原生内置了 DbC 语法与运行时校验；在 Java、C++ 等没有原生 DbC 关键字的语言中，开发者通常将契约写进接口文档（如 Javadoc，见 [[SE/14 文档编写 - Documentation|文档编写（Documentation）]]），并在内部辅以 `assert` 来核验前置条件与不变式。

## 调试的本质与科学排错法/Debugging and Systematic Troubleshooting

### 什么是调试与故障传播链/What Is Debugging and the Infection Chain

**调试（Debugging）是找出已知软件问题的根本原因并将其修复的过程。** 绝大多数时候，真正难的不是把代码改对，而是**准确诊断病根在哪里**。

平时口头泛称的“Bug”，在科学调试中需要精确区分成一条四环相扣的因果链：

```text
人为失误（Mistake） ──▶ 软件缺陷（Defect） ──▶ 运行时感染（Infection） ──▶ 外部失效（Failure）
```

1. **人为失误（Mistake）**：人（或 AI）犯下的认知错误，例如误以为列表下标从 `1` 开始，或者误以为某个 `getItems()` 方法返回的是副本。
2. **缺陷（Defect）**：由失误落到软件产物中的错误（通常在代码里，也可能在配置文件、旧数据、第三方依赖或错误需求中）。
3. **感染（Infection）**：当有缺陷的那行代码执行时，程序内存里的运行状态首次变成错误值；且感染会继续传染给依赖它的其他变量。
4. **失效（Failure）**：感染一路传播到外部，表现为肉眼可见的错误结果（如总价算少、界面空白、程序崩溃）。

**为什么调试往往很难？**
- **缺陷点与崩溃点距离很远**：报错的那一行（案发点）常常只是受害者，真正的元凶（犯罪现场）可能早在几十行前甚至另一个类里就已经污染了状态。
- **运行状态过于庞大**：程序每一步都有成百上千个变量在变化，你不可能全部盯着看，必须有策略地选点观察。
- **盲区延续**：当初让你写出 Bug 的错误脑补假设，在你调试时往往还会继续蒙蔽你——因此调试必须依靠**运行程序的真实证据**，而不是纯靠脑补推理。

#### 四种低效的错误调试方式/How Not to Debug

- **干瞪眼祈祷（Stare and Hope）**：一直盯着静态代码看，指望 Bug 自己跳出来（前 30 秒可以，长时间干看毫无效率）。
- **霰弹式乱改（Shotgun Debugging）**：觉得哪行可疑就随便改一下再跑试试，结果既没验证也没排除任何假设，反而留下一堆无关改动。
- **只治症状不治病根**：例如给刚好出错的那个输入写一个特判 `if`，或用空 `catch` 罩住崩溃——表面报错消失，缺陷还在暗处。
- **不做排查记录**：试过什么、排除了什么全凭脑子记，一被打断就反复原地打转。

### 系统化排错：TRAFFIC 框架与科学方法/Systematic Debugging: TRAFFIC and the Scientific Method

与其碰运气瞎试，专业工程师把科学研究的方法论（**观察 → 提出可验证假设 → 预测 → 最小实验 → 得出结论**）落地为一套被称为 **TRAFFIC** 的系统化调试框架（由调试学权威 Andreas Zeller 提出）：

| 步骤 | 英文原名 | 核心动作与技巧 |
| :--- | :--- | :--- |
| **T** | **Track（追踪定位）** | 先用可检验的方式明确写出“正确行为应该是什么”并记录问题；顺手警惕是不是测试用例本身写错了。 |
| **R** | **Reproduce（稳定复现）** | 重现输入、版本、环境配置与操作序列，让失效能够按需稳定触发。若线上无法本地复现，则先收集堆栈、日志与崩溃转储，把问题变“更常发生/更易观察”。 |
| **A** | **Automate & Simplify（自动化与最小化）** | 尽早把复现步骤写成一键运行的自动化测试；同时不断缩减输入（如二分裁剪输入数据）与剥离无关代码路径，搜索空间越小越好找。 |
| **F** | **Find Origins（寻找候选源头）** | 从错误值倒推哪些语句可能生成或改写了它（**逆向切片，Backward Slicing**）；研读报错与栈跟踪；或者把代码逐行讲给同事甚至桌上的玩具听（**小黄鸭调试法，Rubber Duck Debugging**——强迫自己口述每一步假设，常常讲到一半就自己发现漏洞）。 |
| **F** | **Focus（聚焦排序）** | 按可能性安排排查顺序：优先查**最近刚改的代码**而非长期稳定的代码；优先查**自己的代码**而非成熟标准库；在动手验证前，先明确写下“如果它是元凶，我会观察到什么”。 |
| **I** | **Isolate（二分隔离）** | 一次只改一件事，每次验证直接排除一大片区域：对漫长执行过程做**时间/数据二分**（例如 10,000 行导入，先停在第 5,000 行看状态是否已被污染，14 次二分就能锁定到精确那一行）；对历史版本用 `git bisect` 二分提交记录定位“哪一次提交弄坏的”。 |
| **C** | **Correct（修复与防复发）** | 彻底修复根因，验证并防止同一问题再次出现。 |

> **新手最常犯的错误**：跳过前面的 T-R-A-F-F-I，看到报错就直接冲向 **C（瞎改代码）**！

### 修复与防复发清单/Fixing and Preventing Recurrence

定位到根因后，完整的收尾包含 5 个关键动作：
1. **先能完整解释全部现象，再保留修复**：如果改完“不知怎么就好了”，说明隐患仍在。同时反思这是**编码错误**（代码没按设计写）还是**设计错误**（原本设计意图就有漏洞）。
2. **排查“同类亲戚 Bug”**：同一个误区很可能被你复制粘贴到了隔壁的相似方法或另一个分支里。
3. **验证复现用例并运行全套回归测试**：确认修好当前问题且没有把别的功能改坏。
4. **把最小复现用例永久保留为回归测试**：防止未来有人改代码时把同一个 Bug 又改回来。
5. **清理临时探测代码并独立提交**：删掉调试用的临时 `System.out.println` 和断点（保留有长期价值的断言与日志），把这次 Bug 修复作为独立提交记录到版本控制中。

### 购物车缺陷完整排错案例/End-to-End Debugging Case Study

下面这段源自 SE-EDU 的完整 Java 程序演示了一个非常隐蔽的 Bug：程序算出的购物车总价完全正确，但随后再查看购物车时，里面的商品全凭空消失了！

```java
import java.util.ArrayList;
import java.util.Collections;
import java.util.List;

public class CartDebuggingDemo {
    record Item(String name, int price) {}

    // 含缺陷版本：getItems() 直接暴露内部可变列表，computeTotal() 又对其调用了 remove(0)
    static class BuggyCart {
        private final List<Item> items = new ArrayList<>();

        void add(Item item) {
            items.add(item);
        }

        List<Item> getItems() {
            return items; // 缺陷 1：直接交出了内部真实列表的引用！
        }

        int computeTotal() {
            int total = 0;
            List<Item> pending = getItems();
            while (!pending.isEmpty()) {
                total += pending.remove(0).price(); // 缺陷 2：以为在删副本，其实把购物车清空了！
            }
            return total;
        }
    }

    // 修复版本：同时加固两端契约——getItems() 返回不可修改视图，computeTotal() 只读遍历
    static class FixedCart {
        private final List<Item> items = new ArrayList<>();

        void add(Item item) {
            items.add(item);
        }

        List<Item> getItems() {
            return Collections.unmodifiableList(items);
        }

        int computeTotal() {
            int total = 0;
            for (Item item : items) {
                total += item.price();
            }
            return total;
        }
    }

    public static void main(String[] args) {
        BuggyCart buggy = new BuggyCart();
        buggy.add(new Item("Apple", 10));
        buggy.add(new Item("Book", 30));
        System.out.println("[Buggy] Total = " + buggy.computeTotal()
                + ", remaining items = " + buggy.getItems().size());

        FixedCart fixed = new FixedCart();
        fixed.add(new Item("Apple", 10));
        fixed.add(new Item("Book", 30));
        System.out.println("[Fixed] Total = " + fixed.computeTotal()
                + ", remaining items = " + fixed.getItems().size());
    }
}
```

**用因果链复盘这个案例**：
- **人为失误**：开发者误以为 `getItems()` 返回的是列表副本。
- **缺陷**：`getItems()` 直接返回了内部 `items` 引用，而 `computeTotal()` 用 `remove(0)` 边算边删。
- **感染**：`computeTotal()` 返回后，购物车内部 `items` 变成空列表。
- **失效**：打印总价 `40` 时毫无异常，但后续读取 `buggy.getItems().size()` 却得到 `0`！

**预期输出**：
```text
[Buggy] Total = 40, remaining items = 0
[Fixed] Total = 40, remaining items = 2
```

## 调试工具与读懂堆栈跟踪/Debugging Tools and Reading Stack Traces

查看运行中程序内部状态的任何手段，都称为一种**探针（Probe）**。选工具的黄金准则是看哪个探针成本最低且最适合当前场景：
- **本地可复现的疑难 Bug** → 用 **IDE 交互式调试器（Debugger）**；
- **需要在生产环境留存的运行轨迹** → 用 **日志（Logging）**；
- **希望状态一旦违背假设就在源头当场叫停** → 用 **断言（Assertions）**；
- 临时打印（`System.out.println`）上手快，但每换一个问题就要“改代码 → 重编译 → 重运行”，容易漏删或引入新错，只适合极其简单的快速确认。

### 调试器核心操作/Core Debugger Operations

**调试器（Debugger）**运行在你的程序外部，能够在**不改动一行源码**的前提下，按你的指令把正在执行的程序冻结在指定位置，让你从容观察内存并逐行推进。主流 IDE（如 IntelliJ IDEA、Eclipse、VS Code）都内置了图形化调试器，命令行也有 `jdb`（Java）和 `GDB`（C/C++）。注意必须点击 **Debug（调试）** 按钮而不是普通 Run 按钮启动，断点才会生效。

#### 1. 四种断点/Four Types of Breakpoints

- **行断点（Line Breakpoint）**：点击行号左侧空白处打上红点，程序跑到该行前自动暂停。建议把第一个断点打在**可疑区域之前**，以便亲眼看到状态从对变错的瞬间。
- **条件断点（Conditional Breakpoint）**：右键断点设置条件（如 `i == 4137`），只在条件为真时才暂停。调试大循环里的特定一次迭代时堪称神器，也是新手最容易忽略的高效功能！
- **异常断点（Exception Breakpoint）**：当特定异常刚被抛出的一瞬间立刻暂停，防止调用栈展开后丢失第一现场的变量值。
- **字段监视点（Field Watchpoint）**：当某个成员变量被重新赋值时自动暂停，专治“到底是谁把这个字段改成 `null` 的？”这类问题。（注意：如果字段指向一个 `List`，向列表里增删元素不会改变字段本身指向的引用，监视点不会触发。）

#### 2. 五种单步执行命令/Stepping Commands

| 命令 | 英文原名 | 行为说明 |
| :--- | :--- | :--- |
| **单步跳过** | **Step Over** | 把当前行（含其内部调用的方法）作为一整步执行完毕，停在下一行 |
| **单步进入** | **Step Into** | 钻进当前行所调用的方法内部，停在该方法的第一行（`Force Step Into` 还可强行钻进标准库源码） |
| **单步跳出** | **Step Out** | 一口气跑完当前方法的剩余语句，回到调用它的外层方法处暂停 |
| **运行到光标处** | **Run to Cursor** | 像临时一次性断点一样，直接执行到光标所在行暂停 |
| **恢复运行** | **Resume** | 继续正常执行，直到遇到下一个断点或程序结束 |

#### 3. 三大状态检视视图/Inspection Views

- **调用栈（Call Stack）**：展示“程序是怎么一路调用走到当前这一行的”。点击栈中任意一层方法帧（Frame），都能立刻查看那一层的局部变量——很多时候元凶就在上面几层的调用者里。
- **变量与监视（Variables & Watch）**：Variables 面板列出当前作用域内的全部变量值；**Watch（监视）**可以固定钉住你关心的表达式（如 `items.size()`），每单步执行一次就自动刷新结果。
- **表达式求值（Evaluate Expression）**：在暂停现场直接输入任意合法 Java 表达式（如在上文的购物车案例中直接求值 `pending == items`，立刻得到 `true`！），不改代码、不重启就验证假设。注意：求值会真实执行代码，避免在求值窗口里调用会修改状态的方法污染现场。

### 高效读懂堆栈跟踪/Reading Stack Traces

当未捕获异常发生时，Java 会输出一段**堆栈跟踪（Stack Trace）**。新手看到满屏红字容易慌张，其实只要按固定三步读，几秒就能直奔案发现场：
1. **先看第一行的异常类型和错误消息**：它直接点明了“出了什么错”以及出错的具体值。
2. **往下找第一个属于“你自己项目代码”的栈帧**：最顶上的几行通常以 `java.base/` 等标准库包名开头，标准库一般只是忠实执行了你传给它的错误参数，跳过它们，直奔你自己的包名与行号。
3. **顺着下方调用链追查数据来源**：如果报错被多层异常包装，看到 `Caused by:` 时请**自底向上**阅读，最底下的 `Caused by` 往往才是最初的根因。

```text
Exception in thread "main" java.lang.NumberFormatException: For input string: " 3"
    at java.base/java.lang.NumberFormatException.forInputString(NumberFormatException.java:67)
    at java.base/java.lang.Integer.parseInt(Integer.java:654)
    at shop.OrderParser.parseQuantity(OrderParser.java:13)   <-- 第 2 步：自己代码的最顶层帧
    at shop.OrderParser.parse(OrderParser.java:8)            <-- 第 3 步：调用者把带前导空格的 " 3" 传了下来！
    at shop.Main.main(Main.java:5)
```

从第一行引号里的 `" 3"` 一眼看出多了一个前导空格；再定位到 `OrderParser.java:8`，就能发现是拆分 `"Apples, 3"` 后忘了调用 `.trim()`。

最后附一份初学者最常遇到的 Java 异常速查表：

| 常见异常类型 | 通常意味着什么问题 |
| :--- | :--- |
| `NullPointerException` | 某个引用变量尚未初始化，或者调用的方法意外返回了 `null` |
| `IndexOutOfBoundsException` | 数组或列表下标越界（常见于差一错误 `<=` 写成 `<`，或使用了过期的长度） |
| `ClassCastException` | 强制类型转换失败，对象的真实运行时类型与你假设的不一致 |
| `ConcurrentModificationException` | 在使用 `for-each` 遍历集合的同时直接增删了该集合里的元素 |
| `StackOverflowError` | 递归方法缺少终止条件，或终止条件永远无法到达，导致调用栈爆满 |
| `NumberFormatException` | 把未经校验或包含空格/非数字字符的字符串传给了 `Integer.parseInt` 等解析方法 |

> 小结：让 Bug 最容易被找到的秘诀，其实是在 Bug 出现**之前**就写好易于排查的代码——做到**快速失败（Fail Fast）**、缩小变量作用域、优先使用不可变对象（Immutability）、小步增量开发并随时测试、善用编译器警告与静态检查，以及在关键模块边界记录日志。

## 新手常见误区/Common Pitfalls

1. **写了大量 Java `assert`，却不知道 Java 默认根本没开启断言**：跑完程序没报错就以为所有内部假设都验证通过了，实则一行断言都没执行。务必在运行参数中配置 `-ea` 并用临时 `assert false;` 确认生效。
2. **把真正的业务动作塞进 `assert` 表达式里**：例如 `assert list.remove(item);`，测试环境开了 `-ea` 一切正常，上线关掉断言后核心删除逻辑竟然凭空消失。
3. **混淆异常和断言的职责**：用 `assert` 去拦截用户输入错误（生产环境关掉断言后程序直接裸奔崩溃），或者用 `try-catch` 捕捉并掩盖自己写出的空指针 Bug 而不修复根因。
4. **看到报错就靠“盲改几行再重跑”碰运气**：不先复现、不做最小化、不读堆栈跟踪和用调试器看真实变量值，往往花两小时越改越乱；静下心来打个断点看一眼变量值，两分钟就能真相大白。
5. **在调试器里滥用普通行断点狂按几百次“继续”，或者以为字段监视点能监控集合内容修改**：遇到大循环定位第 N 次出错时应使用**条件断点**；监视对象内部列表元素的增删，则应在增删方法处设断点而非给集合引用字段设监视点。

参考资料：SE-EDU（Software Engineering for Self-Directed Learners）—— Error Handling（Exceptions、Assertions、Logging、Defensive Programming、Design by Contract）与 Debugging 章节。
