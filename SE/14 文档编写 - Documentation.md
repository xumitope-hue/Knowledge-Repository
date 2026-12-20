---
domain: SE
type: concept
status: done
tags: [软件工程]
---

# 文档编写/Documentation

买回一台功能丰富的全自动咖啡机，如果盒子里连一张说明书都没有，普通用户连怎么开机清洗都摸不着头脑；而如果咖啡机坏了送去维修，维修手册里又没有任何电路结构图，技师只能一颗颗拆螺丝硬猜内部走线。软件产品面临完全相同的问题：没有清晰的**文档（Documentation）**，用户不知道怎么用，调用你接口的开发者频频踩坑，接手维护项目的新同事更是要花几周才能理清系统架构。

与 [[SE/11 代码质量与编码规范 - Code Quality and Coding Standards|代码质量与编码规范（Code Quality and Coding Standards）]] 中“聚焦单行或单个方法的代码注释”不同，软件文档站在更高的视角，系统地传达软件的用途、用法、架构设计与接口契约。本专题带你认识软件文档的主要分类、三大编写准则，以及 Markdown、AsciiDoc 与 Javadoc 等主流工具规范。

## 软件文档的分类/Types of Software Documentation

动笔写文档前，最先要明确的一件事是：**这份文档是写给谁看的、用来解决什么问题？** 受众不同，内容深度和写法完全不同。

### 面向用户 vs 面向开发者/User-Facing vs. Developer-Facing Documentation

从宏观受众来看，软件文档分为两大类：

1. **面向最终用户的文档（User-Facing Documentation）**：写给使用软件产品的普通用户（如用户指南 User Guide、快速入门、安装说明、常见问题 FAQ）。它只关心“外部怎么操作能完成任务”，绝不应该暴露内部类名、数据库表结构等实现细节。
2. **面向开发者的文档（Developer-Facing Documentation）**：写给其他程序员看的技术文档。SE-EDU 进一步将它细分为两种截然不同的角色场景：
   - **面向“作为使用者的开发者”（Developer-as-User）**：当你编写的组件、库或接口需要被其他开发者复用时，他们关心的是“怎么正确调用它”，常见形式有两种：
     - **API 文档（API Documentation）**：把对外暴露的每个类、方法、参数、返回值和可能抛出的异常逐一清晰列出（例如 Java 标准库 `String` 类的 API 文档）。
     - **教程型指导文档（Tutorial-Style Instructional Documentation）**：除了逐个解释方法，还需要从更高层面串联示例，演示多个接口如何配合完成一个完整任务（例如“如何在 Java 中使用正则表达式”）。
   - **面向“作为维护者的开发者”（Developer-as-Maintainer）**：写给需要修改、排错和扩展系统的团队成员或后续接手者（如开发者指南 Developer Guide），重点说明系统如何设计、实现和测试。这类文档写作难度更高，但因为读者本身**能直接看到源代码**，所以文档只需与源码互补，提供“入门与高层脉络”，不必把每一行代码重新抄写一遍。

### 四类目的导向文档模型/Four Purpose-Driven Documentation Types

知名技术文档专家丹尼尔·普罗奇达（Daniele Procida）提出过一个极具启发性的观点：软件文档其实不是同一种东西，而是服务于四种不同目的的文档形态，切忌把它们混写成一锅粥：

| 文档类型 | 核心导向 | 解决的问题 | 生活化类比 |
| :--- | :--- | :--- | :--- |
| **教程（Tutorials）** | 学习导向（Learning-oriented） | 带零基础新手一步步走通入门体验 | 手把手教小朋友学做第一道菜 |
| **操作指南（How-To Guides）** | 目标导向（Goal-oriented） | 给已有基础的读者展示解决某个具体问题的明确步骤 | 菜谱书里“如何做宫保鸡丁”的步骤 |
| **原理解释（Explanation）** | 理解导向（Understanding-oriented） | 讲解背景、概念、设计权衡与来龙去脉 | 介绍川菜历史与调味原理的文章 |
| **技术参考（Reference）** | 信息导向（Information-oriented） | 准确、完整、结构化地记录每个接口或参数的精确规约 | 百科全书词条或字典 |

## 文档编写三大准则/Three Core Guidelines for Writing Documentation

