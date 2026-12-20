---
domain: Unity
type: concept
status: done
tags: [Unity, 游戏引擎]
---

# 脚本生命周期/MonoBehaviour Lifecycle

刚学完 C# 控制台程序的新手打开 Unity 脚本，往往会有两个最大的疑惑：**“为什么这里没有 `static void Main()` 程序入口？”** 以及 **“我从来没写过 `new PlayerController()`，我的脚本是怎么跑起来的？”**

原因在于**控制权反转**：在控制台程序里，你的 `Main()` 是大管家，代码从头走到尾全由你掌控；而在 Unity 游戏引擎里，**Unity 引擎本身才是大管家**。当你把一个脚本挂载到场景中的游戏对象（GameObject）上后，进入运行模式（Play Mode）时，引擎会自动帮你创建这个脚本的实例（所以**不能**也不需要自己 `new`），并在游戏运行的各个关键节点——比如对象刚诞生、对象被启用、每一帧画面刷新、物体被销毁——主动回头调用你脚本里约定好名字的方法。这些由引擎按固定顺序自动触发的方法，就叫做**脚本生命周期（MonoBehaviour Lifecycle）**事件回调（Event Callback）。

**何时需要它**：只要在 Unity 中编写挂在游戏对象上的逻辑脚本，就必须决定“这段代码应该放在哪个生命周期回调里执行”，例如把找组件放进初始化、把读取按键移动放进帧更新、把物理推力放进固定步更新。

**适用版本与前置条件**：本文基于 Unity 2021.3，无需额外扩展包。阅读前建议已了解 [[Unity/03 游戏对象与组件 - GameObjects and Components|游戏对象与组件（GameObjects and Components）]] 和 [[Unity/05 运行模式 - Play Mode|运行模式（Play Mode）]]。

## 脚本组件/Script Components

脚本行为基类（MonoBehaviour）用于编写可挂载到游戏对象（GameObject）上的脚本组件（Script Component）。当你通过项目窗口（Project）右键 → 创建 → C# 脚本（Create → C# Script）新建脚本时，Unity 会自动生成继承自 `MonoBehaviour` 的类模板，例如 `public class LifecycleProbe : MonoBehaviour`。代码顶部的 `using UnityEngine;` 引入了 Unity 的核心命名空间（Namespace）。

