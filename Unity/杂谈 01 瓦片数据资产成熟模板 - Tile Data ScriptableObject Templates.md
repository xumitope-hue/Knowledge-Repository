---
domain: Unity
type: misc
status: done
tags: [Unity, 游戏引擎, 杂谈]
---

# 瓦片数据资产成熟模板/Tile Data ScriptableObject Templates

在用瓦片地图（Tilemap）开发战棋、潜行或策略游戏时，画完地图只是第一步。代码很快就会遇到一连串规则问题：“角色脚下这格能不能走？”“踩上去消耗几点行动力（AP）？”“这格墙挡不挡守卫视线？”“这格地雷踩上去会不会报警？”

如果把这些判断全写成一堆 `if (tile.name == "Wall_01" || tile.name == "Wall_02")`，只要美术多画一张新墙贴图，或者想把厚地毯的消耗从 `1` 改成 `2`，就得到处翻代码修改，非常脆弱。更成熟的做法，是用 [[Unity/27 脚本化对象 - ScriptableObject|脚本化对象（ScriptableObject）]] 把**美术外观（`TileBase`）**和**游戏规则（`TileData`）**拆开：美术只管用普通瓦片或规则瓦片（Rule Tile）画图，规则全部收口到可复用的 `.asset` 数据资产里。

本篇杂谈给出一套可直接套用到实战项目里的**瓦片数据资产成熟模板**，重点讲清四个问题：
1. 瓦片系统里的**层（Layer）**该怎么设计，避免把逻辑层、物理层和渲染层混为一谈。
2. **基类与子类**的职责边界怎么划，什么时候直接新建 `.asset`，什么时候才值得继承。
3. 不同瓦片数据的 **4 种标准赋值方法**（字段默认值、检查器填值、子类 `Reset()`、编辑器 `OnValidate()`）。
4. 管理器如何用字典把基类和子类资产统一查出来使用。

> **前置建议**：阅读前建议先了解 [[Unity/14 瓦片地图 - Tilemap|瓦片地图（Tilemap）]]、[[Unity/15 瓦片资源 - Tile Assets|瓦片资源（Tile Assets）]]、[[Unity/19 瓦片查询与遍历 - Tilemap Queries and Iteration|瓦片查询与遍历（Tilemap Queries and Iteration）]]、[[Unity/27 脚本化对象 - ScriptableObject|脚本化对象（ScriptableObject）]] 以及 [[CSharp/杂谈 02 标准脚本代码结构 - Standard Script Structure|标准脚本代码结构（Standard Script Structure）]]。

## 整体结构总览/Architecture Overview

在动笔写代码前，先看清“美术瓦片 → 数据资产（基类/子类）→ 运行时查询”的整体关系：

```mermaid
classDiagram
    class ScriptableObject
    class TileData {
        +TileLayer Layer
        +string TileName
        +IReadOnlyList~TileBase~ Tiles
        +bool IsWalkable
        +int ApCost
        +bool BlocksVision
        #Reset()
        #OnValidate()
    }
    class HazardTileData {
        +int NoiseLevel
        +int DamageOnEnter
        +bool TriggersAlarm
        #Reset()
    }
    class MarkerTileData {
        +TileMarkerKind MarkerKind
        #Reset()
    }
    ScriptableObject <|-- TileData
    TileData <|-- HazardTileData
    TileData <|-- MarkerTileData
```

运行时查询的数据流向如下：

```mermaid
flowchart LR
    CELL["格子坐标 Vector3Int"] -->|"Tilemap.GetTile(cell)"| TB["TileBase 美术瓦片<br/>(Tile / RuleTile)"]
    TB -->|"Dictionary&lt;TileBase, TileData&gt;"| TD["TileData 规则资产<br/>(基类或任意子类)"]
    TD -->|"通用规则"| BASE["读取 Layer / IsWalkable / ApCost / BlocksVision"]
    TD -->|"is HazardTileData"| SUB["读取子类专属字段<br/>NoiseLevel / TriggersAlarm"]
```

这样设计的核心优势是：**同一类地形哪怕有 10 张不同花色的贴图，也只需要共用 1 份 `.asset` 规则卡**；改一次数值，全图所有同款瓦片立刻同步生效。

## 瓦片中的三种“层”/Three Kinds of Layers in Tilemaps

