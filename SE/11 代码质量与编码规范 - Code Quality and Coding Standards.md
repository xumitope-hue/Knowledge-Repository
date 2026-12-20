---
domain: SE
type: concept
status: done
tags: [软件工程]
---

# 代码质量与编码规范/Code Quality and Coding Standards

想象你搬进一套二手房，打开电箱准备修一盏灯，却发现里面几十根电线颜色一模一样、缠成一团、还没有任何标签——虽然灯现在确实能亮，但只要你想改一个小开关，就可能把整屋跳闸甚至烧坏电器。软件开发里的**代码质量（Code Quality）**就是这套电路的布线工艺：程序“能跑通”只是底线，真正要上线给真实用户使用的**生产代码（Production Code）**，必须做到容易读懂、容易修改、不容易埋雷。

在实际软件工程中，一份代码被**阅读和修改的次数远远多于它被写出来的次数**。哪怕是个人项目，过三个月再回头看，你也会变成自己代码的“陌生人”。本专题围绕软件工程中最核心的五大代码质量准则——遵循编码规范、良好命名、最大化可读性、避免偷工减料、精简注释——通过大量可直接运行的 Java 反例与正例对照，带你把“能跑的代码”写进“别人和未来的自己都乐意维护的代码”。

## 什么是代码质量与可读性/What Are Code Quality and Readability

代码质量包含多个维度，例如运行效率、安全性、健壮性（面对异常输入不崩溃的能力）以及**可读性（Readability，又称可理解性 Understandability）**。在所有维度中，**可读性往往是最基础、最关键的一项**。如果一段代码连人都看不懂，你几乎不可能确信它是正确的，更别提安全地给它加功能或修缺陷了。

什么时候需要关注代码质量？答案是**从写下第一行生产代码开始**，而不仅仅是在项目交付前夕才去补救。结合我们在 [[SE/01 软件工程概述 - Software Engineering Overview|软件工程概述（Software Engineering Overview）]] 中提到的软件生命周期，维护阶段通常占据软件总成本的大头；前期随手写下的“凑合代码”，后期都会变成成倍返工的债务。

## 遵循编码规范/Following a Coding Standard

### 为什么需要编码规范/Why Follow a Coding Standard

**编码规范（Coding Standard，又称风格指南 Style Guide）**是一套约定代码外观和写法的明确规则，通常针对特定编程语言制定，涵盖大括号位置、缩进空格数、行宽上限、空行规则和命名大小写风格等。

遵循编码规范的核心目标只有一句话：**让整个代码库看起来像是同一个人写出来的。** 如果团队里五个人有五种缩进和命名习惯，阅读代码时大脑就得不断切换频道。此外，团队规范还应尽量贴合**行业主流惯例**（例如 Java 社区普遍遵循的驼峰命名与标准大括号风格）；如果公司自创一套与业界格格不入的怪异规范，新成员上手成本会大幅上升。

> 提示：现代集成开发环境（IDE，即把编辑器、编译器、调试器等工具集成在一起的开发软件，详见 [[SE/12 重构与开发工具 - Refactoring and Developer Tools|重构与开发工具（Refactoring and Developer Tools）]]）都能自动格式化缩进、大括号和导入语句，并实时标出风格违规。

### 常见 Java 编码规范要点/Key Java Coding Standard Rules

下表总结了初学者在 Java 中最常用的一组基础与进阶规范：

| 规范项 | 推荐写法（Java 惯例） | 常见反例 | 说明 |
| :--- | :--- | :--- | :--- |
| 类名与接口名 | 大驼峰（PascalCase）：`OrderCalculator` | `order_calculator`、`orderCalculator` | 首字母大写，每个单词首字母大写 |
| 方法名与变量名 | 小驼峰（camelCase）：`calculateTotal`、`itemCount` | `CalculateTotal`、`item_count` | 首字母小写，后续单词首字母大写 |
| 常量名 | 全大写下划线（UPPER_SNAKE_CASE）：`MAX_RETRY_COUNT` | `maxRetryCount`、`MaxRetry` | 使用 `static final` 修饰，单词间用 `_` 分隔 |
| 布尔变量与方法 | 肯定语义前缀：`isValid`、`hasExpired`、`canEdit` | `flag`、`notInvalid`、`validStatus` | 读起来像一个是非问句，避免双重否定 |
| 大括号与缩进 | K&R 风格（左大括号不换行）、统一 4 空格缩进、单行 `if` 也加 `{}` | 省略单行 `if` 的大括号、混用 Tab 与空格 | 单行 `if` 加大括号能防止后续加代码时漏进分支 |
| 运算符与关键字空格 | `if (score >= 60)`、`a + b` | `if(score>=60)`、`a+b` | 关键字与括号之间、二元运算符两侧留单空格 |

