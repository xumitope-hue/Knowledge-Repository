# 新版输入系统/Input System

如果你用过旧版 [[Gemini output/Unity/21 输入与拖拽 - Input and Dragging|输入与拖拽（Input and Dragging）]] 里的 `Input.GetKeyDown(KeyCode.Space)`，会发现它在做小原型时非常顺手。但只要项目稍微变大，就会遇到一连串麻烦：

- 想同时支持键盘和手柄，就得把 `Input.GetKeyDown(KeyCode.Space)` 改成一大串 `||` 判断，散落在几十个脚本里。
- 想让玩家在设置菜单里自定义改键，或者按暂停键后让角色停止移动、只响应菜单选择，用旧版硬编码写起来非常混乱。
- 想区分“短按攻击”和“长按蓄力”，得自己写计时器状态机。

**新版输入系统（Input System）** 是 Unity 官方推出的现代输入扩展包（`com.unity.inputsystem`）。它的核心思想是把**“玩家想做什么（动作，Action）”**和**“玩家按了什么键（绑定，Binding）”**彻底分开：脚本只关心“玩家触发了 `Jump`（跳跃）动作”或“玩家输入了 `Move`（移动）方向”，至于这个动作是由空格键、手柄 A 键还是触屏按钮触发的，全部交给一份独立配置文件统一管理。

**何时需要它**：
- 项目需要同时支持键鼠、手柄或触屏等多种设备。
- 需要玩家自定义按键、支持本地多人同屏、或者清晰地区分“游玩状态”和“菜单界面状态”的输入。
- 新建的 Unity 项目希望采用官方长期维护的现代输入工作流（旧版 `Input Manager` 已进入维护状态，不再新增特性）。

**适用版本与前置条件**：本文基于 **Unity 2021.3** 与 **Input System 1.x** 扩展包。阅读前建议先熟悉 [[Gemini output/Unity/06 脚本生命周期 - MonoBehaviour Lifecycle|脚本生命周期（MonoBehaviour Lifecycle）]]、[[Gemini output/Unity/07 检查器序列化 - Inspector Serialization|检查器序列化（Inspector Serialization）]]、[[Gemini output/Unity/21 输入与拖拽 - Input and Dragging|输入与拖拽（Input and Dragging）]]，以及用于理解事件回调的 [[Gemini output/CSharp/18 委托与事件 - Delegates and Events|委托与事件（Delegates and Events）]] 与 [[Gemini output/Unity/29 Unity 事件 - UnityEvent|Unity 事件（UnityEvent）]]。

## 与旧输入管理器的区别/Input System vs Legacy Input Manager

| 对比项 | 旧版输入管理器（Input Manager） | 新版输入系统（Input System） |
| --- | --- | --- |
| 是否需要安装包 | 内置，无需安装 | 需在包管理器（Package Manager）安装 `Input System` |
| 命名空间 | `UnityEngine`（`Input` 类） | `UnityEngine.InputSystem` |
| 核心思路 | 在 `Update` 里按物理按键名逐帧轮询 | 先配置“动作（Action）”，再由事件回调或按动作轮询 |
| 多设备与改键 | 较难维护，轴向配置固定 | 原生支持多设备自动切换与运行时改键 |
| 游玩/菜单输入隔离 | 需自己写布尔开关拦截 | 通过切换动作表（Action Map）一键隔离 |
| 适合场景 | 极简 1~2 脚本原型、只用键鼠的旧工程 | 正式项目、多平台/多设备、需要清晰输入架构的游戏 |

## 安装包与切换输入后端/Installing the Package and Switching Input Backend

新版输入系统默认不包含在空白工程里，使用前需完成安装和后端切换：

1. 在顶部菜单点击 **窗口 → 包管理器（Window → Package Manager）**。
2. 将左上角的包来源下拉菜单切换为 **Unity 注册表（Unity Registry）**。
3. 在右上角搜索框输入 `Input System`，选中官方的 **Input System**，点击右下角 **安装（Install）**。
4. 安装完成后，Unity 会弹出提示框询问是否启用新版输入后端并重启编辑器，点击 **是（Yes）** 等待编辑器重启。

