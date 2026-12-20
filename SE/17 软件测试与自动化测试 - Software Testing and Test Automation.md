---
domain: SE
type: concept
status: done
tags: [软件工程]
---

# 软件测试与自动化测试/Software Testing and Test Automation

写完一个功能后，你是怎么确认它真的好用的？初学者通常的做法是“打开程序，随便点两下或者输两个正常数字，看它没报错就关掉”。这种凭感觉的试跑，就像修车师傅换完刹车后只在院子里挪了半米就交车——一旦开上高速或遇到雨雪急刹，隐患就会瞬间爆发。在软件工程里，**软件测试（Software Testing）** 就是用系统化的方法运行程序、检查结果是否符合预期，尽早把缺陷找出来；而**测试自动化（Test Automation）** 则是让程序自己去跑测试、自己判对错，避免每次改完一行代码都要人工重复点几百遍。

如果没有规范的测试与自动化测试，代码规模稍微一大，你就会陷入“修好东边坏了西边”的恶性循环，不敢重构代码（参见 [[SE/12 重构与开发工具 - Refactoring and Developer Tools|重构与开发工具]]），也无法安心发布新版本。每当你编写完一个新方法、修改了旧逻辑、整合了多个模块，或者准备向用户交付版本时，都需要运用不同层次的测试手段来保驾护航。

## 软件测试基础与可测性/Testing Basics and Testability

### 什么是软件测试/What Is Software Testing

**软件测试（Software Testing）** 是指通过实际运行程序，用一组精心挑选的**测试用例（Test Cases）** 来动态验证**被测软件（Software Under Test, SUT）** 是否呈现出预期行为的过程。这个定义里藏着四个关键词：

1. **动态（Dynamic）**：测试必须真正运行代码（与之相对，不运行代码直接扫描源码属于 [[SE/16 质量保证与安全软件工程 - Quality Assurance and Secure Software Engineering|质量保证与安全软件工程]] 中的静态分析）。
2. **有限（Finite）**：真实软件的输入组合几乎是无穷无尽的，但时间和成本有限，我们只能执行有限数量的测试。
3. **精选（Selected）**：正因为测不完所有情况，必须有策略地挑选最能揭露缺陷的用例（具体设计技巧详见 [[SE/18 测试用例设计 - Test Case Design|测试用例设计]]）。
4. **预期（Expected）**：测试前必须清楚“正确的行为应该是什么”，否则就算程序跑出结果也无法判断对错。

一条最简化的**测试用例（Test Case）** 至少包含两部分：**输入（Input）** 与**预期行为（Expected Behavior）**。例如测试一款浏览器时：

- **输入**：以空白页启动浏览器（此时垂直滚动条处于禁用状态），然后加载测试目录中的超长网页 `longfile.html`。
- **预期行为**：页面加载完毕后，垂直滚动条自动启用。

在正式项目中，测试用例还可以附加唯一编号（如 `TC0034-a`）、描述性名称、测试目标、优先级/类别以及清理步骤（如清空浏览器缓存）。测试用例的来源通常是需求规格说明、同类成熟系统的行为，或被测软件过去已确认正确的历史表现。

执行每条测试用例的标准三步是：① 向被测软件喂入输入 → ② 观察实际输出 → ③ 比对实际输出与预期输出。当实际行为与预期行为不一致时，就发生了一次**测试失败（Failure）**。测试失败意味着存在**潜在缺陷（Defect / Bug）**——之所以强调“潜在”，是因为出错的也可能是测试用例本身（比如写错了预期答案）。

### 可测性/Testability

**可测性（Testability）** 衡量的是“对一个被测软件编写和执行测试有多容易”。可测性很大程度上取决于代码的设计与实现方式；可测性越高，越容易低成本地保障软件质量。

对比下面两个返回问候语的方法（中午 12 点前返回 `"Good morning"`，否则返回 `"Good afternoon"`）：

```java
import java.time.LocalTime;

public class Greeter {

    // 可测性差：方法内部直接读取系统当前时钟
    // 想测下午分支，难道要等到下午再跑测试，或者去篡改电脑系统时间吗？
    public String getGreetingHardToTest() {
        int hour = LocalTime.now().getHour();
        return hour < 12 ? "Good morning" : "Good afternoon";
    }

    // 可测性高：把变化的时间作为参数传入
    // 无论现在是凌晨还是半夜，测试都可以瞬间验证上午和下午两种情况
    public String getGreeting(int hour) {
        return hour < 12 ? "Good morning" : "Good afternoon";
    }
}
```

