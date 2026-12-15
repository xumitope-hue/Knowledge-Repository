# 从拖拽路线到回合移动/Drag a Route and Take a Turn

第一课里，我们画好了地图，也看过角色是怎样被放到指定格子的。现在想象你是玩家，按住右键拖出一条路，觉得能走再点一下确认。工程编译通过后的操作过程如下。

- 点播放（Play）后，圆形角色出现在出生格，游戏视图（Game）顶部显示 `Round 1    AP 2/2`。
- 从角色脚下的格子**按住鼠标右键**往外拖。松开后，地上会留着一条虚线。行动力（AP）够走时是**金色**，点数不足时是**黑色**。拖到墙上或地图外，画面会保留上一次有效的路线。
- 在金线的终点再按一次右键。你会看到行动力立刻扣掉，角色沿路线一格一格地走过去。等它走到终点，虚线就收起来了。
- 如果行动力用完，等角色走到终点后，按回车键（Enter）就能开启下一回合。想主动跳过当前回合时，按一次回车结束它，再按一次开启下一回合。新回合的行动力会恢复到 `2/2`。

我们用 Unity **2021.3.45f2c1** 的 `NS_DEMO-GPT` 工程来练习。打开参考场景 `Assets/Scenes/SampleScene.unity`，可以看到地板在 `Ground`，墙在同一个 `Grid` 下的 `building`。遇到场景配置或调用顺序拿不准的地方，可以对照参考工程。 [Demo 工程](<D:/projects/game mods/probably mods/M1-CrimeExpansion-Workbench/lab/NightScenes/NS_DEMO-GPT>) · [成品场景](<D:/projects/game mods/probably mods/M1-CrimeExpansion-Workbench/lab/NightScenes/NS_DEMO-GPT/Assets/Scenes/SampleScene.unity>) · [代码来源](<D:/projects/game mods/probably mods/M1-CrimeExpansion-Workbench/lab/NightScenes/NS_DEMO-GPT/Assets/Scripts>) · [1.2 需求确认](<D:/projects/game mods/probably mods/M1-CrimeExpansion-Workbench/lab/NightScenes/1.2 玩家人物建立和鼠标控制移动 - 需求确认.md>)

下面每个文件都从 `using` 和字段开始。顺着小节往下抄写，按原样接好每块并保留块里的空行，最后加上类和命名空间的两行花括号。四个文件都写好以后，再按第 5 节核对场景。

**运行前提**　当前源码中，`RoundManager` 位于 `NightScenes`，引用了 `NS_DEMO` 下的 `GridPathfinder` 和 `PathPreview`，文件里缺少对应的命名空间导入，编译会报 `CS0246`。可以先完成场景布置和源码阅读，运行验收需等工程通过编译。 [RoundManager.cs](<D:/projects/game mods/probably mods/M1-CrimeExpansion-Workbench/lab/NightScenes/NS_DEMO-GPT/Assets/Scripts/RoundManager.cs>)

---

## 先在纸上走一回合/Walk a Turn on Paper

先别急着写代码。把角色想象成一枚棋子，我们在纸上走一回合，看看每一步会花多少点。这里把格子简写成 `(x, y)`，写到代码里就用 `Vector3Int`，把 `z` 固定为 `0`。

1. **先试着直走两步。** 从 `(0, 0)` 出发，每次朝上下左右的一边走一格，也就是给 X 或 Y 加减 `1`。想到 `(2, 0)`，就要经过 `(1, 0)`。数一数，纸上有 **3 个格子**，中间只跨了 **2 步**。用 `格子数 - 1` 算出费用是 `2`，刚好花完这一回合的行动力，所以我们把预览画成金色。
2. **再点一下终点。** 当你在 `(2, 0)` 再按一次右键，点数就从 `2` 扣成 `0`，这笔费用在角色起步时就记下了。`CurrentCell` 记的是它已经实际到达的格子，所以会依次是 `(0, 0)`、`(1, 0)`、`(2, 0)`。等最后一格真正走到，再清掉虚线并结束回合。
3. **看看绕墙要走多远。** 如果目标换成 `(2, 4)`，可以沿 `(0, 1)` 一路走到 `(0, 5)`，再经过 `(1, 5)`、`(2, 5)`，折回 `(2, 4)`。我们数一下，这条路线有 9 格、8 步。手上只有 2 点，预览就画成黑色。右键点这条线的终点时，移动请求会被费用检查拦下来。
4. **把鼠标划过墙和空地。** 试想它从有效终点滑到 `(1, 1)` 的墙格，或滑到地图外的 `(-1, 0)`。这两格都走不到，先前画好的那条路线会留在屏幕上。