### 准则一：自顶向下，而非自底向上/Go Top-Down, Not Bottom-Up

编写项目与架构文档时，**自顶向下、广度优先（Top-Down, Breadth-First）**远比从底层细节堆砌上来的自底向上写法更容易理解。

自顶向下的文档就像一棵**倒置的树（Upside-Down Tree）**，树根在最上方、细枝末节在下方。它最大的优势在于：**读者可以顺着自己感兴趣的那一条分支逐层深入到目标模块，而不必被迫读完整篇文档或搞懂整个系统。**

假设你要为一个由 `FrontEnd`（前端）和 `BackEnd`（后端）组成的系统 `SystemFoo` 写开发者文档，标准的自顶向下大纲应当按如下层次展开：

1. **第 1 层（黑盒总览）**：不谈任何内部实现，先从外部视角用一两段话讲清楚 `SystemFoo` 是什么、给谁解决什么问题。
2. **第 2 层（顶层架构）**：介绍 `SystemFoo` 包含两个核心子系统 `FrontEnd` 和 `BackEnd`，各自职责是什么，以及两者如何协作（配合高层架构图，详见 [[SE/09 软件架构与架构风格 - Software Architecture and Architectural Styles|软件架构与架构风格（Software Architecture and Architectural Styles）]]）。
3. **第 3 层（子系统拆解）**：下钻到 `FrontEnd`，说明它内部由 `A`、`B`、`C` 三个主要组件构成，各自职责及交互方式。
4. **第 4 层（组件内部细节）**：再深入讲解 `A`、`B`、`C` 的内部算法或数据结构；对前端底层不感兴趣的读者，可以直接跳过这一节，顺畅阅读接下来的 `BackEnd` 章节。

### 准则二：精简但充分/Document Minimally, but Sufficiently

很多新手误以为“文档越厚越显专业”。但在真实软件工程中，**编写和维护文档都是有成本的**——代码每改一次，过厚的文档就越容易失真过时，而一份过时错误的文档比没有文档更坑人。因此要做到**精简但充分（Document Minimally, but Sufficiently）**：

- **不要用文字复述代码里一眼就能看懂的细节**：面向维护者的文档应与源码互补，重点写清楚**高层架构、模块协作、关键设计权衡与隐含约束**，而不是逐行翻译 `for` 循环。
- **杜绝大段复制粘贴重复文字**：当你需要描述多个相似的算法、设计方案或 API 时，**把它们的共同点集中在一处说清楚，在各个分节中只重点强调差异之处**。让读者在满屏几乎一模一样的段落里自己“找不同”，是非常糟糕的阅读体验。

### 准则三：追求易懂/Aim for Comprehensibility

技术文档存在的唯一意义就是帮助他人快速理解复杂的技术细节。仅仅做到“准确且全面”还远远不够，更要**易于理解（Comprehensible）**。以下五条实践技巧能立刻提升文档可读性：

1. **善用图表辅助说明**：纯文字描述多对象协作或状态流转非常吃力，适时搭配 UML 类图、时序图或流程图（参见 [[SE/07 UML 静态结构建模 - UML Structural Modeling|UML 静态结构建模（UML Structural Modeling）]] 与 [[SE/08 UML 动态行为建模 - UML Behavioral Modeling|UML 动态行为建模（UML Behavioral Modeling）]]），能让人一眼看懂全貌。
2. **多给贯穿全过程的例子**：解释某个算法或核心流程时，选一个具体的输入例子，跟着文字一步步演示数据如何变化。
3. **语言直白简短**：少写弯弯绕绕的超长复句，不要故意堆砌花哨生僻的词汇。
4. **删掉毫无信息量的废话**：比如“我们确保系统运行完美”（谁不想让系统完美？）、“组件 X 承担着它自己的职责”（说了等于没说）。每句话都应传递实质信息。
5. **按“主题/模块”组织章节，不要按“图表种类”机械分章**：把文档拆成“第 1 章：所有用例图”“第 2 章：所有时序图”“第 3 章：所有活动图”是一种典型的形式主义——读者读到这里根本不知道这张图是用来解释哪个功能的！**正确做法是在正文讲解某个模块或功能时，需要什么图就紧挨着文字放什么图**；若为了资料完整想附额外图表，请统一放入文末附录（Appendix）供查阅。