把难以控制的外部因素（系统时间、随机数、数据库、网络连接）从核心计算逻辑里剥离出来、改为由外部传入，是提升可测性最立竿见影的技巧。

## 常见软件测试类型/Types of Software Testing

软件在不同阶段、由不同角色、出于不同目标执行的测试，可以划分为多种类型，它们像多层筛网一样各司其职。

### 单元测试与测试桩/Unit Testing and Stubs

**单元测试（Unit Testing）** 针对软件中最小的可测试部件（在面向对象编程中通常是单个类的公开方法）进行测试。**纯粹的单元测试要求把被测单元与其依赖的其他模块隔离开来（Test in Isolation）**，确保外部依赖里的 Bug 不会干扰当前单元的测试结果。

用来替代真实依赖、实现隔离的轻量级替身对象称为**测试桩（Stub）**。桩与真实依赖实现相同的接口，但内部逻辑极其简单（通常只对测试输入返回写死的固定答案），几乎不可能出错。

假设业务类 `Logic` 依赖接口 `Storage`（实际运行时注入连数据库的 `DatabaseStorage`）。如果测试 `Logic` 时直接传入 `DatabaseStorage`，一旦数据库挂了或 `DatabaseStorage` 写错了，`Logic` 的单元测试也会跟着红灯——你就分不清到底是 `Logic` 错还是 `DatabaseStorage` 错。使用桩隔离后的完整 Java 代码如下：

```java
// 1. 抽象存储接口
interface Storage {
    String getName(int index);
}

// 2. 真实实现（连接真实数据库，生产环境使用）
class DatabaseStorage implements Storage {
    @Override
    public String getName(int index) {
        // 省略实际查询数据库的代码
        return "FromDatabase";
    }
}

// 3. 被测单元（SUT）：只依赖 Storage 接口
class Logic {
    private final Storage storage;

    Logic(Storage storage) {
        this.storage = storage;
    }

    String getFormattedName(int index) {
        return "Name: " + storage.getName(index);
    }
}

// 4. 测试桩（Stub）：实现同一接口，返回可控的固定测试数据
class StorageStub implements Storage {
    @Override
    public String getName(int index) {
        if (index == 5) {
            return "Adam";
        }
        throw new UnsupportedOperationException("测试桩仅预设了 index = 5 的场景");
    }
}
```

配合 JUnit 5 编写纯粹的单元测试：

```java
import static org.junit.jupiter.api.Assertions.assertEquals;
import org.junit.jupiter.api.Test;

class LogicTest {

    @Test
    void getFormattedName_validIndex_returnsPrefixedName() {
        // 注入测试桩，彻底隔离真实数据库
        Logic logic = new Logic(new StorageStub());
        assertEquals("Name: Adam", logic.getFormattedName(5));
    }
}
```

除了测试桩（Stub）之外，工程实践中还会遇到其他测试替身（Test Doubles），如**模拟对象（Mock，侧重验证方法是否按预期被调用）**、**伪造实现（Fake，如用内存集合代替真实数据库的简化版实现）**、**哑对象（Dummy，仅用于占参数位）** 和**间谍对象（Spy，记录真实调用信息）**。

### 集成测试/Integration Testing

**集成测试（Integration Testing）** 检验软件的多个模块拼装在一起后能否**正确协同工作**。它重点捕捉模块接口之间“胶水代码”的缺陷——这类 Bug 往往源于模块间对彼此契约的误解。例如 `Car` 类以为 `Wheel` 类最高承受时速 200 英里，而 `Wheel` 实际只支持 150 英里；即便 `Car` 和 `Wheel` 各自的单元测试都全绿，只有集成测试能暴露这个配合漏洞。

注意：**集成测试不只是把单元测试里的桩换成真实依赖再跑一遍**，还应补充专门测试模块交互行为的用例。

在实际开发中，为了避免为每个依赖都编写大量测试桩，团队常采用**单元+集成混合策略（Hybrid Approach）**：
- **纯分步法**：先单元测试 `Engine` 和 `Wheel` → 再用桩隔离单元测试 `Car` → 最后把三者接在一起做集成测试。
- **混合法**：先单元测试底层的 `Engine` 和 `Wheel` → 跳过为它们写桩的步骤，直接把 `Car` 与已测过的 `Engine`、`Wheel` 组装起来，同时执行 `Car` 的单元测试用例和三者的集成测试用例。代价是 `Car` 没有完全隔离测试，但因为底层依赖已经过单元测试，风险通常可控。

