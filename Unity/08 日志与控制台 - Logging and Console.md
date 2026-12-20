---
domain: Unity
type: concept
status: done
tags: [Unity, 游戏引擎]
---

# 日志与控制台/Logging and Console

游戏跑起来之后，画面上动得飞快，代码在后台一秒执行几十次——如果角色没按预期移动，或者某个按钮点了没反应，你不可能靠肉眼猜“代码到底有没有走到这一行、当时的变量值是多少”。

**调试日志（Debug Log）**就像是给程序装上的“黑匣子记录仪”，而**控制台（Console）**窗口就是查看记录的显示器。你可以在代码的关键位置打印一句话或变量值，再配合控制台（Console）的筛选和定位功能，几秒钟就能查清问题出在哪个脚本、哪一行、哪一个场景对象上。

**何时需要它**：排查“为什么方法没触发”、“变量此时等于几”、“哪个对象报了错”以及验证生命周期顺序时，第一反应就是打日志看控制台（Console）。

**适用版本与前置条件**：本文基于 Unity 2021.3，无需额外扩展包。如果界面上看不到控制台（Console），可以通过顶部菜单窗口 → 常规 → 控制台（Window → General → Console，快捷键 `Ctrl+Shift+C`）打开。

## 输出日志/Debug.Log

在脚本中调用静态方法 `Debug.Log` 即可把信息输出到控制台（Console）：

- **调用对象**：静态类 `Debug`（无需创建实例，直接写 `Debug.Log(...)`）。
- **参数 1（`object message`）**：要打印的内容，可以是字符串、数字、向量或任意对象（Unity 会自动调用它的 `ToString()` 转成文本）。
- **参数 2（`Object context`）**：**可选但极其有用的日志上下文**，通常传入 `this`（当前脚本组件）或 `gameObject`。传入后，在控制台（Console）里**单击**这条日志，层级窗口（Hierarchy）里对应的游戏对象就会自动高亮闪一下黄框（Ping），在场景里有几十个同名敌人时能一秒锁定是谁发出的日志。
- **返回值**：无（`void`）。

### 动手验证/Hands-On Verification

1. 在场景中创建两个空对象，分别命名为 `UnitA` 和 `UnitB`。
2. 新建脚本 `LogProbe.cs`，写入以下代码并同时挂载到 `UnitA` 和 `UnitB` 上：

```csharp
using UnityEngine;

public class LogProbe : MonoBehaviour
{
    private void Start()
    {
        Debug.Log("Ready - 当前对象是 " + gameObject.name, this);
        Debug.LogWarning("这是一条测试警告", this);
        Debug.LogError("这是一条测试错误", this);
    }
}
```

3. 点击播放按钮（Play）进入运行模式（Play Mode），查看控制台（Console）。
4. **预期结果**：控制台出现 6 条记录（`UnitA` 和 `UnitB` 各输出普通、警告、错误 3 条）。
5. 单击 `UnitB` 发出的那条 `Ready` 日志，观察层级窗口（Hierarchy）：`UnitB` 会立刻高亮闪烁；**双击**这条日志，会自动在代码编辑器里精准跳转到 `Debug.Log` 所在的那一行代码。

## 日志级别/Log Levels

Unity 把日志分为三个轻重等级，分别用不同图标和颜色区分，方便在控制台（Console）右上角一键筛选：

| 级别与图标 | 方法 | 适用场景 |
| --- | --- | --- |
| 普通消息（白色气泡） | `Debug.Log(message, context)` | 记录常规流程、状态变化、变量数值。 |
| 警告（黄色感叹号） | `Debug.LogWarning(message, context)` | 记录“虽然没崩溃但需要注意”的异常（例如槽位未填、使用了默认值兜底）。 |
| 错误（红色感叹号） | `Debug.LogError(message, context)` | 标明必须立刻修复的严重逻辑错误（例如关键资源缺失、非法参数）。 |

### 控制台常用工具按钮/Useful Console Toolbar Buttons

控制台（Console）窗口顶部有一排实用开关：
- **Clear**：清空当前显示的所有日志。
- **Collapse（折叠）**：把内容完全相同的重复日志合并成一行，并在右侧显示累计次数（排查 `Update` 里疯狂刷屏的日志时非常有用）。
- **Clear on Play**：勾选后，每次点击播放（Play）进入运行模式时自动清空上一轮的旧日志，强烈建议保持开启。
- **Error Pause**：勾选后，一旦运行中出现任何红色错误（Error），编辑器会自动暂停（Pause），方便你第一时间检查出事那一帧的现场。
- **右上角三个数字图标（白 / 黄 / 红）**：点击可以分别显示或隐藏普通日志、警告、错误。

## 新手常见误区/Common Pitfalls

- **明明写了 `Debug.Log`，控制台却什么都看不到**：先检查控制台（Console）右上角的白色气泡图标是不是被不小心点灭了（变暗代表隐藏了普通日志），再检查搜索栏里是不是残留着上次输入的筛选关键词。
- **只看错误第一行，不看下面的堆栈跟踪（Stack Trace）**：点击控制台里的任意一条日志，下方详情区会列出完整的调用路径和精确的文件名、行号（例如 `LogProbe.cs:9`）。养成看详情区或直接双击跳转源码的习惯。
- **在 `Update()` 里长期留着 `Debug.Log`**：每帧打印一次日志会让控制台瞬间刷屏几千条，不仅淹没有用信息，还会明显拖慢编辑器帧率。调试完每帧逻辑后记得及时删掉或注释掉。

资料依据为 Unity 2021.3 的 Console Window 手册与 Debug 脚本 API。
