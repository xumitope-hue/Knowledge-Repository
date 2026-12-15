# 输入与拖拽/Input and Dragging

## 按一下、按住、松开，各有几次/Press Hold and Release

先看 `Edit → Project Settings → Player → Other Settings → Active Input Handling`。Input Manager (Old) 或 Both 支持下面的例子。在使用内置输入管理器的练习项目中，把本页 `PressCheck.cs` 挂在活动对象上。运行后先点 Game 取得焦点，清掉之前的日志，再把右键按住约一秒，最后松开。

在 Console 读 Down 和 Up 两行。中间经历了多少帧写在第二行。再短按一次，比较两个数字。表示刚按下的信号只来一次，持续按住期间的帧数会变。

> [!tip]- 结果没对上时，先看这里
> 先关 Collapse 看每一行。若提示正在用新输入系统读取旧 Input，检查 Player Settings 的 Active Input Handling。此例针对 Input Manager 或 Both，在练习项目里确认匹配后再试。

本页使用 Unity 2021.3 的内置输入管理器（Input Manager），说明怎样在帧更新中区分刚按下、继续按住和手势结束。

## 单帧按下和持续按住/Press and Hold

| 要识别的信号 | 查询 |
| --- | --- |
| 右键本帧刚按下 | 鼠标按下检测（Input.GetMouseButtonDown(1)） |
| 右键当前按住 | 鼠标按住检测（Input.GetMouseButton(1)） |
| 主键盘回车键本帧刚按下 | 按键检测（Input.GetKeyDown(KeyCode.Return)） |
| 数字小键盘的回车键本帧刚按下 | 按键检测（Input.GetKeyDown(KeyCode.KeypadEnter)） |

把单帧输入查询放在 [[Codex output/Unity/06 脚本生命周期 - MonoBehaviour Lifecycle#更新时机/Frame and Fixed Updates|帧更新（Update）]]。不断按住右键的三帧中，刚按下只在第一帧为真，按住检测在三帧都为真。要将其用于同一个手势，可以先处理按下事件并结束本帧的输入处理，之后再处理持续按住。

```csharp
using UnityEngine;

public class PressCheck : MonoBehaviour
{
    private int heldFrames;

    private void Update()
    {
        if (Input.GetMouseButtonDown(1))
        {
            heldFrames = 0;
            Debug.Log("Down");
        }
        if (Input.GetMouseButton(1)) heldFrames++;
        if (Input.GetMouseButtonUp(1)) Debug.Log($"Up {heldFrames}");
    }
}
```

括号里的 1 选择右键。第一次按下时把旧计数归零。三个 if 分开写，让刚按下的这一帧也有机会算入按住时间。松开（GetMouseButtonUp）时再打印一次总数，帧数受运行速度影响。

## 拖拽状态/Drag State

在允许开始拖拽的位置按下时，记录拖拽状态（Drag State）和起始目标。持续按住时，比较当前目标与上次记录，变化时才更新预览。松手时结束此次拖拽，预览是否保留由业务状态决定。比如一次拖动依次经过目标 A、A、B，只需在首次到 A 和转到 B 时更新。

当目标来自鼠标屏幕位置（Mouse Position）时，先用 [[Codex output/Unity/22 相机射线与平面拾取 - Camera Rays and Plane Picking|相机射线与平面拾取（Camera Rays and Plane Picking）]] 转成所需坐标。

资料依据为 Unity 2021.3 的 Input.GetMouseButtonDown、GetMouseButton 和 GetKeyDown 脚本 API。
