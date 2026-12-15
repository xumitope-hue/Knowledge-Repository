# 线条渲染/Line Renderer

## 三处转角标记能连出几段线/Connect Three Points

在空物体上加 Line Renderer。打开 Use World Space，关闭 Loop，把 Positions 数量设为 3，依次填 `(0,0,0)`、`(2,0,0)`、`(2,1,0)`。用非零宽度和可见材质。

从第一个点出发，先向右，再向上，两段就到头。现在只把中间点换成 `(0,1,0)`，看看同样的起终点怎样换了拐弯方向。

> [!tip]- 结果没对上时，先看这里
> 看到第三段斜线时先检查 Loop。如果整条跟对象移动的关系不对，先读 Use World Space，确认你输入的点属于哪套坐标。

`LineRenderer` 根据给定顺序把若干位置连接成一条线。线条渲染器（Line Renderer）可配置宽度、材质、颜色和排序。

## 从坐标列表画折线/Line Positions

先设位置数量（positionCount），再按索引用设置位置（SetPosition）写入点。已有一组位置时，也可调用批量设置（SetPositions）。三个点形成两段线。开启使用世界空间（Use World Space）时，传给组件的是世界位置，否则可按对象的局部空间给点。要清空线，把 `positionCount` 设成 `0`。

起始颜色（startColor）与末端颜色（endColor）控制渐变的两端。只有两个颜色端点时，给两个端点使用同一颜色，可以得到同色的线。最终画面还取决于所用材质（Material）。

## 用半透明贴图做虚线/Dashed Texture

使用支持透明的材质时，可以给贴图安排不透明条纹和透明间隔。贴图模式（Texture Mode）设为逐段重复（Repeat Per Segment），每个相邻顶点区间重复一份纹理。像素图案可用点过滤（Point）保持间隔清晰。线与附近对象的渲染层（Sorting Layer）和层内顺序（Order in Layer）可查 [[Codex output/Unity/12 二维绘制顺序 - Sorting in 2D#先比较层，再比较层内顺序/Sorting Layers and Order|二维绘制顺序（Sorting in 2D）]]。

## 取得组件引用/Getting the Renderer

脚本可用 `[RequireComponent(typeof(LineRenderer))]` 表达依赖，并在初始化回调（Awake）用 `GetComponent<LineRenderer>()` 取得引用。通用的依赖添加规则见 [[Codex output/Unity/03 游戏对象与组件 - GameObjects and Components#自动添加所需组件/RequireComponent|所需组件（RequireComponent）]]。宽度和材质继续从检查器（Inspector）配置。

资料依据为 Unity 2021.3 的 Line Renderer 手册、LineRenderer.SetPosition、SetPositions 和 LineTextureMode 脚本 API。