### 系统测试与验收测试/System Testing versus Acceptance Testing

**系统测试（System Testing）** 把完整软件当作一个整体，根据外部行为规格进行全面测试（通常由测试团队/QA 团队执行）。系统测试不仅验证正常功能，还常故意超出规格上限以检查软件能否**优雅失败（Fail Gracefully）**——例如规格规定网页最多处理 5000 个字符，输入 6000 个字符时浏览器应中止加载并给出友好提示，而不是直接崩溃。此外，系统测试还涵盖大量**非功能需求测试**：

- **性能测试（Performance Testing）**：检验系统响应速度是否达标；
- **负载/压力/可扩展性测试（Load / Stress / Scalability Testing）**：检验系统在高并发、大流量压力下能否稳住；
- **安全测试（Security Testing）**：检验系统的防越权、防注入等安全防线；
- **兼容性/互操作性测试（Compatibility / Interoperability Testing）**：检验能否与其他系统正常协作；
- **可用性测试（Usability Testing）**：检验普通用户上手是否顺畅直观；
- **可移植性测试（Portability Testing）**：检验在不同操作系统或硬件平台上是否正常运行。

**验收测试（Acceptance Testing，常称用户验收测试 UAT）** 紧随系统测试之后，同样针对完整系统，但目的是向客户证明系统真正解决了他们的业务问题（通常是项目签收交付的前提条件）。系统测试与验收测试的核心差异如下：

| 对比维度 | 系统测试（System Testing） | 验收测试（Acceptance Testing） |
|---|---|---|
| 测试依据 | **系统规格说明（System Specification）**（侧重系统如何实现、异常恢复与内部接口） | **需求规格说明（Requirements Specification）**（侧重用户要解决的业务问题与正常操作） |
| 执行人员 | 项目开发团队内部的测试人员 | 代表客户的一方（真实用户或用户代表） |
| 运行环境 | 开发环境或专用测试环境（Test Bed） | 真实部署现场，或高度仿真的生产环境 |
| 用例侧重 | 正向用例（正常输入）与负向用例（非法/超限输入）并重 | 更侧重正向用例（贴近用户日常核心业务流程） |

> **关键认知**：通过了系统测试，并不代表一定能通过验收测试。原因可能有两个：一是测试环境与真实生产环境存在细微差异（如权限、网络、数据规模）；二是系统严格按设计规格实现了，但设计本身存在偏差，并未真正解决用户的实际痛点（这正是 [[SE/16 质量保证与安全软件工程 - Quality Assurance and Secure Software Engineering|质量保证与安全软件工程]] 中“验证通过但确认失败”的典型体现）。

### 回归测试与开发者测试/Regression Testing and Developer Testing

- **回归测试（Regression Testing）**：修改代码（加新功能或修旧 Bug）有时会意外破坏原本正常的功能，这种副作用称为**回归（Regression）**。重新运行已有测试以排查是否引入新破坏的过程就是**回归测试**。回归测试在每次小改动后越频繁执行越有效，但如果全靠人工重复点击，成本高到难以承受——因此**回归测试高度依赖自动化**。
- **开发者测试（Developer Testing）**：由编写代码的程序员自己进行的测试（而非丢给专职测试员或用户）。之所以不能把测试全拖到开发收尾阶段，是因为拖延测试会带来四大恶果：① 几百万行代码里定位故障的搜索空间极大，且多个 Bug 相互交织；② 若根因出在早期需求或设计，后期返工成本惨重；③ 一个 Bug 可能掩盖另几个 Bug，修完才冒出来；④ 临近交付爆发大量缺陷导致项目延期。工程界有一条铁律：**缺陷发现得越早，修复起来越容易、越便宜。**

### Alpha 与 Beta 测试、吃自己的狗粮及探索式与脚本式测试/Alpha-Beta, Dogfooding, and Exploratory vs. Scripted Testing