## 常见文档格式与工具/Common Documentation Formats and Tools

### 为什么推荐用纯文本格式编写文档/Why Prefer Plain-Text Documentation Formats

无论是用户文档还是开发者文档，现代软件工程都强烈建议采用**纯文本格式（Plain-Text Format）**而非 Word（`.docx`）或专有二进制格式保存，原因有两点：
1. **极易纳入版本控制**：可以和源代码放在同一个仓库里同步更新，轻松对比每次修改了哪一句话（关于版本控制详见 [[SE/19 版本控制与团队协作 - Revision Control and Teamwork|版本控制与团队协作（Revision Control and Teamwork）]]）。
2. **对非程序员友好**：语法轻量直观，技术文档撰写人员（Technical Writers）无需懂编程也能顺畅编辑，并能配合静态网站生成工具（如 Jekyll）以及文本绘图工具（如 PlantUML、Mermaid）自动发布成美观的网页文档。

### Markdown 与 AsciiDoc/Markdown and AsciiDoc

- **Markdown**：目前软件项目最普及的轻量级纯文本标记语言（文件后缀通常为 `.md`），用极少的符号（`#` 表示标题、`**` 表示加粗、```` ``` ```` 表示代码块）就能写出结构清晰的文档，几乎所有开源项目的 `README.md`、用户指南和开发者指南都采用 Markdown。
- **AsciiDoc**：与 Markdown 同属纯文本标记语言（文件后缀通常为 `.adoc`），但**语法功能更强大、也相对更复杂**。它原生支持模块化文件引入（`include::`）、复杂跨行表格、脚注、告警块与出版级排版，适合编写篇幅庞大、交叉引用繁多的技术手册或书籍（配合 Asciidoctor 工具链可一键导出 HTML 或 PDF）。

下表对比了两者最常用语法的写法差异，方便初学者直观区分：

| 排版元素 | Markdown 写法 | AsciiDoc 写法 |
| :--- | :--- | :--- |
| 一级 / 二级标题 | `# 标题` / `## 小节` | `= 标题` / `== 小节` |
| 加粗与斜体 | `**加粗**` / `*斜体*` | `*加粗*` / `_斜体_` |
| 无序列表 | `- 列表项` | `* 列表项` |
| 代码块 | 三个反引号加语言名 | `[source,java]` 加四个短横线 `----` |
| 引入外部片段 | 原生不支持（需依赖扩展工具） | 原生支持 `include::file.adoc[]` |

### Javadoc 与 API 文档规范/Javadoc and API Documentation Conventions

**Javadoc** 是 Java 官方自带的文档生成工具：只要你按照约定格式在 Java 源码的类、字段和方法上方编写以 `/**` 开头、以 `*/` 结尾的文档注释，就可以通过 `javadoc` 命令自动生成整套结构规范的 **HTML 网页版 API 文档**。更实用的是，现代 IDE（如 IntelliJ IDEA、Eclipse、VS Code）会实时解析 Javadoc，当你把鼠标悬停在某个方法调用上时，立刻弹出清晰的**说明提示框（Tooltip）**，无需翻找源码就能知道参数含义与异常约束。

#### 常用 Javadoc 标签/Common Javadoc Tags

| 标签 | 作用 | 书写要点 |
| :--- | :--- | :--- |
| 首句摘要 | 概括类或方法的核心职责 | 方法摘要通常用动词第三人称单数开头（如 `Returns ...`、`Calculates ...`） |
| `@param 参数名 说明` | 解释每个参数的含义与合法范围 | 必须与方法签名里的参数名完全一致 |
| `@return 说明` | 解释返回值的含义及特殊情况 | 若方法返回 `void` 则省略 |
| `@throws 异常类 触发条件` | 说明在什么条件下会抛出该异常 | 明确告知调用方需要防备的错误边界 |
| `{@code ...}` / `{@link ...}` | 行内代码样式 / 链接到其他类或方法 | 生成 HTML 时自动渲染为等宽字体或可点击跳转链接 |
| `@see 目标` | 指向相关类或方法供延伸阅读 | 放在文档注释末尾 |

#### 完整可运行的 Javadoc 示例/Complete Runnable Javadoc Example

