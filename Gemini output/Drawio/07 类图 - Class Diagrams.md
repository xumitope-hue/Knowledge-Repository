# 类图/Class Diagrams

当你的 C# 项目从 1 个脚本长到 10 个脚本——有基类 `Unit`，有子类 `PlayerUnit` 和 `EnemyUnit`，有接口 `IDamageable`，每个单位自带一个血条 `HealthBar`、手里拿着一把 `Weapon`，外头还有 `Squad`（小队）管着一堆单位、`CombatService` 负责算伤害——光靠目录列表根本看不出它们之间“谁继承谁、谁拥有谁、谁只是临时用一下谁”。

**类图（Class Diagram）** 是面向对象程序设计里最核心的静态结构图。它不关心方法里一行行怎么跑，而是把系统里所有的**类（Class）、接口（Interface）、核心字段与方法，以及类与类之间的 6 种静态关系**摊在一张纸上，帮你提前看清代码骨架，防止写出互相纠缠的“循环依赖”。

- **何时使用**：面向对象建模、设计类的继承与组合结构、重构拆解“上帝大类”之前，或阅读开源项目源码时理清类型层级（前置基础见 [[Gemini output/CSharp/10 类与封装 - Classes and Encapsulation|类与封装（Classes and Encapsulation）]]）。
- **何时不用**：如果你关心“某次操作里这几个类按时间先后怎么互相调用”，改用 [[Gemini output/Drawio/06 时序图 - Sequence Diagrams|时序图（Sequence Diagrams）]]；如果你在设计数据库表结构而非内存中的类，改用 [[Gemini output/Drawio/09 实体关系图 - ER Diagrams|实体关系图（ER Diagrams）]]。

## 类框的三栏结构与可见性符号/Class Box Structure and Visibility

在 Draw.io 桌面端点击 **`+ More Shapes...`**，勾选 **`UML`** 并点击 **`Apply`**，拖入 **`Class`**（三栏类框）或 **`Interface`** 图形。一个标准类框自上而下分为三栏：

1. **第一栏：类名与构造型（Class Name & Stereotype）**
   - 普通类：直接粗体居中写类名，如 **`Unit`**。
   - **抽象类（Abstract Class）**：类名用*斜体*，或在上方加 `<<abstract>>`。
   - **接口（Interface）**：上方加构造型 `<<interface>>`，下方写接口名，如 `IDamageable`。
2. **第二栏：字段与属性（Attributes / Fields & Properties）**
   - 标准写法：`可见性 名称 : 类型`（例如 `- hp : int`、`+ Name : string`）。
3. **第三栏：方法（Operations / Methods）**
   - 标准写法：`可见性 方法名(参数名 : 类型) : 返回类型`（例如 `+ TakeDamage(amount : int) : void`）。

### 可见性符号速查表/Visibility Symbols

| 符号 | 对应 C# 关键字 | 含义 |
| --- | --- | --- |
| **`+`** | `public` | 公开，任何外部类都可以访问。 |
| **`-`** | `private` | 私有，只能在当前类内部访问。 |
| **`#`** | `protected` | 受保护，当前类及其子类可以访问。 |
| **`~`** | `internal` | 程序集/包内部可见，同一程序集内可访问。 |

> **静态成员怎么表示？** 在 UML 规范中，静态字段或静态方法（`static`）用**下划线**标示（在 Draw.io 右侧 `Format Panel → Text` 中点击 `U` 按钮即可）。

## 六种核心关系与连线/Six Core Relationships and Connectors

类图里最容易让新手犯迷糊的，就是那 6 种长得很像的连线。按**耦合程度从强到弱**排好队，记住“**箭尾是什么、线是实还是虚、箭头指着谁**”就绝不会画反：

