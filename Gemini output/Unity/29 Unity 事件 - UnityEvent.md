# Unity 事件/UnityEvent

学完纯 C# 的 [[Gemini output/CSharp/18 委托与事件 - Delegates and Events|委托与事件（Delegates and Events）]] 后，你已经可以用 `event Action` 在代码里广播消息了。但在做 Unity 关卡和界面时，你很快会遇到一个非常具体的需求：

> 场景里放了一个机关按钮（或者一个 UI 按钮）。第 1 关按下它要打开一扇铁门、第 2 关按下它要同时点亮三盏灯并播放音效、第 3 关按下它要刷出一批敌人。如果每次换机关效果都要新建脚本改代码，既麻烦又难以复用。

**Unity 事件（UnityEvent）** 就是 Unity 在 `UnityEngine.Events` 命名空间里提供的**可序列化事件容器**。它会直接显示在 **检查器（Inspector）** 面板里，让你像“插接线板”一样，直接把场景里的目标对象拖进列表、下拉选中要调用的公开方法，无需改一行代码就能完成连线。你之前在 [[Gemini output/Unity/28 新版输入系统 - Input System|新版输入系统（Input System）]] 的 `PlayerInput`（`Invoke Unity Events` 模式）以及 UI 按钮的 `On Click ()` 里看到的列表，底层全都是 `UnityEvent`。

**何时需要它**：
- 希望在检查器（Inspector）里直观连线回调（如机关开关、拾取道具、UI 按钮点击、过场动画触发器）。
- 希望把“何时触发”的通用脚本和“触发后具体发生什么”的场景配置彻底解耦，方便关卡搭建。

**适用版本与前置条件**：本文基于 **Unity 2021.3**（内置 `UnityEngine.Events`，无需额外扩展包）。阅读前建议先熟悉 [[Gemini output/CSharp/18 委托与事件 - Delegates and Events|委托与事件（Delegates and Events）]]、[[Gemini output/Unity/06 脚本生命周期 - MonoBehaviour Lifecycle|脚本生命周期（MonoBehaviour Lifecycle）]] 与 [[Gemini output/Unity/07 检查器序列化 - Inspector Serialization|检查器序列化（Inspector Serialization）]]。

## 声明无参与带参数的 UnityEvent/Declaring Parameterless and Generic UnityEvents

使用 `UnityEvent` 前，必须在脚本顶部导入命名空间：`using UnityEngine.Events;`。

- **无参数事件**：直接声明 `[SerializeField] private UnityEvent onActivated;` 即可在检查器中显示。
- **带参数事件（最多支持 4 个泛型参数 `UnityEvent<T0, T1, T2, T3>`）**：
  - 在 **Unity 2020.1 及以上（含 Unity 2021.3）**，Unity 已支持直接序列化闭合泛型字段，因此可以直接写 `[SerializeField] private UnityEvent<int> onScoreAdded;`。
  - 在 Unity 2021.3 官方脚本手册与早期工程中，也常看到先写一个带 `[System.Serializable]` 的空子类再声明字段的做法（如 `[System.Serializable] public class IntUnityEvent : UnityEvent<int> { }`），这种写法兼容所有 Unity 版本，且便于给事件起更具语义的类型名。

```csharp
using UnityEngine;
using UnityEngine.Events;

// 兼容所有 Unity 版本的显式子类写法（可选，Unity 2021.3 也可直接写 UnityEvent<int>）
[System.Serializable]
public class IntUnityEvent : UnityEvent<int> { }

public class EventDeclarationDemo : MonoBehaviour
{
    [SerializeField] private UnityEvent onTriggered;
    [SerializeField] private UnityEvent<int> onScoreAdded;
    [SerializeField] private IntUnityEvent onHealthChanged;
}
```

> **提示**：检查器里的默认初始化通常会自动创建对象实例，但如果你在纯代码里用 `AddComponent` 动态挂载脚本，为防字段为 `null`，触发时建议始终写成 `onTriggered?.Invoke();`。