初学者给瓦片加 `Layer` 字段时，最容易踩的坑是把 Unity 里三种名字都带“层”的概念混在一起。先把它们的职责边界划清：

| 层类型 | 代码中的常见类型 | 真正解决什么问题 | 归谁管理 |
| --- | --- | --- | --- |
| **逻辑地图层（Logical Tile Layer）** | 自定义枚举 `TileLayer` | 区分这张瓦片属于“地面”“墙体障碍”“危险区”还是“出生点标记”，决定多张 `Tilemap` 叠在一起时的规则查询顺序 | **`TileData` 资产与 `MapManager`** |
| **物理层（Physics Layer）** | Unity 内置 `LayerMask` 或单层 `int` | 决定 2D 碰撞体和射线检测（如视野射线、子弹命中）是否会撞到它 | Unity `GameObject.layer` 与物理查询 |
| **渲染层（Sorting Layer）** | `TilemapRenderer` 的 `Sorting Layer` / `Order in Layer` | 决定画面上谁盖住谁（例如墙遮住地面、角色站在地板上） | 场景/预制件里的 `TilemapRenderer` 组件（见 [[Unity/12 二维绘制顺序 - Sorting in 2D\|二维绘制顺序（Sorting in 2D）]]） |

**成熟模板的推荐做法**：
- 在 `TileData` 里**重点保存逻辑地图层（`TileLayer` 枚举）**，让代码明确知道每份数据归属哪一层规则。
- 渲染顺序留给预制件里的 `TilemapRenderer` 配，不要塞进 `TileData`（除非你的项目有动态改渲染层的特殊需求）。
- 只有当你需要根据瓦片类型做物理射线过滤时，才额外在需要物理交互的配置里引入 `LayerMask`。

### 定义逻辑地图层枚举/Defining the Logical TileLayer Enum

建议把枚举单独放在 `TileLayer.cs` 中，方便地图管理器与各类瓦片数据共用：

```csharp
namespace RunAndSteal
{
    /// <summary>
    /// 瓦片所属的逻辑地图层（数值也可代表默认叠加优先级）
    /// </summary>
    public enum TileLayer
    {
        Ground = 0,       // 基础地面：水泥地、木地板、厚地毯
        Hazard = 10,      // 地面附着危险/地形效果：碎玻璃、警报板、积水
        Obstacle = 20,    // 阻挡物：墙体、柱子、不可跨越的柜子
        Marker = 30,      // 策划标记层：友方出生点、撤离点、守卫刷新点（通常局内隐藏渲染）
    }
}
```

> **为什么枚举值写成 `0, 10, 20, 30` 而不是 `0, 1, 2, 3`？**  
> 这是一个很实用的工程习惯：以后万一想在 `Ground` 和 `Hazard` 之间插一个新层（比如 `Cover = 5` 低矮掩体层），可以直接写进空档里，**不会打乱已有 `.asset` 文件里序列化的整数值**！如果当初写成连续的 `0, 1, 2, 3`，往中间插一项会导致之前所有 `.asset` 的枚举选项集体错位。

## 基类模板：通用瓦片数据/Base Class Template: TileData

基类 `TileData` 存放**所有瓦片都具备的通用静态规则**。请把它单独保存为 `TileData.cs`（切记：每个继承 `ScriptableObject` 的类必须独立成同名 `.cs` 文件）。

以下代码沿用 [[CSharp/杂谈 02 标准脚本代码结构 - Standard Script Structure|标准脚本代码结构（Standard Script Structure）]] 的分区顺序：