下面是一个完整可运行的 Java 对照示例，感受“不遵守规范”与“遵守规范”的视觉差距：

```java
// 反例：风格混乱、省略大括号、命名不统一（虽然能编译运行，但极易出错）
public class bad_style_demo {
    static final int max=100;
    public static void main(String[] args) {
        int Score=85;
        if(Score>=60)
            System.out.println("Pass");
            System.out.println("Bonus granted"); // 隐患：看似在 if 里，其实无论及格与否都会执行！
    }
}
```

```java
// 正例：遵循 Java 编码规范，语义清晰、结构安全
public class GoodStyleDemo {
    private static final int MAX_SCORE = 100;
    private static final int PASS_SCORE = 60;

    public static void main(String[] args) {
        int score = 85;
        if (score >= PASS_SCORE && score <= MAX_SCORE) {
            System.out.println("Pass");
            System.out.println("Bonus granted");
        }
    }
}
```

**代码说明与预期输出**：
- 在反例中，开发者省略了 `if` 的大括号并缩进了第二行 `System.out.println`，如果把 `Score` 改成 `40`，`"Bonus granted"` 依然会被错误打印出来。
- 在正例中，类名改为大驼峰 `GoodStyleDemo`，常量使用 `UPPER_SNAKE_CASE`，`if` 始终带大括号。运行 `GoodStyleDemo` 后输出：
```text
Pass
Bonus granted
```

## 良好命名/Naming Well

计算机科学家菲尔·卡尔顿（Phil Karlton）曾调侃：“计算机科学里只有两件难事：缓存失效和给东西起名字。”好的命名不仅能让代码一目了然，还能大幅减少因误解变量或方法意图而引入的缺陷。

### 名词与动词以及单复数/Nouns, Verbs, and Singular vs. Plural

在面向对象编程（详见 [[SE/02 面向对象基础与类间关系 - OOP Basics and Associations|面向对象基础与类间关系（OOP Basics and Associations）]]）中，类和变量代表“事物”，方法代表“动作”：

- **类（Class）与变量（Variable）用名词或名词短语**：如 `LimitChecker`（限制检查器）、`student`、`orderPrice`。不要把类起成动词短语 `CheckLimit`。
- **方法（Method）用动词或动词短语**：如 `calculateTotal()`、`removeSpaces()`。不要把方法起成模糊的名词 `result()`。
- **明确区分单值变量与多值集合**：单个对象用单数名词，列表/数组/集合用复数名词或明确集合后缀，例如 `Student student;` 与 `List<Student> students;`。

### 使用标准词汇/Using Standard Words

起名应使用拼写正确的标准英文单词：
- 避免短信式缩写或随意截断（如 `calcPrc4Usr`、`chk`）。
- 避免生僻外语、俚语、网络热词或只有小圈子才懂的梗（例如用当下某部电视剧的角色名来命名模块）。今天团队里的人会心一笑，半年后新人维护代码时只会一头雾水。

### 用名字自解释/Using Names to Explain

名字不只是为了“区分彼此”，更要**准确、充分地解释它代表什么**：

| 反例 | 问题所在 | 正例 |
| :--- | :--- | :--- |
| `processInput()` | “process（处理）”太笼统，到底怎么处理？ | `removeWhitespaceFromInput()` |
| `flag`、`temp`、`data` | 空洞泛称，看不出业务含义 | `isValidInput`、`swappedScore`、`customerRecord` |
| `bySizeOrder()` | 词序别扭，不符合自然语言习惯 | `orderBySize()` |
| `value1`、`value2` | 仅靠数字区分，像去医院说“我 1 号眼睛肿了” | `originalValue`、`finalValue` |
| `value`、`Value` | 仅靠大小写区分，极易看错写错 | `unitPrice`、`totalPrice` |

### 长度适中与缩写一致/Not Too Long, Not Too Short

名字太长会拖慢阅读节奏，但**太短的名字危害更大**（如单字母 `d`、`s`、`p`，除了极短循环里的索引 `i`、`j` 或坐标 `x`、`y` 外，一般应避免）。如果领域内确实需要使用缩写或首字母缩略词（如 `html`、`id`、`url`），全项目要**保持一致**，并在注释或术语表中清楚说明全称。

### 避免误导与歧义/Avoiding Misleading Names

- **相关的事物命名应相似，不相关的事物绝不要命名相似**：
  - 反例：`colorBlack`（黑色十六进制值）、`colorWhite`（白色十六进制值）、`colorBlue`（蓝色被使用的**次数**）、`hexForRed`（红色十六进制值）。这里 `colorBlue` 和前两个长得像却用途不同，`hexForRed` 用途相同却长得不像。
  - 正例：`hexForBlack`、`hexForWhite`、`hexForRed` 与 `blueColorUsageCount`。