> 在画面里，等距地图（Isometric Tilemap）的格子看起来是斜着的。算路时，我们照样可以用 `(x, y)` 这样的整数格坐标加一格、减一格。等要画出线段或摆放圆点，再用 `GetCellCenterWorld` 把格心换成世界坐标。 [[Gemini output/Unity/13 网格布局与坐标 - Grid Layout and Coordinates#格坐标与世界坐标/Cell and World Coordinates|格坐标与世界坐标]]

---

## 先决定各类知道什么/Choose What Each Class Knows

纸上的步骤已经清楚了。想想刚才做了哪几件事。先找到路，然后画出预览，再让角色走过去，鼠标和回合还要把这几件事接起来。我们把这四项交给四个类，后面就能一次写好一个。

| 编写先后 | 文件与类 | 为什么先写它 & 它只管什么 |
| --- | --- | --- |
| 1 | [GridPathfinder.cs](<D:/projects/game mods/probably mods/M1-CrimeExpansion-Workbench/lab/NightScenes/NS_DEMO-GPT/Assets/Scripts/GridPathfinder.cs>) 的 `GridPathfinder` | 纯逻辑类，不挂在物体上。只要给它地板和墙两张 `Tilemap`，就能回答“某格能不能走”以及“两点间最短路线”。 |
| 2 | [Player.cs](<D:/projects/game mods/probably mods/M1-CrimeExpansion-Workbench/lab/NightScenes/NS_DEMO-GPT/Assets/Scripts/Player.cs>) 的 `Player` | 挂在角色圆点上。保存当前格 `CurrentCell` 和行动力 `ActionPoint`，接到一条路线后负责校验预算、扣点并逐格移动。 |
| 3 | [PathPreview.cs](<D:/projects/game mods/probably mods/M1-CrimeExpansion-Workbench/lab/NightScenes/NS_DEMO-GPT/Assets/Scripts/PathPreview.cs>) 的 `PathPreview` | 挂在路径预览对象上。只管把传入的路线列表和“是否走得起（`affordable`）”画成折线，不管鼠标和回合。 |
| 4 | [RoundManager.cs](<D:/projects/game mods/probably mods/M1-CrimeExpansion-Workbench/lab/NightScenes/NS_DEMO-GPT/Assets/Scripts/RoundManager.cs>) 的 `RoundManager` | 最后写总管家。把前三个类串起来：处理右键拖拽、回车切回合、以及顶部状态框显示。 |

---

## 1. 先读一格，再写最短路/Check a Cell, Then Find a Path

第一课检查了一格。现在我们把这个判断扩展到一条路。`GridPathfinder` 拿到地板和墙两张地图之后，就能替角色找到走得最少的路线。 [[Gemini output/Crime Expansion 实战/01 创建一张棋盘地图 - Create a Board Map|第一课 创建一张棋盘地图（Create a Board Map）]] · [[Gemini output/CSharp/10 类与封装 - Classes and Encapsulation#类、对象与成员/Classes, Objects, and Members|类、对象与成员（Classes, Objects, and Members）]]

### 建立寻路类和四个方向/Set Up the Pathfinder and Four Directions

先用下面这段准备 `Assets/Scripts/GridPathfinder.cs` 的开头。我们把两张地图和四个走路方向留在类里，下一步就可以用它们。

```csharp
using System.Collections.Generic;
using UnityEngine;
using UnityEngine.Tilemaps;

namespace NS_DEMO
{
    public sealed class GridPathfinder
    {
        private static readonly Vector3Int[] Neighbors =
        {
            Vector3Int.right,
            Vector3Int.left,
            Vector3Int.up,
            Vector3Int.down
        };

        private readonly Tilemap ground;
        private readonly Tilemap walls;

```

`GridPathfinder` 定义在命名空间（Namespace）`NS_DEMO`。`Neighbors` 中的四个偏移按右、左、上、下排列，给当前格坐标加一个偏移就得到相邻格。`ground` 和 `walls` 分别保存地板与墙层。 [[Gemini output/CSharp/11 命名空间 - Namespaces|命名空间（Namespaces）]] · [[Gemini output/CSharp/06 数组 - Arrays|数组（Arrays）]]

### 构造函数 `GridPathfinder` 保存两张地图/Store the Two Maps in the GridPathfinder Constructor

字段准备好了。紧接着写构造函数，让寻路器在创建时接住这两张地图。

```csharp
        public GridPathfinder(Tilemap ground, Tilemap walls)
        {
            this.ground = ground;
            this.walls = walls;
        }

```

`RoundManager.Start` 检查场景引用后，把两张瓦片地图（Tilemap）交给构造函数。`this.ground` 和 `this.walls` 是寻路器实例里的只读字段（Readonly Fields），右边的 `ground` 和 `walls` 是传入的参数。 [[Gemini output/CSharp/10 类与封装 - Classes and Encapsulation#构造函数与当前实例/Constructors and This|构造函数与当前实例（Constructors and This）]]

### `IsWalkable` 判断一格能否站人/Check Whether a Cell Is Walkable in IsWalkable

地板和墙有了。现在写在构造函数下面，让 `IsWalkable` 回答一格能不能站人。

```csharp
        public bool IsWalkable(Vector3Int cell)
        {
            return ground.HasTile(cell) && !walls.HasTile(cell);
        }

```

`Start` 调它检查出生格，`FindPath` 调它检查端点和邻格。只有 `ground` 在 `cell` 有瓦片而 `walls` 在同一格为空时才得到 `true`。地面没有瓦片时，`&&` 的短路（Short-Circuiting）会跳过墙层查询。创建寻路器时要提供两层地图。 [[Gemini output/Unity/19 瓦片查询与遍历 - Tilemap Queries and Iteration#读取单格瓦片/GetTile|读取单格瓦片（GetTile、HasTile）]] · [[Gemini output/CSharp/04 运算符 - Operators#布尔运算与短路/Logical Operators and Short-Circuiting|布尔运算与短路（Logical Operators and Short-Circuiting）]]

### `FindPath` 从起点逐层找最短路/Search for the Shortest Path in FindPath

现在知道哪些格能走了。就在 `IsWalkable` 下面一次写完 `FindPath`。遇到 `ReconstructPath` 时，先记住它会把搜索记下的来路拼回路线，下一节就写它。

```csharp
        public List<Vector3Int> FindPath(Vector3Int start, Vector3Int target)
        {
            if (!IsWalkable(start) || !IsWalkable(target))
                return null;

            var frontier = new Queue<Vector3Int>();
            var previous = new Dictionary<Vector3Int, Vector3Int>();
            frontier.Enqueue(start);
            previous.Add(start, start);

            while (frontier.Count > 0)
            {
                Vector3Int current = frontier.Dequeue();
                if (current == target)
                    return ReconstructPath(previous, start, target);

                foreach (Vector3Int direction in Neighbors)
                {
                    Vector3Int next = current + direction;
                    if (previous.ContainsKey(next) || !IsWalkable(next))
                        continue;

                    previous.Add(next, current);
                    frontier.Enqueue(next);
                }
            }

            return null;
        }

```

`RoundManager.PreviewTarget` 传入当前格 `start` 与指向的格 `target`。每跨一格算一步，广度优先搜索（Breadth-First Search）按距起点的步数一层一层找。 [[Gemini output/CSharp/17 广度优先搜索 - Breadth-First Search|广度优先搜索（Breadth-First Search）]]

1. 先检查起点和终点，任何一端不可走就返回 `null`。都能走时，把起点入队，并用 `previous.Add(start, start)` 将它记为已访问。
2. `Dequeue` 从队首取出 `current`。同一步数的格先于下一层被处理，第一次取到目标时，`ReconstructPath` 就能还原一条最少步数路线。 [[Gemini output/CSharp/14 队列 - Queue#入队、出队和查看队首/Enqueue, Dequeue, and Peek|入队与出队（Enqueue、Dequeue）]]
3. 用 `direction` 依次取四个偏移。如果相邻的 `next` 已经在 `previous` 中，或不能走，就用 `continue` 跳过。否则用 `previous.Add(next, current)` 记下来路，再把它入队。每格只入队一次。 [[Gemini output/CSharp/15 字典 - Dictionary#添加与查找/Add, ContainsKey, and TryGetValue|字典（Dictionary）]] · [[Gemini output/CSharp/08 循环语句 - Loops|循环语句（Loops）]]
4. 队列用完还没到终点时返回 `null`。找到时返回包含起点和终点的列表。起点和目标相同且可走时，列表只有一格。点数要在预览和确认时再查，因此八步绕墙路线也能先算出来。

### `ReconstructPath` 从终点倒推路线/Trace the Route Back in ReconstructPath

现在知道终点能到，也记下了每格从哪儿来。我们在 `FindPath` 下面把这些地址连起来。

```csharp
        private static List<Vector3Int> ReconstructPath(
            Dictionary<Vector3Int, Vector3Int> previous, Vector3Int start, Vector3Int target)
        {
            var path = new List<Vector3Int> { target };
            Vector3Int cell = target;
            while (cell != start)
            {
                cell = previous[cell];
                path.Add(cell);
            }

            path.Reverse();
            return path;
        }
```

`FindPath` 把记录来路的字典 `previous`、起点 `start` 和终点 `target` 传进来。先用终点初始化列表。再用 `previous[cell]` 找前一格，把它加进去，直到回到起点。直走两步时，暂存的顺序是 `(2, 0) → (1, 0) → (0, 0)`。用 `Reverse()` 原地反转后，就可以按从起点到终点的顺序画线和移动。 [[Gemini output/CSharp/13 列表 - List#添加、按索引读取和反转/Adding, Indexing, and Reversing|列表操作（List、Add、Reverse）]]

### 结束类与命名空间/Close the Class and Namespace

这些方法都接好了。把下面两行接在最后一个方法的花括号后面，`GridPathfinder.cs` 就完整了。

```csharp
    }
}
```

---

## 2. 先让角色站对格，再让它走/Place and Move the Player

寻路器已经能给出一串格坐标了。接下来让 `Player` 记住角色站在哪格。玩家确认路线时，我们再看它怎么扣点、怎么一步一步到下一个格心。

### 建立角色类和移动状态/Set Up the Player and Movement State

找到 `Assets/Scripts/Player.cs`。先准备角色要保存的数据，再去写它会做的动作。

```csharp
using System.Collections;
using System.Collections.Generic;
using UnityEngine;
using UnityEngine.Tilemaps;

namespace NightScenes
{
    public class Player : MonoBehaviour
    {
        [SerializeField, Min(0.01f)] private float moveSpeed = 1.6f;

        private Tilemap ground;

        public Vector3Int CurrentCell { get; private set; }
        public int ActionPoint { get; private set; }
        public bool IsMoving { get; private set; }

```

`moveSpeed` 是每秒移动的世界单位数，`Min(0.01f)` 设置检查器（Inspector）里的速度下限。`ground` 用于换算格心。`CurrentCell`、`ActionPoint` 和 `IsMoving` 让外部读取格子、点数与移动状态。`private set` 将修改限制在 `Player` 类内部。 [[Gemini output/Unity/07 检查器序列化 - Inspector Serialization#设置数值下限/Min Attribute|数值下限（Min）]] · [[Gemini output/CSharp/10 类与封装 - Classes and Encapsulation#字段与自动属性/Fields and Auto Properties|字段与自动属性（Fields and Auto Properties）]]

### `Place` 把角色放在出生格心/Place the Player at a Cell Center in Place

先解决角色站在哪儿。我们在属性下面写 `Place`，让格子地址和场景里的圆点对上。

```csharp
        public void Place(Tilemap ground, Vector3Int cell)
        {
            this.ground = ground;
            CurrentCell = cell;
            transform.position = ground.GetCellCenterWorld(cell);
        }

```

`RoundManager.Start` 检查出生格后，把地板 `ground` 和格坐标 `cell` 传来。`this.ground` 保存地图，`CurrentCell` 记录格地址，`transform.position` 使用 `GetCellCenterWorld` 返回的世界位置。 [[Gemini output/Unity/04 变换组件 - Transform#局部坐标与世界坐标/Local and World Space|局部坐标与世界坐标（Local and World Space）]] · [[Gemini output/Unity/13 网格布局与坐标 - Grid Layout and Coordinates#获取格心世界坐标/GetCellCenterWorld|获取格心世界坐标（GetCellCenterWorld）]]

### `SetActionPoints` 设置行动力/Set the Turn Budget in SetActionPoints

角色已经就位了。现在给它一个入口，告诉它这回合有多少点。把 `SetActionPoints` 接在 `Place` 后面。

```csharp
        public void SetActionPoints(int points)
        {
            ActionPoint = points;
        }

```

`BeginRound` 传入每回合配置的点数，`EndRound` 传入 `0`。`SetActionPoints` 将收到的 `points` 直接存到 `ActionPoint`，调用后即可读取新值。

### `Move` 核对路线、扣点并启动移动/Validate and Start a Move in Move

回到玩家第二次右键点终点的那一刻。把 `Move` 写在 `SetActionPoints` 下面，让它先核对这条路线。检查通过后调用的 `FollowPath` 会在下一节写好。

```csharp
        public bool Move(IReadOnlyList<Vector3Int> path)
        {
            if (!isActiveAndEnabled || IsMoving || ground == null || path == null ||
                path.Count < 2 || path[0] != CurrentCell)
                return false;

            int cost = path.Count - 1;
            if (cost > ActionPoint)
                return false;

            ActionPoint -= cost;
            IsMoving = true;
            StartCoroutine(FollowPath(path));
            return true;
        }

```

`HandleRightPress` 把预览路线交给 `Move`。`IReadOnlyList<Vector3Int>` 允许按索引读取路线，`bool` 返回值告诉调用方这次移动有没有开始。 [[Gemini output/CSharp/13 列表 - List#只读列表接口/IReadOnlyList|只读列表接口（IReadOnlyList）]]

1. `isActiveAndEnabled` 同时检查组件已启用和游戏对象在层级中处于活动状态。正在移动、缺地图、路线为空、少于两格、首格与当前格不符都会返回 `false`。短路使得只有确认路线有足够格子后才访问 `path[0]`。 [[Gemini output/Unity/06 脚本生命周期 - MonoBehaviour Lifecycle#启用、停用与销毁/Enabling, Disabling, and Destruction|组件启用状态（Enabling and Disabling）]]
2. 用 `path.Count - 1` 算费用。三格等于两步，若角色只剩一点，就返回 `false`。
3. 检查通过时，先扣点并设 `IsMoving`，再用 `StartCoroutine` 启动 `FollowPath` 并返回 `true`。回合管理器可以马上读到已扣的点数。 [[Gemini output/Unity/23 协程 - Coroutines#启动协程/StartCoroutine|启动协程（StartCoroutine）]]

### `FollowPath` 按路线逐格移动/Follow the Route One Cell at a Time in FollowPath

点数已经扣好了。我们接着写 `FollowPath`，看看角色怎样沿每一格的格心走过去。

```csharp
        private IEnumerator FollowPath(IReadOnlyList<Vector3Int> path)
        {
            for (int index = 1; index < path.Count; index++)
            {
                Vector3 destination = ground.GetCellCenterWorld(path[index]);
                while (transform.position != destination)
                {
                    yield return null;
                    transform.position = Vector3.MoveTowards(
                        transform.position, destination, moveSpeed * Time.deltaTime);
                }

                transform.position = destination;
                CurrentCell = path[index];
            }

            IsMoving = false;
        }
```

`Move` 把同一份路线传给协程（Coroutine）。索引 `0` 是角色已经站着的格子，所以从 `1` 开始，每次用 `GetCellCenterWorld` 算出下一格的 `destination`。 [[Gemini output/CSharp/16 迭代器 - Iterators#暂停后继续/Yield Return|暂停后继续（Yield Return）]]

`transform.position != destination` 成立时，`yield return null` 等到下一帧。恢复后以 `moveSpeed * Time.deltaTime` 为本帧的最大移动距离，用 `Vector3.MoveTowards` 向目标靠近。离开循环时把实际位置对准格心，再把 `CurrentCell` 更新为 `path[index]`。整条路线都走完后，`IsMoving` 变为 `false`。 [[Gemini output/Unity/24 逐帧移动 - Frame Movement#以固定速度靠近目标/MoveTowards|逐帧移动（MoveTowards、Time.deltaTime）]]

### 结束类与命名空间/Close the Class and Namespace

这些方法都接好了。把下面两行接在最后一个方法的花括号后面，`Player.cs` 就完整了。

```csharp
    }
}
```

---

## 3. 先画已知折线，再接颜色/Draw a Known Path

角色已经有办法走了。确认之前，玩家还想看看会经过哪些格，点数够不够。我们用 `PathPreview` 画出这条路线。

### 建立预览类和线条引用/Set Up PathPreview and Its Line Reference

先打开 `Assets/Scripts/PathPreview.cs`，把预览类和保存线条渲染器的位置准备好。

```csharp
using System.Collections.Generic;
using UnityEngine;
using UnityEngine.Tilemaps;

namespace NS_DEMO
{
    [RequireComponent(typeof(LineRenderer))]
    public class PathPreview : MonoBehaviour
    {
        private LineRenderer line;

```

`RequireComponent` 让 Unity 在挂载 `PathPreview` 时补齐同一对象所需的线条渲染器（Line Renderer）。`line` 存这个组件引用，下面的三个方法共用它。 [[Gemini output/Unity/03 游戏对象与组件 - GameObjects and Components#自动添加所需组件/RequireComponent|所需组件（RequireComponent）]]

### `Awake` 查找并初始化线条组件/Initialize the Line Renderer in Awake

先在 `line` 下面写 `Awake`，让预览对象找到负责画线的组件。最后一行的 `Clear` 用来收起线条，我们在 `Show` 后面写它。

```csharp
        private void Awake()
        {
            line = GetComponent<LineRenderer>();
            Clear();
        }

```

Unity 初始化组件时调用 `Awake`。`GetComponent<LineRenderer>()` 取同一游戏对象的线条渲染器。存进 `line` 之后清空绘制点，开局就没有路线显示。 [[Gemini output/Unity/06 脚本生命周期 - MonoBehaviour Lifecycle#初始化/Initialization|初始化（Awake）]]

### `Show` 按格心画路线和颜色/Draw the Route and Its Color in Show

线条组件找到了。下面写 `Show`，把路线里的每一格变成线上的一个点。

```csharp
        public void Show(Tilemap ground, IReadOnlyList<Vector3Int> path, bool affordable)
        {
            Color color = affordable ? new Color(1f, 0.79f, 0.18f) : Color.black;
            line.startColor = color;
            line.endColor = color;
            line.positionCount = path.Count;

            for (int index = 0; index < path.Count; index++)
                line.SetPosition(index, ground.GetCellCenterWorld(path[index]));
        }

```

`RoundManager.DrawPreview` 提供地面 `ground`、路线 `path` 和预算判断 `affordable`。预算够时，条件运算符（Conditional Operator）选金色 `new Color(1f, 0.79f, 0.18f)`，否则选黑色 `Color.black`。两端设为同色。 [[Gemini output/CSharp/04 运算符 - Operators#条件运算符/Conditional Operator|条件运算符（Conditional Operator）]]

先将 `line.positionCount` 设为路线格数，再用 `SetPosition` 依次将每个格心的世界位置写入对应的点。到第 5 节接场景时，检查世界空间（Use World Space）已勾选，虚线使用 `Assets/Materials/PathDashes.mat` 和逐段重复（Repeat Per Segment）。 [[Gemini output/Unity/25 线条渲染 - Line Renderer#从坐标列表画折线/Line Positions|折线位置（Line Positions）]] · [[Gemini output/Unity/25 线条渲染 - Line Renderer#用半透明贴图做虚线/Dashed Texture|虚线贴图（Dashed Texture）]]

### `Clear` 隐藏现有折线/Hide the Line in Clear

路线画出来以后，还要在抵达时收起来。把前面用到的 `Clear` 接在 `Show` 后面。

```csharp
        public void Clear()
        {
            line.positionCount = 0;
        }
```

初始化时 `Awake` 调用它，抵达后由 `RoundManager.Update` 调用。把已取得的 `line` 的绘制点数置为零即可收起线，下一次 `Show` 会重新写入点。

### 结束类与命名空间/Close the Class and Namespace

这些方法都接好了。把下面两行接在最后一个方法的花括号后面，`PathPreview.cs` 就完整了。

```csharp
    }
}
```

---

## 4. 接上开局、右键和回合/Connect Startup, Right-Click Input, and Turns

寻路、走路和画线三个类都准备好了。接下来用 `RoundManager` 把它们接起来，先让第一回合能开始，再看鼠标怎么指向一格、什么时候算路和扣点。

### 建立回合管理器和场景引用/Set Up RoundManager and Its Scene References

先到 `Assets/Scripts/RoundManager.cs`，把等一会儿要拖进检查器的引用和回合状态写出来。

```csharp
using System.Collections.Generic;
using UnityEngine;
using UnityEngine.Tilemaps;

namespace NightScenes
{
    public class RoundManager : MonoBehaviour
    {
        [SerializeField] private Tilemap ground;
        [SerializeField] private Tilemap walls;
        [SerializeField] private Camera boardCamera;
        [SerializeField] private Player player;
        [SerializeField] private PathPreview pathPreview;
        [SerializeField] private Vector3Int spawnCell = Vector3Int.zero;
        [SerializeField, Min(1)] private int actionPointsPerRound = 2;

        private GridPathfinder pathfinder;
        private List<Vector3Int> previewPath;
        private Vector3Int lastHovered;
        private bool isDragging;
        private bool waitingForArrival;
        private bool roundEnded;

        public int TotalRound { get; private set; }

```

前五个序列化字段（Serialized Fields）连接地板、墙、相机、圆点和预览，另有出生格与每回合点数。运行时用 `pathfinder` 算路，`previewPath` 保存最近一次有效预览，`lastHovered` 记录上次指向的格。`isDragging`、`waitingForArrival` 和 `roundEnded` 代表三个不同阶段的状态，`TotalRound` 记录回合号。 [[Gemini output/Unity/07 检查器序列化 - Inspector Serialization#从检查器验证引用/Verifying References in the Inspector|检查器引用（Inspector References）]]

### `Start` 校验引用并放置角色/Validate References and Place the Player in Start

字段准备好了。先写 `Start` 把角色放上棋盘。末尾的 `BeginRound` 会开第一回合，我们紧接着就写它。

```csharp
        private void Start()
        {
            if (ground == null || walls == null || boardCamera == null || player == null || pathPreview == null)
            {
                Debug.LogError("Assign Ground, Walls, Board Camera, Player and Path Preview on Round Manager.", this);
                enabled = false;
                return;
            }

            pathfinder = new GridPathfinder(ground, walls);
            if (!pathfinder.IsWalkable(spawnCell))
            {
                Debug.LogError($"Spawn cell {spawnCell} needs a floor and no wall.", this);
                enabled = false;
                return;
            }

            player.Place(ground, spawnCell);
            BeginRound();
        }

```

Unity 在这个组件第一次更新前调用 `Start`。地面、墙、相机、玩家和预览五项都要接好。若有一项没绑定，或 `IsWalkable` 判断出生格无效，`Debug.LogError` 会写出对应原因，`enabled = false` 停用管理器。检查通过才调用 `Place` 和 `BeginRound`。 [[Gemini output/Unity/08 日志与控制台 - Logging and Console#日志级别/Log Levels|错误日志（Debug.LogError）]] · [[Gemini output/Unity/06 脚本生命周期 - MonoBehaviour Lifecycle#首次启动回调/Start|首次启动回调（Start）]]

### `BeginRound` 增加回合号并补点/Advance the Turn and Refill Points in BeginRound

角色放好了。就在 `Start` 下面写 `BeginRound`，为第一回合补点。用到的 `DrawPreview` 负责重画已有预览，我们写到画线那一节再实现它。

```csharp
        private void BeginRound()
        {
            TotalRound++;
            roundEnded = false;
            player.SetActionPoints(actionPointsPerRound);
            DrawPreview();
        }

```

`Start` 会开启第一回合，结束后按回车则由 `Update` 开启下一回合。每次进入这里，回合号加一，`roundEnded` 设为 `false`，行动力设为 `actionPointsPerRound`。如果上一回合留有路线，`DrawPreview` 用新的点数刷新。

### `EndRound` 结束回合并清零/End the Turn and Clear Points in EndRound

能开始就还要能结束。把 `EndRound` 接在 `BeginRound` 后面，给主动跳过和用完点数共用。

```csharp
        private void EndRound()
        {
            roundEnded = true;
            isDragging = false;
            player.SetActionPoints(0);
            DrawPreview();
        }

```

`Update` 会在活动回合按回车或移动结束时剩余点数为零的情况下调用它。`EndRound` 标记回合结束、取消拖拽、把点数清零，再重画已有路线。保留的正步数路线此时显黑色。

### `Update` 处理抵达、回车和鼠标/Handle Arrival and Input in Update

开局和回合切换都有了。现在把 `Update` 放在 `EndRound` 后面。最后要用到的 `ReadMouse` 会读右键动作，下一节就写。

```csharp
        private void Update()
        {
            if (player.IsMoving)
                return;

            if (waitingForArrival)
            {
                waitingForArrival = false;
                previewPath = null;
                pathPreview.Clear();
                if (player.ActionPoint == 0)
                    EndRound();
                return;
            }

            if (Input.GetKeyDown(KeyCode.Return) || Input.GetKeyDown(KeyCode.KeypadEnter))
            {
                if (roundEnded)
                    BeginRound();
                else
                    EndRound();
                return;
            }

            if (!roundEnded)
                ReadMouse();
        }

```

Unity 每帧调用 `Update`。按源码里的顺序看哪件事会先处理。 [[Gemini output/Unity/06 脚本生命周期 - MonoBehaviour Lifecycle#更新时机/Frame and Fixed Updates|更新时机（Update）]]

1. `player.IsMoving` 为真时直接返回，让角色走完当前路线。
2. 角色停下且 `waitingForArrival` 为真时，重置等待状态，把 `previewPath` 置空并清线。点数等于 `0` 时进入 `EndRound`。处理完抵达后结束这一帧。
3. 主键盘回车或小键盘回车刚按下时，用 `roundEnded` 决定开启下一回合还是结束本回合。处理之后结束这一帧。
4. 当前回合还在进行时才调用 `ReadMouse`，这样角色移动、回合结束、处理回车和结算抵达时都不会处理新的拖拽。 [[Gemini output/Unity/21 输入与拖拽 - Input and Dragging#单帧按下和持续按住/Press and Hold|按下与按住（Press and Hold）]]

### `ReadMouse` 区分按下、拖动与松开/Read Press, Drag, and Release in ReadMouse

来处理右键。把 `ReadMouse` 写在 `Update` 后面。等会儿我们逐个写三个助手，`TryGetMouseCell` 负责查鼠标指向，`HandleRightPress` 负责按下这一刻，`PreviewTarget` 负责拖进新格时算路。

```csharp
        private void ReadMouse()
        {
            if (Input.GetMouseButtonDown(1))
            {
                isDragging = false;
                if (TryGetMouseCell(out Vector3Int cell))
                    HandleRightPress(cell);
                return;
            }

            if (!Input.GetMouseButton(1))
            {
                isDragging = false;
                return;
            }

            if (isDragging && TryGetMouseCell(out Vector3Int hovered) && hovered != lastHovered)
            {
                lastHovered = hovered;
                PreviewTarget(hovered);
            }
        }

```

鼠标键编号 `1` 表示右键。刚按下时先清 `isDragging`。成功拾到格子才交给 `HandleRightPress`，然后本帧返回。右键没有按住时也会清拖拽状态并返回，画好的预览会保留。持续按住且在拖拽中时，只有指到了不同的格子才记下 `hovered` 并调用 `PreviewTarget`。 [[Gemini output/Unity/21 输入与拖拽 - Input and Dragging#单帧按下和持续按住/Press and Hold|按下与按住（Press and Hold）]] · [[Gemini output/Unity/21 输入与拖拽 - Input and Dragging#拖拽状态/Drag State|拖拽状态（Drag State）]]

### `HandleRightPress` 开始拖拽或确认路线/Start Dragging or Confirm a Route in HandleRightPress

按下这一帧已经能拿到格地址了。现在在 `ReadMouse` 下加上 `HandleRightPress`，看看这一下是拖拽的开始还是路线的确认。

```csharp
        private void HandleRightPress(Vector3Int cell)
        {
            if (cell == player.CurrentCell)
            {
                isDragging = true;
                lastHovered = cell;
                return;
            }

            if (previewPath != null && cell == previewPath[previewPath.Count - 1] && player.Move(previewPath))
                waitingForArrival = true;
        }

```

从角色所在格按下就设置 `isDragging`，把该格记为 `lastHovered` 再返回。点其他格时，只有已有预览、点中其末尾、且 `player.Move` 返回 `true` 才进入 `waitingForArrival`。黑线的终点会被 `Move` 的费用检查拒绝。

### `TryGetMouseCell` 把鼠标投到地图平面/Project the Pointer onto the Map in TryGetMouseCell

知道点击格的两种用法了。下面把 `TryGetMouseCell` 补齐，让它回答鼠标究竟点在棋盘哪一格。

```csharp
        private bool TryGetMouseCell(out Vector3Int cell)
        {
            Ray ray = boardCamera.ScreenPointToRay(Input.mousePosition);
            var plane = new Plane(ground.transform.forward, ground.transform.position);
            if (plane.Raycast(ray, out float distance))
            {
                cell = ground.WorldToCell(ray.GetPoint(distance));
                return true;
            }

            cell = default;
            return false;
        }

```

`ReadMouse` 在按下和拖拽时用这个方法。相机把 `Input.mousePosition` 换成射线（Ray），地图的正方向 `ground.transform.forward` 和位置 `ground.transform.position` 确定平面（Plane）。`plane.Raycast` 求射线与平面的交点距离，`ray.GetPoint(distance)` 得出世界位置，再用 `ground.WorldToCell` 换成整数格坐标。 [[Gemini output/Unity/22 相机射线与平面拾取 - Camera Rays and Plane Picking#屏幕点投到地图平面/Screen Point to Grid Plane|屏幕点投到地图平面（Screen Point to Grid Plane）]]

成功时写入输出参数（Output Parameter）`cell` 并返回 `true`。求交失败时用 `default` 给输出赋值并返回 `false`。命中地图平面后仍要由寻路器判断落脚格能不能走。 [[Gemini output/CSharp/09 方法 - Methods#参数传递/Parameter Passing|输出参数（out）]] · [[Gemini output/CSharp/01 数据类型 - Data Types#默认值/Default Values|默认值（Default Values）]]

### `PreviewTarget` 更新有效预览/Update a Valid Preview in PreviewTarget

现在右键已经能指到新格了。就在 `TryGetMouseCell` 下写 `PreviewTarget`。找到路线以后，用下一节的 `DrawPreview` 更新地上的线。

```csharp
        private void PreviewTarget(Vector3Int target)
        {
            if (target == player.CurrentCell)
                return;

            List<Vector3Int> path = pathfinder.FindPath(player.CurrentCell, target);
            if (path == null)
                return;

            previewPath = path;
            DrawPreview();
        }

```

`ReadMouse` 提供 `target`。指回脚下就返回。其他格子以 `player.CurrentCell` 为起点调用 `FindPath`，拿到 `null` 也返回，所以扫过墙或空格时保留先前的路线。有有效路径才覆盖 `previewPath` 并重画。

### `DrawPreview` 计算费用并重画/Compute the Cost and Redraw in DrawPreview

前面开回合和拖进新格时都提到了 `DrawPreview`。现在写在 `PreviewTarget` 后面，算一下画金色还是黑色。

```csharp
        private void DrawPreview()
        {
            if (previewPath != null)
            {
                bool affordable = previewPath.Count - 1 <= player.ActionPoint;
                pathPreview.Show(ground, previewPath, affordable);
            }
        }

```

只有 `previewPath` 有值时才刷新。比较 `previewPath.Count - 1` 与剩余 `ActionPoint`，把路线及其是否走得起交给 `PathPreview.Show`。开局尚未有路线时，预览由 `PathPreview.Awake` 初始化为空。走到终点后的清线由 `Update` 处理。

### `OnGUI` 在顶部显示回合和行动力/Show the Turn and Action Points in OnGUI

路线能画出来了。最后在 `DrawPreview` 下面写 `OnGUI`，把回合号和点数显示给玩家。

```csharp
        private void OnGUI()
        {
            if (TotalRound == 0)
                return;

            string hint = roundEnded ? "Press Enter to start the next round" : "press button to skip this round";
            const float width = 285f;
            GUI.Box(new Rect((Screen.width - width) / 2f, 8f, width, 44f),
                $"Round {TotalRound}    AP {player.ActionPoint}/{actionPointsPerRound}\n{hint}");
        }
```

Unity 处理即时界面（IMGUI）事件时调用 `OnGUI`，同一帧可调用多次。`TotalRound` 为零时先返回。开始后，用字符串插值（String Interpolation）把回合和行动力与提示分成两行，画到居中的 `GUI.Box`。框宽 `285f`，顶部偏移 `8f`，高度 `44f`。活动回合显示 `press button to skip this round`，回合结束提示 `Press Enter to start the next round`。 [[Gemini output/Unity/26 即时界面 - IMGUI#在屏幕上画状态框/OnGUI and GUI.Box|即时界面（OnGUI、GUI.Box）]] · [[Gemini output/CSharp/05 字符串 - Strings#字符串插值/String Interpolation|字符串插值（String Interpolation）]]

### 结束类与命名空间/Close the Class and Namespace

这些方法都接好了。把下面两行接在最后一个方法的花括号后面，`RoundManager.cs` 就完整了。

```csharp
    }
}
```

---

## 5. 在检查器连接成品/Connect the Scene in the Inspector

工程通过编译后，我们就可以在练习场景里接上这些脚本。用游戏对象 → 创建空对象（GameObject → Create Empty）把场景对象建起来，再从添加组件（Add Component）挂上对应脚本。现在在检查器（Inspector）里把引用接好，按表对一遍，最后按 `Ctrl+S` 保存场景。 [[Gemini output/Unity/03 游戏对象与组件 - GameObjects and Components#添加组件/Add Component|Add Component]] · [[Gemini output/Unity/07 检查器序列化 - Inspector Serialization#从检查器验证引用/Verifying References in the Inspector|保存组件引用]]

| 选择的对象 | 检查或配置项 |
| --- | --- |
| `Player` | 挂载 `Player (Script)` 和 `Sprite Renderer`；`Sprite` 用 `Assets/Sprites/PlayerDot.png`，`Order in Layer` 设为 `3`（压在虚线和地面之上），`Move Speed` 设为 `1.6`。 |
| `Path Preview` | 挂载 `Path Preview (Script)` 和 `Line Renderer`；材质选 `Assets/Materials/PathDashes.mat`，宽度（`Width`）设 `0.055`，`Order in Layer` 设 `2`（高于地面、低于角色），勾选 `Use World Space`，`Texture Mode` 选 `Repeat Per Segment`。 |
| `Round Manager` | 挂载 `Round Manager (Script)`：`Ground` 拖 `Ground`，`Walls` 拖 `building`，`Board Camera` 拖 `Main Camera`，`Player` 拖 `Player`，`Path Preview` 拖 `Path Preview`；`Spawn Cell` 为 `(0, 0, 0)`，`Action Points Per Round` 为 `2`。 |
| `Main Camera` | 投影模式为正交（`Orthographic`），Y 坐标调到 `2.4`，给顶部状态框留出视觉空间。 |

圆点的图片和虚线的材质都在参考工程里。确认层内顺序是 **地面 `0` < 虚线 `2` < 角色 `3`**，播放时就能同时看清脚下的地面、路线和圆点。 [[Gemini output/Unity/11 精灵渲染器 - Sprite Renderer|Sprite Renderer]] · [[Gemini output/Unity/12 二维绘制顺序 - Sorting in 2D#先比较层，再比较层内顺序/Sorting Layers and Order|Order in Layer]]

---

## 跟一次真实的调用顺序/Trace One Input

先顺着代码看一遍完整的拖拽和确认。编译通过后，我们再按这些动作到游戏视图核对。以后有一步和预期对不上，可以从这个动作对应的方法查起。

1. **先点播放。** `RoundManager.Start` 创建 `GridPathfinder` 并检查出生格，再让 `Player.Place` 把圆点放到 `(0, 0, 0)` 的格心。接着 `BeginRound` 开启第 1 回合，给角色 2 点行动力。
2. **按住右键拖到 `(2, 0)`。** 从圆点格按下时，`Update → ReadMouse → TryGetMouseCell → HandleRightPress` 会打开 `isDragging`。鼠标进入终点那格后，`PreviewTarget → FindPath → ReconstructPath` 算出三格路线，`DrawPreview → PathPreview.Show` 画出两段金色虚线。现在把手松开，`isDragging` 关掉了，虚线还留在地上。
3. **在终点再按一次右键。** `HandleRightPress` 把路线交给 `Player.Move`，检查起点和两点的费用通过后立刻把点数扣到 `0`，然后启动 `FollowPath` 协程，圆点开始一格一格走。
4. **等圆点到达，再按回车。** `FollowPath` 到终点时把 `IsMoving` 设为 `false`。`RoundManager.Update` 在等待分支里清掉虚线并调用 `EndRound`，此时顶部是 `AP 0/2`。按一次回车触发 `BeginRound`，就能看到第 2 回合和补满的两点。

---

## 新手常见误区/Common Pitfalls

- **拖不动或点了没反应？** 先确认你在游戏视图（Game）里操作，然后从角色脚下的菱形内部按下右键试一次。要是还是没反应，看看 `RoundManager` 的 `Board Camera` 有没有接上 `Main Camera`。
- **虚线看不见，或者变成了洋红色？** 看看 `Path Preview` 上的线条渲染器（Line Renderer）有没有用 `PathDashes.mat`。再看层内顺序（Order in Layer）是否大于地面的 `0`，以及世界空间（Use World Space）是否勾上了。
- **刚点播放，控制台就报错并停用 `RoundManager`？** 先看日志具体说的是缺引用还是出生格不可走。报出生格问题时，用 `Spawn Cell` 的 `(x, y, z)` 核对 `Ground` 上确实有地板瓦片，墙层在同一格是空的。
- **三格的路线扣成了三点？** 把这条路在纸上画一遍，从第一格到第二格、再到第三格，只跨了两次。回到代码里检查费用是不是按 `cost = path.Count - 1` 算的。

---

## 自己操作一遍/Verify and Explain

参考工程的既有运行日志记录了出生格、八步绕墙、预览颜色和保留、立即扣点、经过中间格以及回合恢复。等当前源码通过编译，再到游戏视图（Game）按下面的顺序亲手验收。每次按右键时，把指针放在菱形格内。 [Play Mode 日志](<D:/projects/game mods/probably mods/M1-CrimeExpansion-Workbench/lab/NightScenes/NS_DEMO-GPT/Logs/MovementVerification.log>)

- [ ] 从出生格按住右键拖到 `(2, 0)`，松开后看看金色虚线是不是还在。再右键点 `(2, 0)`，看顶部是否立刻变成 `AP 0/2`。留意圆点有没有平滑经过 `(1, 0)`，以及虚线是在什么时候消失的。
- [ ] 重新进入运行模式，这次从出生格拖到 `(2, 4)`，看看绕墙的虚线是不是黑色的。点一下终点，确认圆点仍在出生格，行动力仍是 `2/2`。
- [ ] 画出一条金线后，把鼠标拖过墙格或地图外，看看刚才那条线有没有保留。松手后另外找一格，避开角色格和预览终点，按一次右键，确认它没有触发拖拽或移动。
- [ ] 重新播放，从出生格先走一步到 `(1, 0)`。等虚线收起，再从 `(1, 0)` 拖到 `(2, 0)`，松开右键保留金线。按回车结束回合，确认行动力变为 `0/2`，线变成黑色。再按一次，确认回合号加一、行动力恢复为 `2/2`，同一条路线变回金色。
- [ ] 用自己的话说说，为什么三个格子只扣两点？为什么点数一确定就扣，回合要等圆点走到终点才结束？
- [ ] **换个点数试试。** 退出运行模式，把 `Round Manager` 的 `Action Points Per Round` 设为 `1`。先猜拖到 `(1, 0)` 和 `(2, 0)` 时各会看到什么颜色，再点播放验证，做完记得改回 `2`。

跑完后写下你亲手试过的现象，看看和预期哪里对得上。想用英文写一句预期，可以从 `I expect a two-step route to consume two action points on confirmation.` 开始。
