---
domain: Unity
type: concept
status: done
tags: [Unity, 游戏引擎]
---

# 网格布局与坐标/Grid Layout and Coordinates

做战棋、推箱子、种田、迷宫或 2D 瓦片地图游戏时，我们的地图天然是由一个个整齐的“格子”拼出来的。如果只用连续的小数世界坐标去算角色在哪一格（比如“X 在 1.0 到 2.0 之间、Y 在 3.0 到 4.0 之间，还要算上地图偏移和格子大小”），代码很快就会变成一团算不清的加减乘除。

Unity 的**网格（Grid）**组件就是专门帮你管“格子尺寸、排列形状以及格子与世界坐标换算”的大管家。你只需要问它“某个世界点落在第几格”或者“第 `(3, 2)` 格的中心点在世界哪里”，它就能精确给出答案。

**何时需要它**：只要你的游戏涉及格子地图、瓦片地图（Tilemap）、按格移动棋子/角色，或用鼠标点击选中某一个格子，都需要使用网格布局与坐标换算。

**适用版本与前置条件**：本文基于 Unity 2021.3。`Grid` 是内置组件；若要搭配瓦片地图（Tilemap）使用，需确认项目已安装内置的 `2D Tilemap Editor` 包（2D 模板项目默认自带）。通过顶部菜单游戏对象 → 2D 对象 → 瓦片地图 → 矩形（GameObject → 2D Object → Tilemap → Rectangular）即可一键创建带有 `Grid` 父对象和 `Tilemap` 子对象的完整结构。

## 网格字段/Grid Properties

选中场景中的 `Grid` 对象，在检查器（Inspector）中可以看到控制格子形状的四个核心字段（均定义在网格布局基类 `GridLayout` 上）：

| 网格字段 | 对应代码属性 | 用途 |
| --- | --- | --- |
| 格子尺寸（Cell Size） | `cellSize` | 单个格子的宽、高、深（默认 `(1, 1, 0)`），按美术素材比例调整。 |
| 格子间距（Cell Gap） | `cellGap` | 相邻两个格子之间的额外缝隙（默认 `(0, 0, 0)`）。允许填负值让相邻格紧贴甚至重叠，但负值幅度超过对应轴的格子尺寸时，编辑器会自动限制在格子尺寸范围内。 |
| 格子布局（Cell Layout） | `cellLayout` | 格子排列形状：矩形（`Rectangle`）、六边形（`Hexagon`）、等距（`Isometric`）或等距 Z 转 Y（`Isometric Z as Y`，会把格坐标的 Z 映射到局部 Y 用于表现高度）。 |
| 格子换轴（Cell Swizzle） | `cellSwizzle` | 坐标换算时重排 X、Y、Z 轴顺序（2D 常用默认的 `XYZ`）。 |

## 格坐标与世界坐标/Cell and World Coordinates

这是初学者最容易混淆的一对概念。用**国际象棋棋盘**来打个比方就能秒懂：

| 坐标类型 | C# 类型 | 棋盘类比 | 含义 |
| --- | --- | --- | --- |
| **格坐标（Cell Position）** | `Vector3Int`（三维整数向量） | “第 3 列、第 2 行”的格子编号 `(3, 2, 0)` | 网格里的**整数地址**，只关心是哪一格，没有小数。 |
| **局部坐标（Local Position）** | `Vector3`（三维浮点向量） | 相对棋盘左下角量出来的厘米数 | 相对 `Grid` / `Tilemap` 自身变换组件的位置。 |
| **世界坐标（World Position）** | `Vector3`（三维浮点向量） | 棋盘摆在房间地板上的绝对位置 | 相对整个 Unity 场景原点 `(0, 0, 0)` 的实际空间位置。 |

### 为什么放棋子不能直接用格坐标/Why Not Use Cell Coordinates Directly

假设你的棋盘（`Grid`）摆在世界原点 `(0, 0, 0)`，格子尺寸是 `1 × 1`：
- 格坐标 `(0, 0, 0)` 指的是从 `(0, 0)` 到 `(1, 1)` 这整块正方形区域。
- 如果你直接把格坐标 `(0, 0, 0)` 赋给棋子的 `transform.position`，棋子会被摆在 `(0, 0)`——也就是**四块格子的左下角交点线**上，看起来像是压线歪了一半！
- 更糟的是，一旦你把棋盘 `Grid` 整体向右挪了 5 个单位，或者把格子尺寸改成了 `2 × 2`，格坐标 `(1, 0, 0)` 依然是 `(1, 0, 0)`，但它在世界里真正的中心点其实已经变成了 `(8, 1, 0)`。

因此：**记录逻辑位置（谁占了哪一格）用格坐标 `Vector3Int`；真正摆放物体到画面中（设置 `transform.position`）必须换算成世界坐标 `Vector3`**。下文示例中的 `tilemap` 代表一个已取得的 [[Unity/14 瓦片地图 - Tilemap|瓦片地图（Tilemap）]] 组件引用（它继承自 `GridLayout`，因此既可以通过 `grid` 调用，也可以直接通过 `tilemap` 调用坐标换算方法）。