事件回调（Event Callback）由 Unity 在满足条件时自动触发，脚本按需要只写自己用到的回调即可，用不到的可以删掉。
- 需要跨多帧等待或延时执行时，见 [[Unity/23 协程 - Coroutines|协程（Coroutines）]]（一种能暂停并在后续帧继续执行的特殊方法）。
- 碰撞与触发等物理回调的归属可查 [[Unity/00 知识目录 - Unity Topic Index#预留主题/Planned Topics|预留主题（Planned Topics）]]。

## 回调速查/Lifecycle Callback Reference

| 要做的事 | 回调 | 触发条件与调用次数（按单个脚本实例计） |
| --- | --- | --- |
| 初始化自身状态、缓存自身组件 | 初始化回调（`Awake`） | 对象在层级中处于活动状态时，脚本实例加载后立刻调用；**整个生命周期仅 1 次**。对象初始未激活时，等它首次激活后才调用。 |
| 每次启用时订阅事件或恢复功能 | 启用回调（`OnEnable`） | 对象处于活动状态**且**该脚本组件被勾选启用时调用；**可重复多次**（每次重新启用都触发）。 |
| 在第一次常规更新前做准备 | 首次启动回调（`Start`） | 实例首次启用后、第一次 `Update` 执行前调用；**整个生命周期最多 1 次**。 |
| 按帧更新普通游戏逻辑（输入、移动） | 帧更新回调（`Update`） | 对象活动且组件启用时，**每渲染一帧调用 1 次**。 |
| 按固定时间步更新物理逻辑 | 固定步更新回调（`FixedUpdate`） | 对象活动且组件启用时，**每个固定物理时间步（默认 0.02 秒）调用 1 次**。 |
| 在帧更新结束后跟随目标（如摄像机） | 帧后更新回调（`LateUpdate`） | 同一帧的所有 `Update` 都执行完之后调用，**每帧 1 次**。 |
| 每次停用时解除订阅或暂停功能 | 停用回调（`OnDisable`） | 原本运行的组件被取消勾选，或其所属游戏对象变为非活动状态，或即将销毁前调用；**可重复多次**。 |
| 在销毁时释放实例持有的资源 | 销毁回调（`OnDestroy`） | 已经激活过的对象或组件被销毁（或切换场景卸载）时调用；**仅 1 次**。 |

**单实例典型执行顺序**：`Awake` → `OnEnable` → `Start` →（循环：`FixedUpdate` / `Update` / `LateUpdate`）→ `OnDisable` → `OnDestroy`。

## 初始化/Initialization

初始化回调（`Awake`）是脚本醒来后收到的第一条通知，最适合做**自身内部的准备工作**，例如用 `GetComponent` 缓存自身其他组件，或者读取在检查器（Inspector）中已经配置好的序列化字段（Serialized Field，即能在检查器里填写并保存的字段）。

- **触发条件与边界**：只要游戏对象（GameObject）处于活动状态，**即使该脚本组件在检查器里处于未勾选（禁用）状态，`Awake` 依然会执行**。
- **与构造函数的区别**：千万不要在 C# 构造函数里做初始化，因为 Unity 还没把检查器里保存的字段值恢复到脚本里，也不允许在构造函数里调用大多数 Unity API。统一用 `Awake` 代替构造函数。
- **先后顺序**：同一个脚本实例总是先 `Awake` 再 `OnEnable`。对于随场景一起加载的活动对象，Unity 会先跑完**所有对象**的 `Awake`（和对应 `OnEnable`），然后再去跑所有对象的 `Start`。不过，**不同对象之间谁的 `Awake` 先跑是不保证的**；因此不要在 `Awake` 里去读取另一个脚本在 `Awake` 里才算出来的结果——跨对象读取更适合放在 `Start` 里，或通过显式初始化方法传入依赖。

### 首次启动回调/Start

首次启动回调（`Start`）在组件**第一次真正启用**后、第一次 `Update` 之前执行，且一生最多只执行一次。最常见的签名是 `private void Start()`。

- **`Awake` vs `Start` 怎么选**：
  - 准备“我自己身上的东西”（缓存自身组件、初始化内部列表）放 `Awake`。
  - 需要“等别人也都初始化好了，再去和别人配合”（读取其他脚本准备好的引用或数据）放 `Start`。
- **禁用时的行为**：如果脚本组件在开始时未勾选，它的 `Awake` 会跑，但 `Start` 不会跑，直到以后你第一次把组件勾选启用时，才会补跑一次 `Start`。已经跑过 `Start` 的实例如果先停用再启用，**不会**再跑第二次 `Start`，只会触发 `OnEnable`。

查看 [[#最小验证示例/Lifecycle Verification Example|生命周期验证示例（Lifecycle Verification Example）]] 可以亲眼验证首次启用与再次启用的区别。

## 启用、停用与销毁/Enabling, Disabling, and Destruction

- **成对使用 `OnEnable` 与 `OnDisable`**：非常适合管理“激活期间才生效”的开关逻辑，例如在 `OnEnable` 里订阅事件或打开特效，在 `OnDisable` 里解除订阅或清理临时状态。
- **两种开关的区别**：组件的启用属性（`enabled`）控制的是检查器里脚本名字左侧的小勾；游戏对象的层级活动属性（`activeInHierarchy`）控制的是对象本身（以及它的父对象）有没有被隐藏停用。只有两者都为 `true` 时，组件才会处于运行状态并执行 `Update`。
- **`OnDisable` vs `OnDestroy`**：
  - 只要对象会被反复开关（例如弹窗界面、对象池复用的子弹），清理逻辑必须写在每次停用都会触发的 `OnDisable` 中。
  - `OnDestroy` 只有在对象真正被彻底销毁（或关闭游戏/切场景）时才会触发一次，且前提是该对象曾经处于活动状态。
  - 在编辑器里调试时，如果修改代码触发了脚本重新编译加载（Script Reload），Unity 也可能会先触发一次 `OnDisable` 再触发一次 `OnEnable`。

## 更新时机/Frame and Fixed Updates

三个名字很像的更新回调各有明确分工：

- **帧更新回调（`Update`）**：每渲染一帧跑一次，适合处理玩家按键输入、计时器和普通非物理移动。因为不同电脑帧率不同（有的每秒 60 帧，有的 144 帧），按每秒速度移动时必须乘以帧间隔时间 `Time.deltaTime`（例如 `transform.position += Vector3.right * speed * Time.deltaTime;`），才能保证在任何电脑上移动速度一致。
- **固定步更新回调（`FixedUpdate`）**：按固定时间间隔（默认每 0.02 秒，即每秒 50 次）运行，与屏幕帧率无关。适合对刚体（Rigidbody / Rigidbody 2D）施力、修改速度等物理运算。一个渲染帧内，`FixedUpdate` 可能执行 0 次、1 次甚至多次。
- **帧后更新回调（`LateUpdate`）**：在每一帧所有对象的 `Update` 全部跑完之后才执行。最经典的用途是**摄像机跟随**：先让主角在 `Update` 里走完这一帧的新位置，摄像机再在 `LateUpdate` 里跟过去，画面就不会出现抖动或慢半拍。

需要调整不同脚本类型之间回调的先后顺序时，见 [[#脚本执行顺序/Script Execution Order|脚本执行顺序（Script Execution Order）]]。

## 最小验证示例/Lifecycle Verification Example

按下面步骤亲手跑一遍，观察控制台（Console）的打印顺序：

1. 在场景中通过游戏对象 → 创建空对象（GameObject → Create Empty）创建一个活动对象，改名为 `Probe`。
2. 在项目窗口（Project）右键 → 创建 → C# 脚本（Create → C# Script），命名为 `LifecycleProbe`（确保文件名为 `LifecycleProbe.cs`）。
3. 双击打开脚本，替换为以下完整代码并保存：

```csharp
using UnityEngine;

public class LifecycleProbe : MonoBehaviour
{
    private void Awake()
    {
        Debug.Log("1. Awake - 实例刚创建并激活");
    }

    private void OnEnable()
    {
        Debug.Log("2. OnEnable - 组件被启用");
    }

    private void Start()
    {
        Debug.Log("3. Start - 首次启动（一生最多一次）");
    }

    private void OnDisable()
    {
        Debug.Log("4. OnDisable - 组件被停用");
    }

    private void OnDestroy()
    {
        Debug.Log("5. OnDestroy - 实例被销毁");
    }
}
```

4. 回到 Unity，选中 `Probe`，点击添加组件（Add Component）挂上 `LifecycleProbe`，保持组件勾选状态。
5. 点击顶部播放按钮（Play）进入运行模式（Play Mode），打开控制台（Console）：
   - **预期日志**：依次输出 `Awake` → `OnEnable` → `Start`。
6. 在运行状态下，取消勾选检查器（Inspector）中 `LifecycleProbe` 左侧的小勾：
   - **预期日志**：控制台新增一条 `OnDisable`。
7. 再次勾选 `LifecycleProbe` 左侧的小勾：
   - **预期日志**：控制台新增一条 `OnEnable`，但**不会**再出现 `Awake` 和 `Start`。
8. 点击播放按钮（Play）退出运行模式：
   - **预期日志**：依次新增 `OnDisable` 和 `OnDestroy`。

## 脚本执行顺序/Script Execution Order

默认情况下，两个不同脚本（例如 `GameManager` 和 `PlayerUI`）谁的 `Awake` 先执行是不确定的。如果确实需要指定全局先后，可以在顶部菜单打开编辑 → 项目设置 → 脚本执行顺序（Edit → Project Settings → Script Execution Order），把某个脚本拖进列表并设置更小的数值（数值越小越先执行）。

不过，相比依赖全局执行顺序表，更清晰的做法是：把自身准备放 `Awake`，把读取他人状态放 `Start`；或者由管理脚本主动调用目标的 `Init(...)` 方法来显式传递依赖。

## 新手常见误区/Common Pitfalls

- **试图用 `new MyScript()` 创建脚本组件**：继承自 `MonoBehaviour` 的类不能用 `new` 实例化（Unity 会报警告且不会触发任何生命周期回调）。必须通过检查器挂载，或在代码里用 `gameObject.AddComponent<MyScript>()` 添加。
- **回调方法名拼错或大小写不对**：Unity 通过精确的方法名查找回调。如果你把 `Start()` 写成 `start()`，或者把 `OnDestroy()` 拼成 `OnDestory()`，**编译器不会报错**，但 Unity 永远不会调用它，排查起来非常隐蔽。
- **在 `Update` 里移动物体忘记乘 `Time.deltaTime`**：不乘 `Time.deltaTime` 会导致高帧率电脑上角色跑得飞快、低帧率电脑上慢如蜗牛。
- **把按键检测（`Input.GetKeyDown`）写进 `FixedUpdate`**：瞬时按键只在渲染帧触发，放到 `FixedUpdate` 里极易出现“按了没反应”或“按一次触发两次”。读取按键统一放 `Update`，物理施力放 `FixedUpdate`。

资料依据为 Unity 2021.3 的脚本行为基类（MonoBehaviour）、事件函数执行顺序（Order of Execution for Event Functions）和各回调的脚本 API。