### 手动核对活动输入处理设置/Active Input Handling

如果重启后发现旧脚本里的 `UnityEngine.Input` 报错（`InvalidOperationException: You are trying to read Input using the UnityEngine.Input class...`），或者想同时兼容新旧两套输入，可以手动检查设置：

1. 点击顶部菜单 **编辑 → 项目设置（Edit → Project Settings）**。
2. 左侧选中 **播放器（Player）**，展开右侧的 **其他设置（Other Settings）**。
3. 找到 **活动输入处理（Active Input Handling）**，有三个选项：
   - **Input Manager (Old)**：仅启用旧版 `UnityEngine.Input`。
   - **Input System Package (New)**：仅启用新版 `UnityEngine.InputSystem`（纯新项目推荐）。
   - **Both**：两套系统同时生效（适合老项目逐步迁移，或同时运行旧输入教程与新版输入教程）。
4. 修改后点击弹窗的 **应用（Apply）**，编辑器会重启使设置生效。

## 核心概念：动作资产、动作表、动作与绑定/Core Concepts: Asset, Action Map, Action, and Binding

新版输入系统把输入配置组织成四层嵌套结构，就像一本“操作手册”：

1. **输入动作资产（Input Action Asset，`.inputactions` 文件）**：整本操作手册，存放在项目窗口（Project）中，类似于 [[Gemini output/Unity/27 脚本化对象 - ScriptableObject|脚本化对象（ScriptableObject）]] 式的独立数据资产。
2. **动作表（Action Map）**：手册里的“章节”，按游戏状态分组。例如：
   - `Player`（或 `Gameplay`）：角色移动、跳跃、攻击等游玩操作。
   - `UI`：菜单上下选择、确认、取消等界面操作。
   每次只启用当前需要的动作表，打开菜单时关闭 `Player`、开启 `UI`，就不会出现“在菜单里按确认键结果角色在背后跳起来”的尴尬。
3. **动作（Action）**：章节里的具体“意图”，例如 `Move`（移动）、`Jump`（跳跃）。每个动作都有 **动作类型（Action Type）**：
   - **值（Value）**：连续变化的数值输入，如移动方向（`Vector2`）、油门大小（`float`）。多个设备同时输入时，取当前活跃度最高的设备值。
   - **按钮（Button）**：离散的按下/松开信号，如跳跃、交互、开火。
   - **直通（Pass Through）**：不做多设备消歧，任何绑定的设备有变化就直接透传。
4. **绑定（Binding）**：挂在动作下面的具体“物理按键”，如把 `Jump` 绑定到键盘 `Space` 和手柄 `Button South`。一个动作可以挂多个绑定；方向移动常用 **二维向量复合绑定（2D Vector Composite）** 把 `W / S / A / D` 四个独立按键合成一个 `Vector2`（上、下、左、右）。

## 创建并配置输入动作资产/Creating and Configuring an Input Actions Asset

下面我们从零创建一份名为 `PlayerControls` 的输入配置文件，包含 `Move`（WASD 移动）和 `Jump`（空格跳跃）：

1. 在项目窗口（Project）空白处右键，选择 **创建 → 输入动作（Create → Input Actions）**，将新文件命名为 `PlayerControls`。
2. 双击 `PlayerControls.inputactions`，打开 **输入动作编辑器（Input Actions Editor）** 窗口。你会看到三栏：左栏是 **动作表（Action Maps）**，中栏是 **动作（Actions）**，右栏是 **动作属性（Action Properties）**。
3. **新建动作表**：点击左栏 `Action Maps` 右侧的 `+` 号，命名为 `Gameplay`。
4. **新建 `Move` 动作**：
   - 点击中栏 `Actions` 右侧的 `+` 号，命名为 `Move`。
   - 在右栏把 **动作类型（Action Type）** 改为 `Value`，把 **控件类型（Control Type）** 改为 `Vector 2`。
   - 删除 `Move` 下默认自带的空白 `<No Binding>`，点击 `Move` 右侧的 `+` 号，选择 **Add Up\Down\Left\Right Composite**（添加上下左右复合绑定），命名为 `WASD`。
   - 依次选中复合绑定下的 `Up`、`Down`、`Left`、`Right`，在右栏点击 **路径（Path）** 下拉框，点击 **监听（Listen）** 按钮，然后分别在键盘上按下 `W`、`S`、`A`、`D` 并选中对应的键位。
