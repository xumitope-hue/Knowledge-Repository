# 协程/Coroutines

## 把三句日志剪开，试着排个顺序/Predict the Log Order

先在纸上写 `Before yield`、`After yield`、`Caller continues`。假设你是 Start，手指按在 `StartCoroutine(Show())` 上。现在跳进 Show，读到暂停那一行时，另一根手指还放在 Start。

把 `FrameLog.cs` 挂到空对象上。进入 Play，先看到 Before yield，控制权回到启动者，打印 Caller continues。下一帧再从暂停的位置往后走，打印 After yield。

> [!tip]- 结果没对上时，先看这里
> 若觉得三句同时出现，试着在每句日志后拼上 `+ Time.frameCount`。比较数字，前两句属于同一帧。怀疑没恢复时，再检查运行期间对象是否被停用或销毁。

协程（Coroutine）让 Unity 脚本在暂停之后继续处理同一流程。常用于跨帧等待、分段播放或逐步推进任务。

## 启动协程/StartCoroutine

协程方法通常返回枚举器（IEnumerator）。调用启动协程（StartCoroutine）后，Unity 推进该枚举器，到第一处产出语句（yield return）时暂停并回到调用者。`yield return null` 把接下来的语句安排到下一帧。C# 的语句本身见 [[Codex output/CSharp/16 迭代器 - Iterators#暂停后继续/Yield Return|迭代器（Iterators）]]。

把下面的脚本保存成 `FrameLog.cs`，挂到一个已启用的游戏对象（GameObject），再进入运行模式（Play Mode）。

```csharp
using System.Collections;
using UnityEngine;

public class FrameLog : MonoBehaviour
{
    private void Start()
    {
        StartCoroutine(Show());
        Debug.Log("Caller continues");
    }

    private IEnumerator Show()
    {
        Debug.Log("Before yield");
        yield return null;
        Debug.Log("After yield");
    }
}
```

控制台（Console）先出现 `Before yield`，随后出现 `Caller continues`。到下一帧才出现 `After yield`。

## 停止与对象状态/Stopping and Object State

需要由脚本停止协程时，保留启动时返回的协程句柄（Coroutine），然后传给停止协程（StopCoroutine）。停用协程所属的游戏对象（GameObject）会停止它的协程。只切换脚本组件的启用开关（enabled）时，已启动的协程可以继续，按业务需要在停用回调（OnDisable）中明确清理。

资料依据为 Unity 2021.3 的 Coroutines 手册和 MonoBehaviour.StartCoroutine 脚本 API。

## 等待时间与嵌套协程/Waiting and Nested Coroutines

在返回 IEnumerator 的协程里，`yield return new WaitForSeconds(0.25f);` 会等受 Time.timeScale 影响的游戏时间，再在满足条件的后续帧恢复。它从当前帧末尾开始等，不能保证恰好 250 毫秒。`yield return Child();` 里 Child 返回 IEnumerator 时，父流程等待子流程完成。单独调用 `StartCoroutine(Child());` 后父流程可以继续。验证时让父流程输出 A、子流程等待后输出 B、父流程最后输出 C，比较两种写法的顺序。
