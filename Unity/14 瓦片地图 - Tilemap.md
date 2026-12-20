---
domain: Unity
type: concept
status: done
tags: [Unity, 游戏引擎]
---

# 瓦片地图/Tilemap

在制作 2D 俯视角地图、横版平台关卡或战棋格子地图时，如果把成百上千块草地、墙壁、道路都做成单独的精灵对象（Sprite）一个个摆进场景，不仅层级窗口（Hierarchy）会瞬间塞满，对齐坐标和后续修改也非常痛苦。

**瓦片地图（Tilemap）** 就是 Unity 专门用来“按格子铺地图”的系统：它把一块块可复用的小图块——即 [[Unity/15 瓦片资源 - Tile Assets|瓦片资源（Tile Assets）]]——按照整数格坐标（如 `(0, 0, 0)`、`(1, 0, 0)`）贴在网格上，统一交给渲染组件画出来，也可以统一生成碰撞体。编辑地图时，你可以像画画一样选好瓦片往格子里刷；游戏运行时，则可以通过脚本按格坐标查询或修改地图内容。

**什么时候用**：只要你的 2D 场景由规则重复的格子拼成（矩形、六边形或等距斜视角），需要高效绘制地形、分层管理（如地面层、障碍层、装饰层）或在运行时按格子读写地形数据，就应该使用瓦片地图（Tilemap）。

**前提与环境**：本页的界面路径和脚本 API 以 **Unity 2021.3** 为参考。使用前需在包管理器（Package Manager，菜单路径：窗口 → 包管理器（Window → Package Manager））中确认已安装 **2D 瓦片地图编辑器（2D Tilemap Editor）** 包（使用 2D 模板新建工程时默认已安装）。在 C# 脚本中访问瓦片地图相关类型时，需要在文件顶部引入命名空间 `using UnityEngine.Tilemaps;`。

## 网格与瓦片地图/Grid and Tilemap

初次接触瓦片地图时，新手最容易被几个名字相近的概念绕晕。可以把整套系统想象成**铺瓷砖**：

- **网格（Grid）** 像是地板上弹好的墨线，规定每个格子的大小、形状以及“第几行第几列对应现实里的哪一米”。
- **瓦片地图（Tilemap）** 像是施工图纸，记录每个格子里贴了哪一块瓷砖。
- **瓦片地图渲染器（Tilemap Renderer）** 是负责把这些瓷砖真正画到屏幕上的画师。
- **瓦片资源（Tile Asset）** 是仓库里的瓷砖样品，一份样品可以反复贴到几百个格子里。
- **瓦片调色板（Tile Palette）** 是手里端着的调色盘，用来挑瓷砖样品和选画笔、橡皮擦等工具。

| 名称 | 在哪里找 | 职责 |
| --- | --- | --- |
| 网格（Grid） | 层级窗口（Hierarchy）中的父对象 | 规定格子的形状、间距和坐标换算，详见 [[Unity/13 网格布局与坐标 - Grid Layout and Coordinates|网格布局与坐标（Grid Layout and Coordinates）]]。多个地图层可以共用一个网格。 |
| 瓦片地图（Tilemap） | 地图层对象的检查器（Inspector） | 保存每个格子使用的瓦片资源引用，以及整层色调、锚点和方向。 |
| 瓦片地图渲染器（Tilemap Renderer） | 地图层对象的检查器（Inspector） | 把已经放置的瓦片绘制到画面上，控制渲染模式和绘制顺序。 |
| 瓦片资源（Tile Asset） | 项目窗口（Project） | 提供精灵（Sprite）、颜色和碰撞形状，可在多格或多层反复使用。 |
| 瓦片调色板（Tile Palette） | 窗口 → 2D → 瓦片调色板（Window → 2D → Tile Palette） | 选取瓦片资源、绘制工具和当前要编辑的目标地图层。 |

### 创建第一张瓦片地图/Creating Your First Tilemap