```csharp
using System.Collections.Generic;
using UnityEngine;
using UnityEngine.Tilemaps;

namespace RunAndSteal
{
    /// <summary>
    /// 通用瓦片规则基类：用于普通地板、墙体、减速地毯等只需调整数值的地形
    /// </summary>
    [CreateAssetMenu(fileName = "NewTileData", menuName = "RunAndSteal/Tile Data/Base Tile Data", order = 0)]
    public class TileData : ScriptableObject
    {
        // 3. 面板配置字段（使用 protected 让子类可在 Reset 中覆写默认初始值）
        [Header("归属与映射")]
        [SerializeField] protected TileLayer _layer = TileLayer.Ground;
        [SerializeField] protected string _tileName = "未命名瓦片";
        [SerializeField] protected TileBase[] _tiles;

        [Header("基础通行与视野规则")]
        [SerializeField] protected bool _isWalkable = true;
        [SerializeField, Min(0)] protected int _apCost = 1;
        [SerializeField] protected bool _blocksVision = false;

        // 4. 对外只读属性（外部脚本只能读取，不能在运行时改脏共享资产）
        public TileLayer Layer => _layer;
        public string TileName => _tileName;
        public IReadOnlyList<TileBase> Tiles => _tiles;
        public bool IsWalkable => _isWalkable;
        public int ApCost => _apCost;
        public bool BlocksVision => _blocksVision;

        // 6. 引擎编辑器生命周期（仅在 Unity 编辑器中触发）
        /// <summary>
        /// 新建资产或在检查器点击 Reset 时调用，用于设定该类型的默认初始值
        /// </summary>
        protected virtual void Reset()
        {
            _layer = TileLayer.Ground;
            _isWalkable = true;
            _apCost = 1;
            _blocksVision = false;
        }

        /// <summary>
        /// 在检查器修改任意字段后自动触发，用于约束关联字段，防止配出矛盾数据
        /// </summary>
        protected virtual void OnValidate()
        {
            // 规则兜底：如果标记为不可通行，自动把移动消耗归零，避免误导阅读
            if (!_isWalkable)
            {
                _apCost = 0;
            }
            else if (_apCost < 0)
            {
                _apCost = 0;
            }
        }
    }
}
```

### 模板里的 4 个关键设计点/Key Design Details in the Base Class

1. **为什么字段用 `[SerializeField] protected` 而不是 `public` 或 `private`？**
   - 如果写成 `public int ApCost;`，任何业务脚本都能随手写出 `tileData.ApCost = 99;`，一不小心就会把共享 `.asset` 资产改脏。
   - 如果写成 `[SerializeField] private`，子类就无法在 `Reset()` 里给父类字段改默认初始值。
   - 折中最优解就是 **`[SerializeField] protected` + 对外只读属性（`public int ApCost => _apCost;`）**：检查器能编辑、子类能改默认初值、外部脚本只能只读，三全其美。
2. **为什么用 `TileBase[]` 而不是 `Tile[]`？**
   - `TileBase` 是 Unity 所有瓦片的基类，既能装普通 `Tile`，也能装自动拼墙的 `RuleTile` 或动态瓦片（Animated Tile），后期换美术零成本。
3. **为什么 `Tiles` 对外暴露为 `IReadOnlyList<TileBase>`？**
   - 数组 `TileBase[]` 直接暴露出去时，外部可以改写 `data.Tiles[0] = null;`。包一层 `IReadOnlyList<TileBase>` 后，外部只能读长度和按索引遍历，不能篡改数组内容。
4. **为什么基类不写成 `abstract`？**
   - 因为 80% 的地形（普通地板、厚地毯、水泥墙、玻璃窗）只需要改动 `_isWalkable`、`_apCost`、`_blocksVision` 这几个基础数字，直接用基类 `TileData` 右键创建 `.asset` 最省事，没必要为每种普通地形都写一个空壳子类。

## 子类模板：有专属字段的特殊瓦片/Derived Class Templates

**什么时候才应该写子类继承 `TileData`？**  
记住一条简单准则：**只是数值不同 → 用基类新建 `.asset`；出现了基类没有的新字段或专属行为 → 写子类继承 `TileData`。**

下面给出两个典型的子类模板（务必各自新建独立 `.cs` 文件）。

### 子类一：危险/陷阱瓦片（`HazardTileData.cs`）/Hazard Tile Data

例如碎玻璃（踩上去发声、扣血）或激光警报地板（踩上去触发警报），它们比普通地板多了“噪音等级”“踩踏伤害”“是否触发警报”三个专属字段：

```csharp
using UnityEngine;

namespace RunAndSteal
{
    /// <summary>
    /// 危险或陷阱类瓦片（如碎玻璃、警报地板）
    /// </summary>
    [CreateAssetMenu(fileName = "NewHazardTileData", menuName = "RunAndSteal/Tile Data/Hazard Tile Data", order = 1)]
    public class HazardTileData : TileData
    {
        // 3. 子类专属面板配置字段（父类字段会自动显示在检查器上方，切勿重复声明）
        [Header("危险触发规则")]
        [SerializeField, Min(0)] private int _noiseLevel = 3;
        [SerializeField, Min(0)] private int _damageOnEnter = 0;
        [SerializeField] private bool _triggersAlarm = false;

        // 4. 对外只读属性
        public int NoiseLevel => _noiseLevel;
        public int DamageOnEnter => _damageOnEnter;
        public bool TriggersAlarm => _triggersAlarm;

        // 6. 覆写默认初始值：新建该资产时自动把层设为 Hazard，AP 消耗设为 2
        protected override void Reset()
        {
            base.Reset();
            _layer = TileLayer.Hazard;
            _tileName = "危险地形";
            _isWalkable = true;
            _apCost = 2;
            _blocksVision = false;

            _noiseLevel = 3;
            _damageOnEnter = 0;
            _triggersAlarm = false;
        }
    }
}
```