- **避免多义词、同音词、难拼读和易混淆字符**（如数字 `0` 与字母 `O`，小写 `l`、大写 `I` 与数字 `1`）：

| 反例 | 正例 | 原因 |
| :--- | :--- | :--- |
| `phase0` | `phaseZero` | 容易把数字 `0` 看成字母 `O` |
| `rwrLgtDirn` | `rowerLegitDirection` | 删光元音，完全没法念出来 |
| `right`、`left`、`wrong` | `rightDirection`、`leftDirection`、`wrongResponse` | `right` 既有“右边”又有“正确”的歧义 |
| `redBooks`、`readBooks` | `redColorBooks`、`booksRead` | 口头讨论时 `red` 与过去式 `read` 发音完全相同 |

## 最大化可读性/Maximizing Readability

把代码写得“一眼就能读懂”，有一整套具体、可落地的工程技巧。下面按基础、进阶到高级逐项拆解，并配完整 Java 对照。

### 让代码显而易见/Making Code Obvious

即使编程语言允许“隐式偷懒”，也应尽量把意图写明白：
1. **显式类型转换**：避免依赖让人愣一下的隐式转换，例如明确写出 `(double) totalScore / studentCount`，防止新手误以为发生整数除法截断。
2. **用括号明确分组**：即使运算符优先级（如 `&&` 高于 `||`）可以省略括号，加上括号也能省去读者回忆优先级表的负担。
3. **用枚举（Enum）代替整数状态码**：当某个变量只取有限几个固定值（如系统状态“启动中、已启用、已禁用”）时，定义 `enum SystemState { STARTING, ENABLED, DISABLED }`，而不是用 `0`、`1`、`2`。

### 避免魔法数字与魔法字面量/Avoiding Magic Numbers and Magic Literals

**魔法数字（Magic Number）**是指直接出现在代码里、却没有解释其含义的裸数字（仿佛凭空变出来的）。同理，直接硬编码的神秘字符串（如 `"Error 1432"`）称为**魔法字符串（Magic String）**，统称**魔法字面量（Magic Literals）**。把它们提取为**命名常量（Named Constant）**后，既自解释，又方便未来只改一处就全局生效。

```java
// 反例：魔法数字与魔法字符串，读者根本不知道 0.07、1000 和 "ERR_402" 是什么
public class MagicLiteralBadDemo {
    public static void main(String[] args) {
        double price = 1200.0;
        if (price > 1000) {
            price = price * 0.9;
        }
        double total = price * (1 + 0.07);
        System.out.println("Total: " + total + ", status: OK_200");
    }
}
```

```java
// 正例：使用命名常量与枚举，业务规则一目了然
public class MagicLiteralGoodDemo {
    private static final double DISCOUNT_THRESHOLD = 1000.0;
    private static final double BULK_DISCOUNT_RATE = 0.9;
    private static final double GST_TAX_RATE = 0.07;

    enum OrderStatus {
        SUCCESS,
        PAYMENT_FAILED
    }

    public static void main(String[] args) {
        double price = 1200.0;
        if (price > DISCOUNT_THRESHOLD) {
            price = price * BULK_DISCOUNT_RATE;
        }
        double total = price * (1 + GST_TAX_RATE);
        OrderStatus status = OrderStatus.SUCCESS;
        System.out.printf("Total: %.2f, status: %s%n", total, status);
    }
}
```

**预期输出**：
```text
Total: 1155.60, status: SUCCESS
```

### 避免深层嵌套与过长方法/Avoiding Deep Nesting and Long Methods

- **避免深层嵌套（Avoid Deep Nesting）**：每多一层 `if` 或循环嵌套，读者大脑就得多记一个前提条件。Linux 内核编码风格里有一句名言：“如果你的缩进超过了 3 层，代码就已经出问题了，应该重新组织。”特别要警惕层层右缩再层层左收的**箭头型代码（Arrowhead Code）**。
- **避免过长方法（Avoid Long Methods）**：大脑一次能同时处理的信息量有限。经验法则指出，**当一个方法超过大约 30 行代码（LoC，Lines of Code）时**，就应该认真思考能不能拆分成几个职责更小的方法。草垛越大，找一根针就越难。

### 避免复杂表达式/Avoiding Complicated Expressions

把一连串逻辑运算符、多重否定（`!`）和嵌套括号塞进一行里，看似“紧凑”，实则极其折磨人。**把复杂条件拆成若干语义清晰的中间布尔变量**，代码立刻变得像英语句子一样好读。