| 关系名称 | 线型与箭头外观 | Draw.io `Style` 设置（从 A 连向 B） | 箭头方向与口诀 | C# 代码里的长相 |
| --- | --- | --- | --- | --- |
| **1. 继承 / 泛化（Generalization）** | **实线 + 空心三角箭头** | Solid + End: `Open Block`（空心三角） | **子类 → 父类**（“A 是一种 B”） | `class PlayerUnit : Unit` |
| **2. 实现（Realization）** | **虚线 + 空心三角箭头** | Dashed + End: `Open Block`（空心三角） | **实现类 → 接口**（“A 实现了契约 B”） | `class Unit : IDamageable` |
| **3. 组合（Composition）** | **实线 + 实心菱形**（整体端） | Solid + Start: `Diamond`（实心菱形）, End: `None` 或 `Open Arrow` | **菱形在“整体”端**，整体销毁时部分一起销毁（**同生共死**） | `Unit` 内部 `new HealthBar()` 且外部不共享 |
| **4. 聚合（Aggregation）** | **实线 + 空心菱形**（整体端） | Solid + Start: `Open Diamond`（空心菱形）, End: `None` 或 `Open Arrow` | **菱形在“整体”端**，整体解散后部分依然独立存在（**好聚好散**） | `Squad` 持有 `List<Unit>`，小队解散队员还在 |
| **5. 关联（Association）** | **实线**（可带开放箭头表导航方向） | Solid + End: `None` 或 `Open Arrow` | **持有者 → 被持有者**（长期记住对方的引用） | `Unit` 有字段 `private Weapon equippedWeapon;` |
| **6. 依赖（Dependency）** | **虚线 + 开放箭头** | Dashed + End: `Open Arrow` | **使用者 → 被临时使用者**（方法参数/局部变量用完即走） | `void ResolveAttack(Unit attacker, Unit target)` |

### 一秒分清最容易混淆的两对关系/Clearing Up the Two Hardest Pairs

1. **继承（实线空心三角） vs 实现（虚线空心三角）**：
   - 继承是“亲生父子关系”，子类直接拿到父类的代码实现 → **实线**；
   - 实现是“签合同干活”，接口只定规矩不给完整实现 → **虚线**；
   - **共同点**：空心三角永远指向**父类或接口**（指向更抽象的那一方），千万别画反！
2. **组合（实心菱形） vs 聚合（空心菱形）**：
   - 记住“**实心 = 拴死在一起，空心 = 随时可拆开**”。
   - 单位（`Unit`）和它专属的血条组件（`HealthBar`）：单位没了，这个血条也不可能单独留着给别人用 → **组合（实心菱形贴在 `Unit` 上）**。
   - 小队（`Squad`）和队员（`Unit`）：小队解散了，队员照样能活在场上或加入别的小队 → **聚合（空心菱形贴在 `Squad` 上）**。
   - **共同点**：菱形永远贴在**“整体（容器）”**那一边，不是贴在“部分”那一边！

### 多重性标注（Multiplicity）/Multiplicity Labels

在关联、聚合、组合连线的两端，常会写上数量关系（双击连线或用文本贴在线端旁）：
- `1`：恰好 1 个
- `0..1`：0 个或 1 个（可为空 `null`）
- `0..*` 或 `*`：0 个或多个
- `1..*`：至少 1 个

## Draw.io 手把手绘制步骤/Step-by-Step in Draw.io Desktop

下面我们在 Draw.io 桌面端画出**回合制角色与武器系统类图（RPG Unit and Weapon Class Diagram）**，把全部 6 种关系放进同一个贴近实战的例子里对比：

1. **开启 UML 图形库**
   - `File → New...` → `Blank Diagram` → 命名为 `07-class-rpg-units.drawio`。
   - 确认左侧面板已打开 **`UML`** 库（通过 `+ More Shapes...` 勾选 `UML` → `Apply`）。
2. **拖入接口与类框并填写三栏内容**
   - 顶部拖入接口框 `<<interface>> IDamageable`（方法栏填 `+ TakeDamage(amount : int) : void`）。
   - 中间拖入抽象基类 `Unit`（字段 `- hp : int`、`- weapon : Weapon`、`- healthBar : HealthBar`；方法 `+ TakeDamage(amount : int) : void`、`+ Equip(w : Weapon) : void`）。
   - `Unit` 下方并排放两个子类框：`PlayerUnit`（`+ MoveTo(cell : Cell) : void`）和 `EnemyUnit`（`+ DecideNextAction() : void`）。
   - `Unit` 左侧放 `Squad`（`- members : List<Unit>`、`+ AddMember(u : Unit) : void`）。
   - `Unit` 右侧放 `HealthBar`（`+ UpdateRatio(ratio : float) : void`）和 `Weapon`（`+ Name : string`、`+ AttackPower : int`）。
   - 右下角放服务类 `CombatService`（`+ ExecuteAttack(attacker : Unit, target : Unit) : void`）。
   - **如何增删类框里的行？** 选中 `UML` 的 `Class` 框中的某一行，按 `Ctrl + D` 即可在类框内复制新增一行；按 `Delete` 删除多余行。
