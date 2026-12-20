---
domain: Unity
type: concept
status: done
tags: [Unity, 游戏引擎]
---

# 瓦片地图渲染/Tilemap Rendering

瓦片地图（Tilemap）只负责“记录每个格子里放了什么瓦片”，它本身并不会把画面画到屏幕上。真正负责把这些格子画出来的组件，是与它成对挂载在同一个地图层对象上的 **瓦片地图渲染器（Tilemap Renderer）**。

**为什么需要它**：在 2D 游戏中，仅仅把图块显示出来还不够——你可能遇到“地面把主角盖住了”“主角走到树后面应该被树冠挡住、走到树前面应该挡住树干”“超大装饰物靠近屏幕边缘时突然整块消失”等问题。这些渲染性能、前后遮挡与可见性裁剪规则，全部由瓦片地图渲染器（Tilemap Renderer）控制。

**什么时候用**：当你新建了多个地图层（如地面、障碍物、装饰层）需要调整前后绘制顺序，或者希望角色与瓦片之间产生立体前后遮挡（如俯视角 RPG、等距斜视角地图）时，都需要配置这个组件。

**前提与环境**：本页以 **Unity 2021.3** 为参考，依赖 **2D 瓦片地图编辑器（2D Tilemap Editor）**。新建瓦片地图时，Unity 会自动为地图层子对象挂载瓦片地图渲染器（Tilemap Renderer）。

## 渲染器字段/Renderer Properties

选中场景中的地图层子对象，在检查器（Inspector）中找到 **瓦片地图渲染器（Tilemap Renderer）**，常用属性如下：

| 渲染器字段 | 作用与适用说明 |
| --- | --- |
| 排序方向（Sort Order） | 决定**同一张地图层内部**，哪个角落的瓦片先画、哪个后画（如 `Bottom Left`、`Top Right` 等）。在等距斜视角（Isometric）或带立体高度的俯视角地图中，用于保证下方瓦片正确盖住上方瓦片。 |
| 渲染模式（Mode） | 控制整张地图的打包绘制方式，分为 **分块（Chunk）** 和 **逐瓦片（Individual）** 两种模式（详见下文）。 |
| 分块裁剪边界（Detect Chunk Culling Bounds / Chunk Culling Bounds） | 仅在分块（Chunk）模式下生效。用于告诉相机“这块瓦片区域多大”。如果某个瓦片的精灵图比格子本身大得多（例如一棵高大的树），设为 **自动（Auto）** 可自动估算扩展边界，设为 **手动（Manual）** 则可手动输入扩展尺寸，避免物体还没离开屏幕就被提前裁掉。 |
| 遮罩交互（Mask Interaction） | 控制地图与精灵遮罩（Sprite Mask）的配合方式：默认无（None），也可设为只在遮罩内显示（Visible Inside Mask）或只在遮罩外显示（Visible Outside Mask），常用于制作战争迷雾或手电筒局部视野。 |
| 材质（Material） | 渲染瓦片使用的材质，默认是 `Sprites-Default`。如果希望瓦片受 2D 灯光影响或使用自定义着色器，可在此替换材质。 |
| 渲染层与层内顺序（Sorting Layer / Order in Layer） | 决定这张地图层与场景里其他精灵、粒子或另一张地图层的前后关系。在同一个渲染层（Sorting Layer）内，**层内顺序（Order in Layer）数值越大，越晚绘制，画面上越靠前（盖住数值小的）**。 |

## 与其他精灵交错绘制/Sorting with Other Sprites

很多初学者在做 2D 游戏时，会遇到两类典型的遮挡需求：

### 情况一：纯前后分层（地面永远在角色脚下，屋顶永远在角色头顶）/Case 1: Layer-by-Layer Sorting

这种需求最简单，直接利用 [[Unity/12 二维绘制顺序 - Sorting in 2D|二维绘制顺序（Sorting in 2D）]]：

1. 保持地图层的渲染模式（Mode）为默认的 **分块（Chunk）**。分块模式会把邻近的瓦片合并成批次一起提交给显卡，性能最好。
2. 给不同地图层和角色设置不同的渲染层（Sorting Layer）或层内顺序（Order in Layer）。例如：
   - 地面层（Ground）：`Order in Layer = 0`
   - 角色精灵（Player）：`Order in Layer = 10`
   - 屋顶/前景层（Roof）：`Order in Layer = 20`

### 情况二：角色与单个瓦片动态交错（走树后被挡住，走树前挡住树）/Case 2: Interleaving with Individual Tiles

如果地面上有柱子、树木或矮墙，角色在它**上方**时应该被挡住，走到它**下方**时应该挡住它。这时 **分块（Chunk）** 模式行不通，因为分块模式把整层瓦片当成一整块大贴图一次性画完，角色要么全部被整层盖住，要么全部盖住整层，无法穿插到“某几格后面、另几格前面”。

正确的配置步骤是：

1. 把障碍物/树木所在地图层的渲染模式（Mode）从 **分块（Chunk）** 改为 **逐瓦片（Individual）**。这样 Unity 会把每一格瓦片当作独立元素参与排序，允许与角色交错绘制。
2. 确保障碍物地图层与角色处于**相同的渲染层（Sorting Layer）和相同的层内顺序（Order in Layer）**，这样引擎才会按坐标位置比较谁在前谁在后。
3. 在 **编辑 → 项目设置 → 图形（Edit → Project Settings → Graphics）** 中，把 **透明度排序模式（Transparency Sort Mode）** 设为 **自定义轴（Custom Axis）**，并将 **透明度排序轴（Transparency Sort Axis）** 设为 `(0, 1, 0)`（按 Y 轴从上到下排序，Y 越小的越靠前）。

## 新手常见误区/Common Pitfalls

- **刷了瓦片但在游戏视图（Game）里完全看不见角色，或地图把角色盖住了**：先核对角色和地图层的渲染层（Sorting Layer）与层内顺序（Order in Layer）。默认新建对象的 `Order in Layer` 都是 `0`，相同顺序下绘制先后是不稳定的。务必明确给地面设较小值（如 `0`）、角色设较大值（如 `10`）。
- **开启了逐瓦片（Individual）模式，却依然无法和角色前后交错**：通常有两个原因：① 角色和瓦片地图的 `Order in Layer` 不一样（只要不一样，引擎会先按层内顺序分胜负，不会比较 Y 坐标）；② 没有在项目设置的图形（Graphics）里配置自定义排序轴（Custom Axis `(0, 1, 0)`）。
- **把大精灵（比单格大很多的图片）刷进地图，移动相机时物体在屏幕边缘突然闪烁消失**：这是因为分块模式（Chunk）默认按格子区域做视锥裁剪，引擎以为这一块已经移出屏幕了。把 **Detect Chunk Culling Bounds** 保持为 `Auto`，或在 `Manual` 下适当调大 **Chunk Culling Bounds** 即可解决。
- **盲目把所有地图层都改成逐瓦片（Individual）模式**：逐瓦片模式会打断合批，增加渲染开销。只有真正需要与角色动态交错遮挡的图层（如树木、立柱）才改用 `Individual`，纯地板和纯背景层应始终保持 `Chunk`。

资料依据为 Unity 2021.3 的 Tilemap Renderer 手册。
