---
domain: Drawio
type: concept
status: done
tags: [制图建模, Drawio]
---

# 用例图/Use Case Diagrams

项目刚开始立项、还没写一行代码时，团队或自己脑子里最容易出现的混乱是**范围失控**：一开始只想做一个简单的游戏商店，写着写着突然开始纠结“要不要先写数据库索引”“要不要加好友送礼”“管理员能不能改价格”，结果越想越散，连“这个版本到底要做出哪些功能”都没定下来。

**用例图（Use Case Diagram）** 是需求分析阶段的“功能地图与权限边界”。它**完全不涉及类、函数或实现步骤**，而是站在系统外部，用最通俗的图形回答三个问题：
1. **谁会使用这个系统？（参与者 Actor）**
2. **他们能通过这个系统完成哪些目标？（用例 Use Case）**
3. **哪些功能属于本系统范围，哪些属于外部依赖？（系统边界 System Boundary）**

- **何时使用**：项目立项、梳理版本功能清单、明确不同角色（玩家 / 管理员 / 游客）的权限划分、向非技术成员沟通需求范围。
- **何时不用**：一旦进入具体流程步骤（比如“点击购买后先校验什么、再扣什么”），请切换到 [[Drawio/03 流程图 - Flowchart|流程图（Flowchart）]] 或 [[Drawio/04 泳道图与活动图 - Swimlane and Activity Diagrams|泳道图与活动图（Swimlane and Activity Diagrams）]]——用例图绝不是用来画操作先后顺序的！

## 核心元素速查表/Core Elements Reference

在 Draw.io 桌面端点击 **`+ More Shapes...`**，勾选 **`UML`** 并点击 **`Apply`**（也可以在搜索框输入 `actor`、`use case`、`extend`）。

| 元素中文名 | Draw.io 图形名与所在库 | 视觉外观 | 语义与规则 |
| --- | --- | --- | --- |
| **参与者（Actor）** | `Actor`（`UML` 库） | 简笔火柴人，下方写角色名 | 代表与系统交互的**外部角色或外部系统**（例如 `Player`、`Admin`，甚至外部的 `PaymentGateway` 支付网关）。注意：**参与者永远画在系统边界框的外面**。 |
| **用例（Use Case）** | `Use Case`（`UML` 库） | 水平椭圆，内部写简洁动宾短语 | 代表系统为用户提供的一个**完整、有价值的业务目标**（如 `Browse Items`、`Purchase Item`、`Manage Inventory`）。 |
| **系统边界（System Boundary）** | 带标题栏的矩形框（`General` 矩形或 `UML` `Container`） | 包裹所有内部用例的大矩形，顶部写系统名 | 划清“哪些功能是我们这套程序要开发的（框内）”，以及“谁在外面使用它或配合它（框外）”。 |
| **关联线（Association）** | 实线无箭头（`Straight` + `None`） | 连接参与者与用例的实线 | 表示该参与者可以发起或参与这个用例。通常左侧放主动发起者（主参与者），右侧放被系统调用的外部支撑系统（辅助参与者）。 |
| **包含关系（Include）** | 虚线开放箭头 + `<<include>>` | `基础用例 -----> 被包含用例` | 表示“执行基础用例时，**每次都必须**执行被包含的子用例”（公共必选步骤）。 |
| **扩展关系（Extend）** | 虚线开放箭头 + `<<extend>>` | `扩展用例 -----> 基础用例` | 表示“扩展用例是在特定条件下**可选插入**到基础用例里的额外行为”（不执行它，基础用例也能完整走完）。 |
| **角色泛化（Generalization）** | 实线空心三角箭头 | `子角色 ───▷ 父角色` | 表示某类用户拥有另一类用户的全部权限，并额外拥有自己的特权（例如 `VIP Player` 继承 `Player`）。 |

## 彻底分清 `<<include>>` 与 `<<extend>>`/Mastering Include vs. Extend

这是用例图里**90% 的初学者都会画反箭头**的地方！请记住下面这张对比表和一句口诀：

| 对比维度 | 包含 `<<include>>` | 扩展 `<<extend>>` |
| --- | --- | --- |
| 语义 | **必须包含**（没有它，主用例走不完） | **可选扩展**（没有它，主用例照样正常完成） |
| 典型例子 | `Purchase Item` **必须**包含 `Verify Balance`（校验余额） | `Apply Coupon`（使用优惠券）**可选**扩展 `Purchase Item` |
| **箭头方向** | **主用例 ┈> 公共子用例** | **可选扩展用例 ┈> 主用例**（箭头指向被扩展的主用例！） |
| 为什么箭头相反？ | 主用例依赖公共步骤才能成立，所以主用例指向子用例。 | 主用例压根不知道扩展存在，是扩展主动“挂载”到主用例上，所以扩展指向主用例。 |
| 记忆口诀 | **“主指必”**（主用例指向必选步骤） | **“选指主”**（可选功能指向主用例） |