```java
// 反例：一行复杂布尔表达式，夹杂多重比较与逻辑组合
public class ComplicatedExprBadDemo {
    private static final int MAX_LENGTH = 50;
    private static final int URGENT = 1;

    static boolean shouldEscalate(int length, int previousSize, int typeCode) {
        return ((length < MAX_LENGTH) || (previousSize != length))
                && (typeCode == URGENT);
    }

    public static void main(String[] args) {
        System.out.println(shouldEscalate(30, 30, 1));
    }
}
```

```java
// 正例：拆分为有意义的中间布尔变量，分步表达判断意图
public class ComplicatedExprGoodDemo {
    private static final int MAX_LENGTH = 50;
    private static final int URGENT_TYPE_CODE = 1;

    static boolean shouldEscalate(int length, int previousSize, int typeCode) {
        boolean isWithinSizeLimit = length < MAX_LENGTH;
        boolean hasSizeChanged = previousSize != length;
        boolean meetsSizeRule = isWithinSizeLimit || hasSizeChanged;

        boolean isUrgent = typeCode == URGENT_TYPE_CODE;
        return meetsSizeRule && isUrgent;
    }

    public static void main(String[] args) {
        System.out.println(shouldEscalate(30, 30, 1));
    }
}
```

**预期输出**（两者一致，但正例无需在脑中拆括号）：
```text
true
```

### 按逻辑组织代码结构/Structuring Code Logically

好代码应该像故事一样自然展开。正如写文章要分章节和段落，代码也应该利用类、方法、缩进和**空行**把相关语句聚拢成清晰的逻辑块。有时两个步骤的执行先后不影响计算结果，但打乱交错会让读者困惑，应当按最符合叙事顺序的方式分组排列：

```java
// 反例：把“准备用户信息”和“准备订单金额”的语句交错穿插
String customerName = "Alice";
double itemPrice = 120.0;
String customerTier = "VIP";
int quantity = 2;
String greeting = "Hello, " + customerName + " (" + customerTier + ")";
double subtotal = itemPrice * quantity;
```

```java
// 正例：按逻辑主题聚拢，用空行分段，读起来一目了然
String customerName = "Alice";
String customerTier = "VIP";
String greeting = "Hello, " + customerName + " (" + customerTier + ")";

double itemPrice = 120.0;
int quantity = 2;
double subtotal = itemPrice * quantity;
```

### 单一抽象层次原则/Single Level of Abstraction Principle (SLAP)

在 [[SE/06 软件设计与核心基础 - Software Design Fundamentals|软件设计与核心基础（Software Design Fundamentals）]] 中我们学习了**抽象（Abstraction）**——即隐藏底层琐碎细节、只暴露高层概念。**单一抽象层次原则（Single Level of Abstraction Principle，简称 SLAP）**要求：**同一段代码（通常是同一个方法）里的所有语句，应当处于相同的抽象层次**，不要把高层业务步骤和底层算术/字符拼接细节混写在一起。

同时，尽量让主流程处于**较高的抽象层次**。如果在某些较短方法中确实需要合并**两层**抽象，至少要用清晰的注释标出每个高层步骤，并用空行把相邻步骤隔开。

```java
// 反例：违反 SLAP——高层步骤 readData()/displayResult() 与底层薪资税率公式混在一起
public class SlapBadDemo {
    static double basic = 4000.0;
    static double rise = 1.1;
    static boolean isTaxable = true;
    static double salary;
    static double tax;

    static void runPayroll() {
        readData();
        salary = basic * rise + 1000;
        tax = isTaxable ? salary * 0.07 : 0;
        displayResult();
    }

    static void readData() {
        System.out.println("Data loaded.");
    }

    static void displayResult() {
        System.out.printf("Salary: %.2f, Tax: %.2f%n", salary, tax);
    }

    public static void main(String[] args) {
        runPayroll();
    }
}
```

```java
// 正例：遵循 SLAP——runPayroll() 里的三行全在同一高层抽象上，细节封装进 calculatePayroll()
public class SlapGoodDemo {
    private static final double FIXED_ALLOWANCE = 1000.0;
    private static final double TAX_RATE = 0.07;

    static double basic = 4000.0;
    static double rise = 1.1;
    static boolean isTaxable = true;
    static double salary;
    static double tax;

    static void runPayroll() {
        readData();
        calculatePayroll();
        displayResult();
    }

    static void readData() {
        System.out.println("Data loaded.");
    }

    static void calculatePayroll() {
        salary = basic * rise + FIXED_ALLOWANCE;
        tax = isTaxable ? salary * TAX_RATE : 0.0;
    }

    static void displayResult() {
        System.out.printf("Salary: %.2f, Tax: %.2f%n", salary, tax);
    }

    public static void main(String[] args) {
        runPayroll();
    }
}
```