5. **新建 `Jump` 动作**：
   - 点击中栏 `Actions` 右侧的 `+` 号，命名为 `Jump`（动作类型保持默认的 `Button`）。
   - 选中 `Jump` 下的 `<No Binding>`，在右栏点击 **路径（Path） → 监听（Listen）**，按下键盘 **空格键（Space）** 并选择 `Space [Keyboard]`。
6. **务必保存**：点击窗口顶部工具栏的 **保存资产（Save Asset）**（或勾选旁边的 **自动保存（Auto-Save）**）。**未保存的配置不会在运行时生效。**

## 动作的三种事件阶段/Action Callback Phases

当一个动作被触发时，新版输入系统不会像旧版那样靠 `GetKeyDown` / `GetKey` / `GetKeyUp` 三个独立函数去猜状态，而是通过**事件回调（Event Callback）**通知脚本，并传入一个 `InputAction.CallbackContext`（回调上下文）结构体，包含本次输入的阶段与数值。

动作生命周期有三个核心阶段，对应三个 C# 事件：

| 阶段与事件名 | 触发条件 | 触发次数与典型用途 |
| --- | --- | --- |
| **开始（`started`）** | 检测到输入刚开始进入交互（例如按下按键瞬间、摇杆离开死区）。 | 每次交互开始触发 1 次。适合蓄力开始、播放按下音效。 |
| **执行（`performed`）** | 动作满足触发条件并完成确认（普通按钮在按下瞬间即完成；若配置了长按 `Hold` 交互，则按满时长才触发；`Value` 类型在数值每次变化时触发）。 | 按钮通常每次按下触发 1 次；`Value` 类型随数值变化多次触发。**绝大多数逻辑（跳跃、开火、读取新移动方向）写在这里。** |
| **取消（`canceled`）** | 输入中断或按键松开回到静止状态（如松开空格、松开 WASD 方向归零）。 | 每次交互结束触发 1 次。适合松手停止移动、打断蓄力。 |

**普通按钮按一次并松手的顺序**：按下瞬间依次触发 `started` → `performed`；松开瞬间触发 `canceled`。

`InputAction.CallbackContext` 的常用成员：
- `context.ReadValue<T>()`：按动作配置的类型读取输入值，例如 `context.ReadValue<Vector2>()`、`context.ReadValue<float>()`。
- `context.started` / `context.performed` / `context.canceled`：三个布尔属性，用于当多个阶段共用同一个回调方法时区分当前阶段。
- `context.phase`：返回当前的 `InputActionPhase` 枚举值（`Waiting`、`Started`、`Performed`、`Canceled`、`Disabled`）。
- `context.duration`：本次交互从开始到当前经过的秒数。

## 在脚本中读取输入的三种方式/Three Ways to Read Input in Scripts

根据项目规模与个人习惯，新版输入系统有三种主流接入方式。初学者建议从**方式一**建立直观认知，写正式项目时推荐**方式二**。

### 方式一：通过 PlayerInput 组件与 Unity 事件（最易上手）/Method 1: PlayerInput with Unity Events

`PlayerInput` 是官方提供的高层组件，它会自动帮你管理动作表的启用与禁用，还能在检查器（Inspector）里用拖拽连线的方式绑定回调，无需手写订阅与取消订阅代码。

**操作步骤**：

1. 在场景中新建空对象（游戏对象 → 创建空对象（GameObject → Create Empty）），命名为 `Player`。
2. 选中 `Player`，点击 **添加组件（Add Component）**，搜索并添加 **Player Input**。
3. 把刚才创建的 `PlayerControls.inputactions` 拖进 `Player Input` 组件的 **Actions** 槽位；确认 **Default Map** 为 `Gameplay`。
4. 把 **Behavior（行为模式）** 改为 **Invoke Unity Events**（调用 Unity 事件）。展开下方的 **Events → Gameplay**，你会看到 `Move (CallbackContext)` 和 `Jump (CallbackContext)` 两个事件槽。
5. 新建脚本 `PlayerInputEventDemo.cs`，粘贴以下代码并挂到 `Player` 上：