下面是一份符合规范的 Java 类与方法 Javadoc 示例，展示了类注释、方法注释、参数与异常说明，并附带了可运行入口：

```java
/**
 * 表示二维平面上的一个坐标点。
 * 一个 {@code Point2D} 对象由两个整数坐标 {@code (x, y)} 组成，例如 {@code (3, 6)}。
 */
public class Point2D {
    private final int x;
    private final int y;

    /**
     * 创建一个指定坐标的二维点。
     *
     * @param x 点的横坐标（X 轴位置）。
     * @param y 点的纵坐标（Y 轴位置）。
     */
    public Point2D(int x, int y) {
        this.x = x;
        this.y = y;
    }

    /**
     * 计算当前点到另一个目标点之间的欧几里得距离。
     *
     * @param other 目标点，不能为 {@code null}。
     * @return 当前点与 {@code other} 之间的直线距离（始终大于等于 {@code 0.0}）。
     * @throws IllegalArgumentException 当 {@code other} 为 {@code null} 时抛出。
     */
    public double distanceTo(Point2D other) {
        if (other == null) {
            throw new IllegalArgumentException("Target point cannot be null.");
        }
        int dx = this.x - other.x;
        int dy = this.y - other.y;
        return Math.sqrt(dx * dx + dy * dy);
    }

    /**
     * 根据分区编号计算当前点的横向偏移位置。
     * 若位于未启用区域，返回 {@code Double.NaN}。
     *
     * @param zone 所属分区编号，必须为正整数。
     * @return 计算得到的横向偏移位置。
     * @throws IllegalArgumentException 如果 {@code zone <= 0}。
     */
    public double computeLateralLocation(int zone) {
        if (zone <= 0) {
            throw new IllegalArgumentException("Zone must be positive, got: " + zone);
        }
        return (x + y * 0.5) / zone;
    }

    public static void main(String[] args) {
        Point2D origin = new Point2D(0, 0);
        Point2D target = new Point2D(3, 4);
        System.out.printf("Distance: %.2f%n", origin.distanceTo(target));
        System.out.printf("Lateral location (zone 2): %.2f%n", target.computeLateralLocation(2));
    }
}
```

**如何验证与生成文档**：
1. 编译并运行该文件（`javac Point2D.java && java Point2D`），预期输出：
```text
Distance: 5.00
Lateral location (zone 2): 2.50
```
2. 在终端运行 `javadoc -d docs -encoding UTF-8 -charset UTF-8 Point2D.java`，JDK 会自动在 `docs/` 目录下生成整套可交互的 HTML API 文档网页（打开 `docs/index.html` 即可浏览）；在 IDE 中将鼠标悬停在 `origin.distanceTo(target)` 上，也会直接弹出你在 Javadoc 中写好的方法说明、参数要求和异常提示。

## 新手常见误区/Common Pitfalls

1. **把所有文档混成一团，不分读者对象**：在面向普通用户的《用户指南》里大谈类名、JSON 解析细节，或者在《开发者指南》里反复解释鼠标点哪个按钮，导致两类读者都觉得难读。
2. **自底向上一上来就甩细节**：文档第一页还没说清楚系统整体是干嘛的、分成哪几个大模块，就直接开始贴某个工具类的参数表和细枝末节，把读者直接劝退。
3. **把代码当成流水账重抄进文档，导致文档迅速过时**：文档里事无巨细地写着“第 12 行初始化变量 `i`”，只要代码稍微重构，文档立刻失效。记住文档只写源码看不出来的高层意图、架构关系和对外契约。
4. **为了“凑字数”堆砌废话和按图表类型分章**：塞满“本系统经过精心设计”等空话，或者单独开一章“所有 UML 图”把十张毫无上下文的图硬堆在一起。图表必须服务于正文讲解。
5. **修改方法签名或行为后忘记同步更新 Javadoc**：参数名改了、`@throws` 变了，Javadoc 还留着旧版本说明，这不仅会让 `javadoc` 工具报错警告，还会通过 IDE 悬停提示直接误导其他调用者。

参考资料：SE-EDU（Software Engineering for Self-Directed Learners）—— Documentation 章节（Introduction、Go Top-Down、Document Minimally、Aim for Comprehensibility、Javadoc、Markdown、AsciiDoc）。