**预期输出**：
```text
Data loaded.
Salary: 5400.00, Tax: 378.00
```

### KISS 原则与避免过早优化/KISS Principle and Avoiding Premature Optimization

- **KISS 原则（Keep It Simple, Stupid，“保持简单”）**：不要炫技去写所谓“极其巧妙”的晦涩代码。除非有充分的工程理由，否则不要为了虚无缥缈的“以后可能复用”而放弃简单直观的方案、强行堆砌复杂架构。正如计算机先驱布莱恩·克尼汉（Brian W. Kernighan）所说：“调试代码的难度是写代码的两倍；如果你写代码时把聪明才智发挥到了极致，按定义你就没有足够的聪明才智去调试它。”（更多软件工程核心原则参见 [[SE/21 软件工程核心原则 - Software Engineering Principles|软件工程核心原则（Software Engineering Principles）]]。）
- **避免过早优化（Avoid Premature Optimization）**：计算机大师高德纳（Donald Knuth）指出“过早优化是万恶之源”。行业普遍遵循的顺序是：**先让它跑通，再把它写好，最后才提速（Make it work, make it right, make it fast）**。过早手工优化有三大弊端：
  1. **你往往猜不准真正的性能瓶颈**：代码经过编译、优化和运行时调度后，真正耗时的地方常常不是你以为的那段；应当先用**性能分析工具（Profiler）**实测定位瓶颈，再定点优化。
  2. **优化会牺牲清晰度与正确性**：为了省几纳秒而引入位运算、奇技淫巧，结果程序算错了——算得再快也没有任何价值。
  3. **手工“优化”反而会阻碍编译器自动优化**：现代 Java 虚拟机（JVM）的即时编译器非常擅长优化简洁直白的代码，过于绕弯的手工技巧反而可能让编译器无从下手。
  - **边界说明**：在嵌入式设备、高频交易、实时游戏渲染等明确受限于硬件资源的场景下，性能从一开始就是硬指标；本准则提醒的是**不要在没有证据和需求时盲目牺牲可读性去优化**。

### 突出快乐路径/Making the Happy Path Prominent

**快乐路径（Happy Path）**是指一切条件正常、没有发生异常或特殊分支时，程序沿着主线顺畅执行的那条路径。优秀的代码应该让快乐路径处于**最外层、缩进最少、最显眼的位置**，而把错误或特殊情况尽早处理并返回。

实现这一目标最常用的手法是**卫语句（Guard Clause）**——在方法开头用简短的 `if (...) { handle...; return; }` 拦截掉异常或边界情况，剩下的代码就是干净平直的主流程。在循环体内，同样可以用 `if (!condition) { continue; }` 提前跳过不需要处理的元素，避免把大段核心逻辑套进 `if` 缩进里。

```java
// 反例：快乐路径被埋在两层 if 里，异常检测与处理被拆得很远
public class HappyPathBadDemo {
    static void processOrder(boolean isOrderCancelled, boolean isOutOfStock) {
        if (!isOrderCancelled) {
            if (!isOutOfStock) {
                System.out.println("1. Lock inventory");
                System.out.println("2. Charge payment");
                System.out.println("3. Ship order");
            } else {
                System.out.println("Error: Item is out of stock.");
            }
        } else {
            System.out.println("Notice: Order was cancelled.");
        }
    }

    public static void main(String[] args) {
        processOrder(false, false);
    }
}
```

```java
// 正例：使用卫语句尽早拦截特殊与错误情况，主流程零额外嵌套
public class HappyPathGoodDemo {
    static void processOrder(boolean isOrderCancelled, boolean isOutOfStock) {
        if (isOrderCancelled) { // 卫语句：就地处理已取消订单
            System.out.println("Notice: Order was cancelled.");
            return;
        }

        if (isOutOfStock) { // 卫语句：就地处理缺货错误
            System.out.println("Error: Item is out of stock.");
            return;
        }

        // 快乐路径：平铺直叙，一目了然
        System.out.println("1. Lock inventory");
        System.out.println("2. Charge payment");
        System.out.println("3. Ship order");
    }

    public static void main(String[] args) {
        processOrder(false, false);
    }
}
```

**预期输出**：
```text
1. Lock inventory
2. Charge payment
3. Ship order
```

### 避免绊倒读者/Not Tripping Up the Reader