```csharp
using UnityEngine;
using UnityEngine.InputSystem;

public class PlayerInputEventDemo : MonoBehaviour
{
    private Vector2 moveInput;

    // 绑定到 PlayerInput -> Events -> Gameplay -> Move
    public void OnMove(InputAction.CallbackContext context)
    {
        moveInput = context.ReadValue<Vector2>();
        Debug.Log($"当前移动输入：{moveInput}", this);
    }

    // 绑定到 PlayerInput -> Events -> Gameplay -> Jump
    public void OnJump(InputAction.CallbackContext context)
    {
        // 注意：Invoke Unity Events 会对 started、performed、canceled 都调用此方法
        if (context.performed)
        {
            Debug.Log("玩家起跳！（Jump performed）", this);
        }
    }

    private void Update()
    {
        if (moveInput != Vector2.zero)
        {
            // 按输入方向逐帧移动物体（速度 3 单位/秒）
            Vector3 delta = new Vector3(moveInput.x, moveInput.y, 0f) * (3f * Time.deltaTime);
            transform.position += delta;
        }
    }
}
```

6. 回到 `Player` 的检查器，在 `Player Input` 组件的 **Events → Gameplay → Move** 下点 `+`，把 `Player` 自己拖进对象槽，右侧下拉选择 `PlayerInputEventDemo → OnMove`（注意选上方 **Dynamic CallbackContext** 分组下的同名方法，不要选 Static 分组）。
7. 用同样步骤把 `Jump` 绑定到 `PlayerInputEventDemo → OnJump`。
8. 点击 **播放（Play）**，在游戏视图（Game）中按住 `WASD` 并敲击 `Space`，观察控制台（Console）与检视器中 `Player` 的位置变化。

**预期结果**：
- 按下并松开 `Space` 时，控制台只打印 1 条 `玩家起跳！（Jump performed）`（若不加 `if (context.performed)` 判断，按一次空格会打印 3 次：按下 `started`、按下 `performed`、松开 `canceled`）。
- 按住 `D` 键时打印 `当前移动输入：(1.00, 0.00)` 且物体向右移动；松手时自动回调一次 `当前移动输入：(0.00, 0.00)`，物体停止移动。

> **关于 `PlayerInput` 的其他行为模式**：如果把 `Behavior` 保持默认的 **Send Messages**，Unity 会自动按 `On + 动作名`（如 `OnMove(InputValue value)`、`OnJump()`）调用同一物体上的脚本方法，写法更短，但依赖方法名字符串约定，改名容易静默失效；正式项目通常更推荐 **Invoke Unity Events** 或下面的 **生成 C# 包装类**。

### 方式二：生成 C# 包装类（推荐用于中大型项目）/Method 2: Generated C# Wrapper Class

当项目不想在检查器里逐个拖拽事件，也不想手写容易拼错的字符串（如 `FindAction("Jump")`）时，可以让 Unity 根据 `.inputactions` 自动生成一个强类型的 C# 类，享受代码补全和编译期检查。

**操作步骤**：

1. 在项目窗口（Project）单击选中 `PlayerControls.inputactions`。
2. 在检查器（Inspector）中勾选 **Generate C# Class（生成 C# 类）**，保留默认的类名 `PlayerControls`，点击 **应用（Apply）**。Unity 会在同目录下生成一份 `PlayerControls.cs`（不要手动修改该生成文件，以后改动作表时它会自动重新生成）。
3. 新建脚本 `PlayerInputCodeDemo.cs`，粘贴以下代码并挂到场景里的任意空对象上（**不需要**再挂 `PlayerInput` 组件）：