按以下步骤即可在场景中搭好最基础的瓦片地图结构：

1. 在顶部菜单选择 **游戏对象 → 2D 对象 → 瓦片地图（GameObject → 2D Object → Tilemap）**，然后选择一种格子布局。初次练习建议选择最常见的 **矩形（Rectangular）**。
2. 创建完成后，在层级窗口（Hierarchy）中可以看到自动生成了一个父对象 **Grid**，展开它，里面有一个子对象 **Tilemap**。
3. 选中子对象 **Tilemap**，在右侧的检查器（Inspector）中可以看到它已经自动挂载了 **瓦片地图（Tilemap）** 和 **瓦片地图渲染器（Tilemap Renderer）** 两个组件。
4. 如果你想把地面、墙壁、前景装饰分开管理（例如地面无碰撞、墙壁有碰撞，且都能对齐同一套格子），只需在层级窗口（Hierarchy）中**先选中父对象 Grid**，再右键选择 **2D 对象 → 瓦片地图 → 矩形（2D Object → Tilemap → Rectangular）**。这样新建的地图层会自动成为同一个 `Grid` 的子对象，共用一套格坐标系。

## 瓦片地图检查器属性/Tilemap Inspector Properties

选中任意一个地图层子对象，在检查器（Inspector）的 **瓦片地图（Tilemap）** 组件上可以看到以下属性：

| 字段 | 作用 |
| --- | --- |
| 动画帧率（Animation Frame Rate） | 整层瓦片动画的播放速率倍率。默认为 `1`；设为 `2` 时以原速两倍播放，设为 `0` 时暂停动画。 |
| 颜色（Color） | 整层的叠加色调（乘法混合）。默认为纯白（RGBA 全满），保持瓦片原有的颜色不变；改为浅灰色可让整层变暗。 |
| 瓦片锚点（Tile Anchor） | 以格子尺寸为单位表示瓦片在格内的偏移，默认为 `(0.5, 0.5, 0)`（即格子的正中心），同时决定逻辑格心位置。 |
| 方向（Orientation） | 设置瓦片平铺在哪个平面及朝向，2D 游戏默认 `XY` 平面；若在 3D 地面铺设可选 `XZ`，也可选择自定义（Custom）。 |
| 位置、旋转与缩放（Position / Rotation / Scale） | 仅在方向（Orientation）设为自定义（Custom）时显示，用于微调瓦片的局部变换矩阵。 |
| 信息（Info） | 点击展开后，只读列出这一层当前用到了哪些瓦片（Tiles）和精灵（Sprites），方便排查资源引用。 |

### 分清三个层级的颜色设置/Three Levels of Color Settings

新手改瓦片颜色时常会疑惑“为什么改了颜色所有格子都变了，或者改了没反应”。这是因为颜色控制分为三个层级，范围从小到大互不相同：

1. **单格颜色**：在场景视图（Scene）中，借助瓦片调色板（Tile Palette）里的 **选择工具（Select Tool）** 点中某一格，在检查器（Inspector）可以看到该格单独的颜色（Color）和变换（Transform）。前提是该格的 **锁定颜色（Lock Color）** 未勾选，否则无法单独改色。
2. **瓦片资源颜色**：在项目窗口（Project）中选中某个瓦片资源（Tile Asset），修改它的颜色（Color）会影响**所有引用该资源的格子**。
3. **整层颜色**：选中层级窗口（Hierarchy）里的地图层对象，修改瓦片地图（Tilemap）组件上的颜色（Color），会统一叠乘到**这一层的所有格子**上。

**动手验证**：把同一份瓦片资源刷到地图上的相邻两格，先选中地图层把整层颜色（Color）调成淡蓝，观察两格同时变蓝；恢复纯白后，再用选择工具（Select Tool）只选中其中一格，取消勾选锁定颜色（Lock Color）并把单格颜色改成红色，观察只有这一格变红。

## 瓦片地图组件属性/Tilemap Component Properties