### 子类二：策划标记瓦片（`MarkerTileData.cs`）/Marker Tile Data

例如只在编辑器里画在 `Marker` 层用来标记“友方出生点”“撤离点”“守卫巡逻点”的瓦片：

```csharp
using UnityEngine;

namespace RunAndSteal
{
    /// <summary>
    /// 地图标记类型
    /// </summary>
    public enum TileMarkerKind
    {
        PlayerSpawn,
        EnemySpawn,
        ExtractionPoint,
    }

    /// <summary>
    /// 仅用于标记点位的瓦片数据（如出生点、撤离点）
    /// </summary>
    [CreateAssetMenu(fileName = "NewMarkerTileData", menuName = "RunAndSteal/Tile Data/Marker Tile Data", order = 2)]
    public class MarkerTileData : TileData
    {
        [Header("标记类型")]
        [SerializeField] private TileMarkerKind _markerKind = TileMarkerKind.PlayerSpawn;

        public TileMarkerKind MarkerKind => _markerKind;

        protected override void Reset()
        {
            base.Reset();
            _layer = TileLayer.Marker;
            _tileName = "点位标记";
            _isWalkable = true;
            _apCost = 0;
            _blocksVision = false;

            _markerKind = TileMarkerKind.PlayerSpawn;
        }
    }
}
```

> **设计边界提醒**：如果某个物体在局内有**独立的开关或损坏状态**（比如“A 门已经被撬开了、B 门还锁着”“保险箱已被拿空”），**不要**勉强塞进 `TileData` 子类，直接做成挂着 `MonoBehaviour` 的独立预制件（Prefab）摆在格子上更清晰。

## 不同瓦片数据的四种赋值方法/Four Ways to Assign Values to Different Tiles

写完基类和子类后，不同瓦片的数值（比如地板 `ApCost = 1`、厚地毯 `ApCost = 2`、墙 `IsWalkable = false`、碎玻璃 `NoiseLevel = 5`）到底该在哪儿赋值？按使用场景分为以下 **4 种成熟方法**：

| 赋值方法 | 写在哪里 | 生效时机 | 适用场景 | 会不会覆盖面板手动改的值 |
| --- | --- | --- | --- | --- |
| **1. 字段声明默认值** | 基类/子类字段声明右侧（`= 1`） | 首次创建对象时 | 给全项目最通用的默认值（如默认消耗 `1` AP） | 不会 |
| **2. 检查器（Inspector）填值 + `Ctrl + D`** | Unity 编辑器检查器面板 | 编辑保存进 `.asset` | **最常用！** 用同一份脚本造出“地板/墙/地毯”等几十份不同数值资产 | 这是最终生效值 |
| **3. 子类覆写 `Reset()`** | 子类 `protected override void Reset()` | **仅在刚右键新建资产**或手动点右上角 `Reset` 时 | 让子类资产一建出来就自动填好合理的层与默认数值（如 `Marker` 层默认 `ApCost = 0`） | **不会**（新建完随便改） |
| **4. 覆写 `OnValidate()`** | 基类/子类 `protected override void OnValidate()` | 编辑器里每次改动字段后 | 强制执行字段联动约束（例如取消勾选 `IsWalkable` 时自动把 `ApCost` 归零） | **会按规则纠正非法值** |

### 动手操作：在 Unity 中创建 4 份不同瓦片资产/Hands-On Asset Creation

把上面的 `TileLayer.cs`、`TileData.cs`、`HazardTileData.cs`、`MarkerTileData.cs` 放进工程并等待编译通过后，在项目窗口（Project）新建文件夹 `Assets/Data/Tiles`，按以下顺序创建资产：

