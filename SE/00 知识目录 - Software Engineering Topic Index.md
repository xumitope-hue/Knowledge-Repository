---
domain: SE
type: index
status: done
tags: [软件工程]
---

# 软件工程知识目录/Software Engineering Topic Index

本目录参考 **SE-EDU（Software Engineering for Self-Directed Learners, SEforSDL）** 开源软件工程教材体系整理，面向零基础或刚会写小型脚本的初学者，帮助你建立**从需求分析、系统设计、高质量编码，到测试验收、安全防护、团队协作与架构原则**的完整软件工程视野。

所有专题按学习依赖与实际开发先后顺序编排：先认识软件工程的挑战与面向对象建模基础，再沿“需求 → 设计与建模 → 实现与工具 → 质量、安全与测试 → 协作、规划与核心原则”的主线逐步深入。按序号从 `01` 顺着往下读，不会遇到前置知识倒挂。

> **关于代码示例语言**：为与 SE-EDU 教材保持一致并兼顾面向对象特性表达，本库中的代码示例主要使用简洁、自包含的 **Java** 完整示例（可直接运行并附预期输出）；其中的设计思路、重构手法、测试方法与工程原则均与编程语言无关，可直接迁移到 C#、TypeScript、Python 或 C++ 项目中。

## 一、软件工程与面向对象基础/Software Engineering and OOP Foundations

1. [[SE/01 软件工程概述 - Software Engineering Overview|软件工程概述（Software Engineering Overview）]]
2. [[SE/02 面向对象基础与类间关系 - OOP Basics and Associations|面向对象基础与类间关系（OOP Basics and Associations）]]
3. [[SE/03 继承、接口与多态 - Inheritance, Interfaces, and Polymorphism|继承、接口与多态（Inheritance, Interfaces, and Polymorphism）]]

## 二、需求工程/Requirements Engineering

4. [[SE/04 需求工程与需求获取 - Requirements Engineering and Elicitation|需求工程与需求获取（Requirements Engineering and Elicitation）]]
5. [[SE/05 需求规格说明 - Specifying Requirements|需求规格说明（Specifying Requirements）]]

## 三、软件设计与建模/Software Design and Modeling

6. [[SE/06 软件设计与核心基础 - Software Design Fundamentals|软件设计与核心基础（Software Design Fundamentals）]]
7. [[SE/07 UML 静态结构建模 - UML Structural Modeling|UML 静态结构建模（UML Structural Modeling）]]
8. [[SE/08 UML 动态行为建模 - UML Behavioral Modeling|UML 动态行为建模（UML Behavioral Modeling）]]
9. [[SE/09 软件架构与架构风格 - Software Architecture and Architectural Styles|软件架构与架构风格（Software Architecture and Architectural Styles）]]
10. [[SE/10 设计模式 - Design Patterns|设计模式（Design Patterns）]]

## 四、软件实现与工程实践/Implementation and Engineering Practices

11. [[SE/11 代码质量与编码规范 - Code Quality and Coding Standards|代码质量与编码规范（Code Quality and Coding Standards）]]
12. [[SE/12 重构与开发工具 - Refactoring and Developer Tools|重构与开发工具（Refactoring and Developer Tools）]]
13. [[SE/13 错误处理、防御式编程与调试 - Error Handling, Defensive Programming, and Debugging|错误处理、防御式编程与调试（Error Handling, Defensive Programming, and Debugging）]]
14. [[SE/14 文档编写 - Documentation|文档编写（Documentation）]]
15. [[SE/15 集成、构建自动化与代码复用 - Integration, Build Automation, and Reuse|集成、构建自动化与代码复用（Integration, Build Automation, and Reuse）]]

## 五、质量保证、安全与测试/Quality Assurance, Security, and Testing

16. [[SE/16 质量保证与安全软件工程 - Quality Assurance and Secure Software Engineering|质量保证与安全软件工程（Quality Assurance and Secure Software Engineering）]]
17. [[SE/17 软件测试与自动化测试 - Software Testing and Test Automation|软件测试与自动化测试（Software Testing and Test Automation）]]
18. [[SE/18 测试用例设计 - Test Case Design|测试用例设计（Test Case Design）]]

## 六、版本控制、项目管理与核心原则/Revision Control, Project Management, and Principles