写代码时要避免任何会让读者突然停下来皱眉“咦，这是怎么回事？”的写法：
- **未使用的参数**：方法签名里声明了参数，方法体里却根本没用到，读者会怀疑是不是漏写了逻辑。
- **同类事物写得不像 / 不同事物写得太像**：相同逻辑在 A 处用 `for`、B 处却换成晦涩写法；或者完全不同的功能却套用几乎一模一样的命名与结构。
- **一行塞入多条语句**：如 `x++; y = x * 2; System.out.println(y);` 挤在同一行，极易漏读中间那句。
- **数据流异常（Data Flow Anomaly）**：给变量赋了一个值，还没使用它，紧接着又把它覆盖成另一个值（例如 `int total = 10; total = calculateTotal();`）。

## 避免偷工减料/Avoiding Unsafe Shortcuts

很多编程语言允许一些看似“省打几个字”的捷径，但这些捷径往往违背语言结构的本意，是隐藏缺陷的高发区。

### 使用 default 分支与兜底 else/Using the Default Branch

- 在 `switch` 语句中，**始终包含 `default` 分支**，以证明你已经考虑过所有可能的分支情况。
- **不要用 `default` 或 `if-else` 的最后一个 `else` 来偷懒承接最后一个已知合法选项**；`default` 和最终的 `else` 应当只表示“真正的默认行为”或“其余意外情况的错误兜底”。

```java
// 反例：如果 color 是 "green" 或拼错成 "rd"，也会被悄悄当成 "blue" 处理！
public class DefaultBranchBadDemo {
    static void printSignal(String color) {
        if (color.equals("red")) {
            System.out.println("Stop");
        } else {
            System.out.println("Go");
        }
    }

    public static void main(String[] args) {
        printSignal("purple"); // 明显是非法颜色，却静默输出 Go
    }
}
```

```java
// 正例：显式写出已知分支，用最终 else 捕获非法输入
public class DefaultBranchGoodDemo {
    static void printSignal(String color) {
        if (color.equals("red")) {
            System.out.println("Stop");
        } else if (color.equals("green")) {
            System.out.println("Go");
        } else {
            System.out.println("Error: Unknown signal color -> " + color);
        }
    }

    public static void main(String[] args) {
        printSignal("red");
        printSignal("purple");
    }
}
```

**预期输出**：
```text
Stop
Error: Unknown signal color -> purple
```

### 不复用变量或参数/Not Recycling Variables or Parameters

- **一个变量只用于一个目的**：不要仅仅因为数据类型都是 `int` 或 `double`，就在前半段拿它存“单价”，后半段顺手改存“运费”。
- **不要把形式参数（Formal Parameter）当局部变量覆写**：参数代表着“调用方传进来的原始值”，在方法体里直接改写它，既容易混淆含义，也会给调试带来麻烦。

```java
// 反例：把形参 length 当作局部变量覆写用来存放面积
static double computeRectangleAreaBad(double length, double width) {
    length = length * width; // length 此时已经不再是“长度”了！
    return length;
}

// 正例：声明语义明确的新局部变量 area
static double computeRectangleAreaGood(double length, double width) {
    double area = length * width;
    return area;
}
```

### 避免空 catch 块/Avoiding Empty Catch Blocks

异常处理（当程序运行中出现无法正常继续的错误时，抛出并捕获异常对象的机制，详见 [[SE/13 错误处理、防御式编程与调试 - Error Handling, Defensive Programming, and Debugging|错误处理、防御式编程与调试（Error Handling, Defensive Programming, and Debugging）]]）中，最危险的偷懒就是写一个空的 `catch` 块——它相当于把警报器直接剪断，程序出错却悄无声息，后续出现离奇数据时根本无从排查。如果极少数场景下确实需要忽略某个异常，**至少要在 `catch` 块里写清楚为什么要忽略它**。

```java
// 反例：静默吞掉异常，文件不存在或数字格式错误时毫无提示
try {
    int count = Integer.parseInt(userInput);
} catch (NumberFormatException e) {
}

// 正例：给出明确处理或错误提示（若确需忽略，必须注释理由）
try {
    int count = Integer.parseInt(userInput);
    System.out.println("Parsed count: " + count);
} catch (NumberFormatException e) {
    System.out.println("Invalid integer input: " + userInput);
}
```

### 删除死代码/Deleting Dead Code

**死代码（Dead Code）**是指永远不会被执行到、或已经不再被任何地方调用的废弃代码（包括大段被注释掉的旧代码）。初学者常常舍不得删：“我辛辛苦苦写了半小时，万一以后还要用呢？”

请把所有多余代码都视为背在身上的**包袱**——它会干扰搜索、误导维护者、拖慢理解速度。如果以后真的需要找回旧代码，可以从**版本控制工具（Revision Control，如 Git，用于记录每次代码改动历史并随时回溯的工具，详见 [[SE/19 版本控制与团队协作 - Revision Control and Teamwork|版本控制与团队协作（Revision Control and Teamwork）]]）**的历史记录里轻松恢复。果断删掉过时代码，正是代码演进与进步的标志。

