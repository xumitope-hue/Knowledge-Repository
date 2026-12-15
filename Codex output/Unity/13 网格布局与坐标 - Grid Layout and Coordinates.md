# 网格布局与坐标/Grid Layout and Coordinates

## 给一格写两个地址/Two Positions in One Cell

先用默认矩形 Grid，保持原点为 0，尺寸为 1，Tile Anchor 为 `(0.5,0.5,0)`。在纸上画一格，左下角写 `(2,1)`，沿两条边各走一半，给中心点写上 `(2.5,1.5)`。

把空对象的 Position 设成 `(2.5,1.5,0)`，用 [[Codex output/Unity/19 瓦片查询与遍历 - Tilemap Queries and Iteration#最小读取示例/Minimal Read Example|单格读取脚本]] 读一次。再改成 `(2.8,1.5,0)`。两次世界位置不同，格地址仍应是 `(2,1,0)`。即使这一格没画图，日志也能告诉你地址。

> [!tip]- 结果没对上时，先看这里
> 若读到别处，核对是否把脚本挂在会移动的对象上、地图有没有平移或缩放。换到等距网格，先把“地址”和“位置”的区别留下，格心交给下面的方法计算。

网格（Grid）决定格子的大小、排列和坐标换算。读取地图或摆放对象时，先确认手上的值是格地址还是世界位置。

## 网格字段/Grid Properties

| 网格字段 | 用途 |
| --- | --- |
| 格子尺寸（Cell Size） | 设置格的尺寸，按素材和关卡布局调整比例。 |
| 格子间距（Cell Gap） | 设置相邻格子的间隔。 |
| 格子布局（Cell Layout） | 可选矩形（Rectangle）、六边形（Hexagon）、等距（Isometric）或等距 Z 转 Y（Isometric Z as Y）。最后一项会把格坐标的 Z 映射到局部 Y。 |
| 格子换轴（Cell Swizzle） | 坐标转换时，按设置顺序重排 X、Y、Z。 |

格子间距（Cell Gap）允许负值来缩小相邻格之间的距离。某一轴的负间距幅度超过该轴格子尺寸（Cell Size）时，编辑器会将幅度限制在格子尺寸内。

格子尺寸、间距、布局和换轴属性（cellSize、cellGap、cellLayout、cellSwizzle）来自网格布局基类（GridLayout）。调整布局时，在父网格（Grid）上改相应字段。

## 格坐标与世界坐标/Cell and World Coordinates

| 坐标 | 含义 |
| --- | --- |
| 格坐标（Cell Position） | 网格里的整数地址，类型是三维整数向量（Vector3Int）。 |
| 局部坐标（Local Position） | 相对地图对象的变换组件（Transform）的位置。 |
| 世界坐标（World Position） | 相对世界坐标系的位置，类型是三维向量（Vector3）。 |

格地址一样时，网格布局或对象变换不同，得到的世界位置也可能不同。要知道对象在哪一格，用世界转格坐标（WorldToCell）。要得到物体可用的格内位置，用格心世界坐标（GetCellCenterWorld）。下列示例中的 `tilemap` 代表一个已取得的 [[Codex output/Unity/14 瓦片地图 - Tilemap|瓦片地图（Tilemap）]] 组件引用。

## 世界坐标转格坐标/WorldToCell

世界转格坐标（WorldToCell）接收一个世界位置（Vector3），返回该位置落入的格坐标（Vector3Int）。在组件代码中，`tilemap.WorldToCell(transform.position)` 可以查询组件所在对象的世界位置对应哪个格。这个方法可通过瓦片地图（Tilemap）访问，定义在网格布局基类（GridLayout）上。要比较两个对象分别位于哪一格，先用同一个地图组件将它们的位置转换到同一网格坐标系。

## 获取格心世界坐标/GetCellCenterWorld

格心世界坐标（GetCellCenterWorld）接收格坐标，依据瓦片锚点（Tile Anchor）返回逻辑格心的世界位置（Vector3）。把对象摆到格心时可以用这个结果。要取得格地址对应的参考原点，可用格坐标转世界坐标（CellToWorld）。要取得相对地图的逻辑格心，用格心局部坐标（GetCellCenterLocal）。矩形网格的格坐标转世界坐标（CellToWorld）返回角点，用格心世界坐标（GetCellCenterWorld）能直接取得适合放置物体的格内位置。

资料依据为 Unity 2021.3 的 Grid 手册及 GridLayout 和 Tilemap 坐标转换 API。
