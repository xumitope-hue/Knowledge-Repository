---
domain: CSharp
type: misc
status: done
tags: [CSharp, 编程基础, 杂谈]
---

# 标准脚本代码结构/Standard Script Structure

刚开始写游戏脚本时，很多初学者想到哪写到哪：上面声明两个字段，中间插一个 `Update()`，下面又突然补三个 `[SerializeField]` 变量，最后在文件最底端塞一个枚举（`enum`）。脚本只有三四十行时还能勉强看懂，一旦涨到两三百行，想查“这个脚本对外暴露了哪些事件”“哪些参数能在检查器（Inspector）里改”“哪个方法是给外部调用的”，就只能从头翻到尾。

统一的**代码结构（Code Structure）** 就像把工具箱分好格子：**类型定义、配置参数、对外接口、内部状态、生命周期和方法按固定顺序排好**。不管打开项目里的哪一个脚本，你都能在第一眼定位到想找的内容，也能顺手把“对外公开”和“内部隐藏”的边界划清楚。

- **什么时候用**：每次新建 Unity 脚本（`MonoBehaviour`）或重构一个变长的旧脚本时，都可以对照本页的分区顺序来整理成员位置。

## 通用脚本的内部排布顺序/Standard Member Order Inside a Class

一个标准的 Unity 脚本类内部，推荐按 **“公开程度从外到内、从静态与配置到运行时状态、从引擎回调到业务方法”** 的顺序排成以下 8 个区域（当前脚本用不到的区域直接跳过即可）：

| 顺序 | 分区 | 典型成员 | 说明 |
| --- | --- | --- | --- |
| 0 | 嵌套类型定义（Nested Types） | `private enum`、`private struct` | 仅供当前类内部使用的枚举或结构体，先定义类型再声明后续字段。 |
| 1 | 常量与静态成员（Constants & Statics） | `const`、`static readonly`、`public static ... Instance` | 整个类共享的固定常量或单例入口。 |
| 2 | 对外事件（Public Events） | `public event Action OnDied;` | **非持续性 / 瞬时离散通知**，告诉外部“某件事刚刚发生了”。 |
| 3 | 面板配置字段（Inspector Fields） | `[Header(...)]`、`[SerializeField] private` | 暴露给 Unity 检查器（Inspector）调参或拖引用的配置项，不对其他脚本直接开放修改。 |
| 4 | 对外属性（Public Properties） | `public float CurrentHealth { get; private set; }`、`=>` | **持续性状态**或只读配置入口，供其他脚本在运行时随时读取。 |
| 5 | 内部私有字段与内部属性（Private Fields & Properties） | `private Rigidbody2D _rb;`、`private float _timer;` | 外部不需要知道的组件缓存、运行时临时状态以及极少数仅供内部使用的 `private` 属性。 |
| 6 | 引擎生命周期方法（Unity Lifecycle） | `Awake`、`OnEnable`、`Start`、`Update`、`FixedUpdate`、`OnDisable`、`OnDestroy` | 按引擎实际触发顺序排列，方便核对初始化和反注册是否成对。 |
| 7 | 公共方法（Public Methods） | `TakeDamage()`、`EnableUIInput()` | 对外提供的操作指令或查询入口（API）。 |
| 8 | 内部方法与事件回调（Private Methods & Handlers） | `HandleMove()`、`UpdateTimers()` | 响应底层事件的回调，以及拆分出来的内部辅助方法。 |

下面是一个覆盖这些常见分区的通用脚本骨架示例（以角色控制器为例，展示结构组织方式）：

