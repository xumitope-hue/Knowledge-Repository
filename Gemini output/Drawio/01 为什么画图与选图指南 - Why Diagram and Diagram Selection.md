# 为什么画图与选图指南/Why Diagram and Diagram Selection

很多初学者写程序时习惯直接打开编辑器写代码：一开始几十行还看得明白，等到加了五六个类、十几个状态、七八个判断分支，脑子里就彻底乱成一团——改了这里坏了那里，或者过两周再看自己写的代码，完全想不起来“当时为什么这样调来调去”。

**画软件设计图（Software Diagramming）** 就像盖房子前先画平面图和电路图：
- **写代码前画图**：把脑子里模糊的想法落到纸面或画布上，提前暴露漏掉的边界条件（例如“玩家点到地图外面怎么办”“余额不足怎么退回”），比写完几百行再返工省力得多。
- **读代码或排错时画图**：把分散在不同脚本里的调用链路、状态切换拼成一张图，一眼看出谁调用了谁、在哪里卡住。
- **团队或跨时间沟通**：一张好图胜过一大段纯文字说明，哪怕是几个月后的自己，也能在几分钟内重新看懂当时的设计。

画图最大的门槛往往不是软件不会点，而是**不知道眼前这个问题该画什么图**。本篇先帮你建立“按问题选图”的直觉。

## 静态图与动态图/Static vs. Behavioral Diagrams

程序设计里的常见图表，按关注点可以分成两大阵营：

1. **动态行为图（Behavioral Diagrams）**：回答**“程序运行起来之后，事情怎么一步步发生和变化”**。
   - 关注执行路径、分支与循环 → [[Gemini output/Drawio/03 流程图 - Flowchart|流程图（Flowchart）]]
   - 关注多角色/多模块接力与并行任务 → [[Gemini output/Drawio/04 泳道图与活动图 - Swimlane and Activity Diagrams|泳道图与活动图（Swimlane and Activity Diagrams）]]
   - 关注单个对象随事件切换状态 → [[Gemini output/Drawio/05 状态机图 - State Machine Diagrams|状态机图（State Machine Diagrams）]]
   - 关注多个对象按时间顺序互相调用 → [[Gemini output/Drawio/06 时序图 - Sequence Diagrams|时序图（Sequence Diagrams）]]

2. **静态结构与需求图（Structural and Requirement Diagrams）**：回答**“系统由哪些部分组成、它们之间是什么关系、对外提供什么功能”**。
   - 关注类、接口、字段方法及继承/组合关系 → [[Gemini output/Drawio/07 类图 - Class Diagrams|类图（Class Diagrams）]]
   - 关注用户和外部系统能用这个软件做什么 → [[Gemini output/Drawio/08 用例图 - Use Case Diagrams|用例图（Use Case Diagrams）]]
   - 关注数据表结构、主键外键和数量对应关系 → [[Gemini output/Drawio/09 实体关系图 - ER Diagrams|实体关系图（ER Diagrams）]]
   - 关注整个项目的宏观分层、模块边界与依赖方向 → [[Gemini output/Drawio/10 系统架构与模块图 - Architecture and Component Diagrams|系统架构与模块图（Architecture and Component Diagrams）]]

用一个盖房子的类比来记忆：
- **静态图**相当于“建筑蓝图、房间布局和家具清单”（不涉及人怎么走动）；
- **动态图**相当于“入住后的动线图、开关控制逻辑和应急疏散流程”（强调时间顺序和事件触发）。

## 八种核心程序图横向对比/Comparison of Eight Core Diagrams

| 图种 | 核心回答的问题 | 典型使用时机 | 最容易拿来对比的代码或开发概念 |
| --- | --- | --- | --- |
| [[Gemini output/Drawio/03 流程图 - Flowchart\|流程图（Flowchart）]] | “这段逻辑一步步怎么走？” | 写复杂函数、算法或条件嵌套前 | `if / else`、`switch`、`while`、`for`、函数调用 |
| [[Gemini output/Drawio/04 泳道图与活动图 - Swimlane and Activity Diagrams\|泳道图与活动图（Swimlane & Activity）]] | “每一步归谁做？哪些事同时发生？” | 梳理跨模块业务、玩家输入到渲染的全链路 | UI 层 → 逻辑层 → 数据层协作、异步并行任务 |
| [[Gemini output/Drawio/05 状态机图 - State Machine Diagrams\|状态机图（State Machine）]] | “这个对象有哪些状态？怎么切换？” | 设计角色状态、回合阶段、网络连接、订单状态 | 枚举（`enum`）状态变量、`switch(state)`、状态模式 |
| [[Gemini output/Drawio/06 时序图 - Sequence Diagrams\|时序图（Sequence Diagram）]] | “多个对象按时间先后谁调谁？” | 排查跨脚本调用链、设计登录/网络请求/事件回调 | `A.Do()` 调 `B.Check()` 再调 `C.Save()` 及返回值 |
| [[Gemini output/Drawio/07 类图 - Class Diagrams\|类图（Class Diagram）]] | “有哪些类？它们怎么继承或组合？” | 面向对象建模、重构拆分大类之前 | `class`、`interface`、字段/属性/方法、继承与组合 |
| [[Gemini output/Drawio/08 用例图 - Use Case Diagrams\|用例图（Use Case Diagram）]] | “谁能用这个系统做什么？” | 需求分析初期，确认功能边界与角色权限 | 功能清单、用户故事（User Story）、角色权限表 |
| [[Gemini output/Drawio/09 实体关系图 - ER Diagrams\|ER 图（ER Diagram）]] | “数据分几张表存？表之间怎么关联？” | 设计数据库、玩家存档、道具配置表 | 主键（PK）、外键（FK）、一对多、多对多关联表 |
| [[Gemini output/Drawio/10 系统架构与模块图 - Architecture and Component Diagrams\|系统架构与模块图（Architecture）]] | “整个项目分几层？模块谁依赖谁？” | 项目立项、搭框架、防止模块循环依赖 | 命名空间/程序集划分、MVC/分层架构、外部存储 |

