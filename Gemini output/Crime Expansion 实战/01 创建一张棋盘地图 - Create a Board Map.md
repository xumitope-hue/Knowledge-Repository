# 创建一张棋盘地图/Create a Board Map

我们从一张空场景做起。先用等距瓦片地图（Isometric Tilemap）铺出一块 `3×3` 的地面，再挑一个没有墙的格子当出生点。做到这里，我们就能看懂游戏开局时是怎么把场景里的圆点放到格子正中心的。

我们用 Unity **2021.3.45f2c1** 的 `NS_DEMO-GPT` 工程来做。先打开 `SampleScene` 看看摆好的地面层 `Ground`、墙层 `building` 和圆点角色。等会儿我们在 `Lesson01_Map.unity` 自己铺一遍。 [练习工程](<D:/projects/game mods/probably mods/M1-CrimeExpansion-Workbench/lab/NightScenes/NS_DEMO-GPT>) · [参考场景](<D:/projects/game mods/probably mods/M1-CrimeExpansion-Workbench/lab/NightScenes/NS_DEMO-GPT/Assets/Scenes/SampleScene.unity>)

**运行前提**　当前源码中，`RoundManager` 位于 `NightScenes`，引用了 `NS_DEMO` 下的 `GridPathfinder` 和 `PathPreview`，文件里缺少对应的命名空间导入，编译会报 `CS0246`。可以先完成场景布置和源码阅读，运行验收需等工程通过编译。 [RoundManager.cs](<D:/projects/game mods/probably mods/M1-CrimeExpansion-Workbench/lab/NightScenes/NS_DEMO-GPT/Assets/Scripts/RoundManager.cs>)

> 遇到陌生的 C# 写法，可以点开步骤旁的双链，弄清眼下用到的概念再回来。

## 第一课检查清单/Lesson 1 Checklist

这张清单可以边做边勾。每项都亲手试一次，或用自己的话说一遍。

### A. 认识对象、资源与组件/A. Objects, Assets, and Components