```csharp
using System;
using UnityEngine;

public class PlayerController : MonoBehaviour
{
    // 0. 嵌套类型定义（仅当前类内部需要时）
    private enum MoveState
    {
        Idle,
        Run,
        Airborne
    }

    // 1. 常量与静态成员（const / static / 单例入口）
    private const float MaxFallSpeed = 20f;
    public static PlayerController Instance { get; private set; }

    // 2. 对外事件（非持续性 / 瞬时离散通知）
    public event Action OnDied;
    public event Action<int> OnHealthChanged;

    // 3. 面板配置字段（给 Unity 检查器调参或拖引用）
    [Header("移动参数")]
    [SerializeField] private float _moveSpeed = 5f;
    [SerializeField] private Transform _groundCheck;

    // 4. 对外属性（给其他脚本在运行时读取的状态或配置）
    public int CurrentHealth { get; private set; }       // 外部只读状态
    public bool IsAlive => CurrentHealth > 0;            // 外部只读计算属性
    public float MoveSpeed => _moveSpeed;                // 把面板配置只读暴露给外部
    public bool CanMove { get; set; } = true;            // 外部可读写（确有需要才开 set）

    // 5. 内部私有字段与内部属性（外部不需要知道的缓存与运行时状态）
    private Rigidbody2D _rb;                             // 组件引用缓存
    private MoveState _moveState = MoveState.Idle;       // 内部状态字段
    private float _dashCooldownTimer;                    // 内部计时器
    private bool IsDashCoolingDown => _dashCooldownTimer > 0f; // 内部只读计算属性

    // ---------------------------------------------------------
    // 6. 引擎生命周期方法
    // ---------------------------------------------------------

    private void Awake()
    {
        _rb = GetComponent<Rigidbody2D>();
    }

    private void Update()
    {
        UpdateCooldowns();
    }

    // ---------------------------------------------------------
    // 7. 公共方法（对外 API）
    // ---------------------------------------------------------

    public void TakeDamage(int amount)
    {
        if (!IsAlive || amount <= 0)
        {
            return;
        }

        CurrentHealth = Mathf.Max(0, CurrentHealth - amount);
        OnHealthChanged?.Invoke(CurrentHealth);

        if (!IsAlive)
        {
            OnDied?.Invoke();
        }
    }

    // ---------------------------------------------------------
    // 8. 内部私有方法与事件回调
    // ---------------------------------------------------------

    private void UpdateCooldowns()
    {
        if (_dashCooldownTimer > 0f)
        {
            _dashCooldownTimer = Mathf.Max(0f, _dashCooldownTimer - Time.deltaTime);
        }
    }
}
```

### 几个容易混淆的边界/Common Distinctions

1. **持续性状态 vs 非持续性（离散）动作**：
   - **持续性状态**在任意一帧都有一个“当前值”（例如移动摇杆方向 `MoveInput`、当前血量 `CurrentHealth`、是否存活 `IsAlive`），适合放进 **第 4 区（对外属性）**，外部随时可读。
   - **非持续性 / 离散动作**只发生在某一瞬间（例如“按下跳跃”“角色死亡”“按下暂停”），平时并没有持续值，适合放进 **第 2 区（对外事件 `event`）** 广播出去；如果确实需要在 `Update()` 中按帧主动查询（例如查询输入系统里的“这一帧是否刚按下”），则通常提供 **第 7 区（公共查询方法）**，如 `public bool WasJumpPressedThisFrame()`。
2. **面板配置字段 vs 对外属性**：
   - `[SerializeField] private` 面向 **Unity 编辑器（检查器）**，让策划或开发者在运行前调数值、拖对象引用，同时防止其他脚本在代码里误改。
   - `public ... { get; private set; }` 面向 **其他 C# 脚本**，提供运行时的只读访问入口（Unity 检查器默认不会显示自动属性）。如果某个面板配置项既要能在检查器里调、又要让外部脚本读，可以像上面那样配一行只读表达式属性 `public float MoveSpeed => _moveSpeed;`。
3. **内部私有字段 vs 内部私有属性**：
   - 类自己内部使用的数据，绝大多数情况下直接写 **`private` 字段**（如 `_controls`、`_rb`、`_dashCooldownTimer`）就最简洁。
   - 只有在类内部需要复用一个计算条件（如 `private bool IsDashCoolingDown => _dashCooldownTimer > 0f;`），或连内部赋值都需要夹带范围限制/刷新逻辑时，才写成 `private` 属性，位置放在 **第 5 区** 与私有字段相邻即可。

## 枚举与结构体放在哪里/Where to Place Enums and Structs

在安排位置之前，先把两件事分开：
- **定义类型**（例如 `public enum InputMode { Gameplay, UI }`、`public struct InputSettings { ... }`）：决定了“这种数据长什么样”，按下面三条规则放置。
- **声明该类型的变量或属性**（例如 `public InputMode CurrentMode { get; private set; }`、`private MoveState _moveState;`）：它只是一个普通成员，照常放进上面的 **第 3、4 或 5 区**。

| 使用范围 | 推荐放置位置 | 理由与注意点 |
| --- | --- | --- |
| 多个脚本都会共用 | **单独新建 `.cs` 文件**（如 `InputMode.cs`、`DamageInfo.cs`） | 不与某个具体 `MonoBehaviour` 耦合，外部直接写 `InputMode`，不必写成 `InputManager.InputMode`；项目变大后最容易查找。 |
| 紧跟当前脚本，但外部也需要用到 | **当前文件内、主类上方**（`using` 之后、`public class` 之前） | 同一命名空间下外部同样直接写类型名，小项目不必拆出太多碎文件。Unity 只要求继承 `MonoBehaviour` 的主类名与文件名一致，同文件里附带 `enum` 或 `struct` 完全合法。 |
| 仅当前脚本内部自己用（`private`） | **嵌套在当前类内部最顶部（第 0 区）** | 外部无需知道它的存在，放在类最前面也能让后续字段与方法签名自然引用。 |

