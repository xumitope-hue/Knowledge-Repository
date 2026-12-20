---
domain: Unity
type: concept
status: done
tags: [Unity, 游戏引擎]
---

# 瓦片资源/Tile Assets

新手把图片导入 Unity 后，常会尝试直接把项目窗口（Project）里的精灵（Sprite）往瓦片地图（Tilemap）里刷，却发现无法直接赋给 `Tilemap` 的格子。这是因为 **精灵（Sprite）只是一张图**，而地图格子还需要知道“这张图默认染什么颜色、要不要阻挡角色移动、怎么碰撞”。

**瓦片资源（Tile Asset）** 就是把“一张精灵图 + 颜色 + 碰撞规则 + 附加对象”打包在一起的可复用资产文件（扩展名通常为 `.asset`）。你可以把它理解为一块标准化的瓷砖模板：项目里只需要保存一份“砖墙瓦片”资源，就可以在地图上铺出几百格砖墙；日后如果想把所有砖墙换成新画的贴图，只需要改这一份瓦片资源，所有铺过的格子就会同步更新。

在脚本层面，地图的每个格子内部保存的是瓦片基类引用（`TileBase`）。标准静态瓦片对应的类型是 `Tile`（继承自 `TileBase`）。

**什么时候用**：凡是要通过瓦片调色板（Tile Palette）手绘到瓦片地图上，或者要在脚本中调用 `SetTile` / `GetTile` 读写格子内容时，都必须先有对应的瓦片资源（Tile Asset）。

**前提与环境**：本页以 **Unity 2021.3** 为参考，依赖内置包 **2D 瓦片地图编辑器（2D Tilemap Editor）**。在脚本中使用 `TileBase` 或 `Tile` 时，需要在文件顶部引入 `using UnityEngine.Tilemaps;`。

## 创建瓦片资源/Creating Tile Assets

在 Unity 2021.3 中，创建瓦片资源主要有两种常用方式：

1. **通过瓦片调色板自动生成（最常用）**：打开 **窗口 → 2D → 瓦片调色板（Window → 2D → Tile Palette）**，把项目窗口（Project）中的一张或多张精灵（Sprite）直接拖进调色板网格中。Unity 会弹出保存对话框，让你选择一个文件夹（例如 `Assets/Tiles/`），确认后就会自动为每张精灵生成对应的 `.asset` 瓦片资源。
2. **在项目窗口手动创建**：在项目窗口（Project）空白处右键，选择 **创建 → 2D → 瓦片 → 瓦片（Create → 2D → Tiles → Tile）**，命名后选中该文件，在检查器（Inspector）的 **精灵（Sprite）** 槽位里拖入对应的精灵图。

## 精灵、颜色与碰撞类型/Sprite, Color, and Collider Type

在项目窗口（Project）中单击选中一个瓦片资源（Tile Asset），检查器（Inspector）会显示它的核心配置字段：

| 字段 | 作用与说明 |
| --- | --- |
| 预览图（Preview） | 显示该瓦片在编辑器中的外观缩略图。 |
| 精灵（Sprite） | 该瓦片默认显示的 2D 图片。若留空，格子虽然被占用但画面上什么也看不见。 |
| 颜色（Color） | 该瓦片的基础着色（默认纯白）。修改它会直接改变所有使用此资源的格子外观。 |
| 碰撞体类型（Collider Type） | 决定当瓦片地图挂上 [[Unity/18 瓦片地图碰撞 - Tilemap Collision|瓦片地图碰撞体（Tilemap Collider 2D）]] 时，这一格如何生成物理形状。 |

其中 **碰撞体类型（Collider Type）** 有三个选项，区别如下：

- **无（None）**：该瓦片不生成任何碰撞形状。适合草地、地板、背景花纹等允许角色自由穿过的纯装饰格子。
- **精灵轮廓（Sprite）**：按照精灵（Sprite）本身的不透明轮廓（或你在精灵编辑器（Sprite Editor）中自定义的物理形状（Custom Physics Shape））生成多边形碰撞体。适合斜坡、圆角墙、不规则岩石。
- **格子轮廓（Grid）**：直接按整个网格单元的矩形/六边形边界生成碰撞形状，忽略精灵透明边缘。适合方方正正的墙壁、箱子和平台地面，计算最规整且不易出现微小缝隙。

## 从资源到格子/Using a Tile in a Cell

理解“资源（Asset）”与“格子（Cell）”的关系非常重要：

- **引用而非拷贝**：你在地图上刷 100 格同一块草地瓦片，地图并不是复制了 100 份图片，而是让这 100 个格子都指向同一份瓦片资源（`TileBase`）。因此内存占用极低。
- **区分相同外观的不同地形**：即使两块地砖使用了**完全相同的精灵（Sprite）**，只要你创建了两份不同的瓦片资源（例如 `Floor_Safe.asset` 和 `Floor_Trap.asset`），在脚本里就可以用 `GetTile` 读出 `TileBase` 引用并准确区分它们。

接下来你可以按需要继续阅读：

- 想把一份瓦片资源画到地图层上，见 [[Unity/16 瓦片调色板与绘制 - Tile Palette and Painting|瓦片调色板与绘制（Tile Palette and Painting）]]。
- 想让瓦片资源上配置的碰撞体类型（Collider Type）真正生效、阻挡角色，见 [[Unity/18 瓦片地图碰撞 - Tilemap Collision|瓦片地图碰撞（Tilemap Collision）]]。
- 想在运行时的 C# 脚本中查询某格用了哪份瓦片资源，见 [[Unity/19 瓦片查询与遍历 - Tilemap Queries and Iteration#读取单格瓦片/GetTile|读取单格瓦片（GetTile）]]。

## 新手常见误区/Common Pitfalls

- **把精灵（Sprite）当成瓦片资源直接拖进脚本的 `TileBase` 槽位**：检查器（Inspector）中声明为 `TileBase` 或 `Tile` 的字段只接受瓦片资源（`.asset`），不接受原始图片或精灵（Sprite）。如果拖不进去，请先通过瓦片调色板或右键菜单把精灵转成瓦片资源。
- **以为改了碰撞体类型（Collider Type）就能立刻挡住角色**：瓦片资源只“声明”自己想要什么形状的碰撞体；如果场景里的地图层对象上没有添加 **瓦片地图碰撞体（Tilemap Collider 2D）** 组件，任何碰撞体类型都不会产生实际物理阻挡。
- **误删或移动了原始精灵图片导致瓦片变白或消失**：瓦片资源内部只记录对精灵（Sprite）的引用，并不把像素拷贝进 `.asset` 文件。删除源图片或把图片导入类型从 `Sprite (2D and UI)` 改成 `Default`，都会导致引用它的瓦片丢失画面。
- **图块铺进格子后显得太大或太小**：这通常是因为精灵的 **每单位像素数（Pixels Per Unit，PPU）** 与网格的 **格子尺寸（Cell Size）** 不匹配。例如格子尺寸为 `1 × 1`、素材是 `32 × 32` 像素的正方形，就把精灵的 PPU 设为 `32`，图块就会严丝合缝地填满一格。

资料依据为 Unity 2021.3 的 Tile Asset 手册。