- [ ] 在项目窗口（Project）找到 `SampleScene` 和 `Floor`，在层级窗口（Hierarchy）找到 `Ground`。分别选中 `Floor` 和 `Ground`，说出检查器（Inspector）为什么显示不同内容。 [[Gemini output/Unity/01 编辑器界面 - Editor Interface#编辑器面板/Editor Windows|编辑器面板（Editor Windows）]]
- [ ] 指出 `Ground` 上的变换组件（Transform）、瓦片地图（Tilemap）和瓦片地图渲染器（Tilemap Renderer），并在父对象网格（Grid）上认出等距格子布局（Isometric Cell Layout）。 [[Gemini output/Unity/14 瓦片地图 - Tilemap#网格与瓦片地图/Grid and Tilemap|网格与地图层（Grid and Tilemap）]] · [[Gemini output/Unity/13 网格布局与坐标 - Grid Layout and Coordinates#网格字段/Grid Properties|网格字段（Grid Properties）]]
- [ ] 在瓦片地图（Tilemap）组件上找到动画帧率（Animation Frame Rate）、颜色（Color）、瓦片锚点（Tile Anchor）和方向（Orientation），说出改颜色与改锚点各影响什么；展开信息（Info），找到瓦片（Tiles）和精灵（Sprites）。 [[Gemini output/Unity/14 瓦片地图 - Tilemap#瓦片地图检查器属性/Tilemap Inspector Properties|瓦片地图检查器属性（Tilemap Inspector Properties）]]

### B. 画一张地图/B. Paint a Map

- [ ] 新建并保存 2D 场景，添加等距瓦片地图（Isometric Tilemap），把地图层命名为 `Ground`。指出场景中哪一个是网格（Grid）、哪一个是地图层（Tilemap）。 [[Gemini output/Unity/02 场景 - Scenes#新建并保存场景/Create and Save a Scene|新建并保存场景（Create and Save a Scene）]] · [[Gemini output/Unity/14 瓦片地图 - Tilemap#网格与瓦片地图/Grid and Tilemap|网格与地图层（Grid and Tilemap）]]
- [ ] 在瓦片调色板（Tile Palette）选 `test`，将活动瓦片地图（Active Tilemap）设为自己的 `Ground`。先用画笔（Brush Tool）刷一格，再用矩形填充（Box Fill Tool）铺成 `3×3`，并用选择工具（Select Tool）确认其中一格引用 `Floor`。 [[Gemini output/Unity/16 瓦片调色板与绘制 - Tile Palette and Painting#瓦片调色板绘制工具/Tile Palette Tools|瓦片调色板绘制工具（Tile Palette Tools）]]
- [ ] 擦除（Erase Tool）一格再刷回 `Floor`。试着改一次整层颜色（Color），看看哪些格子跟着变了，再把颜色还原。 [[Gemini output/Unity/16 瓦片调色板与绘制 - Tile Palette and Painting#瓦片调色板绘制工具/Tile Palette Tools|瓦片调色板绘制工具（Tile Palette Tools）]] · [[Gemini output/Unity/14 瓦片地图 - Tilemap#瓦片地图检查器属性/Tilemap Inspector Properties|瓦片地图检查器属性（Tilemap Inspector Properties）]]

### C. 选择出生格与角色/Choose a Spawn Cell and a Player

- [ ] 选一个铺了地面的格子，记下格坐标。保留一个有墙的格子供对比。 [[Gemini output/Unity/13 网格布局与坐标 - Grid Layout and Coordinates#格坐标与世界坐标/Cell and World Coordinates|格坐标与世界坐标（Cell and World Coordinates）]]
- [ ] 把 `PlayerDot.png` 加到场景，找到圆点的精灵渲染器（Sprite Renderer）和层内顺序（Order in Layer）。 [[Gemini output/Unity/11 精灵渲染器 - Sprite Renderer|精灵渲染器（Sprite Renderer）]] · [[Gemini output/Unity/12 二维绘制顺序 - Sorting in 2D#先比较层，再比较层内顺序/Sorting Layers and Order|层内顺序（Order in Layer）]]

### D. 用脚本读取地图/Read the Map from a Script

- [ ] 在 `GridPathfinder.cs` 找到构造函数和 `IsWalkable`，分别判断一格空地、一格墙和一格地图外空白是否能站人。 [[Gemini output/Unity/19 瓦片查询与遍历 - Tilemap Queries and Iteration#读取单格瓦片/GetTile|读取单格瓦片（GetTile、HasTile）]]

### E. 放置并验收角色/Place and Verify the Player

- [ ] 在 `RoundManager.cs` 找到出生格校验和 `Place` 调用，解释为什么圆点位置要用格心的世界坐标。 [[Gemini output/Unity/13 网格布局与坐标 - Grid Layout and Coordinates#获取格心世界坐标/GetCellCenterWorld|获取格心世界坐标（GetCellCenterWorld）]]
- [ ] 在检查器核对 `Spawn Cell` 和场景引用。编译通过后，分别试一个可走格和一个墙格。 [[Gemini output/Unity/07 检查器序列化 - Inspector Serialization#序列化字段与检查器引用/Serialized Fields and Inspector References|序列化字段与检查器引用（SerializeField、Inspector）]]

---

## 1. 认识资源和场景并刷第一格/1. Inspect Assets and Paint the First Cell

我们先打开参考场景看一眼。等会儿要在两个窗口里找东西。项目窗口（Project）里能找到磁盘上的素材，层级窗口（Hierarchy）里能看到摆进当前场景的物体。我们各选一个，看看检查器（Inspector）会显示什么。

1. **看看做好的地图。** 在项目窗口（Project）进入 `Assets/Scenes`，双击 `SampleScene`。展开层级窗口里的网格对象，单击 `Ground`，看右侧检查器里的 `Transform`、`Tilemap` 和 `Tilemap Renderer`。再到项目窗口点一下 `Floor`。这次能看到瓦片资源自己的精灵图片、颜色和碰撞类型。 [[Gemini output/Unity/01 编辑器界面 - Editor Interface#编辑器面板/Editor Windows|编辑器面板（Editor Windows）]] · [[Gemini output/Unity/14 瓦片地图 - Tilemap#网格与瓦片地图/Grid and Tilemap|网格与地图层（Grid and Tilemap）]]
2. **建一张练习场景。** 在顶部菜单选文件 → 新建场景（File → New Scene），用 2D 模板创建场景，保留默认摄像机 `Main Camera`。现在就用文件 → 另存为（File → Save As），保存到 `Assets/Scenes/Lesson01_Map.unity`。 [[Gemini output/Unity/02 场景 - Scenes#新建并保存场景/Create and Save a Scene|新建并保存场景（Create and Save a Scene）]]
3. **给地板加一层地图。** 点游戏对象 → 2D 对象 → 瓦片地图 → 等距（GameObject → 2D Object → Tilemap → Isometric）。看看层级窗口里刚出现的两个对象。父对象叫 `Grid`，我们把下面的 `Tilemap` 改名为 `Ground`。选中这个空图层，按 `Ctrl+D` 复制一份。把副本叫作 `building`，在瓦片地图渲染器（Tilemap Renderer）把层内顺序（Order in Layer）设为 `1`。两层都放在同一个 `Grid` 下面，铺地时把活动瓦片地图选回 `Ground`。 [[Gemini output/Unity/14 瓦片地图 - Tilemap#网格与瓦片地图/Grid and Tilemap|网格与地图层（Grid and Tilemap）]]
4. **铺出 `3×3` 地面。** 打开窗口 → 2D → 瓦片调色板（Window → 2D → Tile Palette），从顶部下拉框选 `test`，把活动瓦片地图（Active Tilemap）设为刚建的 `Ground`。选中 `Floor` 瓦片，用画笔工具（Brush Tool，快捷键 `B`）在场景视图（Scene）点一格试试。能刷上以后，再用矩形填充工具（Box Fill Tool，快捷键 `U`）拖出 `3×3` 的菱形地面。 [[Gemini output/Unity/16 瓦片调色板与绘制 - Tile Palette and Painting#创建调色板并选择目标/Create a Palette and Select a Target|创建调色板并选择目标（Create a Palette and Select a Target）]] · [[Gemini output/Unity/16 瓦片调色板与绘制 - Tile Palette and Painting#瓦片调色板绘制工具/Tile Palette Tools|瓦片调色板绘制工具（Tile Palette Tools）]]

我们来检查刚铺好的地面。场景视图里应该能看到一块 `3×3` 的菱形地面。用选择工具（Select Tool，快捷键 `S`）点其中一格，看看右侧检查器的瓦片字段（Tile）是否显示 `Floor`。

### 参考场景设置/Reference Scene Settings

如果你画出来的地面跟成品显示得不一样，可以切回 `SampleScene`，照着这张表逐项看一遍。

| 对象或组件 | 检查值 |
| --- | --- |
| 父网格（Grid） | 格子布局（Cell Layout）为等距（Isometric），格子尺寸（Cell Size）为 `(1, 0.5, 1)`，间距（Cell Gap）为 `(0, 0, 0)`，换轴（Cell Swizzle）为 `XYZ`。 |
| `Ground` 的瓦片地图（Tilemap） | 动画帧率（Animation Frame Rate）为 `1`，颜色（Color）为白色 `(1, 1, 1, 1)`，瓦片锚点（Tile Anchor）为 `(0.5, 0.5, 0)`，方向（Orientation）为 `XY`。 |
| `Ground` 的瓦片地图渲染器（Tilemap Renderer） | 层内顺序（Order in Layer）为 `0`。 |
| `Ground` 的格坐标范围（cellBounds） | 起点（origin）为 `(-10, -10, 0)`，尺寸（size）为 `(20, 20, 1)`，覆盖 X、Y 为 `-10` 到 `9`、Z 为 `0`。 |

---

## 2. 选定出生格并摆好角色/Choose the Spawn Cell and Set Up the Player

地板铺好了。接下来挑一格作为起点，再放一个圆点当角色。我们的目标是让圆心落在格子中心，所以先要记下棋盘上这一格的地址。

1. **选一个出生格。** 用选择工具（Select Tool）点一格有地面的地方，记下 X、Y、Z。想让它好认一点，可以在 `Ground` 上用 `Spawn point` 覆盖这一格。我们稍后会把这个格坐标填到 `Round Manager` 的 `Spawn Cell`。 [[Gemini output/Unity/13 网格布局与坐标 - Grid Layout and Coordinates#格坐标与世界坐标/Cell and World Coordinates|格坐标与世界坐标（Cell and World Coordinates）]] · [[Gemini output/Unity/15 瓦片资源 - Tile Assets|瓦片资源（Tile Assets）]]
2. **给墙加一格。** 在瓦片调色板（Tile Palette）把活动瓦片地图（Active Tilemap）换成 `building`，选 `Wall`，在另一块有地板的地方刷一格。回头分别选地面层和墙层，点同一个格子，检查两层都有瓦片。我们等会儿用它和出生格做对比。 [[Gemini output/Unity/16 瓦片调色板与绘制 - Tile Palette and Painting#瓦片调色板绘制工具/Tile Palette Tools|瓦片调色板绘制工具（Tile Palette Tools）]]
3. **摆上角色圆点。** 把 `Assets/Sprites/PlayerDot.png` 从项目窗口（Project）拖到场景视图（Scene），把新对象叫作 `Player`。点它的精灵渲染器（Sprite Renderer），把层内顺序（Order in Layer）设为 `3`。回到场景视图，圆点应能显示在地面上方。 [[Gemini output/Unity/11 精灵渲染器 - Sprite Renderer|精灵渲染器（Sprite Renderer）]] · [[Gemini output/Unity/12 二维绘制顺序 - Sorting in 2D#先比较层，再比较层内顺序/Sorting Layers and Order|层内顺序（Order in Layer）]]

现在地面、墙和圆点都在了。我们先看看脚本怎么判断刚才选的那一格能不能站人。

## 3. 检查一格能否站人/Check Whether a Cell Is Walkable

先打开 `Assets/Scripts/GridPathfinder.cs`。这个类有两张地图可以查，下面两段告诉我们，它怎样记住地图，怎样回答某格能不能走。 [GridPathfinder.cs](<D:/projects/game mods/probably mods/M1-CrimeExpansion-Workbench/lab/NightScenes/NS_DEMO-GPT/Assets/Scripts/GridPathfinder.cs>)

### 构造函数保存地面与墙层/Store Ground and Walls in the Constructor

```csharp
        public GridPathfinder(Tilemap ground, Tilemap walls)
        {
            this.ground = ground;
            this.walls = walls;
        }

```

`RoundManager.Start` 会把地面和墙层作为参数传给构造函数（Constructor）。顺着两个等号看一遍。右边是刚传进来的地图，左边有 `this`，指当前寻路器自己的字段。存下来以后，新的格子查同一对地图就行。 [[Gemini output/CSharp/10 类与封装 - Classes and Encapsulation#构造函数与当前实例/Constructors and This|构造函数与当前实例（Constructors and This）]]

### `IsWalkable` 检查单格/Check a Single Cell in IsWalkable

```csharp
        public bool IsWalkable(Vector3Int cell)
        {
            return ground.HasTile(cell) && !walls.HasTile(cell);
        }

```

接下来把一个整数格坐标交给 `IsWalkable`。`HasTile` 会回答指定的图层在这一格有没有瓦片。先查地面，再看墙。在 `Ground` 有地面且 `building` 上这一格是空的情况下，结果才是 `true`。 [[Gemini output/Unity/19 瓦片查询与遍历 - Tilemap Queries and Iteration#读取单格瓦片/GetTile|读取单格瓦片（GetTile、HasTile）]]

现在轮流把 `Ground` 和 `building` 设为活动瓦片地图，看看刚才的出生格和刷了墙的那一格。把这两格的结果各说一遍。再指一格地图外的空格，想想单靠第一项查询能不能得出结论。

## 4. 放置角色并检查出生格/Place the Player and Verify the Spawn Cell

### `Start` 检查引用和出生格/Check References and Spawn in Start

刚才我们能判断一格可不可以站了。接下来看看游戏一打开时怎么用这个结果。打开 `Assets/Scripts/RoundManager.cs`，读一遍 `Start`。Unity 会在这个组件第一次更新之前调用它。 [RoundManager.cs](<D:/projects/game mods/probably mods/M1-CrimeExpansion-Workbench/lab/NightScenes/NS_DEMO-GPT/Assets/Scripts/RoundManager.cs>)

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

先看看开头的五个引用。漏接一个，控制台（Console）就会报告缺少场景引用，并停用这个组件。接齐了，代码用刚才的 `IsWalkable` 核对 `spawnCell`。如果这一格没地板或有墙，会出现写着格坐标的错误。两项检查都通过时，`Start` 调用 `Place` 放好圆点，再用 `BeginRound` 开启第一回合。第二课会继续讲它怎样分配行动力。 [[Gemini output/Unity/06 脚本生命周期 - MonoBehaviour Lifecycle#首次启动回调/Start|首次启动回调（Start）]] · [[Gemini output/Unity/08 日志与控制台 - Logging and Console#日志级别/Log Levels|错误日志（Debug.LogError）]]

### `Place` 把已有角色摆到格心/Place the Scene Player at the Cell Center

知道要站哪一格后，圆点应该用什么坐标？打开 `Assets/Scripts/Player.cs` 看 `Place`。`cell` 是棋盘的整数地址，我们要把它换成场景里的世界位置。 [Player.cs](<D:/projects/game mods/probably mods/M1-CrimeExpansion-Workbench/lab/NightScenes/NS_DEMO-GPT/Assets/Scripts/Player.cs>)

```csharp
        public void Place(Tilemap ground, Vector3Int cell)
        {
            this.ground = ground;
            CurrentCell = cell;
            transform.position = ground.GetCellCenterWorld(cell);
        }

```

第一行存下地图，第二行记住这个格地址。接着用 `GetCellCenterWorld` 算出格心的世界坐标，交给圆点的 `transform.position`。想换起点时，把新的格地址填进检查器，下一次开局就会做同样的换算。 [[Gemini output/Unity/13 网格布局与坐标 - Grid Layout and Coordinates#获取格心世界坐标/GetCellCenterWorld|获取格心世界坐标（GetCellCenterWorld）]]

### 连接场景并验收/Connect and Verify the Scene

现在知道程序需要哪几个对象了。等工程通过编译，回到 `Lesson01_Map.unity`，从检查器里的添加组件（Add Component）挂好脚本。照表把场景里的对象拖入槽位，再用 `Ctrl+S` 保存。 [[Gemini output/Unity/03 游戏对象与组件 - GameObjects and Components#添加组件/Add Component|添加组件（Add Component）]] · [[Gemini output/Unity/07 检查器序列化 - Inspector Serialization#序列化字段与检查器引用/Serialized Fields and Inspector References|序列化字段与检查器引用（SerializeField、Inspector）]]

| 对象 | 检查器配置 |
| --- | --- |
| `Player` | 场景中的圆点，挂载 `Player (Script)` 和精灵渲染器（Sprite Renderer）。 |
| `Path Preview` | 用游戏对象 → 创建空对象（GameObject → Create Empty）创建，添加 `Path Preview (Script)`，同一对象还需要线条渲染器（Line Renderer）。第二课再接虚线材质。 [[Gemini output/Unity/25 线条渲染 - Line Renderer|线条渲染器（Line Renderer）]] |
| `Round Manager` | 用同样的方法创建空对象，添加 `Round Manager (Script)`。把层级窗口的 `Ground`、`building`、`Main Camera`、`Player` 和 `Path Preview` 分别拖入 `Ground`、`Walls`、`Board Camera`、`Player` 和 `Path Preview` 槽。把 `Spawn Cell` 设成你选的格地址，`Action Points Per Round` 保持 `2`。 |

槽接齐后，点播放（Play），到游戏视图（Game）找一找圆心。想试第二个出生格，先退出运行模式（Play Mode），再把 `Spawn Cell` 换成另一格有地面、没墙的坐标。再次播放前先猜圆点会在哪里。最后试试墙格，看看控制台有没有报出你填的那个地址。 [[Gemini output/Unity/05 运行模式 - Play Mode|运行模式（Play Mode）]]

## 新手常见误区/Common Pitfalls

- **明明有地板，还是提示出生格不可走？** 用选择工具（Select Tool）看 `building` 上的同一格是否刷了墙，再核对 `Spawn Cell` 的三个整数。
- **换了标记，圆点没动？** 瓦片供我们看位置，脚本读取的是 `Round Manager` 的 `Spawn Cell`。停在编辑模式时，把新格的坐标填进去，再点播放。
- **圆点被地图遮住了？** 点 `Player`，看看精灵渲染器（Sprite Renderer）的层内顺序（Order in Layer）。也确认 `Main Camera` 对准了你画的地面。

## 验收和我的复述/Verification and My Recap

- [ ] 保存并重新打开 `Lesson01_Map.unity`，找到自己的 `3×3` 地面、墙层、圆点和选中的出生格。
- [ ] 编译通过后点播放（Play），确认层级窗口里的 `Player` 站到你选的格心。
- [ ] 停止播放，换一格可走的出生点再试。最后把坐标换到墙格，核对控制台报出的格地址。

最后用自己的话讲一遍。哪一格能站人，你怎样从两层地图看出来？`GetCellCenterWorld` 又帮圆点算出了什么位置？下一课我们把这些格心连成一条路线。 [[Gemini output/Crime Expansion 实战/02 从拖拽路线到回合移动 - Drag a Route and Take a Turn|第二课 从拖拽路线到回合移动（Drag a Route and Take a Turn）]]