### 缩小变量作用域与减少重复/Minimizing Variable Scope and Code Duplication

- **缩小变量作用域（Minimize Variable Scope）**：
  - 尽量避免全局变量（或满天飞的公共静态字段），因为全局变量会在看似无关的代码段之间制造隐蔽的耦合。
  - **把局部变量声明在它第一次被使用的地方，并且放在尽可能小的代码块里**（例如只在某个 `if` 分支里用到的变量，就声明在那个 `if` 块内部，而不是全堆在方法第一行）。这样既减少读者记忆负担，也杜绝变量在作用域外被误用。
- **减少代码重复（Minimize Code Duplication）**：当你发现自己在“复制一段代码 → 粘贴到另一处 → 改两三个字”时，往往说明该提炼出一个公共方法或常量了。重复代码意味着将来修一个 Bug 要同时记着去改三四个地方，极易遗漏。这直接对应著名的 **DRY 原则（Don't Repeat Yourself，“不要重复自己”）**，详见 [[SE/21 软件工程核心原则 - Software Engineering Principles|软件工程核心原则（Software Engineering Principles）]]。

## 精简而充分的注释/Commenting Minimally, but Sufficiently

很多初学者误以为“注释写得越多，代码质量就越高”。事实恰恰相反：《代码大全》作者史蒂夫·迈克康奈尔（Steve McConnell）说过：“**好代码本身就是最好的文档。**当你准备写一条注释时，先问自己：我能不能把代码改得更清晰，从而让这条注释变得多余？”不要用注释去给糟糕的代码“打补丁”。

### 不重复显而易见的内容/Not Repeating the Obvious

代码已经明明白白写出来的事，再翻译成中文或英文写一遍注释，只会制造视觉噪音，而且代码一旦修改，过时的注释还会反向误导读者。

```java
// 反例：纯粹复读代码，毫无信息增量
// 将 count 加 1
count++;
// 去除输入首尾空格
trimInput();
```

### 面向读者写注释/Writing to the Reader

注释不是写给自己看的“私人日记”，而是写给**未来阅读这份代码的其他开发者**的。对类和重要方法编写清晰规范的**头注释（Header Comment）**（例如 Java 中的 Javadoc，详见 [[SE/14 文档编写 - Documentation|文档编写（Documentation）]]）几乎总是有价值的。

```java
// 反例：私人备忘录口吻，换个人看完全不知道在说什么
// 昨晚熬夜修完那个诡异 Bug 后临时加的裁剪函数
void trimInput() {
    // ...
}

// 正例：面向读者，直接说明方法职责
/** 去除输入字符串开头和结尾的空白字符。 */
void trimInput() {
    // ...
}
```

### 解释 WHAT 和 WHY，而不是 HOW/Explaining WHAT and WHY, Not HOW

一条有价值的注释通常只回答两个问题：
1. **WHAT（做什么）**：说明这段代码**应该**达成的规约或目标。读者可以把注释和实现对照，甚至借此发现实现里的 Bug。例如注释写“移除输入中的**所有**空格”，而代码却只调用了 `input.trim()`（只去首尾空格且未接返回值），读者一眼就能抓出缺陷！
2. **WHY（为什么这么做）**：解释背后的业务原因、外部协议约束或历史权衡——这些信息无法从语法本身看出来。
3. **不要解释 HOW（怎么一步步算的）**：代码应该通过清晰命名和结构自解释执行过程；如果需要靠注释翻译某行表达式在算什么，优先重构代码本身。

```java
// 正例（WHY）：没有这条注释，读者无法知道为何必须在此处去除空格
// 根据外部接口 IE23.5 格式规范要求，发送前必须清除全部空白字符
compact(input);

// 反例（HOW）：用注释翻译晦涩表达式
// 如果左端和右端都正确，或者长度没有变化，就返回 true
return (left && right) || (input.size() == size);

// 正例（自解释代码替代 HOW 注释）：直接通过变量名说清逻辑，不再需要注释
boolean isSameSize = (input.size() == size);
return (isLeftEndCorrect && isRightEndCorrect) || isSameSize;
```

## 综合对照演练/End-to-End Code Quality Comparison

下面我们看一段源自 SE-EDU 经典的“计算补贴金额”Java 程序。先看反例版本：命名模糊、箭头型三层嵌套、多重否定（`!age`、`!notFullTime`）、魔法数字（`500`、`250`、`-1`）全占齐了。