```csharp
using UnityEngine;
using UnityEngine.InputSystem;

public class PlayerInputCodeDemo : MonoBehaviour
{
    private PlayerControls controls;

    private void Awake()
    {
        // 1. 创建自动生成的输入包装类实例
        controls = new PlayerControls();
    }

    private void OnEnable()
    {
        // 2. 订阅回调事件（+= 表示把方法登记到事件通知列表）
        controls.Gameplay.Jump.performed += OnJumpPerformed;

        // 3. 必须启用动作表，否则不会收到任何输入
        controls.Gameplay.Enable();
    }

    private void OnDisable()
    {
        // 4. 取消订阅并禁用，防止对象隐藏或销毁后仍被回调导致报错或内存泄漏
        controls.Gameplay.Jump.performed -= OnJumpPerformed;
        controls.Gameplay.Disable();
    }

    private void Update()
    {
        // 连续值（如移动方向）也可以直接在 Update 里按需读取当前值
        Vector2 move = controls.Gameplay.Move.ReadValue<Vector2>();
        if (move != Vector2.zero)
        {
            transform.position += new Vector3(move.x, move.y, 0f) * (3f * Time.deltaTime);
        }
    }

    private void OnJumpPerformed(InputAction.CallbackContext context)
    {
        Debug.Log("C# 包装类收到跳跃指令！", this);
    }
}
```

4. 点击 **播放（Play）**，在游戏视图中按 `WASD` 和 `Space`。

**预期结果**：按 `Space` 时控制台打印 `C# 包装类收到跳跃指令！`；按住 `WASD` 时物体平滑移动，松手立即停止。`OnEnable` 与 `OnDisable` 成对出现，保证了在禁用物体或切换场景时输入自动断开。

### 方式三：轮询读取与直接读取设备（适合简单原型或逐帧移动）/Method 3: Polling Actions and Direct Device Reads

除了事件回调，新版输入系统也支持在 `Update` 里像旧版那样直接轮询，适合快速调试或逐帧逻辑：

1. **按动作轮询（推荐，仍保留改键与多设备解耦）**：
   - `action.WasPressedThisFrame()`：相当于旧版的 `GetKeyDown`（本帧刚按下）。
   - `action.IsPressed()`：相当于旧版的 `GetKey`（当前正按住）。
   - `action.WasReleasedThisFrame()`：相当于旧版的 `GetKeyUp`（本帧刚松开）。
   - `action.ReadValue<T>()`：读取当前帧的实时输入值（如 `Vector2`）。
2. **直接读取物理设备（仅适合临时调试或极简原型）**：
   使用 `Keyboard.current` 或 `Mouse.current` 读取当前键鼠。**注意必须先判空**（例如在没有键盘的掌机或手机上 `Keyboard.current` 为 `null`）：

```csharp
using UnityEngine;
using UnityEngine.InputSystem;

public class DirectDeviceDemo : MonoBehaviour
{
    private void Update()
    {
        if (Keyboard.current != null && Keyboard.current.spaceKey.wasPressedThisFrame)
        {
            Debug.Log("直接检测到键盘空格键本帧按下", this);
        }

        if (Mouse.current != null && Mouse.current.rightButton.wasPressedThisFrame)
        {
            Vector2 screenPos = Mouse.current.position.ReadValue();
            Debug.Log($"鼠标右键按下，屏幕坐标：{screenPos}", this);
        }
    }
}
```

## 鼠标输入：点击到底接收到什么/Mouse Input: What a Click Actually Receives

初学者第一次把鼠标左键（`Left Button [Mouse]`）绑到动作上时，最常困惑的问题是：**“我点了一下鼠标，回调里收到的到底是什么？为什么拿不到点击的坐标，而且读 `bool` 还会报错？”**

核心结论有两条：

1. **鼠标点击动作只传“按压信号”，不包含坐标**：在新版输入系统里，鼠标左/右/中键本质上都是 **按钮控件（`ButtonControl`）**，底层存储的是一个表示按压程度的 **`float`**（松开为 `0f`，按下为 `1f`），**并不携带光标位置**。
2. **读按压状态用 `ReadValueAsButton()` 或 `ReadValue<float>()`，不要写 `ReadValue<bool>()`**：因为 `ButtonControl` 的底层值类型是 `float`，直接写 `context.ReadValue<bool>()` 或 `context.ReadValue<Vector2>()` 都会在运行时抛出 `InvalidOperationException`。