## 选图决策图示例/Diagram Selection Decision Map

当你面对一个新需求却不知道画什么图时，可以顺着下面这张决策图问自己几个问题，直接落到合适的图种。

![[Gemini output/Drawio/examples/01-diagram-selection-map.drawio.svg]]

- **可编辑 Draw.io 原文件**：`Gemini output/Drawio/examples/01-diagram-selection-map.drawio`（双击即可在 Draw.io 桌面端打开查看与修改）
- **可预览与编辑的 SVG 文件**：`Gemini output/Drawio/examples/01-diagram-selection-map.drawio.svg`

### 按开发阶段串起来用/How Diagrams Fit Across Project Phases

在实际开发一个小项目（比如回合制小游戏或工具软件）时，并不需要把 8 种图全都画一遍，而是按阶段挑最管用的画：

1. **立项与理清需求**：先用**用例图**圈出“玩家、管理员各自能干什么”，再用**架构与模块图**定出大块职责，避免一开始把所有逻辑塞进同一个脚本。
2. **设计数据结构与代码骨架**：用 **ER 图**梳理存档/配置数据表结构，用**类图**定下核心类和接口的职责与关系。
3. **细化具体功能和排查难题**：
   - 某个角色或页面有多种切换状态 → 画**状态机图**；
   - 一次点击要串起三四个类互相调用 → 画**时序图**或**泳道图**；
   - 单个算法或判断条件绕来绕去 → 画**流程图**。

## 为什么选择 Draw.io 桌面端/Why Draw.io Desktop

市面上画图工具有很多，本仓库选择 **Draw.io Desktop（diagrams.net 桌面版）** 作为统一实战工具，原因很务实：
- **免费且完全离线可用**：无需注册账号、没有图形数量限制，所有文件保存在本地文件夹里。
- **图形库覆盖完整**：内置 `Flowchart`、`UML`、`Entity Relation`、`Advanced` 等标准图形库，8 种程序图都能在一款软件里完成。
- **文件本质是开放文本（XML）**：原生 `.drawio` 文件可直接纳入版本管理；导出为 `.drawio.svg` 后，既能直接嵌入 Obsidian 显示高清矢量图，又能重新用 Draw.io 桌面端无损打开编辑，不会遇到“导出成图片后源文件丢了没法改”的窘境。

下一步我们进入 [[Gemini output/Drawio/02 Draw.io 桌面端界面与通用操作 - Draw.io Desktop Interface and Basics|Draw.io 桌面端界面与通用操作（Draw.io Desktop Interface and Basics）]]，把软件里最常用的面板、连线与导出流程一次摸熟。

## 新手常见误区/Common Pitfalls

1. **试图把所有信息塞进同一张图里**：
   新手最容易画出一张“大杂烩图”——既想画类之间的继承，又想在旁边画点击流程和数据库字段。结果线缠成蜘蛛网，谁也看不懂。**原则是一张图只回答一个核心问题**，需要多视角时拆成两张小图。
2. **为了画图而画图，追求把所有 UML 细节画满**：
   图是用来帮人思考和沟通的，不是用来交格式作业的。比如画类图时，不必把每个 `getter/setter` 或临时局部变量都列上去，只画最关键的字段、公开方法和依赖方向即可。
3. **把流程图和状态机图混为一谈**：
   - 流程图关心“**执行步骤**”（做完 A 做 B，如果条件满足做 C）；
   - 状态机图关心“**持续状态与触发事件**”（处于待机状态时，收到移动输入就切到移动状态）。
   如果发现图里的方框写的是“空闲中、移动中、冷却中”而不是“计算伤害、打印日志”，通常应该改画状态机图。
4. **代码已经改了三版，图还停留在第一版**：
   设计图不需要精细到每一行代码，保持适度的抽象层级（模块、主流程、核心状态），这样代码小改时图依然有效，维护成本才低。
