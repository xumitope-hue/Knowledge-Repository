---
domain: Unity
type: concept
status: done
tags: [Unity, 游戏引擎]
---

# 协程/Coroutines

写脚本时，我们经常想表达“按顺序做几件事，但中间需要等一会儿”的流程：比如“先播受击闪烁，等 0.5 秒后恢复颜色”“先移动到 A 点，到了之后再等 1 秒移动到 B 点”“每帧向前走一点，直到抵达终点”。

如果把这些逻辑硬塞进 `Update()`，你得定义一堆计时器变量（`timer`）和阶段编号（`step = 0, 1, 2...`），代码很快就会变成一团乱麻；而如果在方法里用 `while` 死循环去等，整款游戏画面会直接卡死（因为 Unity 主线程被堵住了）。

**协程（Coroutine）** 就是 Unity 提供的“可暂停、稍后再从断点继续执行”的特殊方法。它能让你像写普通顺序代码一样写出跨帧流程，每次遇到 `yield return` 时把控制权交还给 Unity 去渲染画面，等满足条件（例如下一帧或过了 1 秒）后再接着往下跑。

**什么时候用**：需要延迟执行（倒计时、技能冷却表现）、分帧/逐帧推进一段有明确起止的动画或移动流程、按步骤串联多个异步动作时，使用协程最直观。

**前提与环境**：本页以 **Unity 2021.3** 为参考。协程依赖 `MonoBehaviour` 组件运行，且使用 `IEnumerator` 接口时需要在脚本顶部引入 `using System.Collections;`。

## 启动协程/StartCoroutine

编写并启动一个协程分为两步：

1. **定义协程方法**：返回类型必须是 `IEnumerator`（属于 `System.Collections` 命名空间），方法体内部至少包含一处 `yield return` 语句（C# 语言层面的暂停原理见 [[CSharp/16 迭代器 - Iterators#暂停后继续/Yield Return|迭代器（Iterators）]]）。
2. **通过 `StartCoroutine` 启动**：
   - **调用对象**：处于激活状态的 `MonoBehaviour` 脚本实例（通常在自身脚本内直接调用 `StartCoroutine(...)`）。
   - **参数**：传入协程方法调用返回的枚举器，例如 `StartCoroutine(Show())`。
   - **返回值**：返回一个 `Coroutine` 类型的句柄对象，可用于之后精准停止这个协程。

**关键执行顺序**：调用 `StartCoroutine(Show())` 时，Unity 会**立刻同步执行** `Show()` 里的代码，直到遇到第一处 `yield return` 才暂停并把控制权交回给调用者。

### 常用暂停指令/Common Yield Instructions

| 写法 | 暂停多久后继续 |
| --- | --- |
| `yield return null;` | 暂停到**下一帧的 `Update` 之后**继续执行（最常用于逐帧循环）。 |
| `yield return new WaitForSeconds(1.5f);` | 暂停 `1.5` 秒（受 `Time.timeScale` 游戏倍速影响）后继续。 |
| `yield return new WaitForSecondsRealtime(1.5f);` | 按真实时间暂停 `1.5` 秒（即使游戏暂停 `Time.timeScale = 0` 也会继续计时）。 |
| `yield return new WaitUntil(() => isReady);` | 每帧检查条件，直到 `isReady` 变为 `true` 后继续。 |
| `yield return StartCoroutine(OtherRoutine());` | 等待另一个子协程完全执行完毕后，再继续往下走。 |
| `yield break;` | 立即提前结束当前协程（类似普通方法里的 `return;`）。 |

### 完整可运行示例：观察暂停与恢复顺序/Runnable Example

把下面的脚本保存成 `FrameLog.cs`，挂到场景中一个**已激活**的游戏对象（GameObject）上，点击 **播放（Play）** 查看控制台（Console）。

```csharp
using System.Collections;
using UnityEngine;

public class FrameLog : MonoBehaviour
{
    private void Start()
    {
        StartCoroutine(Show());
        Debug.Log("Caller continues", this);
    }

    private IEnumerator Show()
    {
        Debug.Log("Before yield", this);
        yield return null;
        Debug.Log("After yield (next frame)", this);

        yield return new WaitForSeconds(1f);
        Debug.Log("After 1 second", this);
    }
}
```

