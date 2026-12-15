# 即时界面/IMGUI

## 框为什么要先减掉自己的宽度/Center the Box

把 `StatusBox.cs` 挂到空对象，运行时看 Game 画面顶部。想象窗口宽 800，框宽 280。如果把框的左边放在 400，框的中心会跑到哪里？

先减去 280，剩余 520 平分给两侧，每边 260。用左边的位置加上半个框宽，正好得到 400。调整 Game 宽度，看看框是否还居中。

> [!tip]- 结果没对上时，先看这里
> 窗口过窄时左边可能变为负数。若框闪动或计数太快，看看是否把数值修改也放入了 OnGUI。先把它移到合适的输入回调再看。

即时界面（Immediate Mode GUI，IMGUI）在接口回调中直接声明要画的控件，可用来显示运行时状态。

## 在屏幕上画状态框/OnGUI and GUI.Box

在即时界面回调（OnGUI）用 GUI 状态框（GUI.Box）画带文字的矩形。矩形（Rect）用左上角的横纵坐标、宽和高描述，界面横向向右、纵向向下。

把下面的完整脚本挂在活动对象上，在运行时查看游戏视图（Game）。

```csharp
using UnityEngine;

public class StatusBox : MonoBehaviour
{
    private void OnGUI()
    {
        const float width = 280f;
        float left = (Screen.width - width) / 2f;
        GUI.Box(new Rect(left, 8f, width, 44f), "Ready");
    }
}
```

屏幕宽度（Screen.width）为 `800` 时，框左侧为 `260`，宽 `280`，处在水平中央。引擎可能在一帧内因不同的 GUI 事件多次调用这个方法。因此用它读取和显示状态，需要按帧处理的输入与数值更新在 [[Codex output/Unity/06 脚本生命周期 - MonoBehaviour Lifecycle#更新时机/Frame and Fixed Updates|帧更新（Update）]] 完成。

资料依据为 Unity 2021.3 的 MonoBehaviour.OnGUI 与 GUI.Box。
