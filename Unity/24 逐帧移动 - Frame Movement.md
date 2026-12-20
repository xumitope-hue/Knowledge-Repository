---
domain: Unity
type: concept
status: done
tags: [Unity, 游戏引擎]
---

# 逐帧移动/Frame Movement

如果直接把物体的位置写成 `transform.position = destination;`，物体会在一瞬间“瞬移”到终点，完全没有走过去的动画感；而如果每帧固定写 `transform.position += Vector3.right * 0.1f;`，在 60 帧的电脑上每秒走 `6` 米，在 120 帧的电脑上每秒却狂奔 `12` 米，不同电脑上游戏速度全乱了。

**逐帧移动（Frame Movement）** 解决的就是“让物体以恒定速度、不依赖电脑帧率地平滑走向目标点”的问题。它的核心公式非常朴素：

$$\text{本帧最大移动距离} = \text{每秒速度 (speed)} \times \text{本帧经过的秒数 (Time.deltaTime)}$$

- 在 60 FPS 下，`Time.deltaTime` 约为 `0.0167` 秒，60 帧加起来正好是 `1` 秒。
- 在 120 FPS 下，`Time.deltaTime` 约为 `0.0083` 秒，120 帧加起来也正好是 `1` 秒。
- 无论玩家电脑帧率高低，物体每秒走过的世界距离都严格等于 `speed`。

**什么时候用**：适合不需要物理碰撞推挤的平滑位移动画，例如棋子沿网格路径走格子、巡逻 NPC 按路点移动、飞向背包的掉落物、视角平滑过渡等。（如果物体需要受重力、推箱子或与墙体发生真实物理碰撞反弹，应改用刚体（`Rigidbody2D` / `Rigidbody`）移动。）

**前提与环境**：本页以 **Unity 2021.3** 为参考，使用 `UnityEngine` 内置的 `Vector3.MoveTowards`、`Time.deltaTime` 与 `Transform.position`，无需额外安装包。

## 以固定速度靠近目标/MoveTowards

当你想让物体匀速走向某个终点、并且**到了终点就稳稳停住绝不冲过头**时，最省心的 API 是 **`Vector3.MoveTowards`**。

- **调用对象**：静态方法，直接通过 `Vector3.MoveTowards(...)` 调用。
- **参数**：
  1. `Vector3 current`：物体当前的世界位置（通常是 `transform.position`）。
  2. `Vector3 target`：目标点的世界位置（如 `destination`）。
  3. `float maxDistanceDelta`：这一帧允许移动的最大距离（通常传入 `speed * Time.deltaTime`）。
- **返回值**：计算出的**新位置（`Vector3`）**。
- **边界行为**：
  - 当剩余距离大于 `maxDistanceDelta` 时，沿直线向目标推进恰好 `maxDistanceDelta` 的距离。
  - 当剩余距离**小于或等于** `maxDistanceDelta` 时，**直接精准返回 `target`**，永远不会冲过终点来回鬼畜抖动。
  - 传入负数 `maxDistanceDelta` 会使物体反向远离目标，常规靠近应保证速度非负（可用 `[Min(0f)]` 限制）。
- **关键注意**：`Vector3.MoveTowards` **只是做数学计算并返回一个新坐标，它不会直接修改物体的位置**。调用方必须把返回值赋回给 `transform.position`！

