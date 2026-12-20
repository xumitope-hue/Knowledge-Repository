---
domain: Unity
type: concept
status: done
tags: [Unity, 游戏引擎]
---

# 即时界面/IMGUI

开发游戏原型或做功能调试时，我们常常想在屏幕顶部临时显示一行字（比如“当前状态：准备就绪”“已选格数：4”），或者放一个临时按钮测一下重置关卡。如果为了这一行临时调试文字，专门去建画布（Canvas）、事件系统（EventSystem）、字体资源和排版锚点，显得过于笨重。

**即时界面（Immediate Mode GUI，简称 IMGUI）** 是 Unity 内置的一套纯代码绘制界面的系统：你不需要在层级窗口（Hierarchy）里建任何 UI 游戏对象，只要在脚本里写一个 `OnGUI()` 方法，在里面直接调用 `GUI.Box`、`GUI.Label`、`GUI.Button` 等静态方法，就能立刻在屏幕上画出文字框和按钮。

**什么时候用**：
- **适合**：快速制作原型提示条、实时显示调试数据（坐标、状态机、帧率）、以及编写 Unity 编辑器扩展窗口。
- **不适合**：正式游戏里复杂美观、需要适配各种屏幕分辨率、带动画特效的菜单与 HUD（那些应该使用 UGUI / UI Toolkit）。

**前提与环境**：本页以 **Unity 2021.3** 为参考，使用 `UnityEngine` 内置的 `MonoBehaviour.OnGUI`、`GUI` 和 `Rect`，无需额外安装包，也无需在场景中创建画布（Canvas）。

## 在屏幕上画状态框/OnGUI and GUI.Box

### 屏幕坐标系规则（左上角为原点）/Screen Coordinate System (Top-Left Origin)

IMGUI 使用**像素坐标系**，通过矩形结构 `new Rect(x, y, width, height)` 来描述控件的位置和大小：

- **原点 `(0, 0)` 在游戏视图（Game）的左上角**（注意：这和 `Input.mousePosition` 原点在左下角是相反的！）。
- **`x` 轴向右增大**，`y` 轴**向下增大**。
- `Screen.width` 和 `Screen.height` 分别表示当前游戏视图的像素宽度和高度。

例如想把一个宽 `280`、高 `44` 的状态框放在屏幕顶部正中央、距离上边缘 `8` 像素处，只需把左边距算为 `float left = (Screen.width - 280f) / 2f;`，然后传给 `new Rect(left, 8f, 280f, 44f)`。当 `Screen.width` 为 `800` 时，`left` 就是 `260`，左右各留 `260` 像素，精准居中。

### 常用控件方法与回调触发机制/Common Controls and OnGUI Lifecycle

| 方法 | 参数与返回值 | 作用 |
| --- | --- | --- |
| `GUI.Box(Rect position, string text)` | 传入位置矩形与显示文本，无返回值 | 绘制带半透明深色背景框和居中文字的状态条。 |
| `GUI.Label(Rect position, string text)` | 传入位置矩形与显示文本，无返回值 | 绘制纯文字标签（无背景框）。 |
| `GUI.Button(Rect position, string text)` | 传入位置矩形与按钮文字，返回 `bool` | 绘制可点击按钮；在玩家点击该按钮的那一次事件中返回 `true`。 |

**事件回调 `OnGUI()` 的触发特点**：