19. [[SE/19 版本控制与团队协作 - Revision Control and Teamwork|版本控制与团队协作（Revision Control and Teamwork）]]
20. [[SE/20 项目规划与开发流程模型 - Project Planning and SDLC Process Models|项目规划与开发流程模型（Project Planning and SDLC Process Models）]]
21. [[SE/21 软件工程核心原则 - Software Engineering Principles|软件工程核心原则（Software Engineering Principles）]]

## 按工程问题快速定位/Quick Lookup by Engineering Question

写项目、做课程大作业或排查工程难题时，可按下面的对照表直接跳到对应专题：

| 你现在想解决的问题 | 推荐主页面 | 判断依据 |
| --- | --- | --- |
| 写小脚本很快，项目变大就失控；想知道软件工程到底解决什么问题 | [[SE/01 软件工程概述 - Software Engineering Overview\|软件工程概述（Software Engineering Overview）]] | 建立软件工程宏观认知、复杂度概念与 AI 时代工程职责边界。 |
| 分不清类、对象、封装、抽象，或者搞混聚合、组合、关联、依赖与多重性 | [[SE/02 面向对象基础与类间关系 - OOP Basics and Associations\|面向对象基础与类间关系（OOP Basics and Associations）]] | 关注对象静态建模与类间各种关系的语义边界。 |
| 搞不清继承与接口怎么选、重写与重载的区别，或不懂动态绑定与多态原理 | [[SE/03 继承、接口与多态 - Inheritance, Interfaces, and Polymorphism\|继承、接口与多态（Inheritance, Interfaces, and Polymorphism）]] | 关注类型层级、契约抽象与运行时多态分发机制。 |
| 需求总在变、分不清功能需求与非功能需求，或不知道怎么采访用户挖需求 | [[SE/04 需求工程与需求获取 - Requirements Engineering and Elicitation\|需求工程与需求获取（Requirements Engineering and Elicitation）]] | 关注需求识别、优先级排序、变更管理与 7 种需求获取方法。 |
| 不知道怎么写用户故事、用例（含 MSS 与 Extensions）、术语表或需求文档 | [[SE/05 需求规格说明 - Specifying Requirements\|需求规格说明（Specifying Requirements）]] | 关注把需求准确、无歧义地记录成规格说明的方法。 |
| 改一处坏一片、类越写越臃肿，想理解高内聚、低耦合与抽象设计思维 | [[SE/06 软件设计与核心基础 - Software Design Fundamentals\|软件设计与核心基础（Software Design Fundamentals）]] | 关注衡量软件设计好坏的基础标尺与敏捷/自顶向下设计方法。 |
| 想用 UML 画出领域模型、类图（含关联类/约束/构造型）或对象图 | [[SE/07 UML 静态结构建模 - UML Structural Modeling\|UML 静态结构建模（UML Structural Modeling）]] | 关注静态结构图的规范记法与读图/画图避坑。 |
| 想用 UML 画出活动图（含并行/泳道）、时序图（含激活条/组合片段）或状态机图 | [[SE/08 UML 动态行为建模 - UML Behavioral Modeling\|UML 动态行为建模（UML Behavioral Modeling）]] | 关注系统运行时动态交互、流程与状态变化建模。 |
| 不知道如何划分大型系统的宏观模块，或在分层、事件驱动、单体与微服务间犹豫 | [[SE/09 软件架构与架构风格 - Software Architecture and Architectural Styles\|软件架构与架构风格（Software Architecture and Architectural Styles）]] | 关注高层组件划分、多视图架构图与经典架构风格权衡。 |
| 面对反复出现的设计难题（如全局访问、撤销操作、事件通知、界面与数据分离） | [[SE/10 设计模式 - Design Patterns\|设计模式（Design Patterns）]] | 关注单例、外观、命令、观察者、MVC、抽象-实例等经典模式与反模式。 |
| 代码能跑但很难读、变量乱命名、嵌套太深、注释写得啰嗦或毫无用处 | [[SE/11 代码质量与编码规范 - Code Quality and Coding Standards\|代码质量与编码规范（Code Quality and Coding Standards）]] | 关注命名规范、SLAP、KISS、快乐路径、避免偷工减料与精简注释。 |
| 发现代码坏味道想安全整理结构，或想用好 IDE 导航与自动重构能力 | [[SE/12 重构与开发工具 - Refactoring and Developer Tools\|重构与开发工具（Refactoring and Developer Tools）]] | 关注不改变外部行为的小步重构流程、坏味道识别与 IDE 工具提效。 |
| 分不清异常与断言怎么选、对象关联易被破坏，或定位 Bug 只会盲目加打印 | [[SE/13 错误处理、防御式编程与调试 - Error Handling, Defensive Programming, and Debugging\|错误处理、防御式编程与调试（Error Handling, Defensive Programming, and Debugging）]] | 关注异常/断言/日志边界、契约式设计、防御式编程与科学调试。 |
| 写文档不知道从哪下笔，或写出的说明文档又臭又长、代码一改就过时 | [[SE/14 文档编写 - Documentation\|文档编写（Documentation）]] | 关注自顶向下、精简易懂原则，以及 Markdown/AsciiDoc/Javadoc 实践。 |
| 多模块拼起来就炸、想配自动化构建与 CI/CD，或分不清库、框架、API 与云服务 | [[SE/15 集成、构建自动化与代码复用 - Integration, Build Automation, and Reuse\|集成、构建自动化与代码复用（Integration, Build Automation, and Reuse）]] | 关注增量集成、Stub/Driver、CI/CD 与控制反转等代码复用模式。 |
| 想知道测试之外如何防缺陷、如何做安全设计与审查 AI 生成代码的安全隐患 | [[SE/16 质量保证与安全软件工程 - Quality Assurance and Secure Software Engineering\|质量保证与安全软件工程（Quality Assurance and Secure Software Engineering）]] | 关注验证与确认、代码审查、静态分析、威胁建模与 AI 代码安全验收。 |
| 想系统搞懂单元测试、集成/系统/验收/回归测试、自动化测试、覆盖率与 TDD | [[SE/17 软件测试与自动化测试 - Software Testing and Test Automation\|软件测试与自动化测试（Software Testing and Test Automation）]] | 关注测试分类、JUnit 自动化、依赖注入解耦与测试驱动开发流程。 |
| 测试用例写了一堆却依然漏 Bug，想知道如何用更少用例测到更多边界缺陷 | [[SE/18 测试用例设计 - Test Case Design\|测试用例设计（Test Case Design）]] | 关注等价类划分、边界值分析、多输入防屏蔽启发式与用例测试。 |
| 多人协作代码互相覆盖、不会解 Git 冲突、不懂 Forking 工作流与 Pull Request | [[SE/19 版本控制与团队协作 - Revision Control and Teamwork\|版本控制与团队协作（Revision Control and Teamwork）]] | 关注 Git/GitHub 协作流程、冲突解决与高效团队结构。 |
| 不会拆分项目任务、画甘特图或算关键路径，或在瀑布、迭代、Scrum 与 XP 间选型 | [[SE/20 项目规划与开发流程模型 - Project Planning and SDLC Process Models\|项目规划与开发流程模型（Project Planning and SDLC Process Models）]] | 关注 WBS、里程碑与缓冲、PERT 关键路径及主流 SDLC 开发流程。 |
| 听过 SOLID、DRY、YAGNI、迪米特法则、布鲁克斯法则但不知道怎么落地与权衡 | [[SE/21 软件工程核心原则 - Software Engineering Principles\|软件工程核心原则（Software Engineering Principles）]] | 关注十大核心工程原则的代码对照与实战取舍边界。 |