```java
// 反例：可读性极差的补贴计算程序
public class SubsidyBadDemo {
    static int subsidy(boolean age, boolean sub, boolean notFullTime) {
        int subsidy;
        if (!age) {
            if (!sub) {
                if (!notFullTime) {
                    subsidy = 500;
                } else {
                    subsidy = 250;
                }
            } else {
                subsidy = 250;
            }
        } else {
            subsidy = -1;
        }
        return subsidy;
    }

    public static void main(String[] args) {
        System.out.println("Senior: " + subsidy(true, false, false));
        System.out.println("Full-time eligible: " + subsidy(false, false, false));
        System.out.println("Part-time eligible: " + subsidy(false, false, true));
    }
}
```

现在，我们综合运用本专题的**良好命名 + 命名常量 + 消除双重否定 + 扁平化分支/突出快乐路径**，将它改写为高质量版本：

```java
// 正例：结构扁平、命名自解释、常量清晰的高质量版本
public class SubsidyGoodDemo {
    private static final int REJECT_SENIOR = -1;
    private static final int FULL_TIME_SUBSIDY = 500;
    private static final int ALREADY_SUBSIDIZED_AMOUNT = 250;
    private static final double PART_TIME_RATIO = 0.5;

    /**
     * 根据申请人条件计算可获得的补贴金额；若为高龄不符合条件，返回 REJECT_SENIOR。
     */
    static int calculateSubsidy(boolean isSenior, boolean isAlreadySubsidized, boolean isPartTime) {
        if (isSenior) {
            return REJECT_SENIOR;
        }
        if (isAlreadySubsidized) {
            return ALREADY_SUBSIDIZED_AMOUNT;
        }
        if (isPartTime) {
            return (int) (FULL_TIME_SUBSIDY * PART_TIME_RATIO);
        }
        return FULL_TIME_SUBSIDY;
    }

    public static void main(String[] args) {
        System.out.println("Senior: " + calculateSubsidy(true, false, false));
        System.out.println("Full-time eligible: " + calculateSubsidy(false, false, false));
        System.out.println("Part-time eligible: " + calculateSubsidy(false, false, true));
    }
}
```

**改进要点与预期输出**：
1. 方法名从名词 `subsidy` 改为动词短语 `calculateSubsidy`；参数从含糊或负向的 `age`、`sub`、`notFullTime` 改为清晰肯定布尔名 `isSenior`、`isAlreadySubsidized`、`isPartTime`。
2. 消除所有魔法数字，改为业务语义常量，清晰体现“兼职补贴为全职的 50%”这一关联。
3. 使用卫语句把 3 层嵌套彻底拉平为 1 层，最后一行就是最清晰的全职合格者快乐路径。
4. 运行 `SubsidyGoodDemo`，输出与原版逻辑完全一致：
```text
Senior: -1
Full-time eligible: 500
Part-time eligible: 250
```

如果你手头已经有一堆类似反例的旧代码，如何在不改坏原有功能的前提下安全地把它们整理成正例？这就是下一专题 [[SE/12 重构与开发工具 - Refactoring and Developer Tools|重构与开发工具（Refactoring and Developer Tools）]] 要系统讲解的内容。

## 新手常见误区/Common Pitfalls

1. **误以为“代码越短、行数越少就越高级”**：为了少写两行，把三四个判断塞进一行三元表达式或复写形参，结果可读性暴跌。衡量代码好坏的标准是“别人几秒能看懂”，而不是字符数最少。
2. **用大量注释去掩盖烂代码**：变量起名叫 `a`、`b`、`flag`，然后再在上面写五行注释解释 `a` 是什么。正确做法是先把变量和方法起好名字、拆清结构，注释只留给 WHAT 和 WHY。
3. **死代码舍不得删，通通注释掉留在文件里**：满屏被 `//` 注释掉的旧代码块会让文件臃肿难读，甚至让人误以为以后还要恢复。用版本控制保存历史，把当前文件里不需要的代码干脆删掉。
4. **为了“以后性能优化”在写第一版时就搞复杂技巧**：在程序还没完全跑对、也没有性能测量数据时，就牺牲可读性手写各种绕弯优化，往往既增加了 Bug 风险，又没优化到真正的瓶颈上。
5. **把最终的 `else` 当成最后一个已知条件来写**：例如只判断 `if (status == PAID)`，然后 `else` 直接按“未支付”处理，却忽略了“已退款”“已取消”或非法状态，导致新状态加入时悄无声息地走错逻辑。

参考资料：SE-EDU（Software Engineering for Self-Directed Learners）—— Code Quality 章节（Follow a Standard、Name Well、Maximize Readability、Avoid Unsafe Shortcuts、Comment Minimally）。