- **触发条件**：脚本所在的组件与游戏对象均处于启用/激活状态时，由 Unity 自动调用。
- **调用次数与顺序**：**并不是每帧只调用一次！** 引擎在一帧内会针对不同的界面事件（例如布局计算 `Layout`、画面重绘 `Repaint`、鼠标点击 `MouseDown`、键盘按下 `KeyDown` 等）**多次调用 `OnGUI()`**。
- **分工原则**：`OnGUI()` 只负责**读取状态并把控件画出来**（以及响应 `GUI.Button` 点击）；所有按帧推进的计时器、移动计算、键盘快捷键检测都必须放在 [[Unity/06 脚本生命周期 - MonoBehaviour Lifecycle#更新时机/Frame and Fixed Updates|帧更新（Update）]] 中完成。

### 完整可运行示例：顶部居中状态框与调试按钮/Runnable Example

**挂载与测试步骤**：

1. 在场景中新建空对象（游戏对象 → 创建空对象（GameObject → Create Empty）），命名为 `HudOverlay`。
2. 创建脚本 `StatusHudExample.cs`，粘贴下方代码并挂到 `HudOverlay` 上。
3. 点击 **播放（Play）**，查看游戏视图（Game）顶部居中的状态栏和左上角的加分/重置按钮，也可以按键盘空格键观察状态文字变化。

```csharp
using UnityEngine;

public class StatusHudExample : MonoBehaviour
{
    private int score;
    private string statusText = "Ready (Press Space)";

    private void Update()
    {
        // 按帧处理的键盘输入放在 Update 中
        if (Input.GetKeyDown(KeyCode.Space))
        {
            score += 10;
            statusText = $"Running | Score: {score}";
        }
    }

    private void OnGUI()
    {
        // 1. 顶部水平居中的状态框
        const float boxWidth = 280f;
        const float boxHeight = 44f;
        float left = (Screen.width - boxWidth) / 2f;
        GUI.Box(new Rect(left, 8f, boxWidth, boxHeight), statusText);

        // 2. 左上角调试按钮：点击后重置状态
        if (GUI.Button(new Rect(12f, 12f, 110f, 32f), "Reset Score"))
        {
            score = 0;
            statusText = "Ready (Press Space)";
            Debug.Log("已通过 IMGUI 按钮重置分数。", this);
        }
    }
}
```

**预期画面与日志**：

- 游戏视图顶部正中显示一个半透明黑底框，文字为 `Ready (Press Space)`；无论如何拉伸游戏视图窗口宽度，它都始终保持水平居中。
- 左上角显示一个 `Reset Score` 按钮。每按一次空格键，顶部文字里的分数加 `10`；点击 `Reset Score` 按钮后分数归零，控制台打印重置日志。

## 新手常见误区/Common Pitfalls

- **在 `OnGUI()` 里写计时器或递增数值（如 `count++` 或 `timer += Time.deltaTime`）**：因为 `OnGUI()` 单帧内会因 `Layout`、`Repaint` 和各种输入事件被调用多次，写在里面的数值会莫名其妙翻倍暴涨，甚至移动鼠标都会让计数狂飙。所有帧逻辑必须放回 `Update()`。
- **把 IMGUI 的 `Rect` 坐标和 `Input.mousePosition` 直接混用**：IMGUI 的原点 `(0, 0)` 在屏幕**左上角**、Y 轴**向下**；而 `Input.mousePosition` 的原点 `(0, 0)` 在屏幕**左下角**、Y 轴**向上**。如果必须把鼠标 Y 坐标转成 IMGUI 坐标，需要用 `Screen.height - Input.mousePosition.y` 翻转。
- **把 `GUI.Box` 或 `GUI.Button` 写进了 `Update()` 或 `Start()`**：运行后会立刻报错 `ArgumentException: You can only call GUI functions from inside OnGUI.`。所有 `GUI.*` 和 `GUILayout.*` 绘制函数都**只能在 `OnGUI()` 内部调用**。
- **在游戏视图高分辨率下觉得 IMGUI 字体太小却不知怎么调**：默认 `GUI.skin` 的字号是固定像素值，在 4K 屏幕上会显得很小。可以通过自定义 `GUIStyle` 设置 `fontSize`（例如 `var style = new GUIStyle(GUI.skin.box) { fontSize = 20 };`）再作为第三个参数传给 `GUI.Box`（注意不要在 `OnGUI` 里每帧 `new` 新对象，可缓存为字段）。

资料依据为 Unity 2021.3 的 MonoBehaviour.OnGUI 与 GUI.Box。