下面是“同文件、主类上方”与“类内第 0 区”的写法对照：

```csharp
using System;
using UnityEngine;

// 1. 与当前脚本强相关、且外部也需要使用的类型：放在主类上方
public enum InputMode
{
    Gameplay,
    UI
}

// 加上 [Serializable] 后，才能作为字段显示在 Unity 检查器（Inspector）中
[Serializable]
public struct InputSettings
{
    public float Deadzone;
    public bool InvertY;
}

public class InputConfigExample : MonoBehaviour
{
    // 2. 仅当前脚本内部使用的类型：嵌套在类内部最顶部（第 0 区）
    private enum CalibrationStep
    {
        Idle,
        Sampling,
        Completed
    }

    // 3. 声明这些类型的字段/属性，照常放进对应成员区
    [SerializeField] private InputSettings _settings;
    public InputMode CurrentMode { get; private set; } = InputMode.Gameplay;
    private CalibrationStep _step = CalibrationStep.Idle;
}
```

## 完整实战范例：InputManager/Complete Example: InputManager

下面是一份使用 Unity 新版输入系统（Input System，详见 [[Unity/28 新版输入系统 - Input System|新版输入系统（Input System）]]）的标准 `InputManager.cs` 示例。你可以对照前面的分区顺序观察每一块是如何落位的：
- **第 1 区（单例入口）**：提供全局唯一访问点 `Instance`。
- **第 2 区（对外事件）**：`OnJumpPressed`、`OnAttackPressed`、`OnPausePressed` 负责广播**非持续性的离散按键操作**。
- **第 3 区（对外只读属性）**：`MoveInput`、`LookInput` 负责提供**持续性输入的当前值**（本脚本没有面板配置字段，所以跳过检查器配置区）。
- **第 4 区（内部私有变量）**：`_controls` 持有底层生成的输入配置实例，对外部完全隐藏。
- **生命周期 → 公共控制方法 → 内部回调方法**：`Awake` / `OnEnable` / `OnDisable` 管自身生命周期；`EnableGameplayInput` / `EnableUIInput` 给 `GameManager` 调度；`HandleXxx` 把底层 `InputAction.CallbackContext` 翻译成干净的事件与状态。

> 运行前提：Unity 项目已安装 `Input System` 包，并由名为 `PlayerControls.inputactions` 的输入动作资产生成了对应的 C# 类 `PlayerControls`（包含 `Gameplay` 与 `UI` 两个动作表）。

