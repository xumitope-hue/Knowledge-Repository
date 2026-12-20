---
domain: Drawio
type: index
status: done
tags: [制图建模, Drawio]
---

# 程序设计制图知识目录/Draw.io Diagramming Topic Index

本目录面向零基础初学者，以 **Draw.io Desktop（英文界面）** 为实战工具，按“先建立选图直觉与工具基础、再掌握逻辑与动态行为图、最后学习结构数据与系统架构图”的学习顺序编排。每篇专题均包含动机说明、图形与连线语义、Draw.io 手把手操作步骤、完整程序设计实例及新手常见误区，并在 `examples/` 子目录提供可直接用 Draw.io 桌面端打开修改的 `.drawio` 源文件，以及可在 Obsidian 中直接预览且同样可编辑的 `.drawio.svg` 文件。

## 入门与工具基础/Foundations and Tool Basics

1. [[Drawio/01 为什么画图与选图指南 - Why Diagram and Diagram Selection|为什么画图与选图指南（Why Diagram and Diagram Selection）]]
2. [[Drawio/02 Draw.io 桌面端界面与通用操作 - Draw.io Desktop Interface and Basics|Draw.io 桌面端界面与通用操作（Draw.io Desktop Interface and Basics）]]

## 逻辑与动态行为图/Logic and Behavioral Diagrams

3. [[Drawio/03 流程图 - Flowchart|流程图（Flowchart）]]
4. [[Drawio/04 泳道图与活动图 - Swimlane and Activity Diagrams|泳道图与活动图（Swimlane and Activity Diagrams）]]
5. [[Drawio/05 状态机图 - State Machine Diagrams|状态机图（State Machine Diagrams）]]
6. [[Drawio/06 时序图 - Sequence Diagrams|时序图（Sequence Diagrams）]]

## 结构、数据与系统设计图/Structural, Data, and Architecture Diagrams

7. [[Drawio/07 类图 - Class Diagrams|类图（Class Diagrams）]]
8. [[Drawio/08 用例图 - Use Case Diagrams|用例图（Use Case Diagrams）]]
9. [[Drawio/09 实体关系图 - ER Diagrams|实体关系图（ER Diagrams）]]
10. [[Drawio/10 系统架构与模块图 - Architecture and Component Diagrams|系统架构与模块图（Architecture and Component Diagrams）]]

## 按表达需求快速选图/Quick Diagram Lookup by Goal

写代码前或梳理系统时，如果你不确定该画哪一种图，可以按下面的对照表直接定位到主页面：

| 你现在想表达的问题 | 推荐图种与主页面 | 判断依据 |
| --- | --- | --- |
| 不知道该选哪一种图、分不清静态图和动态图 | [[Drawio/01 为什么画图与选图指南 - Why Diagram and Diagram Selection\|为什么画图与选图指南（Why Diagram and Diagram Selection）]] | 先确定自己要讲清“步骤、状态、时序、类关系、需求、数据表还是整体分层”。 |
| 不知道怎么开图形库、调箭头样式、对齐排版、导出到 Obsidian | [[Drawio/02 Draw.io 桌面端界面与通用操作 - Draw.io Desktop Interface and Basics\|Draw.io 桌面端界面与通用操作（Draw.io Desktop Interface and Basics）]] | 问的是 Draw.io 桌面端的通用操作与导出方式。 |
| 理清单个方法、算法里的分支判断（`if`）和循环（`while`/`for`） | [[Drawio/03 流程图 - Flowchart\|流程图（Flowchart）]] | 关注“一步接一步怎么走、条件成立走哪条路”。 |
| 展示多个角色、模块或系统之间如何接力协作，或存在同时发生的并行任务 | [[Drawio/04 泳道图与活动图 - Swimlane and Activity Diagrams\|泳道图与活动图（Swimlane and Activity Diagrams）]] | 既要看步骤顺序，又要看“每一步是谁负责的”或“哪些事同时做”。 |
| 梳理一个对象有哪些状态（如待机、移动、攻击、死亡）以及什么事件触发切换 | [[Drawio/05 状态机图 - State Machine Diagrams\|状态机图（State Machine Diagrams）]] | 关注单个主体随事件变化的状态流转，而不是线性代码步骤。 |
| 追踪一次操作中，多个类、脚本或服务按时间先后“谁调用谁、返回什么” | [[Drawio/06 时序图 - Sequence Diagrams\|时序图（Sequence Diagrams）]] | 关注跨对象调用的精确时间顺序与消息往返。 |
| 设计类与接口的字段、方法，以及继承、实现、组合、聚合、关联、依赖关系 | [[Drawio/07 类图 - Class Diagrams\|类图（Class Diagrams）]] | 关注代码的静态类型结构与对象持有关系。 |
| 在需求阶段说清“系统对外给哪些人用、提供哪些功能” | [[Drawio/08 用例图 - Use Case Diagrams\|用例图（Use Case Diagrams）]] | 站在用户和外部视角划清功能边界，不深入内部代码细节。 |
| 设计数据库表、存档表或配置表的字段、主键外键与表间数量关系 | [[Drawio/09 实体关系图 - ER Diagrams\|实体关系图（ER Diagrams）]] | 关注数据如何拆分存储以及一对一、一对多、多对多关系。 |
| 从宏观俯瞰项目分层、子系统边界、模块依赖方向与数据流向 | [[Drawio/10 系统架构与模块图 - Architecture and Component Diagrams\|系统架构与模块图（Architecture and Component Diagrams）]] | 关注全局模块如何划分与解耦，而非单个类内部细节。 |