- **Alpha 测试（Alpha Testing）**：由用户在开发团队设定的**受控环境**下试用软件。
- **Beta 测试（Beta Testing）**：由选定的一部分目标用户在他们**真实日常工作环境**中使用软件。如果面向全体公众开放“尚未达到正式生产质量但已接近完成”的版本，则称为**公开 Beta 发布（Open Beta Release）**。
- **吃自己的狗粮（Dogfooding）**：开发团队自己在真实日常工作中使用自己开发的产品（例如做邮件客户端的公司让员工天天用它收发工作邮件）。与普通测试“假装自己是用户”不同，Dogfooding 是“真正成为用户”，能暴露出短时间模拟测试很难察觉的体验痛点。但前提是必须**有意识地收集和整理使用反馈**，光是自己用了却不记录改进，效果大打折扣。
- **脚本式测试（Scripted Testing）与探索式测试（Exploratory Testing）**：
  - **脚本式测试**：先依据预期行为提前写好一份详细的测试用例清单，再按清单逐条执行。优点是系统全面，给足时间能稳定捞出大量 Bug；缺点是前期编写成本高，碰到某些特定 Bug 路径较慢。
  - **探索式测试**（又称反应式测试 Reactive Testing、错误猜测 Error Guessing、攻击式测试 Attack-Based Testing 或猎虫 Bug Hunting）：把“学习系统、设计用例、执行测试”三者同时进行，根据上一条测试观察到的怪异现象，临场决定下一条怎么试探（例如“奇怪，功能 X 输这个值崩了，功能 Y 和它逻辑很像，我马上也去试试！”）。探索式测试高度依赖测试者的直觉与经验，能快速击中薄弱点，但不宜作为关键系统的唯一测试手段。**最佳实践是将脚本式测试（守底线）与探索式测试（挖盲区）结合使用。**

## 测试自动化/Test Automation

**自动化测试（Automated Testing）** 是指能以程序方式自动运行、且能由程序自动判定“通过（Pass）”或“失败（Fail）”的测试。相比手动测试，自动化测试大幅降低了重复测试（尤其是回归测试）的人力成本，并且消除了人工比对看花眼的误差。

### 命令行应用（CLI）的半自动化测试/Semi-Automated Testing of CLI Applications

对于通过命令行输入文字、在控制台打印结果的程序（例如一个名为 `AddressBook` 的 Java 命令行通讯录），不需要改一行业务代码，利用操作系统的**输入/输出重定向（I/O Redirection）** 即可实现半自动化测试：

1. 把一连串待测试的命令存进 `input.txt`：
   ```text
   add Valid Name p/12345 valid@email.butNoPrefix
   add Valid Name 12345 e/valid@email.butPhonePrefixMissing
   ```
2. 把你期望程序打印出的准确文本存进 `expected.txt`：
   ```text
   Command: || [add Valid Name p/12345 valid@email.butNoPrefix]
   Invalid command format: add

   Command: || [add Valid Name 12345 e/valid@email.butPhonePrefixMissing]
   Invalid command format: add
   ```
3. 在终端（Windows 推荐使用 `cmd.exe`）用 `<` 和 `>` 重定向输入输出：
   ```bat
   java AddressBook < input.txt > output.txt
   ```
   操作系统会把 `input.txt` 的内容逐行喂给程序，仿佛有人在键盘上敲字，再把屏幕输出写入 `output.txt`。
4. 用文件比对工具（Windows 的 `FC`、macOS/Linux 的 `diff` 或图形对比工具 WinMerge）自动检查差异：
   ```bat
   FC output.txt expected.txt
   ```
   若无任何差异，测试通过。**局限性**：这种方法只适用于“输出完全可预先确定”的 CLI 程序；如果输出包含当前时间戳、随机 ID 等每次运行都会变化的内容，直接比对文本就会失败。

### 测试驱动器与 JUnit 自动化测试框架/Test Drivers and JUnit

**测试驱动器（Test Driver）** 是专门用来“驱动”被测软件的代码——向被测代码传入测试数据，并自动检查结果是否符合预期。最原始的测试驱动器可以就是一个包含 `main` 方法的 Java 类：

```java
// 最原始的手写测试驱动器（不依赖任何框架）
public class ManualCalculatorDriver {
    public static void main(String[] args) {
        Calculator calc = new Calculator();

        // 测试用例 1
        if (calc.add(2, 3) != 5) {
            throw new AssertionError("用例 1 失败：2 + 3 应等于 5");
        }
        // 测试用例 2
        if (calc.divide(10, 2) != 5.0) {
            throw new AssertionError("用例 2 失败：10 / 2 应等于 5.0");
        }
        System.out.println("所有测试通过！");
    }
}
```