## 在检查器中绑定回调：动态参数与静态参数/Inspector Binding: Dynamic vs Static Parameters

把带 `UnityEvent` 的脚本挂到游戏对象（GameObject）后，检查器里会出现一个事件列表框。点右下角的 `+` 号即可新增一条监听项，这类在检查器里配置、会随场景/预制件保存的监听称为**持久化监听器（Persistent Listener）**。

每一条监听项包含三格：
1. **调用时机下拉框**：默认 `Runtime Only`（仅在运行模式触发），也可改为 `Off`（临时禁用）或 `Editor And Runtime`（编辑和运行时都触发）。
2. **目标对象槽位**：拖入场景中挂有目标脚本的游戏对象（或组件本身）。
3. **方法选择下拉框**：从目标对象的各个组件里选一个 `public` 方法或属性。

### 关键区别：Dynamic 与 Static/Dynamic vs Static Calls

当你的事件**带有参数**（例如 `UnityEvent<int>`）时，点开方法下拉框会看到两个分组：

- **动态参数（Dynamic `int`）**：运行时把 `Invoke(实际值)` 传进来的**实时数值**自动转发给目标方法。绝大多数时候你应该选这一栏！
- **静态参数（Static Parameters）**：忽略 `Invoke` 传来的实时值，改为在检查器框里**手动写死一个固定常量**（比如永远传 `100`）。只有当你明确想忽略事件实参、固定传某个常量时才选这一栏。

> 注意：检查器下拉框**只能列出满足以下条件的方法**：访问级别为 `public`、返回类型为 `void`、且参数数量为 0 个或 1 个受支持的类型（如 `int`、`float`、`string`、`bool` 或 `UnityEngine.Object` 子类，或者与 `Dynamic` 签名完全匹配的参数）。

## 在代码中监听与触发/Listening and Invoking in Code

除了在检查器里拖拽连线，你也可以在 C# 脚本里动态增删监听（称为**运行时监听器 / 非持久化监听器，Non-Persistent Listener**）。核心 API 如下（调用对象为 `UnityEvent` 或 `UnityEvent<T>` 实例）：

| 方法 | 参数 | 返回值 | 说明与边界 |
| --- | --- | --- | --- |
| `Invoke(...)` | 与事件泛型签名一致的实参 | `void` | 依次调用所有已注册的持久化监听器与运行时监听器。无监听者时安全返回，不报错。 |
| `AddListener(UnityAction call)` | 签名匹配的回调方法 | `void` | 添加一个**运行时监听器**（不会显示在检查器中）。 |
| `RemoveListener(UnityAction call)` | 之前传入的同一回调方法 | `void` | 移除指定的运行时监听器。 |
| `RemoveAllListeners()` | 无 | `void` | 清空所有**通过代码 `AddListener` 添加的运行时监听器**；**不会清除检查器里配置的持久化监听器**。 |
| `GetPersistentEventCount()` | 无 | `int` | 返回检查器里配置的持久化监听器数量。 |

### 完整可运行示例：检查器连线与代码监听并存/Runnable Example

下面演示一个“金币拾取器”触发 `UnityEvent` 和 `UnityEvent<int>`，同时由检查器里的面板日志和代码里的 `AddListener` 共同响应。

**操作步骤**：

1. 新建脚本 `CoinTrigger.cs`，粘贴以下代码：

```csharp
using UnityEngine;
using UnityEngine.Events;

public class CoinTrigger : MonoBehaviour
{
    [SerializeField] private int coinValue = 10;
    [SerializeField] private UnityEvent onPickedUp;
    [SerializeField] private UnityEvent<int> onScoreGained;

    // 公开只读属性，允许外部脚本通过代码 AddListener / RemoveListener
    public UnityEvent<int> OnScoreGained => onScoreGained;

    private void Update()
    {
        // 按空格键模拟“玩家拾取到一枚金币”
        if (Input.GetKeyDown(KeyCode.Space))
        {
            Debug.Log("触发拾取事件！", this);
            onPickedUp?.Invoke();
            onScoreGained?.Invoke(coinValue);
        }
    }
}
```

