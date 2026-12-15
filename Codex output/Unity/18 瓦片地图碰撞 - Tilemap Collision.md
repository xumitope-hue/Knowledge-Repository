# 瓦片地图碰撞/Tilemap Collision

## 脚下有画出来的砖，物体就能落在上面吗/Will the Brick Stop the Fall

先让一只方块往下落。刚体（Rigidbody 2D）负责让它受重力影响，碰撞体（Collider 2D）提供能与地面接触的形状。选用带 2D Physics 的练习项目，保留默认的向下重力。

1. 在 [[Codex output/Unity/14 瓦片地图 - Tilemap#网格与瓦片地图/Grid and Tilemap|默认矩形 Grid]] 下，用 [[Codex output/Unity/16 瓦片调色板与绘制 - Tile Palette and Painting#创建调色板并选择目标/Create a Palette and Select a Target|Tile Palette]] 画一排连在一起的地砖，选中 Project 中的练习 Tile，把 Collider Type 设为 Grid。
2. 从 `GameObject → 2D Object → Sprites → Square` 建一个方块。在 Scene 把它放在地砖正上方，底边与地面隔开两三格。
3. 选中方块，在 Inspector 用 Add Component 添加 Box Collider 2D 和 Rigidbody 2D。Body Type 选 Dynamic，Gravity Scale 保持 1。地图子对象先只保留 Tilemap 和 Renderer。

第一遍先别给地图加碰撞体，观察它是否落下穿过。停止，在地图子对象上加 `Tilemap Collider 2D`，重新运行。比较两次，留意第二次停下的位置。

> [!tip]- 结果没对上时，先看这里
> 仍然穿过时，在 Scene 选地砖看碰撞轮廓，并确认双方是 2D 组件，没勾 Is Trigger，图层间允许碰撞。若角色是按格直接写坐标的，能否通行还要去读移动规则。

瓦片地图碰撞体（Tilemap Collider 2D）把地图中已摆放的瓦片转换成 2D 碰撞形状。格子使用的形状先由 [[Codex output/Unity/15 瓦片资源 - Tile Assets|瓦片资源（Tile Assets）]] 上的碰撞体类型（Collider Type）决定。

## 生成和合并碰撞形状/Generating and Composing Shapes

在地图层对象的检查器（Inspector）添加瓦片地图碰撞体（Tilemap Collider 2D）。需要把相邻瓦片的碰撞形状合并时，可在同一地图层添加复合碰撞体（Composite Collider 2D），在瓦片地图碰撞体（Tilemap Collider 2D）勾选用于复合体（Used by Composite）。

## 核对碰撞来源/Checking Collider Sources

需要判断某一格是否参与碰撞时，先确认格子有瓦片，再检查其碰撞体类型（Collider Type）。无（None）跳过该瓦片的碰撞形状，格子轮廓（Grid）按格形生成，精灵轮廓（Sprite）使用该精灵的物理形状。

资料依据为 Unity 2021.3 的 Tile Asset 和 Tilemap Collider 2D 手册。