但手写驱动器有明显短板：第一个用例抛异常后整个程序就停了，后面的用例根本跑不到，也没有直观的测试报告。因此实际工程都使用成熟的测试框架（Java 生态中最主流的是 **JUnit 5**，Python 中有 `pytest`/`unittest`，C# 中有 `xUnit`/`NUnit`）。

下面是一个完整的 **Java + JUnit 5** 示例，展示如何测试普通返回值以及预期异常：

```java
// 被测类：Calculator.java
public class Calculator {
    public int add(int a, int b) {
        return a + b;
    }

    public double divide(int dividend, int divisor) {
        if (divisor == 0) {
            throw new IllegalArgumentException("除数不能为 0");
        }
        return (double) dividend / divisor;
    }
}
```

```java
// JUnit 5 测试类：CalculatorTest.java
import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertThrows;
import org.junit.jupiter.api.Test;

class CalculatorTest {

    @Test
    void add_twoPositiveNumbers_returnsSum() {
        Calculator calc = new Calculator();
        assertEquals(5, calc.add(2, 3));
    }

    @Test
    void divide_validDivisor_returnsQuotient() {
        Calculator calc = new Calculator();
        // 浮点数比对传入允许误差 delta = 0.0001
        assertEquals(2.5, calc.divide(5, 2), 0.0001);
    }

    @Test
    void divide_zeroDivisor_throwsIllegalArgumentException() {
        Calculator calc = new Calculator();
        // 断言调用 calc.divide(10, 0) 时必定抛出 IllegalArgumentException
        assertThrows(IllegalArgumentException.class, () -> calc.divide(10, 0));
    }
}
```

**运行与预期结果**：在 IDE（如 IntelliJ IDEA）中点击类旁的绿色运行按钮，或通过构建工具（详见 [[SE/15 集成、构建自动化与代码复用 - Integration, Build Automation, and Reuse|集成、构建自动化与代码复用]]）执行测试任务，JUnit 会独立运行所有带 `@Test` 注解的方法。三条测试全部绿灯通过（`3 passed, 0 failed`）；即便其中某条失败，其余测试仍会继续运行并汇总成清晰报告。

### 图形用户界面（GUI）的自动化测试/Automated Testing of GUIs

如果产品带有图形界面（GUI），最终仍需通过 GUI 做端到端验证。但**测试 GUI 比测试 CLI 或 API 困难得多**，原因有三：

1. GUI 支持的操作极多，且用户可以按几乎任意顺序点击组合；
2. 模拟鼠标点击并自动断言界面视觉效果是否正确，远比调用一个函数比对返回值脆弱得多，导致 GUI 回归测试维护成本很高；
3. GUI 的外观乃至行为会随操作系统、窗口最大化/最小化、是否获得焦点、高分屏/低分屏而变化。

**应对之道**：把尽可能多的业务逻辑从 GUI 代码中抽离出来，放到独立逻辑层（参见 [[SE/09 软件架构与架构风格 - Software Architecture and Architectural Styles|软件架构与架构风格]]），这样绝大部分功能就能绕过 GUI 直接通过高速稳定的 API/单元测试验证，只需保留少量覆盖核心交互的 GUI 测试即可。常用的 GUI 自动化工具包括针对 JavaFX 的 **TestFX**、Visual Studio 的录制回放工具，以及面向 Web 应用的 **Selenium、Playwright、Cypress 和 Puppeteer**。

## 测试覆盖率/Test Coverage

**测试覆盖率（Test Coverage）** 是衡量“已有测试把被测代码执行到了多大比例”的量化指标。现代 IDE（如 IntelliJ IDEA 内置覆盖率运行模式）或覆盖率插件（如 Java 的 JaCoCo）都能在跑完测试后直接用绿/红高亮标出哪些行、哪些分支还没被测到，帮助我们定向补充遗漏用例。

工程中有六种由浅入深的覆盖标准：

