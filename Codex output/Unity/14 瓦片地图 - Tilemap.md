# 瓦片地图/Tilemap

## 同一个地址可以存两块瓦片吗/Two Layers at One Address

用 `GameObject > 2D Object > Tilemap > Rectangular` 创建矩形网格。复制 Grid 下面的 Tilemap 子对象，分别命名为 Base 和 Mark。确认两者的 Transform 对齐。

打开 [[Codex output/Unity/16 瓦片调色板与绘制 - Tile Palette and Painting#创建调色板并选择目标/Create a Palette and Select a Target|调色板]]，把 Active Tilemap 设为 Base，刷一格。切到 Mark，在同一格刷另一种瓦片。分别关闭两个子对象的 Tilemap Renderer，每次只关一个。

> [!tip]- 结果没对上时，先看这里
> 如果关闭一层后另一层也没有东西，先查两个对象是否同属一个启用的 Grid，再查自己是不是两笔都画在了同一层。地图层名和格地址合在一起才能指向这次写入。

瓦片地图（Tilemap）把瓦片资源（Tile Asset）放在整数格坐标上，供渲染和碰撞组件使用。编辑时选瓦片和目标地图层，运行时按格地址查询或修改内容。本页的界面和脚本 API 以 Unity 2021.3 为参考。

## 网格与瓦片地图/Grid and Tilemap

| 名称 | 在哪里找 | 职责 |
| --- | --- | --- |
| 网格（Grid） | 层级窗口（Hierarchy）中的父对象 | 规定格子的形状、间距和坐标换算。多个地图层可以共用一个网格。 |
| 瓦片地图（Tilemap） | 地图层对象的检查器（Inspector） | 保存每个格子使用的瓦片，以及整层色调、锚点和方向。 |
| 瓦片地图渲染器（Tilemap Renderer） | 地图层对象的检查器（Inspector） | 绘制已经放置的瓦片，控制渲染模式和绘制顺序。 |
| 瓦片资源（Tile Asset） | 项目窗口（Project） | 提供精灵、颜色和碰撞形状，可在多格或多层复用。 |
| 瓦片调色板（Tile Palette） | 窗口 → 2D → 瓦片调色板（Window → 2D → Tile Palette） | 选取瓦片、绘制工具和目标地图层。 |

安装 2D 瓦片地图编辑器（2D Tilemap Editor）后，从游戏对象 → 2D 对象 → 瓦片地图（GameObject → 2D Object → Tilemap）选择布局。初次验证可以选择矩形（Rectangular）。新建后在层级窗口（Hierarchy）展开网格对象，在子对象的检查器（Inspector）查看瓦片地图（Tilemap）和瓦片地图渲染器（Tilemap Renderer）。创建时会一并建立网格父对象（Grid）和瓦片地图子对象（Tilemap）。需要让多个地图层共用一个格坐标系时，先选中父网格（Grid），再向它添加另一个地图层。

## 瓦片地图检查器属性/Tilemap Inspector Properties

| 字段 | 作用 |
| --- | --- |
| 动画帧率（Animation Frame Rate） | 整层瓦片动画的播放速率系数。设为 `2` 时，动画以原速的两倍播放。 |
| 颜色（Color） | 整层着色。白色保持瓦片原有色调。 |
| 瓦片锚点（Tile Anchor） | 以网格单位表示瓦片在格内的偏移，也用于确定逻辑格心。 |
| 方向（Orientation） | 设置瓦片的平面及轴向，例如 `XY` 或 `XZ`，也可选择自定义（Custom）。 |
| 位置、旋转与缩放（Position / Rotation / Scale） | 在自定义方向（Custom）下设置瓦片的方向变换。 |
| 信息（Info） | 展开查看这层使用的瓦片（Tiles）和精灵（Sprites）。 |

调色前先确定影响范围。在项目窗口（Project）选中瓦片资源，颜色（Color）是资源自身的设置。在场景视图（Scene）通过选择工具（Select Tool）选中格子，检查器（Inspector）可以查看单格颜色和变换。锁定颜色（Lock Color）和锁定变换（Lock Transform）控制能否调整对应设置。选中地图层对象时，瓦片地图组件的颜色（Color）作用于整层。可以将同一资源绘制到两格，分别试一次单格着色和整层着色，确认影响范围。

## 瓦片地图组件属性/Tilemap Component Properties

| 属性 | 类型 | 用途 |
| --- | --- | --- |
| 布局网格（layoutGrid） | `Grid`，只读 | 取得地图所用的网格。 |
| 瓦片锚点（tileAnchor） | `Vector3`，可读写 | 格内锚点，决定逻辑格心。 |
| 整层色调（color） | `Color`，可读写 | 地图层的着色。 |
| 动画帧率（animationFrameRate） | `float`，可读写 | 地图上的瓦片动画播放速率。 |
| 方向与方向矩阵（orientation / orientationMatrix） | 枚举 / `Matrix4x4`，可读写 | 瓦片平面方向及其变换矩阵。 |

## 相关主题/Related Topics

- [[Codex output/Unity/13 网格布局与坐标 - Grid Layout and Coordinates|网格布局与坐标（Grid Layout and Coordinates）]]
- [[Codex output/Unity/15 瓦片资源 - Tile Assets|瓦片资源（Tile Assets）]]
- [[Codex output/Unity/16 瓦片调色板与绘制 - Tile Palette and Painting|瓦片调色板与绘制（Tile Palette and Painting）]]
- [[Codex output/Unity/17 瓦片地图渲染 - Tilemap Rendering|瓦片地图渲染（Tilemap Rendering）]]
- [[Codex output/Unity/18 瓦片地图碰撞 - Tilemap Collision|瓦片地图碰撞（Tilemap Collision）]]
- [[Codex output/Unity/19 瓦片查询与遍历 - Tilemap Queries and Iteration|瓦片查询与遍历（Tilemap Queries and Iteration）]]
- [[Codex output/Unity/20 瓦片修改与刷新 - Tilemap Editing and Refresh|瓦片修改与刷新（Tilemap Editing and Refresh）]]

资料依据为 Unity 2021.3 的 Tilemap 手册与脚本 API。