## 按核心术语与方法反查/Quick Lookup by Concept and Technique

看教材、论文或团队评审意见时遇到常见 SE 术语，可直接通过下表定位所属专题：

| 核心术语或方法 | 主页面 | 简要含义 |
| --- | --- | --- |
| 本质复杂度与偶然复杂度（Essential vs. Accidental Complexity）、《没有银弹》 | [[SE/01 软件工程概述 - Software Engineering Overview\|软件工程概述（Software Engineering Overview）]] | 区分问题本身固有的复杂度与开发工具/方法引入的复杂度。 |
| 封装（Encapsulation）、聚合（Aggregation）vs 组合（Composition）、关联类 | [[SE/02 面向对象基础与类间关系 - OOP Basics and Associations\|面向对象基础与类间关系（OOP Basics and Associations）]] | 隐藏内部实现细节，区分对象间弱拥有与同生共死的强拥有关系。 |
| 可替代性（Substitutability）、动态绑定（Dynamic Binding）、多态（Polymorphism） | [[SE/03 继承、接口与多态 - Inheritance, Interfaces, and Polymorphism\|继承、接口与多态（Inheritance, Interfaces, and Polymorphism）]] | 父类引用指向子类对象并在运行时按实际类型分派方法。 |
| 功能需求（FR）vs 非功能需求（NFR）、绿地/棕地项目、原型法（Prototyping） | [[SE/04 需求工程与需求获取 - Requirements Engineering and Elicitation\|需求工程与需求获取（Requirements Engineering and Elicitation）]] | 区分“做什么”与“做得多好”，尽早识别性能/安全/约束并验证需求。 |
| 用户故事（User Story）、Epic、用例（Use Case）、主成功场景（MSS）与扩展（Extensions） | [[SE/05 需求规格说明 - Specifying Requirements\|需求规格说明（Specifying Requirements）]] | 以用户价值和交互契约形式清晰描述需求规格。 |
| 耦合（Coupling）、内聚（Cohesion）、自顶向下/自底向上与敏捷设计 | [[SE/06 软件设计与核心基础 - Software Design Fundamentals\|软件设计与核心基础（Software Design Fundamentals）]] | 追求模块内部职责紧密（高内聚）与模块之间依赖松散（低耦合）。 |
| 领域模型（OODM）、多重性（Multiplicity）、构造型（Stereotype）、对象图 | [[SE/07 UML 静态结构建模 - UML Structural Modeling\|UML 静态结构建模（UML Structural Modeling）]] | 用标准 UML 静态图表达概念实体、类结构和运行时对象快照。 |
| 活动图（Fork/Join/Swimlane/Rake）、时序图（Activation Bar/`alt`/`opt`/`loop`/`ref`） | [[SE/08 UML 动态行为建模 - UML Behavioral Modeling\|UML 动态行为建模（UML Behavioral Modeling）]] | 用标准 UML 动态图表达流程分支并行、对象消息调用链与状态迁移。 |
| 分层架构（Layered）、事件驱动（Event-Driven）、客户端-服务器、微服务与 C4 视图 | [[SE/09 软件架构与架构风格 - Software Architecture and Architectural Styles\|软件架构与架构风格（Software Architecture and Architectural Styles）]] | 从全局组件边界与通信模式层面规划和表达系统架构。 |
| 单例（Singleton）、外观（Facade）、命令（Command）、观察者（Observer）、MVC、抽象-实例 | [[SE/10 设计模式 - Design Patterns\|设计模式（Design Patterns）]] | 针对高频设计问题沉淀的可复用结构模板与适用边界。 |
| SLAP 单一抽象层次、KISS、快乐路径（Happy Path）、魔法数字（Magic Numbers） | [[SE/11 代码质量与编码规范 - Code Quality and Coding Standards\|代码质量与编码规范（Code Quality and Coding Standards）]] | 提升代码可读性与可维护性的日常编写细则。 |
| 代码坏味道（Code Smells）、技术债（Technical Debt）、小步重构 | [[SE/12 重构与开发工具 - Refactoring and Developer Tools\|重构与开发工具（Refactoring and Developer Tools）]] | 识别结构劣化信号并在测试保护下安全改善内部设计。 |
| 异常（Exceptions）vs 断言（Assertions）、契约式设计（DbC）、TRAFFIC 科学调试 | [[SE/13 错误处理、防御式编程与调试 - Error Handling, Defensive Programming, and Debugging\|错误处理、防御式编程与调试（Error Handling, Defensive Programming, and Debugging）]] | 区分外部异常与内部假设检查，用科学方法定位并根除缺陷。 |
| 自顶向下文档（Top-Down）、Diátaxis 四类文档、Javadoc / Markdown / AsciiDoc | [[SE/14 文档编写 - Documentation\|文档编写（Documentation）]] | 按读者角色与阅读目的编写精简、同步、易懂的技术文档。 |
| 增量集成、Stub 与 Driver、CI/CD、控制反转（IoC）、IaaS/PaaS/SaaS | [[SE/15 集成、构建自动化与代码复用 - Integration, Build Automation, and Reuse\|集成、构建自动化与代码复用（Integration, Build Automation, and Reuse）]] | 降低多模块组装风险，自动化构建验证并理性复用外部生态。 |
| 验证（Verification）vs 确认（Validation）、STRIDE 威胁建模、AI 辅助代码安全验收 | [[SE/16 质量保证与安全软件工程 - Quality Assurance and Secure Software Engineering\|质量保证与安全软件工程（Quality Assurance and Secure Software Engineering）]] | 区分“做对事”与“把事做对”，防范传统安全漏洞与自动化偏差。 |
| 单元测试、回归测试、测试覆盖率（Coverage）、依赖注入（DI）、TDD | [[SE/17 软件测试与自动化测试 - Software Testing and Test Automation\|软件测试与自动化测试（Software Testing and Test Automation）]] | 建立分层自动化测试网，通过解耦提升代码可测性。 |
| 黑盒/白盒/灰盒、等价类划分（EP）、边界值分析（BVA）、防屏蔽多输入启发式 | [[SE/18 测试用例设计 - Test Case Design\|测试用例设计（Test Case Design）]] | 以最少的高价值测试用例系统覆盖正常路径与隐蔽边界缺陷。 |
| 分支与合并冲突、Forking 工作流、Pull Request、无我编程（Egoless Programming） | [[SE/19 版本控制与团队协作 - Revision Control and Teamwork\|版本控制与团队协作（Revision Control and Teamwork）]] | 用规范的 Git 流程与健康的团队文化支撑多人并行开发。 |
| WBS、显性缓冲（Buffers）、甘特图、PERT 关键路径、瀑布/迭代/Scrum/XP/UP | [[SE/20 项目规划与开发流程模型 - Project Planning and SDLC Process Models\|项目规划与开发流程模型（Project Planning and SDLC Process Models）]] | 科学拆解进度风险，按项目特征匹配合适的软件生命周期模型。 |
| SOLID（SRP/OCP/LSP/ISP/DIP）、SoC、DRY、YAGNI、迪米特法则（LoD）、布鲁克斯法则 | [[SE/21 软件工程核心原则 - Software Engineering Principles\|软件工程核心原则（Software Engineering Principles）]] | 指导模块划分、扩展演化与团队协作的高层软件工程准则。 |