## Draw.io 手把手绘制步骤/Step-by-Step in Draw.io Desktop

下面我们在 Draw.io 桌面端画一个完整的**游戏内商店系统用例图（In-Game Shop Use Case Diagram）**：

1. **开启 UML 库并画出系统边界框**
   - `File → New...` → `Blank Diagram` → 命名为 `08-usecase-game-shop.drawio`。
   - 从 `General` 拖入一个较大矩形（宽约 `460 px`、高约 `400 px`），居中摆放在画布上；把文字对齐设为顶部居中（`Format Panel → Text → Top`），输入 `In-Game Shop System`。填充色用极浅灰白，按 `Ctrl + Shift + B` 置于底层。
2. **在系统边界外部放置参与者（Actors）**
   - 在大框**左侧**从 `UML` 库拖入两个 `Actor` 火柴人：
     - 上方命名为 `Player`（主参与者：使用商店消费）
     - 下方命名为 `Admin`（主参与者：后台管理商品）
   - 在大框**右侧**拖入一个 `Actor`（或带 `<<system>>` 的矩形框）命名为 `PaymentGateway`（辅助参与者：外部支付渠道）。
3. **在系统边界内部摆放用例椭圆**
   - 在大框内从 `UML` 库拖入多个 `Use Case` 椭圆：
     - 玩家核心用例：`Browse Items`（浏览商品）、`Purchase Item`（购买商品）、`View Purchase History`（查看购买记录）
     - 必选公共子用例：`Verify Balance`（校验余额）
     - 可选扩展用例：`Apply Coupon`（使用优惠券）
     - 管理员用例：`Manage Catalog & Price`（管理商品与价格）
4. **绘制关联线、Include 与 Extend**
   - **参与者关联线**：把 `Player` 分别用**实线无箭头直线**（`Straight` + `Solid` + Line End `None`）连向 `Browse Items`、`Purchase Item`、`View Purchase History`；把 `Admin` 连向 `Manage Catalog & Price`；把 `Purchase Item` 连向右侧的 `PaymentGateway`。
   - **画 `<<include>>`**：从 `Purchase Item` 连向 `Verify Balance`，设为 **`Dashed` + Line End `Open Arrow`**，双击连线输入 `<<include>>`（主指必！）。
   - **画 `<<extend>>`**：从 `Apply Coupon` 连向 `Purchase Item`，设为 **`Dashed` + Line End `Open Arrow`**，双击连线输入 `<<extend>>`（选指主！）。
5. **排版检查与导出**
   - 调整椭圆位置尽量避免连线交叉；确认所有火柴人都在系统边界外、所有椭圆都在边界内。
   - 保存 `.drawio` 并导出 `.drawio.svg`（勾选 `Include a copy of my diagram`）。

## 完整程序设计实例/Complete Programming Example

![[Drawio/examples/08-usecase-game-shop.drawio.svg]]

- **可编辑 Draw.io 原文件**：`Drawio/examples/08-usecase-game-shop.drawio`
- **可预览与编辑的 SVG 文件**：`Drawio/examples/08-usecase-game-shop.drawio.svg`

**读图验收要点**：
- 一眼就能看出整个商店第一期一共只需要做哪些功能点、哪些给玩家用、哪些给管理员用、哪项功能要对接外部支付接口。
- 清楚区分了每次购买必走的 `Verify Balance`（`<<include>>`）与只有玩家填券时才触发的 `Apply Coupon`（`<<extend>>`）。

## 新手常见误区/Common Pitfalls

1. **把用例图画成了流程图（给用例之间乱连先后箭头）**：
   例如画出 `Browse Items → Add to Cart → Purchase Item → View History` 一串箭头。用例图**不表达时间顺序**，每个椭圆都是一个独立的用户目标，连线只表达“谁能用”和“包含/扩展”关系。想画先后步骤请用流程图或活动图。
2. **`<<extend>>` 的箭头画成从主用例指向扩展用例**：
   这是最高频错误。记住口诀：**“主指必（include），选指主（extend）”**——优惠券是可选的，所以箭头从 `Apply Coupon` 指向 `Purchase Item`。
3. **把颗粒度拆得太碎，把按钮点击当成用例**：
   例如画一个椭圆叫 `Click Confirm Button` 或 `Enter Text in Search Box`。用例应该是**对用户有完整业务价值的一件事**（如 `Purchase Item`），而不是单个 UI 控件操作。
4. **把参与者放进系统边界框里，或把系统自己画成一个参与者**：
   系统边界大框本身就代表你的程序，参与者只能是站在系统外部的人或外部系统。