1. **创建普通地板（用基类 + 面板填值）**：
   - 在 `Assets/Data/Tiles` 右键 → **创建 → RunAndSteal → Tile Data → Base Tile Data（Create → RunAndSteal → Tile Data → Base Tile Data）**，命名为 `TileData_Floor`。
   - 检查器里默认就是 `Layer = Ground`、`Is Walkable = 勾选`、`Ap Cost = 1`，把所有普通地板美术瓦片拖进 `Tiles` 数组即可。
2. **创建厚地毯（用 `Ctrl + D` 复制 + 改一个数字）**：
   - 选中 `TileData_Floor` 按 **`Ctrl + D`** 复制一份，重命名为 `TileData_Carpet`。
   - 把 `Tile Name` 改为 `厚地毯`，`Ap Cost` 改为 `2`，把 `Tiles` 换成地毯美术瓦片。**一行新代码都不用写！**
3. **创建水泥墙（触发 `OnValidate()` 自动联动）**：
   - 再新建一份 `Base Tile Data`，命名为 `TileData_Wall`。
   - 把 `Layer` 改为 `Obstacle`，取消勾选 `Is Walkable`，勾选 `Blocks Vision`。
   - **可观察现象**：当你取消勾选 `Is Walkable` 的瞬间，你会看到 `Ap Cost` 自动从 `1` 变成 `0`——这就是基类 `OnValidate()` 在生效。
4. **创建碎玻璃（触发子类 `Reset()` 预设默认值）**：
   - 右键 → **创建 → RunAndSteal → Tile Data → Hazard Tile Data**，命名为 `TileData_BrokenGlass`。
   - **可观察现象**：刚创建出来时，检查器里的 `Layer` 已经自动选好了 `Hazard`，`Ap Cost` 自动是 `2`，下方还多出了 `Noise Level`、`Damage On Enter`、`Triggers Alarm` 三个子类专属字段。把 `Noise Level` 改成 `5` 即可。

## 在地图管理器中统一查询/Unified Querying in MapManager

基类和子类建好后，查询端不需要为每个子类单独建字典——利用面向对象的**多态**，一张 `Dictionary<TileBase, TileData>` 就能同时装下基类和所有子类资产！

下面是一份最小可运行的查询参考写法（放在地图管理器里）：

```csharp
using System.Collections.Generic;
using UnityEngine;
using UnityEngine.Tilemaps;

namespace RunAndSteal
{
    public class TileLookupExample : MonoBehaviour
    {
        // 把所有 Base TileData、HazardTileData、MarkerTileData 资产统一拖进这一个列表
        [Header("全项目瓦片规则资产列表")]
        [SerializeField] private List<TileData> _tileDataList = new List<TileData>();

        // 按逻辑层引用场景中的多层 Tilemap（实际项目可从加载出的地图 Prefab 中获取）
        [Header("地图各层 Tilemap")]
        [SerializeField] private Tilemap _groundTilemap;
        [SerializeField] private Tilemap _hazardTilemap;
        [SerializeField] private Tilemap _obstacleTilemap;

        // 运行时查找表：美术瓦片 -> 规则数据
        private readonly Dictionary<TileBase, TileData> _tileLookup = new Dictionary<TileBase, TileData>();

        private void Awake()
        {
            BuildTileLookup();
        }

        /// <summary>
        /// 开局建表：把所有资产里的 TileBase 展开成 O(1) 哈希字典
        /// </summary>
        private void BuildTileLookup()
        {
            _tileLookup.Clear();

            for (int i = 0; i < _tileDataList.Count; i++)
            {
                TileData data = _tileDataList[i];
                if (data == null || data.Tiles == null)
                {
                    continue;
                }

                for (int j = 0; j < data.Tiles.Count; j++)
                {
                    TileBase tile = data.Tiles[j];
                    if (tile == null)
                    {
                        continue;
                    }

                    if (_tileLookup.ContainsKey(tile))
                    {
                        Debug.LogWarning($"瓦片 {tile.name} 在多个 TileData 中重复配置，后者 {data.name} 将被忽略！", data);
                        continue;
                    }

                    _tileLookup.Add(tile, data);
                }
            }
        }

        /// <summary>
        /// 查询某一格是否可通行及最终 AP 消耗（按 障碍层 -> 危险层 -> 地面层 顺序结算）
        /// </summary>
        public bool TryGetCellMoveRule(Vector3Int cell, out int apCost, out HazardTileData hazardData)
        {
            apCost = 0;
            hazardData = null;

            // 1. 先查障碍层：只要有不可通行的墙，直接返回 false
            if (TryGetTileData(_obstacleTilemap, cell, out TileData obstacleData) && !obstacleData.IsWalkable)
            {
                return false;
            }

            // 2. 再查地面层：没有地面（虚空）或地面不可走，返回 false
            if (!TryGetTileData(_groundTilemap, cell, out TileData groundData) || !groundData.IsWalkable)
            {
                return false;
            }

            apCost = groundData.ApCost;

            // 3. 最后查危险层：如果叠了危险瓦片，叠加/替换规则，并用 is 识别子类专属字段
            if (TryGetTileData(_hazardTilemap, cell, out TileData topData))
            {
                if (!topData.IsWalkable)
                {
                    return false;
                }

                apCost = Mathf.Max(apCost, topData.ApCost);

                // 模式匹配：安全读取子类 HazardTileData 独有的属性
                if (topData is HazardTileData hazard)
                {
                    hazardData = hazard;
                }
            }

            return true;
        }

        private bool TryGetTileData(Tilemap tilemap, Vector3Int cell, out TileData data)
        {
            data = null;
            if (tilemap == null)
            {
                return false;
            }

            TileBase tile = tilemap.GetTile(cell);
            return tile != null && _tileLookup.TryGetValue(tile, out data);
        }
    }
}
```

