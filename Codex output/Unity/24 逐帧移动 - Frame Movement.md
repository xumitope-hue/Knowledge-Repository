# 逐帧移动/Frame Movement

## 每次都向右走 2，还是一秒走 2/Speed per Second

建一个没有父对象的可见方块，把 Position 归零。把 `MoveCheck.cs` 挂上，Speed 设为 2，Destination 保持 `(4,0,0)`。先在纸上算一算，走完这段大概需要几秒。

运行时选中方块看 Transform。X 逐渐接近 4。若上一帧用了 0.05 秒，这一步最多走 0.1。停止，速度换成 4 再试。比较到达时间和最终坐标。

> [!tip]- 结果没对上时，先看这里
> 到达时间应从约两秒变为约一秒，取决于帧步长和游戏时间。若每次都停在原点，先看 Speed 是否为零、目标是否跟当前重合，以及是否有其他组件每帧又把位置写回。

逐帧移动先确定目标，每帧计算这次最多移动多远。速度以世界单位每秒计，乘以从上帧到当前帧经过的秒数（Time.deltaTime），得出这一帧的位移上限。

## 以固定速度靠近目标/MoveTowards

向目标移动（Vector3.MoveTowards）接收当前位置（Current Position）、目标位置（Target Position）和最大位移（Max Distance Delta）。给出非负上限时，返回靠近目标的新位置，剩余距离小于上限时直接返回目标位置。调用方再把结果赋给世界位置（Transform.position）。

已知每秒速度 `speed` 和世界目标 `destination` 时，可在每次 [[Codex output/Unity/06 脚本生命周期 - MonoBehaviour Lifecycle#更新时机/Frame and Fixed Updates|帧更新（Update）]] 中运行下面两句位置计算，外层脚本已写好。

```csharp
using UnityEngine;

public class MoveCheck : MonoBehaviour
{
    public float speed = 2f;
    public Vector3 destination = new Vector3(4f, 0f, 0f);

    private void Update()
    {
        float step = speed * Time.deltaTime;
        transform.position = Vector3.MoveTowards(transform.position, destination, step);
    }
}
```

速度为 `2`、过去时间为 `0.05` 秒时，最多前进 `0.1` 个世界单位。需要走多个目标时，可以在抵达一个目标后更新进度，再选择下一个目标。若需要用跨帧方法书写整个过程，可放在 [[Codex output/Unity/23 协程 - Coroutines#启动协程/StartCoroutine|协程（Coroutines）]] 内逐帧执行。

资料依据为 Unity 2021.3 的 Vector3.MoveTowards、Time.deltaTime 与 Transform.position 脚本 API。

## 按固定时长插值/Timed Interpolation

若每步动画规定用时 0.2 秒，保存起点 a、终点 b 和已过时间 elapsed。令 t 等于 elapsed 除以 0.2，再执行 Vector3.Lerp(a, b, t)。t 被限制在 0 到 1，0 返回 a，1 返回 b。测试 a.x 为 2、b.x 为 6、elapsed 为 0.1，预期 x 为 4。每帧累加 Time.deltaTime，完成后显式写终点，避免某一帧跨过 1 造成落点误差。

需要轻微起伏时，把 Vector3.up 乘以 Mathf.Sin(t * Mathf.PI) 和高度，加到插值位置上。两端高度约为 0，中点最高。Time.time 是累计的游戏时间，适合持续摆动。Mathf.Abs 取绝对值，Mathf.Max 取较大数。比较距离时向量的 sqrMagnitude 是长度平方，比较阈值也必须平方。位置动画只负责画面，格子和点数仍由规则决定。