2. 新建第二个脚本 `ScoreFeedback.cs`，粘贴以下代码：

```csharp
using UnityEngine;

public class ScoreFeedback : MonoBehaviour
{
    [SerializeField] private CoinTrigger coinTrigger;

    private void OnEnable()
    {
        if (coinTrigger != null)
        {
            // 通过代码添加运行时监听器
            coinTrigger.OnScoreGained.AddListener(HandleScoreByCode);
        }
    }

    private void OnDisable()
    {
        if (coinTrigger != null)
        {
            // 成对移除运行时监听器，防止对象反复开关导致重复监听
            coinTrigger.OnScoreGained.RemoveListener(HandleScoreByCode);
        }
    }

    // 供检查器绑定的无参公开方法
    public void PlayPickupLog()
    {
        Debug.Log("[检查器-无参] 播放拾取音效与特效", this);
    }

    // 供检查器 Dynamic int 绑定的带参公开方法
    public void ShowScoreInInspector(int addedScore)
    {
        Debug.Log($"[检查器-动态参数] 获得分数：+{addedScore}", this);
    }

    private void HandleScoreByCode(int addedScore)
    {
        Debug.Log($"[代码 AddListener] 统计总分增加：{addedScore}", this);
    }
}
```

3. 在场景中新建空对象 `Coin`，挂载 `CoinTrigger`（`Coin Value` 默认 `10`）。
4. 再新建空对象 `Feedback`，挂载 `ScoreFeedback`，把 `Coin` 拖进 `Feedback` 检查器的 `Coin Trigger` 槽位。
5. 选中 `Coin`，在检查器中配置两个持久化事件：
   - 在 **On Picked Up ()** 下点 `+`，拖入 `Feedback`，下拉选 `ScoreFeedback → PlayPickupLog ()`。
   - 在 **On Score Gained (Int32)** 下点 `+`，拖入 `Feedback`，下拉选 **Dynamic int** 分组下的 `ScoreFeedback → ShowScoreInInspector`。
6. 点击 **播放（Play）**，在游戏视图（Game）中按一次空格键（若项目已切换至新版输入系统且设为仅新版，请将“活动输入处理”设为 `Both` 或参考 [[Gemini output/Unity/28 新版输入系统 - Input System|新版输入系统（Input System）]] 触发）。

**预期日志**（按一次空格输出 4 条日志）：
```text
触发拾取事件！
[检查器-无参] 播放拾取音效与特效
[检查器-动态参数] 获得分数：+10
[代码 AddListener] 统计总分增加：10
```

如果你此时把 `Coin` 检查器里的 `Coin Value` 改成 `50` 再按空格，两条带参日志都会立刻变成 `50`——这正是选对 **Dynamic int** 的效果。

## 在 Unity 中选择 C# event 还是 UnityEvent/C# Event vs UnityEvent in Unity

在 Unity 项目里，纯 C# `event Action` 和 `UnityEvent` 并不是“谁取代谁”，而是各有最适合的场景：

| 对比维度 | C# `event` / `Action` | `UnityEvent` / `UnityEvent<T>` |
| --- | --- | --- |
| 检查器可视化连线 | 不支持（仅纯代码订阅） | **支持**，可拖拽对象和下拉选方法 |
| 运行开销与 GC | 极轻、调用快，适合高频触发 | 首次触发与持久化调用开销略高，适合低频交互事件 |
| 查找引用与重构 | IDE 可一键“查找所有引用”，改方法名自动同步 | 场景/预制件里靠方法名字符串序列化，改方法名容易断连 |
| 跨预制件/跨场景通信 | 灵活，可配合静态类或管理器 | 仅方便连接**同一场景内**已存在的物体 |
| 典型使用场景 | 伤害结算、每帧状态变更、底层系统间通信、C# 纯逻辑层 | UI 按钮、关卡机关、动画事件、教学/原型快速连线 |

