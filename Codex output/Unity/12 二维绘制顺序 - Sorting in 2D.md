# 二维绘制顺序/Sorting in 2D

## 同一个位置上哪张图露在上面/Which Sprite Appears in Front

准备一红一蓝两个方块，X 相差半个单位。确认两个 Sprite Renderer 的 Sorting Layer 相同，材质相同。红色的 Order in Layer 设为 0，蓝色设为 1。

先看重叠处是蓝色，再把红色的 Order 改为 2。只看重叠处，红色应盖在前面。露出来的两边能证明两个物体都还在。

> [!tip]- 结果没对上时，先看这里
> 若结果不一样，先确认比较的是同一个 Sorting Layer，同一排序组里的普通透明精灵，同时核对是否改到了 GameObject 顶部用于筛选的 Layer。

二维绘制顺序决定重叠的精灵与瓦片哪一个更靠前。查看精灵渲染器（Sprite Renderer）或瓦片地图渲染器（Tilemap Renderer）上的渲染层（Sorting Layer）和层内顺序（Order in Layer）。

## 先比较层，再比较层内顺序/Sorting Layers and Order

渲染层（Sorting Layer）用来整理背景、地图、角色等渲染对象。在同一层内，较大的层内顺序（Order in Layer）通常画在较小的上方。要验证这两个字段，可以重叠两个精灵，然后在同一渲染层里改变其中一个的层内顺序。

## 逐格瓦片与其他精灵/Interleaving Tiles and Sprites

需要地图中不同格子的瓦片与角色分别交错绘制时，在 [[Codex output/Unity/17 瓦片地图渲染 - Tilemap Rendering|瓦片地图渲染（Tilemap Rendering）]] 查分块与逐瓦片模式（Chunk、Individual）。

资料依据为 Unity 2021.3 的 Sprite Renderer 和 Tilemap Renderer 手册。