## 世界坐标转格坐标/WorldToCell

当你想知道“角色当前站在哪一格”或“鼠标点击的世界位置落在了哪一格”时，调用 `WorldToCell`：

- **调用对象**：`Grid` 组件或 `Tilemap` 组件（方法定义在它们的共同基类 `GridLayout` 上）。
- **参数**：`Vector3 worldPosition`（世界空间中的坐标点）。
- **返回值**：`Vector3Int`（该点落入的整数格坐标）。
- **边界**：它会自动把 `Grid` 的位置偏移、旋转、缩放和 `Cell Size` 全都算进去。如果要比较两个物体是否在同一个格子里，务必使用**同一个** `Grid` 或 `Tilemap` 组件来转换它们的位置。

```csharp
// 查询当前对象所在的世界位置对应哪个格子
Vector3Int cell = tilemap.WorldToCell(transform.position);
```

## 获取格心世界坐标/GetCellCenterWorld

当你手里有一个格坐标（比如想把棋子放到 `(2, 1, 0)` 这一格正中间），应调用 `GetCellCenterWorld`：

- **调用对象**：`Grid` 组件或 `Tilemap` 组件（定义在 `GridLayout` 基类上）。
- **参数**：`Vector3Int position`（目标格坐标）。
- **返回值**：`Vector3`（依据瓦片锚点 Tile Anchor 算出的该格逻辑中心点的世界坐标）。
- **与相近方法的对比**：
  - `GetCellCenterWorld(cell)`：返回格子的**逻辑中心点**的世界坐标（在默认 1×1 矩形网格中，`(0, 0, 0)` 格返回 `(0.5, 0.5, 0)`）——**摆放棋子/角色最常用**。
  - `CellToWorld(cell)`：返回格子的**参考角点（矩形网格里是左下角）** 的世界坐标（`(0, 0, 0)` 格返回 `(0, 0, 0)`），适合对齐格子边界或画框。
  - `GetCellCenterLocal(cell)`：返回格子逻辑中心点相对于地图的**局部坐标**。

### 动手验证：把棋子精准吸附到格心/Hands-On Verification

1. 点击游戏对象 → 2D 对象 → 瓦片地图 → 矩形（GameObject → 2D Object → Tilemap → Rectangular），场景里会生成 `Grid` 和子对象 `Tilemap`。
2. 创建一个 2D 圆形对象改名为 `ChessPiece`，把它的 `Position` 故意拖到一个歪歪扭扭的位置，例如 `(2.8, 1.3, 0)`。
3. 新建脚本 `SnapToGridCenter.cs`，写入以下完整代码并挂到 `ChessPiece` 上：

```csharp
using UnityEngine;
using UnityEngine.Tilemaps;

public class SnapToGridCenter : MonoBehaviour
{
    [SerializeField] private Tilemap tilemap;

    private void Start()
    {
        if (tilemap == null)
        {
            Debug.LogWarning("请先在检查器里拖入场景中的 Tilemap！", this);
            return;
        }

        // 1. 先算当前世界坐标落在哪一格
        Vector3Int cell = tilemap.WorldToCell(transform.position);
        // 2. 再算这一格正中心的世界坐标
        Vector3 centerWorld = tilemap.GetCellCenterWorld(cell);
        // 3. 把棋子精准移到格心
        transform.position = centerWorld;

        Debug.Log("原始位置落入格坐标：" + cell + "，已吸附到格心世界坐标：" + centerWorld, this);
    }
}
```

4. 把层级窗口（Hierarchy）里的 `Tilemap` 拖进 `ChessPiece` 检查器的 `Tilemap` 槽位，点击播放（Play）进入运行模式（Play Mode）。

**预期结果**：`ChessPiece` 自动跳到 `(2.5, 1.5, 0)` 正好居中落在 `(2, 1, 0)` 格内，控制台（Console）输出 `原始位置落入格坐标：(2, 1, 0)，已吸附到格心世界坐标：(2.50, 1.50, 0.00)`。

## 新手常见误区/Common Pitfalls

- **把格坐标直接赋给 `transform.position`**：写 `transform.position = cell;` 不仅会让棋子歪在格子左下角交点线上，还会完全忽略 `Grid` 的位置偏移和 `Cell Size` 缩放。摆放对象到格子正中，统一用 `GetCellCenterWorld(cell)`。
- **混用 `CellToWorld` 和 `GetCellCenterWorld`**：在矩形网格中，`CellToWorld` 返回的是格子左下角点，用它放角色会导致角色整体往左下角偏半个格子。
- **拿不同 `Grid` 算出来的格坐标直接比较**：如果场景里有两个位置或格子大小不同的 `Grid`，同一个 `(1, 1, 0)` 代表的是完全不同的两个地点。同一套棋盘逻辑必须统一使用同一个 `Grid`（或其下的 `Tilemap`）进行换算。

资料依据为 Unity 2021.3 的 Grid 手册及 GridLayout 与 Tilemap 坐标转换脚本 API。