在脚本中获取了 `Tilemap` 组件引用后（需引入 `using UnityEngine.Tilemaps;`），可以读写以下常用属性来查询或调整整层配置：

| 属性 | 类型 | 读写权限 | 用途与说明 |
| --- | --- | --- | --- |
| 布局网格（`layoutGrid`） | `Grid` | 只读 | 获取该地图层所属的父级 `Grid` 组件；若对象不在任何 `Grid` 下则返回 `null`。 |
| 瓦片锚点（`tileAnchor`） | `Vector3` | 可读写 | 格内锚点偏移，影响 `GetCellCenterWorld` 等格心计算结果。 |
| 整层色调（`color`） | `Color` | 可读写 | 运行时修改整张地图层的叠加颜色，常用于昼夜变暗或受击闪烁。 |
| 动画帧率（`animationFrameRate`） | `float` | 可读写 | 运行时调整整层动态瓦片的播放倍速。 |
| 方向与方向矩阵（`orientation` / `orientationMatrix`） | `Tilemap.Orientation` / `Matrix4x4` | 可读写 | 读写瓦片所在平面方向，以及在 `Custom` 模式下的自定义变换矩阵。 |

## 新手常见误区/Common Pitfalls

- **把多个地图层建成了多个独立的 Grid**：如果在层级窗口（Hierarchy）未选中现有 `Grid` 时直接通过顶部菜单新建瓦片地图，Unity 会新建另一个独立的 `Grid` 父对象。如果两个 `Grid` 的位置或格子大小（Cell Size）不小心被改得不一致，地面层和墙壁层就会错位。建议同一张地图的所有图层都挂在同一个 `Grid` 下。
- **直接修改子对象 Tilemap 的缩放（Scale）来调格子大小**：新手常想把地图放大两倍就直接改 `Tilemap` 的 `Transform.localScale`。这容易导致格子坐标换算与碰撞体尺寸混乱。调整格子大小应优先修改父对象 **Grid** 组件上的 **格子尺寸（Cell Size）**，或者检查精灵（Sprite）导入设置中的 **每单位像素数（Pixels Per Unit）**。
- **忘记给瓦片地图区分渲染顺序**：同一个 `Grid` 下建了“地面”和“墙体”两层后，如果两层的渲染顺序完全相同，画面可能会互相遮挡。应通过瓦片地图渲染器（Tilemap Renderer）调整渲染层（Sorting Layer）或层内顺序（Order in Layer），详见 [[Unity/17 瓦片地图渲染 - Tilemap Rendering|瓦片地图渲染（Tilemap Rendering）]]。
- **在脚本里写了 `Tilemap` 却报找不到类型**：`Tilemap` 和 `TileBase` 并不在 `UnityEngine` 根命名空间里，必须在脚本开头加上 `using UnityEngine.Tilemaps;`。

## 相关主题/Related Topics

- [[Unity/13 网格布局与坐标 - Grid Layout and Coordinates|网格布局与坐标（Grid Layout and Coordinates）]]
- [[Unity/15 瓦片资源 - Tile Assets|瓦片资源（Tile Assets）]]
- [[Unity/16 瓦片调色板与绘制 - Tile Palette and Painting|瓦片调色板与绘制（Tile Palette and Painting）]]
- [[Unity/17 瓦片地图渲染 - Tilemap Rendering|瓦片地图渲染（Tilemap Rendering）]]
- [[Unity/18 瓦片地图碰撞 - Tilemap Collision|瓦片地图碰撞（Tilemap Collision）]]
- [[Unity/19 瓦片查询与遍历 - Tilemap Queries and Iteration|瓦片查询与遍历（Tilemap Queries and Iteration）]]
- [[Unity/20 瓦片修改与刷新 - Tilemap Editing and Refresh|瓦片修改与刷新（Tilemap Editing and Refresh）]]

资料依据为 Unity 2021.3 的 Tilemap 手册与脚本 API。