**运行过程追踪（假设玩家想走到 `(3, 2, 0)`，该格地板是普通地板，上面叠了碎玻璃）**：
1. 查 `_obstacleTilemap.GetTile((3, 2, 0))` → 为 `null`（没墙），继续。
2. 查 `_groundTilemap.GetTile((3, 2, 0))` → 查表得到 `TileData_Floor`，`IsWalkable = true`，暂定 `apCost = 1`。
3. 查 `_hazardTilemap.GetTile((3, 2, 0))` → 查表得到 `TileData_BrokenGlass`（类型为 `HazardTileData`），`Mathf.Max(1, 2)` 更新 `apCost = 2`；`topData is HazardTileData hazard` 匹配成功，把 `hazardData` 带出，调用方立刻就能读到 `hazardData.NoiseLevel` 为 `5`。

## 新手常见误区/Common Pitfalls

- **在子类里重新声明和父类同名的字段（例如子类又写了一行 `protected int _apCost = 2;`）**
  - 这会造成字段遮蔽（Shadowing），Unity 序列化器会在控制台直接报错或导致检查器显示错乱。想改父类默认值，只需在 `protected override void Reset()` 里写 `_apCost = 2;` 赋值即可。
- **把基类和多个子类全塞进同一个 `TileData.cs` 文件里**
  - Unity 要求每个继承 `ScriptableObject` 的类必须放在与其类名完全一致的独立 `.cs` 文件中，否则无法通过菜单创建资产，或已有资产会变成 `Missing (Mono Script)`。
- **在运行时直接修改 `TileData` 的数值（例如把某格碎玻璃的 `NoiseLevel` 改成 `0`）**
  - 全图所有碎玻璃共享同一份 `TileData_BrokenGlass.asset`，改它会让全图碎玻璃同时失效，而且在编辑器里退出运行模式后改动还会被保存进磁盘文件！单格动态变化的状态（哪一格玻璃被清扫了）应该由地图实例在内存里单独用 `HashSet<Vector3Int>` 或 `Dictionary<Vector3Int, ...>` 记录。
- **在枚举中间随意插入新成员且没写明整数值**
  - Unity 序列化枚举默认存的是底层的 `int` 值。如果不显式编号（如 `Ground = 0, Hazard = 10`），往枚举中间插新项会导致已有 `.asset` 的 `Layer` 全部串位。
- **新建了 `.asset` 资产，但忘了拖进管理器的 `_tileDataList`（或忘了把美术瓦片拖进资产的 `Tiles` 数组）**
  - 查表时 `TryGetValue` 会返回 `false`，导致原本能走的地板被当成空地走不过去。建议在 `BuildTileLookup()` 或查不到时打一行 `Debug.LogWarning`，方便第一时间定位漏配的瓦片。

资料依据为 Unity 2021.3 的 ScriptableObject 官方手册、TileBase 脚本 API、`MonoBehaviour.Reset` 与 `ScriptableObject.OnValidate` 脚本 API。