**预期日志顺序**：

1. 第 1 帧立刻出现 `Before yield`（说明启动时会先同步跑完 `yield` 之前的代码）。
2. 紧接着同一帧出现 `Caller continues`（`yield return null` 把控制权还给了 `Start`）。
3. 第 2 帧出现 `After yield (next frame)`。
4. 大约 1 秒后出现 `After 1 second`。

## 停止与对象状态/Stopping and Object State

很多时候流程中途需要打断（比如玩家取消了移动指令，或者角色阵亡）。

### 用句柄精准停止单个协程/Stopping a Coroutine by Handle

启动协程时，把 `StartCoroutine` 的返回值保存到字段里；需要停止时传给 `StopCoroutine`：

```csharp
using System.Collections;
using UnityEngine;

public class CoroutineStopExample : MonoBehaviour
{
    private Coroutine runningRoutine;

    private void Update()
    {
        // 按空格开始或重新开始倒计时
        if (Input.GetKeyDown(KeyCode.Space))
        {
            if (runningRoutine != null)
            {
                StopCoroutine(runningRoutine);
            }
            runningRoutine = StartCoroutine(Countdown());
        }

        // 按 Escape 手动停止
        if (Input.GetKeyDown(KeyCode.Escape) && runningRoutine != null)
        {
            StopCoroutine(runningRoutine);
            runningRoutine = null;
            Debug.Log("倒计时已被手动停止。", this);
        }
    }

    private IEnumerator Countdown()
    {
        for (int i = 3; i > 0; i--)
        {
            Debug.Log($"倒计时：{i}", this);
            yield return new WaitForSeconds(1f);
        }

        Debug.Log("倒计时结束！", this);
        runningRoutine = null;
    }
}
```

如果想一次性停止**当前脚本组件上正在运行的全部协程**，可以调用 `StopAllCoroutines()`（不会影响挂载在同一个游戏对象上的其他脚本组件的协程）。

### 对象激活状态与组件启用状态的区别/GameObject Active vs. Component Enabled

- **停用游戏对象（`gameObject.SetActive(false)`）或销毁对象**：Unity 会**自动永久停止**该对象上所有脚本正在运行的协程；之后重新 `SetActive(true)` 也不会恢复之前的协程。
- **仅禁用脚本组件（`enabled = false`）**：**不会自动停止**已经启动的协程！哪怕组件左上角的勾选框被取消了，已经跑起来的协程依然会继续执行直到结束。如果业务上要求禁用脚本时同步停止流程，应在停用回调 `OnDisable()` 中手动调用 `StopCoroutine` 或 `StopAllCoroutines()`。

## 新手常见误区/Common Pitfalls

- **在未激活的游戏对象（`activeInHierarchy == false`）上调用 `StartCoroutine`**：会直接报错 `Coroutine couldn't be started because the the game object '...' is inactive!` 并启动失败。启动前应确保载体对象处于激活状态。
- **以为禁用脚本组件（`enabled = false`）就能顺带停掉协程**：如上所述，禁用 `MonoBehaviour` 只会停止 `Update` 等回调，**不会停掉已经启动的协程**。需要停掉必须在 `OnDisable()` 里显式清理。
- **用 `StopCoroutine(Countdown())` 试图停止协程**：这是极其隐蔽的写法错误！每次写 `Countdown()` 都会创建一个**全新的**枚举器实例，传给 `StopCoroutine` 根本匹配不到之前启动的那个协程，结果完全停不下来。正确做法是**保存 `StartCoroutine` 返回的 `Coroutine` 句柄**，再传给 `StopCoroutine(runningRoutine)`。
- **把 `StartCoroutine(...)` 写进 `Update()` 却没加触发条件**：会导致每一帧都开启一个新的并发协程，几秒钟内就同时跑着几百个协程，画面和日志彻底失控。启动协程前必须有单次触发条件（如 `GetKeyDown`）或判重标志（如 `if (runningRoutine == null)`）。

资料依据为 Unity 2021.3 的 Coroutines 手册和 MonoBehaviour.StartCoroutine 脚本 API。