每次点击鼠标左键并松开，依然遵循三阶段顺序：按下瞬间触发 `started` → `performed`（值变为 `1f`），松开瞬间触发 `canceled`（值变回 `0f`）。

### 鼠标各类控件接收的数据类型/Mouse Controls and Value Types

新版输入系统把鼠标的不同能力拆成了彼此独立的控件，你可以按需绑定到不同动作上：

| 鼠标控件路径（Binding Path） | 控件类型 | 实际接收的值类型 | 含义与常见读取方式 |
| --- | --- | --- | --- |
| `Left Button [Mouse]` / `Right Button [Mouse]` / `Middle Button [Mouse]` | `ButtonControl` | `float`（`0f` 或 `1f`） | 按键按压状态。用 `context.ReadValueAsButton()` 读 `bool`，或 `context.ReadValue<float>()` 读浮点值；**不含坐标**。 |
| `Position [Mouse]` 或 `Position [Pointer]` | `Vector2Control` | `Vector2` | 光标在游戏窗口中的**屏幕像素坐标**（左下角为 `(0, 0)`，右上角为 `(Screen.width, Screen.height)`）。 |
| `Delta [Mouse]` | `DeltaControl` | `Vector2` | 本帧相对上一帧移动了多少像素（适合 3D 镜头旋转、拖拽增量）。 |
| `Scroll [Mouse]` | `Vector2Control` | `Vector2` | 滚轮滚动量（常规上下滚轮看 `.y` 分量，也可单独绑定 `Scroll/Y [Mouse]` 读 `float`）。 |

### 同时获取“点击动作”与“点击位置”/Getting Both Click and Cursor Position

既然“按键”和“位置”是两个独立控件，想在玩家点击时知道“点在了屏幕哪里”，标准做法是**把 `Click` 和 `Point` 拆成两个动作**（Unity 自带的默认 `UI` 动作表正是这么设计的）：

1. 在 `PlayerControls.inputactions` 的 `Gameplay` 动作表中新增两个动作并保存资产：
   - **`Click`**：动作类型 `Button`，绑定 `Left Button [Mouse]`（若希望同时兼容触屏，可改绑 `Press [Pointer]`）。
   - **`Point`**：动作类型 `Value`（或 `Pass Through`），控件类型 `Vector 2`，绑定 `Position [Mouse]`（兼容触屏可绑 `Position [Pointer]`）。
2. 在 `Click` 触发 `performed` 时，去读 `Point` 动作的当前值（或者直接判空读取 `Pointer.current.position.ReadValue()`）：

```csharp
using UnityEngine;
using UnityEngine.InputSystem;

public class MouseClickInputDemo : MonoBehaviour
{
    private PlayerControls controls;

    private void Awake()
    {
        controls = new PlayerControls();
    }

    private void OnEnable()
    {
        controls.Gameplay.Click.performed += OnClickPerformed;
        controls.Gameplay.Click.canceled += OnClickCanceled;
        controls.Gameplay.Enable();
    }

    private void OnDisable()
    {
        controls.Gameplay.Click.performed -= OnClickPerformed;
        controls.Gameplay.Click.canceled -= OnClickCanceled;
        controls.Gameplay.Disable();
    }

    private void OnClickPerformed(InputAction.CallbackContext context)
    {
        // 1. 鼠标点击动作本身收到的值：float (1f) 或用 ReadValueAsButton() 读 bool (true)
        float rawValue = context.ReadValue<float>();
        bool isPressed = context.ReadValueAsButton();

        // 2. 光标屏幕像素坐标需从 Point 动作（或 Pointer.current.position）单独读取
        Vector2 screenPos = controls.Gameplay.Point.ReadValue<Vector2>();
        Debug.Log($"鼠标按下！raw={rawValue}, isPressed={isPressed}, 屏幕坐标={screenPos}", this);

        // 3. 如需得到场景里的世界坐标或地图格子，可再交给主相机投射射线：
        // Ray ray = Camera.main.ScreenPointToRay(screenPos);
    }

    private void OnClickCanceled(InputAction.CallbackContext context)
    {
        Debug.Log($"鼠标松开！raw={context.ReadValue<float>()}, isPressed={context.ReadValueAsButton()}", this);
    }
}
```

