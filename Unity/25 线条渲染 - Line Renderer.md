---
domain: Unity
type: concept
status: done
tags: [Unity, 游戏引擎]
---

# 线条渲染/Line Renderer

在游戏里，我们经常需要实时画一条动态折线：比如战棋游戏里的移动路径预览线、塔防游戏里的激光射线、投掷技能的抛物线轨迹，或者拖拽连线。如果用一堆矩形精灵（Sprite）去拼、去算旋转角度和长度，不仅代码繁琐，拐角处还会出现难看的裂口。

**线条渲染器（Line Renderer）** 是 Unity 内置的专门用来画折线的组件：你只需要按顺序给它一串 3D 坐标点，它就会自动把这些点首尾相连渲染成一条连续的线段，并且支持自由设置线宽、渐变颜色、圆润拐角、虚线贴图和 2D 渲染顺序。

**什么时候用**：只要你需要在游戏运行时动态绘制路径预览、射线、连接线、边界框或轨迹线，都可以直接用 `LineRenderer`。

**前提与环境**：本页以 **Unity 2021.3** 为参考，`LineRenderer` 属于 `UnityEngine` 核心组件，无需额外安装包。你可以通过 **添加组件 → 效果 → 线条渲染器（Add Component → Effects → Line Renderer）** 或代码 `[RequireComponent(typeof(LineRenderer))]` 为对象添加该组件。

## 从坐标列表画折线/Line Positions

使用 `LineRenderer` 画线的核心就是告诉它“一共几个点”以及“每个点在哪里”：

- **设置点数 — `lineRenderer.positionCount`**：类型为 `int`，可读写。**必须先设置好 `positionCount`**，才能写入对应索引的顶点。例如画一条由 3 个点组成的两段折线，先把 `positionCount` 设为 `3`。
- **逐点写入 — `lineRenderer.SetPosition(int index, Vector3 position)`**：把第 `index` 个顶点（从 `0` 开始，最大为 `positionCount - 1`）设到指定位置。
- **批量写入 — `lineRenderer.SetPositions(Vector3[] positions)`**：手里已经有一个点数组时，先确保 `positionCount = positions.Length`，再一次性传给 `SetPositions` 更高效。
- **清空线条**：只需把 `lineRenderer.positionCount = 0;` 即可立刻隐藏整条线，无需销毁组件。

### 关键检查器属性/Key Inspector Properties