3. **精准设置 6 种关系连线（右侧 `Format Panel → Style`）**
   - 先把全部连线的 Waypoints 设为 `Orthogonal`（直角折线），画面最工整。
   - **实现**：从 `Unit` 顶边连到 `IDamageable` 底边 → 设 `Dashed` + Line End `Open Block`（空心三角指接口）。
   - **继承**：分别从 `PlayerUnit`、`EnemyUnit` 顶边连到 `Unit` 底边 → 设 `Solid` + Line End `Open Block`（空心三角指父类）。
   - **聚合**：从 `Squad` 连到 `Unit` → 设 `Solid` + Line Start `Open Diamond`（空心菱形贴 `Squad`）+ Line End `None`，两端标 `1` 和 `0..*`。
   - **组合**：从 `Unit` 连到 `HealthBar` → 设 `Solid` + Line Start `Diamond`（实心菱形贴 `Unit`）+ Line End `None`，两端标 `1` 和 `1`。
   - **关联**：从 `Unit` 连到 `Weapon` → 设 `Solid` + Line Start `None` + Line End `Open Arrow`，标 `0..1`。
   - **依赖**：从 `CombatService` 连到 `Unit` → 设 `Dashed` + Line Start `None` + Line End `Open Arrow`，线上标 `<<use>>`。
4. **排版检查与导出**
   - 惯例排版：**抽象层/接口放最上面，具体子类放下面**，关联的组件与服务排两侧，阅读时自顶向下自然流畅。
   - 保存 `.drawio` 并通过 `File → Export as → SVG...`（勾选 `Include a copy of my diagram`）导出 `.drawio.svg`。

## 完整程序设计实例与 C# 对照/Complete Example and C# Mapping

![[Gemini output/Drawio/examples/07-class-rpg-units.drawio.svg]]

- **可编辑 Draw.io 原文件**：`Gemini output/Drawio/examples/07-class-rpg-units.drawio`
- **可预览与编辑的 SVG 文件**：`Gemini output/Drawio/examples/07-class-rpg-units.drawio.svg`

下面是与上图一一对应的精简 C# 骨架代码，你可以对照图里的 6 条线逐一验证：

```csharp
interface IDamageable
{
    void TakeDamage(int amount);
}

class HealthBar { public void UpdateRatio(float ratio) { } }
class Weapon { public string Name; public int AttackPower; }

// 实现 IDamageable（虚线空心三角）
abstract class Unit : IDamageable
{
    private int hp = 100;
    private readonly HealthBar healthBar = new HealthBar(); // 组合（实心菱形）
    private Weapon weapon;                                  // 关联（实线开放箭头）

    public void Equip(Weapon w) => weapon = w;
    public virtual void TakeDamage(int amount) { hp -= amount; }
}

// 继承 Unit（实线空心三角）
class PlayerUnit : Unit { public void MoveTo(int x, int y) { } }
class EnemyUnit : Unit { public void DecideNextAction() { } }

// 聚合 Unit（空心菱形：小队解散，Unit 仍独立存在）
class Squad
{
    private readonly System.Collections.Generic.List<Unit> members = new();
    public void AddMember(Unit u) => members.Add(u);
}

// 依赖 Unit（虚线开放箭头：仅作为方法参数临时使用，不存成字段）
class CombatService
{
    public void ExecuteAttack(Unit attacker, Unit target)
    {
        target.TakeDamage(10);
    }
}
```

## 新手常见误区/Common Pitfalls

1. **继承和实现的空心三角箭头画反了**：
   新手常顺着“父类派生出子类”的念头，把箭头从父类指向子类。**这是错的！** UML 规定空心三角箭头必须从**子类指向父类**、从**实现类指向接口**（表示“我依赖并遵循上面的抽象”）。
2. **聚合/组合的菱形贴在了“部分”这一端**：
   菱形代表“容器/整体”，必须紧贴整体类（如 `Squad`、`Unit`），而不是贴在成员类（`Unit`、`HealthBar`）上。
3. **把所有私有辅助方法和临时变量都塞进类框**：
   一个类有 30 个字段和方法，全抄进类图里会把图撑爆。类图只展示**影响设计理解的关键字段、对外公开方法和核心多态方法**即可。
4. **分不清关联和聚合时过度纠结**：
   在实际工程画图里，如果拿不准到底该画“普通关联”还是“空心菱形聚合”，优先画**带方向箭头的普通关联（Association）**就完全够用，语义清晰且不误导；只有当你明确强调“强生命周期绑定（整体死则部分死）”时，再用实心菱形组合（Composition）。
