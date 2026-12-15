# 瓦片查询与遍历/Tilemap Queries and Iteration

## 先挑一个你百分之百知道答案的格子/Start with a Known Cell

在默认矩形 Tilemap 上只画一个格。用 Select 工具找到它，若地址是 `(0,0,0)`，就在场景里另建空对象 Reader，Position 填 `(0.5,0.5,0)`。其他格子按 [[Codex output/Unity/13 网格布局与坐标 - Grid Layout and Coordinates#获取格心世界坐标/GetCellCenterWorld|相同换算]] 处理。

`map = null` 给字段一个初始的空值，接下来需要你在编辑器提供地图。把下方 `TilemapReadExample` 挂到 Reader，Map 拖进画过的那一层。运行时第一行先认坐标，再看冒号后的名字。停止，把 Reader 的 X 加 1，第二次运行应该报告隔壁为空。

> [!tip]- 结果没对上时，先看这里
> 日志说空时别急着改 GetTile。若地址不对，检查世界位置和格心。若地址正确，点一下 Map 引用定位目标图层。只有这两项都对，再检查图层上的瓦片。

瓦片查询回答某格用了什么、某范围有多少瓦片，或某种资源是否已使用。开始前先取得瓦片地图（Tilemap）组件引用。已知世界位置时先做 [[Codex output/Unity/13 网格布局与坐标 - Grid Layout and Coordinates#世界坐标转格坐标/WorldToCell|坐标换算（Grid Layout and Coordinates）]]。

## 读取单格瓦片/GetTile

读取瓦片（GetTile）接收一个格坐标（Vector3Int），返回该格的瓦片资源引用（TileBase），空格返回空引用（null）。例如 `TileBase tile = tilemap.GetTile(new Vector3Int(0, 0, 0));` 查询格地址 `(0, 0, 0)`。要判断格子是否占用，可以调用占用检查（HasTile）。要区分使用相同精灵（Sprite）的不同瓦片，可以取得各自的瓦片资源引用再比较。需要取得特定瓦片类型时，可调用带类型参数的读取方法（GetTile<T>）。

## 格坐标范围与遍历/cellBounds and allPositionsWithin

格坐标范围（cellBounds）返回整数包围盒（BoundsInt）。可以读取它的最小坐标（min）和范围尺寸（size）。从每一轴的最小坐标开始，到最小坐标加尺寸之前，都是候选地址。例如最小坐标是 `(-1, 0, 0)`、尺寸是 `(3, 2, 1)` 时，X 为 `-1` 到 `1`，Y 为 `0` 到 `1`，Z 为 `0`。

范围遍历（allPositionsWithin）会给出包围盒内所有格地址。铺成两行两列后擦掉一格，包围盒仍可覆盖四个地址，其中空格的读取瓦片（GetTile）会得到 `null`。需要查已铺内容时，用 [[Codex output/CSharp/08 循环语句 - Loops#遍历集合/foreach Loop|集合遍历（foreach）]] 对候选地址逐一调用读取瓦片（GetTile）或占用检查（HasTile）。枚举范围不包含各轴的上限。任一轴长度为零时，范围内没有可枚举的格地址。

## 地图范围属性/Bounds Properties

| 属性 | 类型 | 用途 |
| --- | --- | --- |
| 原点与尺寸（origin / size） | `Vector3Int`，可读写 | 范围起点和各轴的格数。 |
| 格坐标范围（cellBounds） | `BoundsInt`，只读 | 用于枚举候选地址。 |
| 局部包围范围（localBounds） | `Bounds`，只读 | 在局部空间中查看地图范围。 |

## 读取和查找瓦片/Tile Queries

| 需求 | 方法 | 结果 |
| --- | --- | --- |
| 读一格或判断占用（Cell Query） | `GetTile`、`GetTile<T>`、`HasTile` | 瓦片资源引用、指定类型的资源，或是否有瓦片。 |
| 查某资源是否使用（Find Tile Asset） | `ContainsTile` | 地图是否用了指定瓦片资源。 |
| 成批读块（Block Query） | `GetTilesBlock`、`GetTilesBlockNonAlloc` | 读取一个整数包围盒内的瓦片。后者写到调用方提供的数组。 |
| 读给定起止范围（Range Query） | `GetTilesRangeCount`、`GetTilesRangeNonAlloc` | 获取瓦片数，或将地址与瓦片写入两个给定数组，包含起止地址。 |
| 查不同资源（Used Assets） | `GetUsedTilesCount`、`GetUsedTilesNonAlloc`、`GetUsedSpritesCount`、`GetUsedSpritesNonAlloc` | 查询不同资源的数量或内容。同一种瓦片铺满四格时，瓦片资源数是一个。 |
| 查格子表现（Tile Appearance and Collision） | `GetSprite`、`GetColor`、`GetTransformMatrix`、`GetTileFlags`、`GetColliderType` | 取得单格当前的精灵、颜色、变换、标记或碰撞体类型。 |
| 查瓦片关联对象（Tile GameObjects） | `GetObjectToInstantiate`、`GetInstantiatedObject` | 取得瓦片指定的生成模板，或它已生成的实例。 |

要成批取得瓦片和其格坐标时，可以先用范围计数（GetTilesRangeCount）查询所需的数组长度，再用范围填入数组（GetTilesRangeNonAlloc）把地址和值分别写入对应数组。

## 最小读取示例/Minimal Read Example

准备一个瓦片地图（Tilemap），刷一格并留出相邻空格。用游戏对象 → 创建空对象（GameObject → Create Empty）建一个查询对象。将以下代码保存为 `TilemapReadExample.cs` 并挂上。在检查器（Inspector）的地图字段（Map）拖入要查询的地图，再把查询对象移动到已刷格的中心。

```csharp
using UnityEngine;
using UnityEngine.Tilemaps;

public class TilemapReadExample : MonoBehaviour
{
    [SerializeField] private Tilemap map = null;

    private void Start()
    {
        Vector3Int cell = map.WorldToCell(transform.position);
        TileBase tile = map.GetTile(cell);

        if (tile == null)
        {
            Debug.Log($"Empty cell at {cell}", this);
            return;
        }

        Debug.Log($"{cell}: {tile.name}", this);
    }
}
```

按播放（Play），在控制台（Console）核对格地址和瓦片资源名。停止运行，把查询对象移到同一地图的空格，再运行时应看到 `Empty cell at ...`。

资料依据为 Unity 2021.3 的 Tilemap 和 BoundsInt 查询 API。