| 属性 | 脚本属性名 | 用途与说明 |
| --- | --- | --- |
| 使用世界空间（Use World Space） | `useWorldSpace` | **勾选（默认）**：传入的点被当作世界坐标，移动载体对象不会带动线条一起跑（最适合画地图路径）。**取消勾选**：传入的点是相对载体对象的局部坐标，线会跟着物体移动和旋转。 |
| 宽度（Width） | `startWidth` / `endWidth` / `widthMultiplier` | 控制线条粗细，可以在检查器的宽度曲线里调出“头粗尾细”的效果。 |
| 颜色（Color） | `startColor` / `endColor` / `colorGradient` | 控制线条的渐变颜色。当只需要纯色线条时，把 `startColor` 和 `endColor` 设为同一种颜色即可。注意：最终颜色会与材质（Material）颜色相乘。 |
| 材质（Materials） | `material` / `sharedMaterial` | 决定线条怎么着色。**2D 场景中最常用内置的 `Sprites-Default` 材质**，它能正确响应 `startColor`、`endColor` 和透明度。 |
| 拐角与端点圆滑度（Corner Vertices / Cap Vertices） | `numCornerVertices` / `numCapVertices` | 适当调大（如 `4`）可以让折线转弯处和起终点更圆滑，不再尖锐断开。 |
| 渲染层与层内顺序（Sorting Layer / Order in Layer） | `sortingLayerName` / `sortingOrder` | 在检查器的 **其他设置（Additional Settings）** 中展开配置，决定线条在 2D 画面中是盖在地图上面还是下面，详见 [[Unity/12 二维绘制顺序 - Sorting in 2D#先比较层，再比较层内顺序/Sorting Layers and Order|二维绘制顺序（Sorting in 2D）]]。 |

## 用半透明贴图做虚线/Dashed Texture

很多时候路径预览希望画成“虚线”而不是实线。在 Unity 中给 `LineRenderer` 做虚线的标准做法是**给它配一张带透明间隔的条纹贴图**：

1. 准备一张小型 PNG 贴图（例如 `8 × 2` 像素），左半边画白色不透明条纹，右半边留完全透明。
2. 在项目窗口（Project）选中这张贴图，设置：
   - **过滤模式（Filter Mode）**：设为 **点（Point (no filter)）**，让像素边缘清晰锐利、不发虚。
   - **循环模式（Wrap Mode）**：设为 **重复（Repeat）**，让条纹可以沿整条线无限平铺。
3. 新建一个材质（Material），着色器（Shader）选择 **`Sprites/Default`**（支持透明且支持顶点色染色），把刚准备好的虚线贴图拖进材质的贴图槽（若用 `Unlit/Transparent` 也可）。
4. 把这个材质赋给 `LineRenderer` 的 **Materials → Element 0**。
5. 将 `LineRenderer` 的 **贴图模式（Texture Mode）** 设为 **逐段重复（Repeat Per Segment）**（每个相邻顶点区间重复一份贴图）或 **平铺（Tile）**（按世界长度均匀平铺，需确保贴图 Wrap Mode 为 `Repeat`）。

## 取得组件引用/Getting the Renderer

编写控制线条的脚本时，最佳实践是在类上方加上 `[RequireComponent(typeof(LineRenderer))]`（详见 [[Unity/03 游戏对象与组件 - GameObjects and Components#自动添加所需组件/RequireComponent|自动添加所需组件（RequireComponent）]]），这样把脚本挂到空对象上时 Unity 会自动补上 `LineRenderer` 组件；然后在 `Awake()` 中用 `GetComponent<LineRenderer>()` 缓存引用。宽度、材质与排序顺序则可以直接在检查器（Inspector）中直观调整。

### 完整可运行示例：用代码画一条折线并按键切换/Runnable Example

**挂载与测试步骤**：

1. 在场景中新建空对象，命名为 `PathLine`。
2. 创建脚本 `LineRendererExample.cs`，粘贴下方代码并挂到 `PathLine` 上（你会看到检查器自动添加了 `LineRenderer` 组件）。
3. 选中 `PathLine`，在 `LineRenderer` 的检查器中：
   - 展开 **Materials**，点击 `Element 0` 右侧的小圆点，搜索并选择 **`Sprites-Default`**（非常重要，否则线条会显示为洋红色！）。
   - 展开 **Additional Settings**，把 **Order in Layer** 设为 `20`，确保线条画在背景和地图上方。
4. 点击 **播放（Play）**，观察画面中出现的绿色折线；按键盘 **空格键（Space）** 清空线条，再按一次重新画出来。

```csharp
using UnityEngine;

[RequireComponent(typeof(LineRenderer))]
public class LineRendererExample : MonoBehaviour
{
    [SerializeField] private float lineWidth = 0.15f;
    [SerializeField] private Color lineColor = Color.green;

    private LineRenderer lineRenderer;
    private bool isVisible = true;

    private readonly Vector3[] demoPoints =
    {
        new Vector3(-3f, -1f, 0f),
        new Vector3(-1f, 1.5f, 0f),
        new Vector3(1.5f, 0.5f, 0f),
        new Vector3(3f, 2f, 0f)
    };

    private void Awake()
    {
        lineRenderer = GetComponent<LineRenderer>();
        lineRenderer.useWorldSpace = true;
        lineRenderer.startWidth = lineWidth;
        lineRenderer.endWidth = lineWidth;
        lineRenderer.startColor = lineColor;
        lineRenderer.endColor = lineColor;
    }

    private void Start()
    {
        DrawPath(demoPoints);
    }

    private void Update()
    {
        if (Input.GetKeyDown(KeyCode.Space))
        {
            isVisible = !isVisible;
            if (isVisible)
            {
                DrawPath(demoPoints);
                Debug.Log("已重新绘制折线。", this);
            }
            else
            {
                lineRenderer.positionCount = 0;
                Debug.Log("已清空折线。", this);
            }
        }
    }

    public void DrawPath(Vector3[] points)
    {
        lineRenderer.positionCount = points.Length;
        lineRenderer.SetPositions(points);
    }
}
```

**预期画面与日志**：

- 进入运行模式后，游戏视图中立刻出现一条由 4 个点连成的 3 段绿色折线。
- 按空格键后折线消失，控制台打印 `已清空折线。`；再次按空格键，折线重新出现。

## 新手常见误区/Common Pitfalls

- **忘记给 `LineRenderer` 赋材质，线条变成刺眼的洋红色（Magenta）**：新添加的 `LineRenderer` 组件默认 `Materials` 为空（`None`），Unity 遇到缺少材质的对象一律用洋红色报错色渲染，而且此时改 `startColor` 也不会生效。2D 项目请第一时间在 `Materials` 中选择内置材质 **`Sprites-Default`**。
- **没先设置 `positionCount` 就直接调 `SetPosition(i, pos)`**：会立刻抛出 `IndexOutOfRangeException` 或索引越界错误。永远记住顺序：**先设 `positionCount`，再写坐标点**。
- **在 2D 场景里画了线却完全看不见**：常见三个原因：① 没调 **Order in Layer**，线被背景图或 `Tilemap` 盖住了；② 顶点的 Z 坐标跑到了摄像机后面（默认 2D 相机在 `Z = -10` 朝 `+Z` 看，顶点 Z 应设为 `0`）；③ 线条宽度（Width）太大（默认是 `1.0` 个世界单位，可能粗得像一堵墙把整个屏幕糊住）或设成了 `0`。
- **把 `LineRenderer` 挂在移动的角色上却勾选了 `Use World Space`**：如果传入的是角色自身的局部偏移点（如 `(0, 0, 0)` 到 `(1, 0, 0)`），勾选世界空间会让线死死钉在世界原点，不会跟着角色走。跟随物体移动的线应关闭 `Use World Space`，画在地图上的固定路径线则应开启 `Use World Space`。

资料依据为 Unity 2021.3 的 Line Renderer 手册、LineRenderer.SetPosition、SetPositions 和 LineTextureMode 脚本 API。