### Unity 生命周期内的订阅铁律/Lifecycle Subscription Rules

无论是在 Unity 里使用 C# `event` 还是用代码调用 `UnityEvent.AddListener`，都必须严格配合 [[Gemini output/Unity/06 脚本生命周期 - MonoBehaviour Lifecycle|脚本生命周期（MonoBehaviour Lifecycle）]]：

- **订阅放在 `OnEnable()`，退订放在 `OnDisable()`**（或者在 `Start()` / `Awake()` 订阅并在 `OnDestroy()` 退订）。
- 这样即使某个监听者游戏对象被 `SetActive(false)` 隐藏或被 `Destroy()` 销毁，发布者再次广播时也不会尝试调用一个“已经死掉的物体”而抛出 `MissingReferenceException`。

### 进阶思路：用 ScriptableObject 做事件频道/ScriptableObject Event Channels

当两个**不同预制件**（例如玩家预制件和界面 HUD 预制件）想在检查器里互相连接事件，但它们在编辑阶段还不在同一个场景里时，可以把一个 `event Action` 放进 [[Gemini output/Unity/27 脚本化对象 - ScriptableObject|脚本化对象（ScriptableObject）]] 资产（例如 `VoidEventChannelSO.asset`）里作为“公共广播站”：
- 发布者脚本引用这份资产并调用 `RaiseEvent()`；
- 订阅者脚本也引用同一份资产，在 `OnEnable` / `OnDisable` 里订阅/退订它的 C# 事件。
这样两个预制件彼此完全不需要互相引用，就能干净地跨场景、跨预制件通信。

## 新手常见误区/Common Pitfalls

- **在检查器里选错了 Static 分组，导致参数永远是 `0`**：给 `UnityEvent<int>` 绑方法时，方法下拉列表顶部是 `Dynamic int`，下方是 `Static Parameters`。如果错选了下方静态分组且没填数字，运行时无论 `Invoke(50)` 传多少，回调收到的永远是 `0`。
- **以为 `RemoveAllListeners()` 能清掉检查器里配好的事件**：`RemoveAllListeners()` **只清空代码里 `AddListener` 加的运行时监听**，不会移除检查器里的持久化监听。如果确实要在运行时临时关闭检查器里的第 `i` 条监听，应使用 `SetPersistentListenerState(i, UnityEventCallState.Off)`。
- **方法写成了 `private`，结果在检查器下拉框里死活找不到**：检查器只能显示 `public` 方法；且在 Unity 编辑器里改名或删除已被场景连线的 `public` 方法后，检查器中对应那一行会变成 `<Missing ...>`，运行到它时不会再执行，重构方法名后务必检查场景连线。
- **把 `UnityEvent` 放进 `Update` 里每帧高频触发**：`UnityEvent` 适合“点击按钮、开门、死亡、过关”这类离散低频事件；如果是每帧都要广播的高频通知，优先使用纯 C# `event Action`。
- **销毁订阅者对象前忘了退订 C# `event`**：如果你在 `ScoreUI` 里写了 `player.OnDamaged += UpdateUI;` 却忘了在 `OnDisable` 或 `OnDestroy` 里 `-=`，切换场景或销毁 `ScoreUI` 后，只要 `player` 再次受伤，Unity 就会尝试访问已被销毁的 UI 组件并报 `MissingReferenceException`。
- **用 Lambda 表达式调用 `AddListener` 导致无法 `RemoveListener`**：和 C# 事件一样，`AddListener(() => DoSomething())` 每次都会创建新的匿名委托，事后写 `RemoveListener(() => DoSomething())` 无法移除它；若要移除，应传入具名方法或复用同一个 `UnityAction` 变量。

资料依据为 Unity 2021.3 的 UnityEvents 官方手册与 UnityEvent、UnityEvent<T0> 脚本 API。