1. **函数/方法覆盖（Function / Method Coverage）**：统计被执行过的方法占总方法数的比例（例如 100 个方法执行了 90 个，覆盖率 90%）。
2. **语句覆盖（Statement Coverage）**：统计被执行过的代码行数占总可执行行数的比例。
3. **判定/分支覆盖（Decision / Branch Coverage）**：统计每个判断点（如 `if`、`while`）的 `true` 和 `false` 两条分支是否都被执行过。
4. **条件覆盖（Condition Coverage）**：要求一个复合判断中的**每一个布尔子条件**都分别取到过 `true` 和 `false`。注意：**条件覆盖与分支覆盖并不相同**，而且因为编程语言对 `&&` / `||` 采用**短路求值（Short-Circuiting）**，设计用例时要特别小心：
   - 考察判断语句：`if (x > 2 && x < 44)`（1 个判定点，但包含 2 个子条件 `x > 2` 与 `x < 44`）。
   - **达到 100% 分支覆盖**：只需 2 条用例——① `x = 4`（整体为 `true`）；② `x = 100`（整体为 `false`）。
   - **达到 100% 条件覆盖**：至少需要 3 条用例——① `x = 4`（`x > 2` 为 `true`，`x < 44` 为 `true`）；② `x = 100`（`x > 2` 为 `true`，`x < 44` 为 `false`）；③ `x = 0`（`x > 2` 为 `false`，注意由于短路求值，此时右边的 `x < 44` 根本不会被计算，所以不能单靠 `x = 0` 来满足 `x < 44` 为 `true`！）。
5. **路径覆盖（Path Coverage）**：衡量代码中所有可能的执行路径被覆盖的比例（常用**控制流图 Control Flow Graph, CFG** 来梳理路径）。看下面两段 Java 代码：
   ```java
   // 示例 A：不含循环，共有 3 条路径，用输入 0、-5、8 即可达到 100% 路径覆盖
   int findRate(int input) {
       if (input == 0) {
           return 0;               // 路径 1：直接返回 0（如 input = 0）
       }
       int cap = 100 / input;
       if (cap < 0) {
           return -1;              // 路径 2：cap < 0（如 input = -5）
       } else {
           return cap;             // 路径 3：cap >= 0（如 input = 8）
       }
   }

   // 示例 B：一旦包含循环，循环 0 次、1 次、2 次……各算一条不同路径
   // 路径数量近似无穷大，100% 路径覆盖在现实中几乎不可能实现
   void sayHello(java.util.List<String> names) {
       for (String n : names) {
           System.out.println(n);
       }
   }
   ```
6. **入口/出口覆盖（Entry / Exit Coverage）**：衡量方法中所有可能的调用入口点，以及所有退出点（`return` 语句、抛出异常的位置）是否都被执行到。

## 依赖注入提升可测性/Dependency Injection for Testability

前面在讲单元测试时，我们看到了测试桩如何隔离数据库。把一个外部替身对象“塞进去”替换掉类原本持有的依赖对象，这一技术就叫做**依赖注入（Dependency Injection, DI）**。它充分利用了面向对象编程中的**多态（Polymorphism）** 特性（回顾 [[SE/03 继承、接口与多态 - Inheritance, Interfaces, and Polymorphism|继承、接口与多态]]）：只要替身对象和真实依赖拥有相同的父类或实现相同的接口，被测类就可以毫无察觉地和替身交互。

下面用一个完整的工资计算系统 `Payroll` 演示如何通过 Setter 注入（同理也可通过构造器注入）替换依赖并编写 JUnit 5 单元测试：

```java
// 1. 真实依赖类：实际运行中会访问数据库与工资历史
class SalaryManager {
    double getSalaryForEmployee(String empId) {
        // 真实代码会查询员工薪资历史数据库并计算应付薪资
        throw new UnsupportedOperationException("真实环境需连接工资数据库");
    }
}

// 2. 被测类（SUT）：提供 setSalaryManager 入口，支持外部注入依赖
class Payroll {
    private SalaryManager manager = new SalaryManager();
    private String[] employees;

    void setEmployees(String[] employees) {
        this.employees = employees;
    }

    // 关键：依赖注入点，允许测试代码在运行时替换内部依赖
    void setSalaryManager(SalaryManager sm) {
        this.manager = sm;
    }

    double totalSalary() {
        double total = 0;
        for (String empId : employees) {
            total += manager.getSalaryForEmployee(empId);
        }
        return total;
    }
}

// 3. 测试桩：继承 SalaryManager 并覆写方法，返回写死的预期薪资
class SalaryManagerStub extends SalaryManager {
    @Override
    double getSalaryForEmployee(String empId) {
        if ("E001".equals(empId)) {
            return 1000.0;
        } else if ("E002".equals(empId)) {
            return 1500.0;
        }
        throw new IllegalArgumentException("未知员工编号: " + empId);
    }
}
```

编写对应的 JUnit 5 测试：