```csharp
using System;
using UnityEngine;
using UnityEngine.InputSystem;

public class InputManager : MonoBehaviour
{
    // 1. 单例入口（方便全局访问）
    public static InputManager Instance { get; private set; }

    // 2. 对外广播的事件（离散操作，如按下跳跃、攻击、暂停）
    public event Action OnJumpPressed;
    public event Action OnAttackPressed;
    public event Action OnPausePressed;

    // 3. 持续性输入的状态属性（如移动摇杆方向、视角旋转）
    // 外部只读，内部通过 InputSystem 更新
    public Vector2 MoveInput { get; private set; }
    public Vector2 LookInput { get; private set; }

    // 4. 内部私有变量：持有自动生成的 InputAction 资源实例
    private PlayerControls _controls; // 假设你的 .inputactions 文件名叫 PlayerControls

    // ---------------------------------------------------------
    // 生命周期方法
    // ---------------------------------------------------------

    private void Awake()
    {
        // 单例初始化
        if (Instance == null)
        {
            Instance = this;
        }
        else
        {
            Destroy(gameObject);
            return;
        }

        // 实例化输入配置表
        _controls = new PlayerControls();
    }

    private void OnEnable()
    {
        // 启用输入并绑定回调（推荐使用事件回调，避免在 Update 里每帧轮询）
        _controls.Enable();

        // 绑定持续性输入（如 WASD / 左摇杆）
        _controls.Gameplay.Move.performed += HandleMove;
        _controls.Gameplay.Move.canceled += HandleMove; // 松开按键时归零

        // 绑定离散按钮输入（如空格跳跃）
        _controls.Gameplay.Jump.performed += HandleJump;
        _controls.Gameplay.Attack.performed += HandleAttack;
        _controls.UI.Pause.performed += HandlePause;
    }

    private void OnDisable()
    {
        // 禁用时务必取消订阅，防止内存泄漏或报错
        if (_controls != null)
        {
            _controls.Gameplay.Move.performed -= HandleMove;
            _controls.Gameplay.Move.canceled -= HandleMove;
            _controls.Gameplay.Jump.performed -= HandleJump;
            _controls.Gameplay.Attack.performed -= HandleAttack;
            _controls.UI.Pause.performed -= HandlePause;

            _controls.Disable();
        }
    }

    // ---------------------------------------------------------
    // 公共控制方法（供 GameManager 调度不同输入模式）
    // ---------------------------------------------------------

    /// <summary>切换到战斗/游玩输入模式</summary>
    public void EnableGameplayInput()
    {
        _controls.UI.Disable();
        _controls.Gameplay.Enable();
    }

    /// <summary>切换到 UI 菜单输入模式（例如游戏暂停时）</summary>
    public void EnableUIInput()
    {
        _controls.Gameplay.Disable();
        _controls.UI.Enable();
    }

    // ---------------------------------------------------------
    // 内部回调方法（将底层 InputAction.CallbackContext 翻译为干净的数据/事件）
    // ---------------------------------------------------------

    private void HandleMove(InputAction.CallbackContext context)
    {
        MoveInput = context.ReadValue<Vector2>();
    }

    private void HandleJump(InputAction.CallbackContext context)
    {
        OnJumpPressed?.Invoke();
    }

    private void HandleAttack(InputAction.CallbackContext context)
    {
        OnAttackPressed?.Invoke();
    }

    private void HandlePause(InputAction.CallbackContext context)
    {
        OnPausePressed?.Invoke();
    }
}
```

## 新手常见误区/Common Pitfalls

1. **为了让变量显示在检查器里，把所有字段都改成 `public`**：这样虽然能在 Unity 检查器（Inspector）里看到，但任何其他脚本也能直接改写它，出了 Bug 极难排查。正确做法是用 `[SerializeField] private` 暴露给检查器，只在外部脚本确实需要读取时再补一个只读属性（`public float Speed => _speed;`）。
2. **混淆“定义枚举/结构体类型”和“声明变量”**：`enum` 和 `struct` 是**类型定义**，要么独立建文件、要么放在主类上方或类内部最顶部（第 0 区）；不要把它夹在方法之间，更不能写进方法体里（C# 不允许在方法内部声明 `enum` 或 `struct`）。
3. **结构体在 Unity 检查器里显示不出来**：自定义 `struct` 必须加上 `[Serializable]`（位于 `System` 命名空间），且其内部成员需要是可序列化的字段（如 `public float Deadzone;` 或 `[SerializeField] private`），而不能写成自动属性 `{ get; set; }`。
4. **用普通布尔属性表达离散按键，却忘了重置**：如果把“按下跳跃”存成 `public bool JumpPressed` 并在按下时设为 `true`，却忘了在消费后或帧末清零，角色就会连续多帧重复起跳。离散瞬时动作优先用 **第 2 区的 `event Action`** 广播。
5. **在 `OnEnable` 订阅了事件，却忘了在 `OnDisable` 取消订阅**：对象被禁用或销毁后，底层输入系统或事件发布者仍可能尝试调用已失效对象的回调，引发空引用异常或内存泄漏；订阅（`+=`）与取消订阅（`-=`）务必成对编写。

## 相关条目/Related Topics

- [[CSharp/杂谈 01 游戏脚本英文命名 - Game Script Naming|游戏脚本英文命名（Game Script Naming）]]
- [[CSharp/10 类与封装 - Classes and Encapsulation#字段与自动属性/Fields and Auto Properties|字段与自动属性（Fields and Auto Properties）]]
- [[CSharp/18 委托与事件 - Delegates and Events#事件：给委托加上封装保护/Events: Encapsulated Delegates|事件：给委托加上封装保护（Events: Encapsulated Delegates）]]
- [[Unity/06 脚本生命周期 - MonoBehaviour Lifecycle#回调速查/Lifecycle Callback Reference|回调速查（Lifecycle Callback Reference）]]
- [[Unity/07 检查器序列化 - Inspector Serialization#序列化字段与检查器引用/Serialized Fields and Inspector References|序列化字段与检查器引用（Serialized Fields and Inspector References）]]
- [[Unity/28 新版输入系统 - Input System#切换动作表（战斗与界面分离）/Switching Action Maps|切换动作表（Switching Action Maps）]]
