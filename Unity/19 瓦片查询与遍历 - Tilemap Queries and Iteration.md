---
domain: Unity
type: concept
status: done
tags: [Unity, 游戏引擎]
---

# 瓦片查询与遍历/Tilemap Queries and Iteration

用瓦片调色板（Tile Palette）把地图画好之后，游戏逻辑往往需要“读懂”这张地图：比如玩家脚下这一格是不是草地、前方那格有没有墙挡路、整张地图里一共铺了多少格可占领领地、某种特殊地块是否还存在。

**瓦片查询与遍历（Tilemap Queries and Iteration）** 就是通过 C# 脚本向 `Tilemap` 组件提问的方法集合：既可以精准查“某一格是什么”，也可以按矩形范围把整张地图扫描一遍。

**什么时候用**：凡是游戏规则依赖格子内容时——例如判断能否移动到目标格、统计地图上所有资源点位置、初始化寻路网格或检查胜利条件——都需要用到瓦片查询与遍历。

**前提与环境**：本页以 **Unity 2021.3** 为参考，依赖 **2D 瓦片地图编辑器（2D Tilemap Editor）**。在脚本中操作 `Tilemap`、`TileBase` 之前，必须在文件顶部引入 `using UnityEngine.Tilemaps;`，并通过 `[SerializeField]` 或 `GetComponent<Tilemap>()` 拿到目标地图层的组件引用。如果手里只有世界坐标（如角色位置或鼠标点击点），需要先用 [[Unity/13 网格布局与坐标 - Grid Layout and Coordinates#世界坐标转格坐标/WorldToCell|世界坐标转格坐标（WorldToCell）]] 把它换算成整数格坐标（`Vector3Int`）。

## 读取单格瓦片/GetTile

最常用的查询是问“某个整数格坐标上放了什么瓦片”。

- **调用对象**：`Tilemap` 组件实例（如 `map`）。
- **常用方法**：
  - `TileBase GetTile(Vector3Int position)`：传入格坐标（`Vector3Int`），返回该格的瓦片资源引用（`TileBase`）；如果这一格是空的，返回 `null`。
  - `T GetTile<T>(Vector3Int position) where T : TileBase`：带泛型参数的版本，用于把该格直接转成具体的瓦片子类（例如 `Tile` 或自定义瓦片类）；如果格子为空或类型不匹配，返回 `null`。
  - `bool HasTile(Vector3Int position)`：只关心“这一格有没有放瓦片”而不关心具体是哪份资源时使用，有瓦片返回 `true`，空格返回 `false`。

```csharp
Vector3Int cell = new Vector3Int(0, 0, 0);
TileBase tile = map.GetTile(cell);
bool occupied = map.HasTile(cell);
```

如果要判断这一格是不是某种特定地形（即便两种地形用了同一张精灵图），可以在脚本里序列化保存那份目标瓦片资源引用（如 `roadTile`），再比较 `tile == roadTile`。

## 格坐标范围与遍历/cellBounds and allPositionsWithin

很多时候我们不知道瓦片具体画在哪些坐标上，而是想把“整张地图画过瓦片的所有格子”都扫一遍。这时要用到两个配合属性：

- **`cellBounds`**（返回类型 `BoundsInt`，只读）：表示当前地图层涵盖的最小整数矩形包围盒。可以通过 `cellBounds.min` 读出起点坐标，通过 `cellBounds.size` 读出各轴跨度（X、Y、Z 方向各有几格）。
- **`allPositionsWithin`**（`BoundsInt` 上的属性）：提供一个可枚举序列，依次给出包围盒里的每一个整数格坐标（`Vector3Int`），可以直接配合 [[CSharp/08 循环语句 - Loops#遍历集合/foreach Loop|集合遍历（foreach）]] 使用。

**范围边界规则**：

- 包围盒在每个轴上采用**左闭右开**区间 `[min, min + size)`，也就是**包含最小值，不包含最大值（`min + size`）**。
- 举例：如果 `min` 是 `(-1, 0, 0)`、`size` 是 `(3, 2, 1)`，那么：
  - X 轴依次取 `-1, 0, 1`（共 3 个）
  - Y 轴依次取 `0, 1`（共 2 个）
  - Z 轴只取 `0`（共 1 个）
- 如果任意一轴的 `size` 为 `0`（例如一张从未画过任何瓦片的空地图），`allPositionsWithin` 不会产出任何坐标。
- **重要特性**：`cellBounds` 只是一个外接矩形框，框内可能夹杂着空格！比如铺了 `2 × 2` 共四格后擦掉其中一格，`cellBounds` 依然覆盖四个格坐标，遍历到空格时 `GetTile(pos)` 会返回 `null`。因此遍历时务必先用 `HasTile(pos)` 或判空 `tile != null` 过滤掉空格。

## 地图范围属性/Bounds Properties

| 属性 | 类型 | 读写权限 | 用途与边界说明 |
| --- | --- | --- | --- |
| 原点与尺寸（`origin` / `size`） | `Vector3Int` | 可读写 | 地图内部格范围的起点坐标与各轴格数；修改后通常配合 `ResizeBounds()` 生效。 |
| 格坐标范围（`cellBounds`） | `BoundsInt` | 只读 | 由 `origin` 和 `size` 组成的整数包围盒，最常用于配合 `allPositionsWithin` 遍历候选格坐标。 |
| 局部包围范围（`localBounds`） | `Bounds` | 只读 | 以地图层对象自身局部空间（米/世界单位）表示的浮点包围盒，适合做视野或相机边界计算。 |

## 读取和查找瓦片/Tile Queries

除了单格读取和包围盒遍历，`Tilemap` 还提供了一整套查询方法，按场景选用即可：

| 需求 | 方法 | 参数与返回值说明 |
| --- | --- | --- |
| 读一格或判断占用（Cell Query） | `GetTile`、`GetTile<T>`、`HasTile` | 传入 `Vector3Int` 格坐标；返回 `TileBase`、`T` 或 `bool`。 |
| 查某资源是否使用（Find Tile Asset） | `ContainsTile(TileBase tileAsset)` | 传入目标瓦片资源，返回 `bool`，判断整张地图层是否至少有一格用了它。 |
| 成批读块（Block Query） | `GetTilesBlock(BoundsInt bounds)`、`GetTilesBlockNonAlloc(BoundsInt bounds, TileBase[] tiles)` | 一次性读取矩形包围盒内所有格子的瓦片数组；`NonAlloc` 版本直接写入调用方预先准备好的数组，避免高频分配内存。 |
| 读给定起止范围（Range Query） | `GetTilesRangeCount(Vector3Int start, Vector3Int end)`、`GetTilesRangeNonAlloc(Vector3Int start, Vector3Int end, Vector3Int[] positions, TileBase[] tiles)` | 按起止格坐标（**包含起止点**）查询有效瓦片数量，或将非空格的坐标与瓦片批量填入两个数组。 |
| 查不同资源（Used Assets） | `GetUsedTilesCount`、`GetUsedTilesNonAlloc`、`GetUsedSpritesCount`、`GetUsedSpritesNonAlloc` | 查询地图上用到了多少**种**不同的瓦片资源或精灵（注意：同一种草地铺满 4 格，种类数计为 `1`）。 |
| 查格子表现（Tile Appearance and Collision） | `GetSprite`、`GetColor`、`GetTransformMatrix`、`GetTileFlags`、`GetColliderType` | 传入格坐标 `Vector3Int`，分别取得该格当前的精灵、颜色、变换矩阵、锁定标记或碰撞体类型。 |
| 查瓦片关联对象（Tile GameObjects） | `GetObjectToInstantiate`、`GetInstantiatedObject` | 取得瓦片配置中要实例化的预制件模板，或该格已经在场景里生成的实例对象。 |

**批量读取小技巧**：当你想一次性拿到某一范围里所有非空瓦片及其坐标时，可以先调用 `int count = map.GetTilesRangeCount(start, end);` 知道需要多长的数组，再按 `count` 创建 `Vector3Int[]` 和 `TileBase[]`，交给 `map.GetTilesRangeNonAlloc(start, end, positions, tiles)` 一次性填满。

## 最小读取示例/Minimal Read Example

下面通过一个完整脚本同时演示**单格查询**和**全图遍历统计**。

### 准备工作与挂载步骤/Setup and Attachment Steps

1. 在场景中准备一张已铺设若干瓦片的瓦片地图（例如刷 3 格草地，旁边留出空白格）。
2. 在顶部菜单选择 **游戏对象 → 创建空对象（GameObject → Create Empty）**，重命名为 `TilemapReader`。
3. 在项目窗口（Project）中创建 C# 脚本 `TilemapReadExample.cs`，写入下方完整代码，然后把它挂载到 `TilemapReader` 上。
4. 选中 `TilemapReader`，在检查器（Inspector）中把场景里的瓦片地图对象拖入 **Map** 槽位。
5. 用移动工具把 `TilemapReader` 摆放到某一格已刷瓦片的中心附近。

```csharp
using UnityEngine;
using UnityEngine.Tilemaps;

public class TilemapReadExample : MonoBehaviour
{
    [SerializeField] private Tilemap map;

    private void Start()
    {
        if (map == null)
        {
            Debug.LogWarning("请在检查器（Inspector）中先拖入 Tilemap 引用。", this);
            return;
        }

        // 1. 单格查询：把当前对象的世界坐标转成格坐标，再读该格瓦片
        Vector3Int cell = map.WorldToCell(transform.position);
        TileBase tile = map.GetTile(cell);

        if (tile == null)
        {
            Debug.Log($"Empty cell at {cell}", this);
        }
        else
        {
            Debug.Log($"{cell}: {tile.name}", this);
        }

        // 2. 全图遍历：收紧边界后统计非空格数量
        map.CompressBounds();
        int nonEmptyCount = 0;

        foreach (Vector3Int pos in map.cellBounds.allPositionsWithin)
        {
            if (map.HasTile(pos))
            {
                nonEmptyCount++;
            }
        }

        Debug.Log($"地图边界 {map.cellBounds} 中共有 {nonEmptyCount} 格有效瓦片。", this);
    }
}
```

### 预期现象/Expected Result

- 点击 **播放（Play）** 后，打开控制台（Console）：
  - 第一条日志会输出类似 `(0, 0, 0): GrassTile`（显示当前格坐标和该格瓦片资源名）。
  - 第二条日志会输出收紧后的边界范围以及有效瓦片总数（例如 `共有 3 格有效瓦片`）。
- 退出运行模式，把 `TilemapReader` 移到同一地图的空白格上，再次运行，第一条日志会变为 `Empty cell at ...`。

## 新手常见误区/Common Pitfalls

- **擦除瓦片后直接读 `cellBounds`，发现范围没有自动缩小**：为了性能，当你用橡皮擦或代码清空地图边缘的瓦片时，`Tilemap` 不会自动收缩 `cellBounds`，导致包围盒里残留大量空坐标，遍历时会白白多跑很多次循环。需要精确边界时，务必在读取 `cellBounds` 之前先调用一次 `map.CompressBounds()`。
- **遍历 `allPositionsWithin` 时忘记判空，导致空引用异常（`NullReferenceException`）**：包围盒是矩形的，只要地图不是严丝合缝的实心矩形，遍历中就一定会遇到空格，此时 `GetTile(pos)` 返回 `null`。直接访问 `tile.name` 会立刻报错，必须先判断 `if (tile == null) continue;` 或先用 `HasTile(pos)` 检查。
- **直接把 `transform.position` 强转成 `Vector3Int` 当作格坐标**：如果 `Grid` 的位置不在原点、或者格子尺寸不是 `1`、或者坐标是负数（`(int)-0.5f` 在 C# 里会向零截断成 `0`，而网格里 `-0.5` 应该属于 `-1` 格），直接强转一定出错。永远应该使用 `map.WorldToCell(worldPos)` 做换算。
- **在脚本里漏写 `using UnityEngine.Tilemaps;`**，导致编译器报错找不到 `Tilemap` 或 `TileBase`。

资料依据为 Unity 2021.3 的 Tilemap 和 BoundsInt 查询 API。