**预期日志**（点击游戏视图左键再松开）：
```text
鼠标按下！raw=1, isPressed=True, 屏幕坐标=(640.00, 360.00)
鼠标松开！raw=0, isPressed=False
```

拿到屏幕像素坐标 `screenPos` 后，若要转换成场景里的世界坐标或点击的 3D/2D 平面交点，可继续阅读 [[Gemini output/Unity/22 相机射线与平面拾取 - Camera Rays and Plane Picking|相机射线与平面拾取（Camera Rays and Plane Picking）]]。

## 切换动作表（战斗与界面分离）/Switching Action Maps

当玩家按下 `Esc` 打开暂停菜单时，通常希望冻结角色移动与攻击，只允许操控菜单。如果已经在 `PlayerControls.inputactions` 里分别建了 `Gameplay` 和 `UI` 两个动作表，切换非常简单：

- **使用 C# 包装类时**：先禁用旧表，再启用新表。
  ```csharp
  // 进入暂停菜单：关闭游玩输入，开启界面输入
  controls.Gameplay.Disable();
  controls.UI.Enable();

  // 返回游戏：关闭界面输入，恢复游玩输入
  controls.UI.Disable();
  controls.Gameplay.Enable();
  ```
- **使用 `PlayerInput` 组件时**：直接调用 `playerInput.SwitchCurrentActionMap("UI");` 即可自动切到 `UI` 并禁用之前的动作表。

## 新手常见误区/Common Pitfalls

- **忘了调用 `Enable()`，导致怎么按键都没反应**：新版输入系统的动作表与动作在创建后默认处于**禁用状态**。用 C# 包装类（或 `InputActionReference`）时，必须在 `OnEnable()` 中调用 `.Enable()`；否则不会触发任何回调，`ReadValue<T>()` 也只会返回默认值 `0`。
- **在 `PlayerInput` 的 `Invoke Unity Events` 里忘了判断 `context.performed`**：Unity Event 模式会把 `started`、`performed`、`canceled` 三次事件全部发给同一个方法。如果不写 `if (context.performed)`，玩家按一次跳跃键就会触发三次跳跃逻辑。
- **修改完 `.inputactions` 编辑器忘了点 `Save Asset`**：动作编辑器不会在关闭窗口时自动保存（除非手动勾选了 `Auto-Save`）。改完按键绑定后如果测试没生效，先回去看窗口左上角文件名旁有没有代表未保存的星号 `*`。
- **忘了在 `OnDisable()` 里取消订阅（`-=`）与禁用（`Disable()`）**：如果只在 `OnEnable()` 订阅了 `+=` 却没在 `OnDisable()` 里取消，反复开关物体会导致同一个回调被重复绑定多次（按一次键触发 2 次、3 次），销毁物体后还会引发空引用报错。
- **只切成了 `Input System Package (New)`，却忘了项目里还有旧版 `Input` 脚本或旧版 UI 事件系统**：如果场景里有 Canvas 的 `EventSystem` 组件，切换到新版输入系统后，旧的 `Standalone Input Module` 会无法点击按钮。此时只需选中 `EventSystem`，点击检查器里黄色提示框上的 **Replace with InputSystemUIInputModule** 按钮一键替换即可。
- **在鼠标点击回调里写 `context.ReadValue<bool>()` 或 `context.ReadValue<Vector2>()`**：鼠标按键是 `ButtonControl`，底层值类型是 `float`，既不是 `bool` 也不包含鼠标坐标，强行读取会抛出 `InvalidOperationException`。判断按下应使用 `context.ReadValueAsButton()` 或检查 `context.performed`，读取坐标应另读 `Point` 动作或 `Pointer.current.position.ReadValue()`。
- **直接访问 `Keyboard.current` / `Mouse.current` 不判空**：在没有外接键鼠的设备上它们会是 `null`，直接访问属性会抛出 `NullReferenceException`。使用设备直读时务必先判断 `Keyboard.current != null`。

资料依据为 Unity 2021.3 对应的 Input System 扩展包官方手册与脚本 API。