## 按常见图形与连线反查/Lookup by Shape and Connector

看别人的设计图时，遇到不认识的形状或箭头，可按这张表反查：

| 图上看到的图形或连线 | 主页面 | 常见含义 |
| --- | --- | --- |
| 圆角矩形/胶囊形、直角矩形、菱形、平行四边形 | [[Drawio/03 流程图 - Flowchart#核心元素速查表/Core Elements Reference\|流程图核心元素（Flowchart Core Elements）]] | 起止点、处理步骤、条件判断、输入/输出。 |
| 垂直/水平泳道分栏、黑色粗横杠（分叉/汇合条） | [[Drawio/04 泳道图与活动图 - Swimlane and Activity Diagrams#核心元素速查表/Core Elements Reference\|泳道与活动图核心元素（Swimlane & Activity Elements）]] | 职责分区、并行开始（Fork）与等待汇合（Join）。 |
| 实心圆点、牛眼圆点（双圈圆）、`事件 [条件] / 动作` 箭头 | [[Drawio/05 状态机图 - State Machine Diagrams#核心元素速查表/Core Elements Reference\|状态机图核心元素（State Machine Elements）]] | 初态、终态、带触发条件的转换规则。 |
| 垂直虚线生命线、细长激活条、实线调用箭头、虚线返回箭头、`alt`/`loop` 框 | [[Drawio/06 时序图 - Sequence Diagrams#核心元素速查表/Core Elements Reference\|时序图核心元素（Sequence Diagram Elements）]] | 对象存活时间、方法执行期、调用与返回、条件/循环片段。 |
| 三栏类框、`+ - # ~`、空心三角箭头、空心/实心菱形连线 | [[Drawio/07 类图 - Class Diagrams#六种核心关系与连线/Six Core Relationships and Connectors\|类图六种关系（Six Class Relationships）]] | 类成员可见性，以及继承、实现、聚合、组合等关系。 |
| 火柴人、椭圆、系统边界大框、`<<include>>`、`<<extend>>` | [[Drawio/08 用例图 - Use Case Diagrams#核心元素速查表/Core Elements Reference\|用例图核心元素（Use Case Elements）]] | 参与者、用户目标用例、必含步骤与可选扩展。 |
| 表格实体框、`PK`/`FK`、鸡爪/乌鸦脚（Crow's Foot）分叉线端 | [[Drawio/09 实体关系图 - ER Diagrams#基数与乌鸦脚连线/Cardinality and Crow's Foot Notation\|ER 图与乌鸦脚基数（ER Cardinality）]] | 数据表、主键外键与一对一/一对多/多对多关系。 |
| 分层虚线框、组件图标、圆柱形数据库、单向依赖箭头 | [[Drawio/10 系统架构与模块图 - Architecture and Component Diagrams#核心元素速查表/Core Elements Reference\|架构图核心元素（Architecture Elements）]] | 逻辑分层、模块边界、数据存储与依赖方向。 |

## 示例文件说明/Example Files Guide

本目录下的 `examples/` 文件夹为 `01` 至 `10` 每篇笔记都配有一组双格式示例图：
- **`.drawio` 文件**：Draw.io 桌面端原生工程文件，在资源管理器中双击即可直接用 Draw.io Desktop 打开编辑。
- **`.drawio.svg` 文件**：内嵌了完整 Draw.io 图表数据的矢量图。既可以直接在 Obsidian 笔记中通过 `![[...]]` 渲染查看，也可以在 Draw.io Desktop 中通过 `文件 → 打开（File → Open...）` 重新打开修改。

## 预留主题/Planned Topics

后续在项目实践中如果遇到更细分的画图需求，可按需在对应位置补充独立专题：

| 已确定的主题 | 归到这里的内容 | 放在 |
| --- | --- | --- |
| 数据流图（Data Flow Diagram, DFD） | 外部实体、加工过程、数据流、数据存储与多级分解 | 泳道图与 ER 图之后。 |
| 行为树图（Behavior Tree Diagram） | 游戏中 AI 常用的选择节点（Selector）、顺序节点（Sequence）、装饰节点（Decorator）与叶节点 | 状态机图之后。 |
| C4 架构模型（C4 Model） | 上下文图（Context）、容器图（Container）、组件图（Component）与代码层（Code）四级缩放画法 | 系统架构与模块图之后。 |

## 跨领域联动/Cross-Domain Bridges

- **UML 建模规范、需求用例与软件架构理论**：[[SE/05 需求规格说明 - Specifying Requirements|SE 05 需求规格说明]] · [[SE/07 UML 静态结构建模 - UML Structural Modeling|SE 07 UML 静态结构建模]] · [[SE/08 UML 动态行为建模 - UML Behavioral Modeling|SE 08 UML 动态行为建模]] · [[SE/09 软件架构与架构风格 - Software Architecture and Architectural Styles|SE 09 软件架构]]
- **游戏脚本类结构与状态机代码实例**：[[CSharp/00 知识目录 - CSharp Topic Index|C# 知识目录]] · [[Unity/00 知识目录 - Unity Topic Index|Unity 知识目录]]
- **返回全库总入口**：[[00 知识库总览 - Knowledge Library Home|知识库总览（Knowledge Library Home）]]

参考资料：diagrams.net（draw.io）桌面端官方用户手册、OMG UML 2.5.1 规范与常见软件工程建模约定。