已知每秒速度 `speed` 和世界目标 `destination` 时，在每次 [[Unity/06 脚本生命周期 - MonoBehaviour Lifecycle#更新时机/Frame and Fixed Updates|帧更新（Update）]] 中只需两行代码：

```csharp
float step = speed * Time.deltaTime;
transform.position = Vector3.MoveTowards(transform.position, destination, step);
```

举个具体数字：当 `speed` 为 `2`（单位/秒）、当前帧耗时 `Time.deltaTime` 为 `0.05` 秒时，`step = 2 * 0.05 = 0.1`，这一帧最多前进 `0.1` 个世界单位。如果距离目标只剩 `0.04` 单位，返回值就直接等于 `destination`，一步到位停在终点。

### 依次走过多个路点（结合协程或进度索引）/Moving Through Multiple Waypoints

需要沿一条路径依次走过多个目标点时，常见有两种组织方式：

1. **在 `Update` 中维护路点索引**：每帧向当前目标点移动，抵达后索引 `+1`，切换下一个目标。
2. **放进 [[Unity/23 协程 - Coroutines#启动协程/StartCoroutine|协程（Coroutines）]] 逐帧执行**：用 `foreach` 遍历路点列表，每个路点内用 `while` 循环逐帧调用 `MoveTowards` 并 `yield return null;` 等下一帧，非常适合一次性播放“从起点走到终点”的行动流程。

### 完整可运行示例：物体在两个点之间匀速往返巡逻/Runnable Example

下面给出一个可直接挂载运行的脚本，让一个方块以固定速度在多个世界坐标点之间匀速往返移动。

**挂载与测试步骤**：

1. 在场景中创建一个可见对象（例如 **游戏对象 → 2D 对象 → 精灵 → 方形（GameObject → 2D Object → Sprites → Square）**），命名为 `Mover`。
2. 创建脚本 `PatrolMoveExample.cs`，粘贴下方代码并挂载到 `Mover` 上。
3. 选中 `Mover`，可以在检查器（Inspector）中调整 **Speed**（默认 `2`）或 **Waypoints** 列表中的坐标。
4. 点击 **播放（Play）**，在游戏视图（Game）中观察方块平滑匀速地按顺序走过每个路点，并在控制台查看抵达日志。

```csharp
using UnityEngine;

public class PatrolMoveExample : MonoBehaviour
{
    [Min(0f)]
    [SerializeField] private float speed = 2f;

    [SerializeField] private Vector3[] waypoints =
    {
        new Vector3(-3f, 0f, 0f),
        new Vector3(3f, 0f, 0f),
        new Vector3(0f, 2f, 0f)
    };

    private int currentIndex;

    private void Start()
    {
        if (waypoints.Length > 0)
        {
            transform.position = waypoints[0];
            currentIndex = 1 % waypoints.Length;
        }
    }

    private void Update()
    {
        if (waypoints.Length == 0)
        {
            return;
        }

        Vector3 destination = waypoints[currentIndex];
        float step = speed * Time.deltaTime;
        transform.position = Vector3.MoveTowards(transform.position, destination, step);

        // 判断是否已抵达目标点（使用极小平方距离阈值，避免浮点精度误差）
        if ((transform.position - destination).sqrMagnitude <= 0.0001f)
        {
            transform.position = destination;
            Debug.Log($"已抵达路点 {currentIndex}：{destination}", this);
            currentIndex = (currentIndex + 1) % waypoints.Length;
        }
    }
}
```

**预期画面与日志**：

- 方块从 `(-3, 0, 0)` 出发，以每秒 `2` 个单位的恒定速度先直线走到 `(3, 0, 0)`，再走到 `(0, 2, 0)`，再回到 `(-3, 0, 0)` 循环往复。
- 每次抵达一个路点时，控制台打印一条 `已抵达路点 ...`。

## 新手常见误区/Common Pitfalls

- **只调用了 `Vector3.MoveTowards(...)` 却忘了写回 `transform.position`**：写出 `Vector3.MoveTowards(transform.position, destination, step);` 编译不会报错，但运行起来物体纹丝不动。必须写成 `transform.position = Vector3.MoveTowards(...);`。
- **忘记乘以 `Time.deltaTime`**：直接把 `speed` 当作 `maxDistanceDelta` 传进去，物体会在 1 帧内飞出几米远，而且电脑帧率越高飞得越快。
- **用 `Vector3.Lerp(transform.position, destination, speed * Time.deltaTime)` 误当成匀速移动**：把当前位置不断传回给 `Lerp` 做插值，会产生“先快后慢、永远无限接近但走不到终点”的指数衰减效果，而不是固定速度移动。想要**匀速且精准停在终点**，应使用 `Vector3.MoveTowards`。
- **用 `transform.position == destination` 判断抵达却在手写位移时一直不触发**：虽然 `Vector3.MoveTowards` 在最后一步会直接返回 `destination`，且 Unity 重载的 `Vector3 ==` 已自带极小容差（约 `1e-5`），但在涉及额外向量运算时仍建议用 `(transform.position - destination).sqrMagnitude <= 0.0001f` 判断是否到达，既省去开平方开销又更稳妥。

资料依据为 Unity 2021.3 的 Vector3.MoveTowards、Time.deltaTime 与 Transform.position 脚本 API。