## 预留主题/Planned Topics

SE-EDU 教材中的以下补充章节偏重特定编程语言、特定 IDE 或综合习题，暂不作为通用软件工程主线条目，后续如有需要可按对应位置补充独立页面：

| 预留主题 | 归到这里的内容 | 建议放置位置 |
| --- | --- | --- |
| C++ 到 Java 迁移指南（C++ to Java） | Java 编译运行、基本类型、集合框架、异常处理、JavaFX 与 JUnit 语法速览 | 作为语言附录或单列在 `03` 之后。 |
| IntelliJ IDEA 实战技巧（IntelliJ IDEA Guide） | 项目配置、代码导航快捷键、可视化调试与自动重构操作 | 放在 `12` 重构与开发工具之后。 |
| 软件工程综合练习集（Combined Exercises） | 跨需求、UML 建模、设计模式与测试用例设计的综合案例演练 | 放在 `21` 软件工程核心原则之后。 |

## 跨领域联动/Cross-Domain Bridges

- **把 UML 与架构理论画成标准图纸**：[[Drawio/00 知识目录 - Drawio Diagramming Topic Index|Draw.io 制图目录]]（类图见 [[Drawio/07 类图 - Class Diagrams|Drawio 07]]，活动/泳道/状态/时序/用例图见 [[Drawio/04 泳道图与活动图 - Swimlane and Activity Diagrams|Drawio 04]]–[[Drawio/08 用例图 - Use Case Diagrams|08]]，系统架构图见 [[Drawio/10 系统架构与模块图 - Architecture and Component Diagrams|Drawio 10]]）。
- **把 OOP、事件与异常处理迁回 C# / Unity 代码**：[[CSharp/10 类与封装 - Classes and Encapsulation|CSharp 10 类与封装]] · [[CSharp/18 委托与事件 - Delegates and Events|CSharp 18 委托与事件]] · [[CSharp/21 异常处理 - Exception Handling|CSharp 21 异常处理]] · [[Unity/33 游戏测试与构建 - Testing and Building Games|Unity 33 游戏测试与构建]]。
- **返回全库总入口**：[[00 知识库总览 - Knowledge Library Home|知识库总览（Knowledge Library Home）]]

参考资料：SE-EDU（Software Engineering for Self-Directed Learners, SEforSDL 开源软件工程教材）各章节内容、IEEE SWEBOK 软件工程知识体系指南与 OMG UML 2.5.1 规范。