```java
import static org.junit.jupiter.api.Assertions.assertEquals;
import org.junit.jupiter.api.Test;

class PayrollTest {

    @Test
    void totalSalary_multipleEmployees_returnsSum() {
        Payroll payroll = new Payroll();
        // 执行依赖注入：把真实数据库依赖替换为 SalaryManagerStub
        payroll.setSalaryManager(new SalaryManagerStub());

        payroll.setEmployees(new String[]{"E001", "E002"});
        assertEquals(2500.0, payroll.totalSalary(), 0.001);

        payroll.setEmployees(new String[]{"E001"});
        assertEquals(1000.0, payroll.totalSalary(), 0.001);
    }
}
```

**分步解释与预期结果**：`PayrollTest` 创建 `Payroll` 后，先调用 `setSalaryManager(new SalaryManagerStub())` 换掉默认的 `SalaryManager`。当 `payroll.totalSalary()` 循环调用 `manager.getSalaryForEmployee(...)` 时，多态机制会自动执行 `SalaryManagerStub` 中的方法，分别返回 `1000.0` 与 `1500.0`。测试全程无需启动数据库，瞬间运行并绿灯通过，且完全隔离了 `SalaryManager` 可能存在的缺陷。

## 测试驱动开发/Test-Driven Development (TDD)

**测试驱动开发（Test-Driven Development, TDD）** 是一种**先写测试、再写业务实现代码**，并在极小的增量循环中让测试与功能同步演进的开发方式。TDD 先用测试代码精确定义软件“应该表现成什么样”，再动手把业务代码改到符合预期。尽管业界对 TDD 是否适合所有场景仍有争论，但它公认的一大强项是：**从写第一行代码起就天然倒逼出高可测性的设计**。

注意，TDD **绝不是**“先把整个项目的所有测试一次性全写完，再去写业务代码”，而是坚持**极小步快跑**（常概括为“红 → 绿 → 重构”循环）：

1. 决定下一个要实现的最小行为；
2. 编写或修改一条针对该行为的测试用例；
3. 运行测试，亲眼看到它失败（**红灯**——确认测试真的在检测缺失的行为，而不是永远通过的空壳）；
4. 编写刚好能让测试通过的业务代码；
5. 运行所有测试；
6. 反复微调代码并重跑测试，直到全部通过（**绿灯**）；
7. **重构（Refactor）** 代码消除重复、提升清晰度，同时重跑测试确保没有改坏；
8. 回到第 1 步，继续下一个最小行为。

许多 TDD 实践者遵循三条严格纪律来保持小步节奏：
1. 除非是为了让一条失败的单元测试通过，否则不写任何生产代码；
2. 每次只写“刚好足以失败”的测试代码（编译不通过也算失败）；
3. 每次只写“刚好足以让当前那条失败测试通过”的生产代码。

## 新手常见误区/Common Pitfalls

1. **把“100% 语句覆盖率”当成“代码零 Bug”**：覆盖率高只能说明代码被跑过，不代表断言写对了、也不代表测全了所有输入组合或漏写的逻辑分支（比如忘了写 `if (divisor == 0)` 的校验，语句覆盖率照样可以是 100%）。
2. **测试全绿了，其实是测试里漏写了断言或逻辑写错**：如果单元测试只调用了方法却没写 `assertEquals`/`assertThrows`，或者把预期值按错误实现的输出直接抄上去，测试只会“假绿”。TDD 先看一次红灯正是为了防范这种假象。
3. **单元测试里直接连真实数据库、文件系统或外部网络**：一旦网络抖动、测试库数据被队友改了，测试就会随机失败（Flaky Tests），且跑起来极慢，最终没人愿意运行它。单元测试应当通过依赖注入和测试桩做好隔离。
4. **误以为 TDD 是“先一口气写完几百个测试再写代码”**：这种做法不仅容易在需求微调时大面积报废测试，也违背了 TDD 小步反馈的初衷。正确做法是每次只围绕一个微小行为走完“红-绿-重构”。
5. **把大量业务逻辑塞进 GUI 事件回调里，导致只能靠人工点界面做回归测试**：界面层应尽量薄，核心逻辑抽到独立类中用 JUnit 自动化测试，GUI 测试只负责验证关键交互联通性。

---

参考资料：SE-EDU（Software Engineering for Self-Directed Learners）教材 `testing` 专题，以及 IEEE SWEBOK V3 软件测试章节相关定义。
