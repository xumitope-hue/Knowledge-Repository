# 创建一张棋盘地图/Create a Board Map

从出生点向右上走一格，原来要花 1 点。假如我们亲手在这里加一堵墙，小人还能过去吗？再往远处点一格，它会不会自己绕路？今天先验证这两件事。

第一次打开这一课，做到 **把墙擦回去** 就可以合上笔记。后半篇的源码是你做完实验以后回来找原因的地方。想先学会点人和走路，可以从 [[Codex output/Crime Expansion 实战/00 夜班仓库学习清单 - Night Shift Learning Checklist#第一次坐下来，只做这一次移动/Your First Move|一次只走一格]] 开始。

## 先在画面里找到家门口/Find the Starting Cell

打开 Unity Hub，选 [NS_DEMO-AGENTS](<D:/projects/game mods/probably mods/M1-CrimeExpansion-Workbench/lab/NightScenes/NS_DEMO-AGENTS>)，版本为 Unity 2021.3.45f2c1。在 [[Codex output/Unity/01 编辑器界面 - Editor Interface#编辑器面板/Editor Windows|Project 窗口]] 打开 `Assets → Scenes`，双击 [NightShift.unity](<D:/projects/game mods/probably mods/M1-CrimeExpansion-Workbench/lab/NightScenes/NS_DEMO-AGENTS/Assets/Scenes/NightShift.unity>)。先看一眼 Hierarchy 顶部是不是 NightShift，再点工具栏的 [[Codex output/Unity/05 运行模式 - Play Mode#核对对象、画面与日志/Checking Objects, Output, and Logs|Play]]。

![开局的青色人物在地图下方，右栏显示第 1 轮、5 HP 和 2 AP](images/NS-Start.png)

先在图里找青色人物脚下那块菱形。人物有头和脚，我们用**脚下的格子**记位置。刚开始脚在 `(2,2)`。右边红色的 HP 是生命值，先放着。绿色的 AP 是本轮的行动点，两个绿色短条就是两点。

1. 点一下人物，等青色范围出现。把鼠标从脚下沿右上斜边挪到隔壁。盯着顶栏，先找到 `X 03　Y 02`。只要数字对，就找对位置了。看不清可以按 F 切近景。
2. 在这个位置左键点一下。出现 **移动** 和 **放弃**，读一遍“将消耗 1 AP”。现在选“放弃”，我们要把人留在同一格重复实验。
3. 还是从脚下出发，这次沿左上方向挪一格。坐标应为 `(2,3)`。第一步增加的是 x，第二次增加的是 y。图上的菱形摆法叫等距布局（Isometric）。刚刚两次移动鼠标，就是在对照 [[Codex output/Unity/13 网格布局与坐标 - Grid Layout and Coordinates#格坐标与世界坐标/Cell and World Coordinates|格坐标]]。
4. 再按一下 Play 退出，确认已回到编辑状态。后面几步需要把改动画在场景里。

> [!tip]- 没有看到“移动”，先别去改脚本
> 点的是 Scene 还是 Game？如果选中物体后出现了移动手柄，切到 Game。能看到菜单但坐标一直不动时，先点“放弃”。位置和下一张图仍对不上时，点“重新开始”，把人送回 (2,2)。

## 先给同一个格子加一堵墙/One Wall Experiment

这一步会改场景。我们把练习和原关卡分开，这样随时可以跨回原来的画面对照。

**第一步，拿到自己的副本。** 在 Unity 顶部点 [[Codex output/Unity/02 场景 - Scenes#新建并保存场景/Create and Save a Scene|File → Save As]]，选 `Assets/Scenes`，取名 `PracticeBoard.unity`。如果已有同名练习，用一个新的名字。看 Hierarchy 顶部，确认当前打开的是刚才取的名字。这里先停两秒，避免下一笔画在正式关卡里。

**第二步，找到负责墙的图层。** 展开 `Hierarchy → Warehouse`，选中 `Walls`。旁边的 `Ground` 留着，它是脚下的地面。现在要往地面上加一层东西。先在 [[Codex output/Unity/14 瓦片地图 - Tilemap#网格与瓦片地图/Grid and Tilemap|同一网格的两张图]] 上想象一下，把墙拿走以后下面应该还剩什么。

**第三步，只取一块墙砖。** 打开 [[Codex output/Unity/16 瓦片调色板与绘制 - Tile Palette and Painting#创建调色板并选择目标/Create a Palette and Select a Target|Window → 2D → Tile Palette]]。如果已有等距调色板，直接用它。若面板是空的，点 Create New Palette，布局选 Isometric，取名 Practice，保存到练习目录。在 Project 找 `Assets/Art/NightShift/Wall.asset`，把这份 [Wall.asset](<D:/projects/game mods/probably mods/M1-CrimeExpansion-Workbench/lab/NightScenes/NS_DEMO-AGENTS/Assets/Art/NightShift/Wall.asset>) 拖到调色板的空格，点选它。若临时进入了编辑调色板模式，先退出该模式。

**第四步，落一笔。** 在调色板顶部读一遍 `Active Tilemap = Walls`，再把光标移回 **Scene**。点 [[Codex output/Unity/16 瓦片调色板与绘制 - Tile Palette and Painting#瓦片调色板绘制工具/Tile Palette Tools|Brush 画笔]]，从青色人物脚下向右上找第一格，只单击一次。用 Select 工具选该格，核对选区位置、右侧 Tile 引用和 Walls 层。画错一格现在就用 Ctrl+Z 撤回重画。按 Ctrl+S。

**第五步，先查原来的目标。** 再次 Play，点人物。先别急着走。对照刚才能点的 (3,2)，青色范围应该少了这一格，点它也不会出现移动菜单。墙上可能只显示 `X --　Y --`，因为顶栏只给可站地面和货箱显示坐标。这个细节容易让人误以为鼠标失灵了。

> [!question]- 墙已经画上了，为什么还是能走？
> 先停 Play。用 Select 点新画的那一格，分别看 Ground 和 Walls 的 Tile 引用。只把墙的图案刷在 Ground，程序仍读到“这里有地面”。再看 Warehouse 上 Map Manager 的 Walls 字段是否指向刚才画的图层。最后重新 Play，开局时才会根据图层建立这一局的名单。

## 两次点同一块地/Trace Two Routes

墙先留一下。让玩家仍站在 (2,2)，只预览两个目标，每次看完按“放弃”。下面是从正上方看的草图。画纸上 x 向右，y 向上，和游戏里斜着看的角度有区别。

```text
         x=2      x=3      x=4
y=3       甲       乙        ·
y=2       人       墙        丙
y=1       ·        ·         ·
```

先用手指从“人”走到“乙”。每次只许横着或竖着挪一格。再走到“丙”。两次都只有 2 点，你觉得哪次够？试着点一下乙 **(3,3)** 和丙 **(4,2)**。

> [!example]- 展开对照两条路
> 去乙可以从人到甲、从甲到乙，共 2 步。原来经过 (3,2) 的短路被堵了，另一条同样短的路还在。
>
> 去丙原来只要 2 步。墙挡住了正中间，至少得绕上去再下来，或绕下去再上来，共 4 步。丙是空地，仍能预览，却会提示行动力不足。你刚才看到的三个结果分别是**目标被墙挡住**、**能走且够点**、**有路但点不够**。

```mermaid
flowchart LR
    A["人 2,2"] --> B["甲 2,3"]
    B --> C["乙 3,3 · 花 2"]
    C --> D["4,3"]
    D --> E["丙 4,2 · 共花 4"]
    A -. 原先的路 .-> X["3,2 现在有墙"]
```

**把墙擦回去就下课。** 停止 Play。检查当前仍是场景副本，Active Tilemap 仍是 Walls，选择 Eraser，只擦刚才自己画的格。保存、重新运行，(3,2) 应再次可选，(4,2) 应恢复 2 点。若这一格连地面也少了，先撤回来查擦除目标。结束后重新打开原场景 NightShift。

**这两条路已在规则代码里核过一次。** 用实际布局和四条巡逻线，临时把 (3,2) 从可走地面中去掉。到乙经过 (2,3)，仍花 2 点。到丙经过 (2,3)、(3,3)、(4,3)，最后到 (4,2)，共花 4 点。鼠标选层、落笔、再擦掉这一格是留给你的编辑器练习。

你的记录可以只写“加墙前我点了＿＿，看到＿＿。加墙后我点了同一个地方，看到＿＿”。能讲明白丙为什么还可以点，这次练习就有收获。

---

## 下一次再回来，从现象找原因/Choose a Reading Path

- 想继续做地图，直接看 [[Codex output/Crime Expansion 实战/01 创建一张棋盘地图 - Create a Board Map#2. 亲手读图和改一格/Read and Edit One Cell|地图文件是怎样对应到格子的]]。
- 想知道墙为何让 (3,2) 消失，从 [[Codex output/Crime Expansion 实战/01 创建一张棋盘地图 - Create a Board Map#查询一个格子/CanStand|三行的 CanStand]] 读起，再回头看 [[Codex output/Crime Expansion 实战/02 从拖拽路线到回合移动 - Drag a Route and Take a Turn#地图就绪后再放置人物/Load|哪张名单交给了它]]。
- 想知道丙怎么会显示 4 点，跳到 [[Codex output/Crime Expansion 实战/01 创建一张棋盘地图 - Create a Board Map#从玩家所在格向外搜索/Search|搜索]]。想从空白文件学着写，按下面顺序做，一次只写完一个文件。
- 想先玩到宝箱，去 [[Codex output/Crime Expansion 实战/02 从拖拽路线到回合移动 - Drag a Route and Take a Turn#12. 实测路线和边界/Verified Walkthrough and Boundaries|完整路线]]。下一课会讲按钮、镜头和动作播放。

## 从验收结果倒推开发顺序/Work Backwards from Play

先对照 [第 1 轮的实际画面](<D:/projects/game mods/probably mods/M1-CrimeExpansion-Workbench/lab/NightScenes/验收/261212-NightShift/NS-Start.png>) 找到四种对象。动手前读 [[Codex output/Unity/31 从需求到可玩版本 - From Requirements to a Playable Build#写出可观察的规则/Acceptance Criteria|写出可观察的规则]] 和 [[Codex output/Unity/31 从需求到可玩版本 - From Requirements to a Playable Build#区分职责与时序/Responsibilities and Sequence|区分职责与时序]]，试着用一句话描述“玩家站在箱子斜对角时按打开会怎样”。

先读 [本轮已确认的需求](<D:/projects/game mods/probably mods/M1-CrimeExpansion-Workbench/design/261212-1.2 玩家人物建立和鼠标控制移动 - 需求确认.md>)，再读 [时序图第 2 页](<D:/projects/game mods/probably mods/M1-CrimeExpansion-Workbench/design/261211-NightSceneFlow.drawio>) 和 [玩家回合状态机](<D:/projects/game mods/probably mods/M1-CrimeExpansion-Workbench/design/261208-玩家回合状态机.drawio>)。运行时先初始化场景，写代码时先把一格的规则写稳。下面两条线解释这个区别。

```mermaid
flowchart TD
  A["玩家能在货箱旁开箱并继续走"] --> B["需要距离、AP 和开箱记录"]
  B --> C["先做地图与人物占格"]
  C --> D["再做寻路、动作查询"]
  D --> E["再做玩家状态和安保轮转"]
  E --> F["下一课接画面、输入和按钮"]
  F --> G["生成场景，验证操作与边界"]
  G --> H["构建并复测，记录证据"]
```

```mermaid
sequenceDiagram
    participant Scene as NightSceneManager
    participant Map as MapManager
    participant Data as MapData
    participant Game as NightGame
    participant Actors as CharacterManager
    participant Turn as GamerTurn
    Scene->>Map: Load
    Map->>Data: 校验地面、出生格与箱子
    Map->>Game: 传地图、初始 HP 和拐点
    Game->>Actors: 建立名单和巡逻数组
    Game->>Turn: 绑定地图与角色
    Game->>Turn: Begin 赋予 2 AP
    Game->>Actors: 每名保安准备 2 AP
    Map-->>Scene: 角色落在格心，返回新的一局
    Scene->>Scene: 刷新并等待输入
```

第一张图从目标倒推，第二张图从 Play 的入口向下执行。图中的箭头概括调用，实际实例化由构造函数完成。配置非法时会在建立规则数据时抛出异常，先检查 Console 第一条属于本关的堆栈，再进入下一步。[[Codex output/CSharp/20 异常处理 - Exception Handling#抛出与定位/Throw and Locate|抛出与定位]] · [[Codex output/Unity/08 日志与控制台 - Logging and Console#日志级别/Log Levels|日志级别]]

## 1. 先拿四格做实验/Inspect Four Cells

1. 左键点青色 Player，再点 (3,3)。右栏应显示需要 2 AP。先点“放弃”，保留选中。按一次右键，确认范围消失。此时仍有 2 AP。坐标在顶栏显示，等距地图的坐标轴沿画面两条斜线延伸。
2. 再选中，点金色箱子。远处能看见交互选项，打开按钮禁用。箱子有地面，也有独立规则。确认没有自动走过去。
3. 点击“结束回合”再取消。轮数不变。再点一次并确认，观察四名保安依次行动，玩家没有花掉的点不叠加。
4. 退出 Play。在层级面板（Hierarchy）展开 Warehouse，选中 Grid 所在的父对象，看检查器（Inspector）的 Map Manager。依次点 Ground、Walls、Action Range 和 Preview 的引用。下面这张表可用来判断该改哪层。[[Codex output/Unity/03 游戏对象与组件 - GameObjects and Components#添加组件/Add Component|添加组件]] · [[Codex output/Unity/07 检查器序列化 - Inspector Serialization#从检查器验证引用/Verifying References in the Inspector|从检查器验证引用]] · [[Codex output/Unity/12 二维绘制顺序 - Sorting in 2D#先比较层，再比较层内顺序/Sorting Layers and Order|先比较层，再比较层内顺序]]

| 格子或对象 | 画面和数据来源 | 能否站立 |
| --- | --- | --- |
| (2,2) | Ground 有地面，玩家从这里开始 | 离开后能走回来 |
| (2,4) | 地面上叠了 Walls | 不能穿过，需从 (3,4) 或 (4,4) 入内 |
| (6,5) | 初始有 Guard 01 | 保安离开后重新判断 |
| (20,8) | 地面上放 ABoxOfGoods | 开箱前后都不能站立 |

## 2. 亲手读图和改一格/Read and Edit One Cell

[Warehouse.txt](<D:/projects/game mods/probably mods/M1-CrimeExpansion-Workbench/lab/NightScenes/NS_DEMO-AGENTS/Assets/Maps/Warehouse.txt>) 是手工排好的 24 列、16 行布局。左下角是 (0,0)。从上往下数第 1 行对应 y=15，第 16 行对应 y=0。x 从左到右由 0 数到 23。`.` 是普通地面，`#` 叠加墙，`P` 和 `B` 分别标记唯一出生点和唯一货箱。保安拐点存在 Inspector 的 Guards 中。条纹表示装卸区边界，行走费用仍为 1。[[Codex output/CSharp/22 逐行读取文本 - Reading Text Files#行列和原点/Rows Columns and Origin|行列和原点]]

```text
########################
#.......#.....#........#
#.......#.....#..###...#
#..##.....##...........#
#..##...#.....#........#
###..#####..#####...####
#......#.......#.......#
#......#.......#....B..#
#...#.....###.....##...#
#......#.......#.......#
#......#.......#.......#
###..#####..#####...####
........................
..P.........##.....##...
........................
........................
```

回到刚才画过墙的地方。把左上角第一行记为 0，`y = 15 - 行索引`。所以 (3,2) 在索引 13，也就是**从上数第 14 行、从左数第 4 个字符**。先找 P，P 右边那个点就是它。若读成第 3 行，先检查 y 是从哪一端起算的。

> [!example]- 只改文本然后按 Play 会怎样？
> 场景里仍是上次生成的图层。对照 [[Codex output/Crime Expansion 实战/02 从拖拽路线到回合移动 - Drag a Route and Take a Turn#逐行抄写人的地图/Paint|生成器如何读取布局]] 和 [[Codex output/Crime Expansion 实战/02 从拖拽路线到回合移动 - Drag a Route and Take a Turn#地图就绪后再放置人物/Load|Play 到底从哪里取数]]，分别圈出一次读文件和一次读 Tilemap 的位置。

若从空场景复现外观，在 Hierarchy 右键 → 2D Object → Tilemap → Isometric，选父 Grid，检查 Cell Size 为 (1,0.5,1)。把首层命名为 Ground。复制三个空层为 Walls、Action Range、Preview。各层 Transform 局部位置归零。Tilemap Renderer 的 Order in Layer 分别为 0、1、2、3。先在 Ground 用 Deck0 铺一小片，再在 Walls 放一格 Wall。画图实验到这里即可运行观察。只有接好下一课的脚本才会有点击规则。[[Codex output/Unity/13 网格布局与坐标 - Grid Layout and Coordinates#网格字段/Grid Properties|网格字段]] · [[Codex output/Unity/14 瓦片地图 - Tilemap#瓦片地图检查器属性/Tilemap Inspector Properties|瓦片地图检查器属性]] · [[Codex output/Unity/15 瓦片资源 - Tile Assets#从资源到格子/Using a Tile in a Cell|从资源到格子]] · [[Codex output/Unity/17 瓦片地图渲染 - Tilemap Rendering#渲染器字段/Renderer Properties|渲染器字段]]

**为什么有两种改图入口。** 编辑器工具把文本烘焙为可编辑的场景。Play 读取已保存的 Tilemap，修改文本后须使用下一课的重建步骤才会更新正式场景。只改副本可安全试画。若准备长期保留布局改动，应同步回文本并复测巡逻。重建正式场景会替换手调的对象、引用和参数。

## 3. 从编辑器转到脚本/Prepare the Scripts

在 VS Code 选 File → Open Folder，打开 [项目文件夹](<D:/projects/game mods/probably mods/M1-CrimeExpansion-Workbench/lab/NightScenes/NS_DEMO-AGENTS>)。对照 [运行时代码目录](<D:/projects/game mods/probably mods/M1-CrimeExpansion-Workbench/lab/NightScenes/NS_DEMO-AGENTS/Assets/Scripts/NightShift>)。先看 NightShift.asmdef 的 References，它引用 UnityEngine.UI。后面的普通类虽然使用 Vector3Int，但无需挂到 GameObject 上。只有继承 MonoBehaviour 的脚本才作为组件使用。[[Codex output/Unity/28 编辑器自动化 - Editor Automation#程序集边界/Assembly Definitions|程序集边界]] · [[Codex output/Unity/06 脚本生命周期 - MonoBehaviour Lifecycle#脚本组件/Script Components|脚本组件]]

若要从零重写，在独立练习副本中逐个建立同名 .cs 文件，保留原工程作对照。已有完整工程可直接读、下断点、运行测试，不要把同名类再粘贴一遍。同一个文件下各块从第一行开始依次接起来，不复制行号和围栏。原始模板中的空 Start 和 Update 没有保留。每个文件末尾才会合上全部花括号，片段未完成时先别切回 Unity。[[Codex output/CSharp/11 命名空间 - Namespaces#完全限定与导入/Fully Qualified Names and Imports|完全限定与导入]] · [[Codex output/CSharp/10 类与封装 - Classes and Encapsulation#类、对象与成员/Classes, Objects, and Members|类、对象与成员]]

把 `MapData.cs` 当成第一个可保存的完整文件。先写到第 38 行，等 Unity 编译通过。它本身不会出现在 Add Component 列表里。接下来依次补 CharacterManager、ActionManager、GamerTurn、NightGame，每完成一份再看一次 Console。若在现成工程里删掉依赖，原有控制器理应编译失败，所以增量练习应在没有后续脚本的独立副本中进行。

### 从一张空纸到第一个方法/Write Your First Method

如果你在练习副本里第一次面对空文件，可以按这个顺序写。只想读成品，跳到下一节就行。

1. 先在纸上写一句“给我一个格子，我答它能不能站”。把问题拆成两头，送进来的是格坐标 `Vector3Int`，送出去的是可以表示真假的 `bool`。这两样就决定了 [[Codex output/CSharp/09 方法 - Methods#方法声明/Method Declaration|方法声明]] 里括号内外的类型。
2. 在 VS Code 的独立练习工程建 `Assets/Scripts/NightShift/MapData.cs`。把第一段的 using、namespace 和 class 写到类的左花括号。编辑器可能已经帮你补了两只右花括号，把光标放在类里面。下面每一段都在这对括号里面接着写，最后核对括号一次即可。第一次看这些符号，先读 [[Codex output/CSharp/02 变量与赋值 - Variables and Assignment#从第一对大括号读到屏幕/Read a Console Program|入口、括号和分号]]。
3. 第一次跟写先对着原文，按顺序补字段、构造函数、CanStand 和 Adjacent。写到一个方法末尾就用手指指一下这对括号从哪儿开始。等这一份文件完整后再回 Unity。若第一个错误是 `CS1513`，通常要补一只右花括号，先看报错行上面有没有一段没合上。
4. 第二次把 [[Codex output/Crime Expansion 实战/01 创建一张棋盘地图 - Create a Board Map#查询一个格子/CanStand|CanStand 方法]] 遮住。只看字段名，自己写出“查名单、把真假送回来”的那一句。忘记语法时按提示顺序看，哪一步已经能写就停在哪儿。

> [!hint]- 第一个提示，只给你名字
> 名单叫 floor，要找的格子叫 cell。集合里负责回答“有吗”的方法叫 Contains。

> [!hint]- 第二个提示，按执行顺序念
> 先请 floor 检查圆括号里的 cell，得到一个真假。再把这整个查询放到 return 后面。结果要送回调用者，所以这一句要以分号结束。

> [!example]- 写完再对照
> `return floor.Contains(cell);`。如果少了 return，方法声明承诺会给出 bool，调用它的人却收不到结果。语法能通过编译以后，拿一个普通地格和一个箱格分别预测一次。

**换个做法会怎样？** 地面也可以存成一张布尔数组，每个位置写能走或不能走。固定矩形、整张图频繁扫描时很直观，读取前要把地图边界和数组下标对应好。这次从 Tilemap 收到一串实际存在的格地址，选择 HashSet 直接按地址查，省去换算。代价是每个元素还有额外存储开销。

## 4. 棋盘给谁读/MapData

把地图想成一张允许进入的格子清单。角色不需要知道地板是哪张图，只需要给出坐标，问能否站立。先从这里写起，后面巡逻检查、寻路和开箱都能问同一份数据。

打开 [MapData.cs](<D:/projects/game mods/probably mods/M1-CrimeExpansion-Workbench/lab/NightScenes/NS_DEMO-AGENTS/Assets/Scripts/NightShift/MapData.cs>)，从文件开头顺着读。自己重写时，把本节的各段从上到下接在同一个文件里。

> [!tip]- 读到生词时再查
> [[Codex output/CSharp/10 类与封装 - Classes and Encapsulation#类、对象与成员/Classes, Objects, and Members|类、对象与成员]] · [[Codex output/CSharp/11 命名空间 - Namespaces#完全限定与导入/Fully Qualified Names and Imports|完全限定与导入]] · [[Codex output/Unity/13 网格布局与坐标 - Grid Layout and Coordinates#格坐标与世界坐标/Cell and World Coordinates|格坐标与世界坐标]]

### 给地图一套固定的说法/Declarations

现在手里有一张空白清单。先给“哪些方向能走”“哪些格子有地面”“人和箱子从哪里开始”各留一个位置。先写到 `Box` 那一行，不用把后面的判断一起想完。

MapData.cs 第 1～17 行

```csharp
using System;
using System.Collections.Generic;
using UnityEngine;

namespace NightShift
{
    public sealed class MapData
    {
        public static readonly Vector3Int[] Directions =
        {
            Vector3Int.right, Vector3Int.left, Vector3Int.up, Vector3Int.down
        };

        private readonly HashSet<Vector3Int> floor;
        public Vector3Int Spawn { get; }
        public Vector3Int Box { get; }

```

第一遍只读 `private readonly HashSet<Vector3Int> floor;`。从右往左看，`floor` 是我们给这份名单起的名字。尖括号里的 `Vector3Int` 说每一项是一个整数坐标。外面的 `HashSet` 说明要问的是“名单里有没有它”。`private` 把直接改名单的入口留在类里面。

把手指停在分号上。现在只声明了一个能保存引用的字段。新对象刚分到这个字段、还没走到下面的赋值时，值是 `null`。好比桌上预留了一处放登记簿的位置。**哪一句才把登记簿放过来？** 接下来找 `new`。

> [!info]- MapData.cs 第 1～17 行的语法和细节
> 前三行导入异常类型、集合和 Unity 的坐标类型。命名空间 NightShift 隔开旧 Demo。
> 
> Vector3Int 是包含三个整数分量的值类型，我们取 z 为 0。Directions 数组的右左上下顺序会决定两条等长路径先用哪一条。
> 
> static 表示所有地图共用，readonly 限制重新赋值，仍应避免改动数组元素。floor 只能由本类访问，Spawn 和 Box 允许外部读取。
>
> [[Codex output/CSharp/01 数据类型 - Data Types#值类型与引用类型/Value and Reference Types|值类型与引用类型]] · [[Codex output/CSharp/06 数组 - Arrays#创建与访问/Creation and Access|创建与访问]] · [[Codex output/CSharp/10 类与封装 - Classes and Encapsulation#常量、只读字段和计算属性/Constants Readonly Fields and Computed Properties|常量、只读字段和计算属性]] · [[Codex output/CSharp/12 泛型 - Generics#泛型类型与类型实参/Generic Types and Type Arguments|泛型类型与类型实参]]

### 从合法地面扣掉货箱/MapData

紧挨着 `Box` 的下一行，写一个和类同名的 `MapData(...)`。别人把地面清单、出生点、箱子位置交过来，这里负责接住。

MapData.cs 第 18～27 行

```csharp
        public MapData(IEnumerable<Vector3Int> cells, Vector3Int spawn, Vector3Int box)
        {
            floor = new HashSet<Vector3Int>(cells);
            if (!floor.Contains(spawn) || !floor.Contains(box) || spawn == box)
                throw new ArgumentException($"Invalid spawn {spawn} or box {box}.");
            Spawn = spawn;
            Box = box;
            floor.Remove(box);
        }

```

先用纸代替程序，假设 `cells` 里只有 (2,2)、(3,2)、(4,2)，人从 (2,2) 出发，箱子放在 (4,2)。

1. 先看等号右边。`new HashSet<Vector3Int>(cells)` 按收到的三项建立一份新集合。再看左边，`floor =` 把新集合的引用交给刚才留好的字段。原始的 `cells` 仍是三项。
2. `if` 里三个条件由 `||` 隔开，依次读成“人没地可站”“箱子底下没地”“两者重合”。哪怕只中一条都需要停下来检查配置。我们这三格可以通过。
3. `Spawn = spawn;` 左边大写的是以后能读到的属性，右边小写的是这次传进来的参数。记录好两个地址以后，`Remove` 拿掉箱格。现在 `floor` 有两项，`Box` 仍记得 (4,2)。

> [!question]- 为什么不在最开始就把箱格删掉？
> 用铅笔先把 (4,2) 划掉，再回去读 `!floor.Contains(box)`。即使箱子本来放得好好的，这句也会变成真，程序会误报地图配置错误。

> [!info]- MapData.cs 第 18～27 行的语法和细节
> 构造函数在 new MapData 时执行。cells 是可以依次读取的坐标。
> 
> 先复制成集合，检验出生点和箱子都在地面上且互不重叠，再记录两者，最后移除箱子所在格。顺序反过来，合法货箱也会被当成没有地面。
> 
> 若看到 Invalid spawn，先查传入的格子，不要删掉检查。
>
> [[Codex output/CSharp/10 类与封装 - Classes and Encapsulation#构造函数与当前实例/Constructors and This|构造函数与当前实例]] · [[Codex output/CSharp/19 哈希集合 - HashSet#加入、查询与移除/Add Contains and Remove|加入、查询与移除]] · [[Codex output/CSharp/04 运算符 - Operators#布尔运算与短路/Logical Operators and Short-Circuiting|布尔运算与短路]] · [[Codex output/CSharp/20 异常处理 - Exception Handling#抛出与定位/Throw and Locate|抛出与定位]]

### 查询一个格子/CanStand

手上有名单了。寻路的人每次只给你一个坐标，只要一个“可以”或“不行”。把这句问答写在构造函数最后一只右花括号的下面。

MapData.cs 第 28～32 行

```csharp
        public bool CanStand(Vector3Int cell)
        {
            return floor.Contains(cell);
        }

```

拿刚才的 (4,2) 代进 `cell`。`floor.Contains(cell)` 先得出 `false`，`return` 把这个答案送回提问的地方。换成 (3,2) 试一次，答案翻转了。还记得画墙的实验吗？墙是在 [[Codex output/Crime Expansion 实战/02 从拖拽路线到回合移动 - Drag a Route and Take a Turn#地图就绪后再放置人物/Load|收集地面时]] 就被跳过，箱格则在刚才的构造函数里被去掉。

这里的 `CanStand` 只问地面条件。正式关卡里的 (6,5) 有保安，地面查询依然会答 `true`。要阻止两个人站到一起，接下来还得请人物名单回答一次。

> [!info]- MapData.cs 第 28～32 行的语法和细节
> 调用者给一个坐标，Contains 回答集合里有没有它，返回 true 或 false。这里不知道保安的位置。
> 
> 墙和箱子属于固定布局，保安会移动，把人物也写进这份集合会留下旧位置。
>
> [[Codex output/CSharp/09 方法 - Methods#方法声明/Method Declaration|方法声明]] · [[Codex output/CSharp/19 哈希集合 - HashSet#选用稳定的键/Stable Keys|选用稳定的键]]

### 用距离定义正交相邻/Adjacent

现在换一个问题。人站在箱子旁边可不可以伸手打开？把“旁边”画在纸上，先划掉四个斜角，再写 `Adjacent`。

MapData.cs 第 33～38 行

```csharp
        public static bool Adjacent(Vector3Int a, Vector3Int b)
        {
            return a.z == b.z && Mathf.Abs(a.x - b.x) + Mathf.Abs(a.y - b.y) == 1;
        }
    }
}
```

| 人在 | 箱子在 | 横差绝对值 + 纵差绝对值 | 答案 |
| --- | --- | --- | --- |
| (19,8) | (20,8) | 1 + 0 | 真 |
| (19,7) | (20,8) | 1 + 1 | 假 |
| (20,8) | (20,8) | 0 + 0 | 假 |

`Abs` 把左右两个方向的差都变成非负距离，`a.z == b.z` 先要求同一平面。末尾两个额外的 `}` 依次合上类和命名空间。这是第一个可以把文件保存好、切回 Unity 看 Console 的位置。到这里即使没写一行画图代码，也能用三个例子验证规则。

> [!info]- MapData.cs 第 33～38 行的语法和细节
> 从 (19,8) 到 (20,8) 的横向差是 1，纵向差是 0，绝对值相加恰好为 1。从 (19,9) 到同一个箱子总差是 2，所以斜角不行。
> 
> z 不同也不行。结尾两层大括号依次关闭类和命名空间。
> 
> 保存后 Console 应没有本文件的编译错误。
>
> [[Codex output/CSharp/04 运算符 - Operators#相等比较/Equality Operators|相等比较]] · [[Codex output/Unity/24 逐帧移动 - Frame Movement#按固定时长插值/Timed Interpolation|按固定时长插值]]

## 5. 把巡逻拐点展开成每一步/CharacterManager

只配置几个拐点比手写一长串格子更容易维护。执行时又必须每一步都知道下一格。选择在创建保安时一次展开路线，代价是每条路线占一段数组空间。先写单名保安，再写所有人的位置管理。

打开 [CharacterManager.cs](<D:/projects/game mods/probably mods/M1-CrimeExpansion-Workbench/lab/NightScenes/NS_DEMO-AGENTS/Assets/Scripts/NightShift/CharacterManager.cs>)，从文件开头顺着读。自己重写时，把本节的各段从上到下接在同一个文件里。

> [!tip]- 读到生词时再查
> [[Codex output/CSharp/06 数组 - Arrays#引用与遍历/References and Iteration|引用与遍历]] · [[Codex output/CSharp/13 列表 - List#清空和固定路径快照/Clear and ToArray|清空和固定路径快照]]

### 一名保安需要记住什么/Declarations

地图能判断一格，保安还要知道自己走到了第几格。把一条路线画成一排格，用硬币代表人，再拿一个小箭头指向**下一格**。

CharacterManager.cs 第 1～15 行

```csharp
using System;
using System.Collections.Generic;
using UnityEngine;

namespace NightShift
{
    public sealed class Guard
    {
        private readonly Vector3Int[] route;
        private int next;
        public Vector3Int Cell { get; private set; }
        public int AP { get; private set; }
        public bool MustInteract { get; private set; }
        public Vector3Int NextCell => route[next];

```

第一个拐点写 (6,5)，往左的下一格写 (5,5)。把 `Cell` 放在硬币旁，把 `next` 写在箭头下。`route[next]` 才是下一个坐标。注意 `next` 是一个编号，`NextCell` 是用编号查出的地址。

> [!info]- CharacterManager.cs 第 1～15 行的语法和细节
> 同一文件第一个类是 Guard。route 保存完整格序列，next 指向下次要去的格子。
> 
> Cell、AP、MustInteract 允许别人查看，写入保留在本类。NextCell 每次读取都从 route 取下一个值，避免缓存与索引不一致。
>
> [[Codex output/CSharp/10 类与封装 - Classes and Encapsulation#字段与自动属性/Fields and Auto Properties|字段与自动属性]] · [[Codex output/CSharp/10 类与封装 - Classes and Encapsulation#常量、只读字段和计算属性/Constants Readonly Fields and Computed Properties|常量、只读字段和计算属性]]

### 验证线段并逐格展开/Guard

配置只有四个拐点。要让保安每次正好走一格，先在构造函数里把长线展开。第一次只追第一段，后面三段可以等第一段走通再看。

CharacterManager.cs 第 16～41 行

```csharp
        public Guard(MapData map, Vector3Int[] corners)
        {
            if (corners == null || corners.Length < 2)
                throw new ArgumentException("Missing patrol corners.");

            var cells = new List<Vector3Int>();
            for (int i = 0; i < corners.Length; i++)
            {
                Vector3Int from = corners[i];
                Vector3Int to = corners[(i + 1) % corners.Length];
                if (from.z != 0 || to.z != 0 || (from.x == to.x) == (from.y == to.y))
                    throw new ArgumentException($"Patrol must use straight segments: {from} to {to}.");

                Vector3Int step = new Vector3Int(Math.Sign(to.x - from.x), Math.Sign(to.y - from.y), 0);
                for (Vector3Int cell = from; cell != to; cell += step)
                {
                    if (!map.CanStand(cell))
                        throw new ArgumentException($"Blocked patrol cell {cell}.");
                    cells.Add(cell);
                }
            }
            route = cells.ToArray();
            Cell = route[0];
            next = 1;
        }

```

把 `i` 固定为 0，`from=(6,5)`，`to=(2,5)`。两个 x 相等吗？否。两个 y 相等吗？是。把两个答案再拿来比较，`false == true` 得到假，说明没有触发非法线段的异常。若两个答案同为真，拐点重合。同为假，则走成了斜线。

横向步长是 `Math.Sign(2 - 6)`，得到 -1。纵向是 0。依次把 (6,5)、(5,5)、(4,5)、(3,5) 写进 cells。下一次一到 (2,5)，`cell != to` 为假。这一个拐点留给下一段作为开头。最后一段里 `(3 + 1) % 4` 得到 0，就接回第一段了。

写完 `ToArray()`，再把刚才的硬币放在 `route[0]`，箭头放在 `route[1]`。要是 Console 提示 `Blocked patrol cell`，先沿报出的坐标查地面，检查是否把墙画进了巡逻线。

> [!info]- CharacterManager.cs 第 16～41 行的语法和细节
> 传入地图和拐点。第一个 if 阻止空数组。
> 
> 循环用余数让最后一段接回首点。两端的 x 是否相等和 y 是否相等若得出一样的布尔值，就意味着两者都相等或都不同，分别是重复点与斜线，都拒绝。
> 
> Math.Sign 只取增减方向。从 (6,5) 到 (2,5) 依次写入 6、5、4、3，终点 2 由下一段写入，拐角不会重复。
> 
> ToArray 冻结这次展开得到的顺序。角色站在索引 0，下一格读索引 1。
>
> [[Codex output/CSharp/04 运算符 - Operators#余数与循环索引/Modulo and Wrapping|余数与循环索引]] · [[Codex output/CSharp/08 循环语句 - Loops#计数循环/for Loop|计数循环]] · [[Codex output/CSharp/13 列表 - List#添加、按索引读取和反转/Adding, Indexing, and Reversing|添加、按索引读取和反转]] · [[Codex output/CSharp/20 异常处理 - Exception Handling#选择异常类型/Choosing Exception Types|选择异常类型]]

### 准备本轮点数/Begin

新回合只需要发新的点数。看看你手里的硬币和箭头，有哪一个应该跟着回到起点？

CharacterManager.cs 第 42～47 行

```csharp
        public void Begin(int points)
        {
            AP = points;
            MustInteract = false;
        }

```

都留在原地。试着先把保安走到 (4,5)，再在纸上执行 `Begin(2)`。把 AP 写成 2，擦掉上次的强制标记，下一格还是 (3,5)。

> [!info]- CharacterManager.cs 第 42～47 行的语法和细节
> 外层每轮把点数传进来，清掉强制标记。这里没有改 Cell 或 next，所以新一轮仍从原处接着走。
> 
> 遇到前方被占用的情况，外层还会传入 0 表示本轮到此为止。
>
> [[Codex output/CSharp/02 变量与赋值 - Variables and Assignment#声明、初始化和赋值/Declaration, Initialization, and Assignment|声明、初始化和赋值]]

### 移动后才判断强制行动/Move

现在把玩家的纸片放到 (3,4)。让保安从 (4,5) 出发。读到最后一行以前，先判断该用移动前还是移动后的点数。

CharacterManager.cs 第 48～55 行

```csharp
        public void Move(Vector3Int player)
        {
            Cell = NextCell;
            next = (next + 1) % route.Length;
            AP--;
            MustInteract = AP > 0 && MapData.Adjacent(Cell, player);
        }

```

| 读完哪一句 | 保安位置 | 还剩 AP | 接着要检查什么 |
| --- | --- | --- | --- |
| 进入 Move | (4,5) | 2 | 下一格 (3,5) |
| `Cell = NextCell` | (3,5) | 2 | 箭头还没挪 |
| 更新 next | (3,5) | 2 | 新的下一格是 (2,5) |
| `AP--` | (3,5) | 1 | 和玩家的距离是 1 |
| 写 MustInteract | (3,5) | 1 | 标记为真，等下一次结算 |

此时玩家 HP 仍然是 5。换成只剩 1 AP 才走出这一步，最后一行的左半边就为假，整件事会在这里分岔。

> [!info]- CharacterManager.cs 第 48～55 行的语法和细节
> 前提由外层保证，当前有点且下一格空闲。先抵达 NextCell，再把索引推到下一格，再扣点，最后判断剩余点与相邻关系。
> 
> 若把 AP 检查放到扣点之前，第二步到达也会误报。这里仅安排下个动作，玩家的 HP 还没改。
>
> [[Codex output/CSharp/04 运算符 - Operators#布尔运算与短路/Logical Operators and Short-Circuiting|布尔运算与短路]] · [[Codex output/CSharp/04 运算符 - Operators#余数与循环索引/Modulo and Wrapping|余数与循环索引]]

### 消耗交互点/Interact

保安已经走到旁边。现在再花一次行动，把“必须交互”办完。

CharacterManager.cs 第 56～62 行

```csharp
        public void Interact()
        {
            AP--;
            MustInteract = false;
        }
    }

```

只改两样，`AP` 从 1 到 0，`MustInteract` 变回假。用手指对照上一张表，坐标和下一格都不用重写。至于玩家的生命从哪儿扣，留个书签，等第 8 节读 [[Codex output/Crime Expansion 实战/01 创建一张棋盘地图 - Create a Board Map#结算保安的一次行动/StepGuard|StepGuard]] 时回来对。

> [!info]- CharacterManager.cs 第 56～62 行的语法和细节
> 由外层在下一次处理同一名保安时调用。只消耗 AP 并取消标记，位置和路线索引不变。
> 
> 玩家扣血由负责全部角色的对象做。代码块末尾的右大括号关闭 Guard。
>
> [[Codex output/CSharp/09 方法 - Methods#调用方法并接收返回值/Method Calls and Return Values|调用方法并接收返回值]]

### 建立人物名单/CharacterManager Fields

一名保安写好了。刚才最后一个右花括号合上的是 Guard。现在退回一级缩进，在同一个文件里给整张人物名单开一行。

CharacterManager.cs 第 63～68 行

```csharp
    public sealed class CharacterManager
    {
        public Vector3Int Player { get; private set; }
        public int HP { get; private set; }
        public IReadOnlyList<Guard> Guards { get; }

```

先看谁拥有这三份信息。玩家的位置和生命全局各一份，四名保安就照顺序放进一张表。查询者能读第几名，却不能通过 `IReadOnlyList` 调 `Add`。

> [!info]- CharacterManager.cs 第 63～68 行的语法和细节
> 在相同命名空间继续写 CharacterManager。角色共享的 Player 和 HP 只保存在这里。
> 
> Guards 暴露只读列表，调用者能按编号访问，不能通过这个接口增删。列表里的 Guard 自身仍能改变。
>
> [[Codex output/CSharp/13 列表 - List#只读列表接口/IReadOnlyList|只读列表接口]]

### 按配置顺序登记/CharacterManager

先摆人，再挨个登记保安。设想第二名也想站第一名的格子，我们在什么时刻能发现？

CharacterManager.cs 第 69～85 行

```csharp
        public CharacterManager(MapData map, int hp, IEnumerable<Vector3Int[]> patrols)
        {
            if (hp < 1)
                throw new ArgumentOutOfRangeException(nameof(hp));
            Player = map.Spawn;
            HP = hp;
            var guards = new List<Guard>();
            Guards = guards;
            foreach (Vector3Int[] route in patrols)
            {
                var guard = new Guard(map, route);
                if (guard.Cell == Player || GuardAt(guard.Cell))
                    throw new ArgumentException($"Occupied spawn {guard.Cell}.");
                guards.Add(guard);
            }
        }

```

执行到 `Guards = guards;` 时，右边是刚建好的空列表，左边是类提供给其他方法看的入口。两边都指着同一份名单。第一名通过后 `guards.Add(guard)` 会改变这份名单。第二名进来时，下面即将编写的 `GuardAt` 就能查到第一名。

> [!info]- CharacterManager.cs 第 69～85 行的语法和细节
> 先确认 hp 为正，再摆放玩家。把刚创建的空列表交给 Guards 后才遍历输入路线，否则校验重复出生位置时还没有名单可查。
> 
> 每次构造一名 Guard，遇到玩家或已登记保安占格就停止并指出坐标。最后名单次序也决定行动次序。
>
> [[Codex output/CSharp/08 循环语句 - Loops#遍历集合/foreach Loop|遍历集合]] · [[Codex output/CSharp/13 列表 - List#添加、按索引读取和反转/Adding, Indexing, and Reversing|添加、按索引读取和反转]] · [[Codex output/CSharp/20 异常处理 - Exception Handling#选择异常类型/Choosing Exception Types|选择异常类型]]

### 查询有没有保安/GuardAt

把刚才欠下的“这个位置有没有保安”补上。调用它时，交进来的是一个坐标。

CharacterManager.cs 第 86～93 行

```csharp
        public bool GuardAt(Vector3Int cell)
        {
            foreach (Guard guard in Guards)
                if (guard.Cell == cell)
                    return true;
            return false;
        }

```

第一次拿 (6,5) 查，匹配第一名就可以回去。第二次拿 (2,2) 查，得问完所有人才能答没有。若把 `return false` 缩进到循环里，第一名答没有就会漏掉后面三个人。

> [!info]- CharacterManager.cs 第 86～93 行的语法和细节
> 遍历 Guards，发现第一个匹配立即返回 true。遍历完成仍没找到才返回 false。
> 
> 四名保安直接遍历容易核查，单位很多时再考虑按坐标建立字典并同步移动。
>
> [[Codex output/CSharp/09 方法 - Methods#提前返回/Early Return|提前返回]] · [[Codex output/CSharp/15 字典 - Dictionary#添加与查找/Add, ContainsKey, and TryGetValue|添加与查找]]

### 只记一格的位置变化/MovePlayer

把玩家沿路线挪一步，先只改纸面上的地址。

CharacterManager.cs 第 94～98 行

```csharp
        public void MovePlayer(Vector3Int cell)
        {
            Player = cell;
        }

```

`Player = cell;` 写下新的规则坐标。它没有扣点，也没有计算像素。第二课的 [[Codex output/Crime Expansion 实战/02 从拖拽路线到回合移动 - Drag a Route and Take a Turn#让身体在规定时间抵达/Travel|Travel]] 会拿这里的结果，把画面中那个人带过去。

> [!info]- CharacterManager.cs 第 94～98 行的语法和细节
> 已检查过的路径每前进一步调用一次。这里只接收新格子，不读鼠标也不控制动画。
> 
> 随意从别的脚本直接调用会绕过合法性判断，操作入口应当走后面的 Commit。
>
> [[Codex output/CSharp/10 类与封装 - Classes and Encapsulation#访问修饰符/Access Modifiers|访问修饰符]]

### 扣除一点生命/Damage

最后，给玩家留一个明确的扣血入口。

CharacterManager.cs 第 99～104 行

```csharp
        public void Damage()
        {
            HP = Mathf.Max(0, HP - 1);
        }
    }
}
```

`HP = 1` 时，右边算出 `Max(0,0)`，保存 0。再试一次 `HP = 0`，会算出 `Max(0,-1)`。把这两行结果写下来。现在这两个类都已合上，可以保存 CharacterManager.cs，再回 Unity 查第一条编译错误。

> [!info]- CharacterManager.cs 第 99～104 行的语法和细节
> 当前生命减一后用 Mathf.Max 与 0 比较，保留较大者。比如 HP 是 1 就落在 0，界面不出现负数。
> 
> 是否立即终止整轮要留给下一层判断。保存后可检查两类都在 NightShift 命名空间中。
>
> [[Codex output/Unity/24 逐帧移动 - Frame Movement#按固定时长插值/Timed Interpolation|按固定时长插值]]

## 6. 从可达格推导菜单/ActionManager

选中玩家时先做一次广度优先搜索（BFS），悬停时复用结果。地图每步都花 1 点，经过的格子最少就等于消耗最少。以后若加不同费用的地形，须重新比较累计费用，例如改用 Dijkstra 算法。

打开 [ActionManager.cs](<D:/projects/game mods/probably mods/M1-CrimeExpansion-Workbench/lab/NightScenes/NS_DEMO-AGENTS/Assets/Scripts/NightShift/ActionManager.cs>)，从文件开头顺着读。自己重写时，把本节的各段从上到下接在同一个文件里。

> [!tip]- 读到生词时再查
> [[Codex output/CSharp/17 广度优先搜索 - Breadth-First Search#用队列搜索并记录前驱/Searching and Recording Predecessors|用队列搜索并记录前驱]]

### 把可做的事和做不了的原因分开/Declarations

回忆墙边的三个目标。哪块地没有移动选项？哪块地有选项，只是按不下去？这两个问题需要两份答案。

ActionManager.cs 第 1～15 行

```csharp
using System.Collections.Generic;
using UnityEngine;

namespace NightShift
{
    public enum ActionKind { None, Move, Open }
    public enum Block { None, Occupied, NoPath, TooFar, NoPoints, AlreadyOpen }

    public sealed class ActionManager
    {
        private readonly MapData map;
        private readonly CharacterManager actors;
        private readonly Dictionary<Vector3Int, Vector3Int> previous = new Dictionary<Vector3Int, Vector3Int>();
        private readonly Dictionary<Vector3Int, int> distance = new Dictionary<Vector3Int, int>();

```

`ActionKind` 记录要做的动作，`Block` 记录挡住它的理由。对 (4,2) 绕路那次，我们需要能同时表达“这是移动”和“还差点数”。下面的两本字典也各记一件事，`distance` 记步数，`previous` 记上一步站在哪里。

> [!info]- ActionManager.cs 第 1～15 行的语法和细节
> ActionKind 回答要做什么，Block 回答为何不能执行。一个远处的箱子仍然是 Open，原因是 TooFar，因此可以显示灰色按钮。
> 
> previous 存每格从哪里来，distance 存从起点走几步。
>
> [[Codex output/CSharp/18 枚举与状态机 - Enums and State Machines#命名有限的状态/Enum Values|命名有限的状态]] · [[Codex output/CSharp/15 字典 - Dictionary#添加与查找/Add, ContainsKey, and TryGetValue|添加与查找]]

### 接收同一张地图和名单/ActionManager

谁把地图交给动作查询器？先留好接收已有对象的入口。

ActionManager.cs 第 16～21 行

```csharp
        public ActionManager(MapData map, CharacterManager actors)
        {
            this.map = map;
            this.actors = actors;
        }

```

请把 `this.map = map;` 读成“把这次送来的地图交给我以后保管”。左边的 `this` 指这一个 ActionManager，右边从圆括号的参数里找。没有再写 `new MapData`，所以它和角色看到的是同一张地图。

> [!info]- ActionManager.cs 第 16～21 行的语法和细节
> 构造时保存两个已有引用。this.map 表示对象上的字段，右边 map 是这个方法收到的参数。
> 
> 让搜索和移动共用同一份人物位置，避免保安已走而搜索还看上一轮。
>
> [[Codex output/CSharp/10 类与封装 - Classes and Encapsulation#构造函数与当前实例/Constructors and This|构造函数与当前实例]]

### 从玩家所在格向外搜索/Search

把墙擦掉，回到最初的 (2,2)。先猜一猜，两格外的 (3,3)，会记谁是自己的前一格？在下面这段里先只看 `Enqueue` 和 `Dequeue`。

ActionManager.cs 第 22～44 行

```csharp
        public void Search()
        {
            previous.Clear();
            distance.Clear();
            var frontier = new Queue<Vector3Int>();
            frontier.Enqueue(actors.Player);
            distance.Add(actors.Player, 0);

            while (frontier.Count > 0)
            {
                Vector3Int current = frontier.Dequeue();
                foreach (Vector3Int direction in MapData.Directions)
                {
                    Vector3Int next = current + direction;
                    if (!map.CanStand(next) || actors.GuardAt(next) || distance.ContainsKey(next))
                        continue;
                    previous.Add(next, current);
                    distance.Add(next, distance[current] + 1);
                    frontier.Enqueue(next);
                }
            }
        }

```

在纸上把 `(2,2)` 简写为 人，右、左、上、下分别代表四个邻居。先把人放进队里，步数写 0。拿走最左边的一张，才把新发现的格子放去最右边。到这里用的是 [[Codex output/CSharp/14 队列 - Queue#入队、出队和查看队首/Enqueue, Dequeue, and Peek|队列]]。

| 刚取走 | 队列里接下来是谁 | 我们只追 (3,3) 这条线 |
| --- | --- | --- |
| 人 (2,2) | 右、左、上、下 | (3,2) 首次登记，来自人，距离 1 |
| 右 (3,2) | 左、上、下、(4,2)、(3,3)、(3,1) | (3,3) 来自右，距离 2 |
| 左 (1,2) | 下一张是上 | 它没碰到我们的目标 |
| 上 (2,3) | 队首轮到下 | 再遇 (3,3)，发现已登记，跳过 |

第二行有个小细节。向左检查时会见到起点。起点在 `distance` 里已经有 0，不必再排。这就是 `distance.ContainsKey(next)` 的用处。再往下读三句 `Add、Add、Enqueue`，把它们念成“写来源，写步数，等着以后检查它的邻居”。

> [!question]- 如果改成只搜两步会怎样？
> 青色范围仍然可以画。可是一旦 (4,2) 前面添了墙，程序会查不到绕行四步的记录，无法区分有路但点不够与根本没路。当前地图只有 384 个格，选人和走完时各搜一次，鼠标悬停可以继续查表。

> [!info]- ActionManager.cs 第 22～44 行的语法和细节
> 选人和行动后各运行一次。清空两张表，玩家入队并把距离记为 0。
> 
> 每次取出最早入队的格子，按右左上下找邻居。墙、箱、保安和访问过的点用 continue 跳过。
> 
> 给新格记前驱和距起点的步数，再排入队尾。搜索不在第 2 步截断，因为还要预览超出 AP 的路线。
>
> [[Codex output/CSharp/14 队列 - Queue#入队、出队和查看队首/Enqueue, Dequeue, and Peek|入队、出队和查看队首]] · [[Codex output/CSharp/15 字典 - Dictionary#重新搜索前清空/Clearing Search Data|重新搜索前清空]] · [[Codex output/CSharp/08 循环语句 - Loops#条件循环/while and do...while|条件循环]] · [[Codex output/CSharp/08 循环语句 - Loops#跳过一轮与退出循环/break and continue|跳过一轮与退出循环]] · [[Codex output/CSharp/17 广度优先搜索 - Breadth-First Search#用队列搜索并记录前驱/Searching and Recording Predecessors|用队列搜索并记录前驱]]

### 给目标报出代价/Inspect

有了两本字典，右栏还在等答复。先用三行数据看清一个方法为什么既有 `return`，又有两个 `out`。

ActionManager.cs 第 45～64 行

```csharp
        public Block Inspect(Vector3Int target, int ap, bool opened, out ActionKind kind, out int cost)
        {
            kind = ActionKind.None;
            cost = 0;
            if (target == map.Box)
            {
                kind = ActionKind.Open;
                cost = 1;
                if (opened) return Block.AlreadyOpen;
                if (!MapData.Adjacent(actors.Player, target)) return Block.TooFar;
            }
            else
            {
                if (actors.GuardAt(target) || target == actors.Player) return Block.Occupied;
                if (!map.CanStand(target) || !distance.TryGetValue(target, out cost)) return Block.NoPath;
                kind = ActionKind.Move;
            }
            return cost > ap ? Block.NoPoints : Block.None;
        }

```

| 输入，均有 2 AP，箱子未开 | kind（做什么） | cost（花多少） | 返回值（为什么被拦） |
| --- | --- | --- | --- |
| 墙所在格 | None | 0 | NoPath |
| 丙有四步绕路 | Move | 4 | NoPoints |
| 远处的货箱 | Open | 1 | TooFar |

若先按普通地面检查箱格，之前已经把它从名单里去掉，就永远不会出现打开选项。现在先识别箱子，才有机会检查距离。最后一句只有 `cost > ap` 才拦住，恰好够用会放行。

> [!info]- ActionManager.cs 第 45～64 行的语法和细节
> target 是想点的格子，ap 和 opened 是当前状态。out 把动作和消耗带回给调用者，返回值表示阻止原因。
> 
> 先查箱子，因为它已被移出可站立集合。其余目标检查占用、地面和距离表。
> 
> 最后才比较费用，费用恰好等于 AP 时允许执行。
>
> [[Codex output/CSharp/09 方法 - Methods#参数传递/Parameter Passing|参数传递]] · [[Codex output/CSharp/04 运算符 - Operators#条件运算符/Conditional Operator|条件运算符]]

### 从终点倒推实际路线/PathTo

既然 (3,3) 记下自己从 (3,2) 来，我们可以反过来一站站问回去。

ActionManager.cs 第 65～75 行

```csharp
        public void PathTo(Vector3Int target, List<Vector3Int> path)
        {
            path.Clear();
            while (previous.TryGetValue(target, out Vector3Int parent))
            {
                path.Add(target);
                target = parent;
            }
            path.Reverse();
        }

```

第一次查到 (3,2)，先把被问的 (3,3) 放进列表。第二次查到 (2,2)，放入 (3,2)。轮到起点时，它没有前驱，循环停。此刻列表还是倒的，`Reverse()` 之后才是 `[(3,2), (3,3)]`。和 [[Codex output/CSharp/17 广度优先搜索 - Breadth-First Search#最小验证示例/Minimal Verification Example|字母例子]] 比一下，这里故意没把脚下的起点算成要走的一步。

> [!info]- ActionManager.cs 第 65～75 行的语法和细节
> 调用者传入一只可以重复使用的列表。清空列表，从目标格一路查 previous，逐格加入，直到起点没有前驱。
> 
> Reverse 把逆序改成正序。起点本身不入列表，所以两步路线的 Count 正好是 2。
>
> [[Codex output/CSharp/13 列表 - List#清空和固定路径快照/Clear and ToArray|清空和固定路径快照]] · [[Codex output/CSharp/13 列表 - List#添加、按索引读取和反转/Adding, Indexing, and Reversing|添加、按索引读取和反转]] · [[Codex output/CSharp/15 字典 - Dictionary#添加与查找/Add, ContainsKey, and TryGetValue|添加与查找]]

### 只取本轮能走的格子/Reachable

找到的路比这一轮能走的多。画青色地格时，单独筛一下。

ActionManager.cs 第 76～83 行

```csharp
        public IEnumerable<Vector3Int> Reachable(int ap)
        {
            foreach (var pair in distance)
                if (pair.Value > 0 && pair.Value <= ap)
                    yield return pair.Key;
        }
    }
}
```

给三个候选写上 0、1、2。若 `ap = 1`，0 被第一半条件排除，2 被第二半排除，只交出 1。把 AP 改成 0 再试，能交出几个？没有可走格仍可申请结束回合。保存这个文件，先用这三个数检查两个比较符号。

> [!info]- ActionManager.cs 第 76～83 行的语法和细节
> 在 Paint 遍历结果时才逐项执行。pair.Key 是坐标，pair.Value 是步数。
> 
> 排除 0 等于排除自己，再排除费用大于剩余点数的格子。保存后对照 (2,2) 到 (3,3) 应先过 (3,2)。
>
> [[Codex output/CSharp/16 迭代器 - Iterators#暂停后继续/Yield Return|暂停后继续]] · [[Codex output/CSharp/02 变量与赋值 - Variables and Assignment#隐式类型局部变量/Implicitly Typed Local Variables|隐式类型局部变量]]

## 7. 用图来约束输入/GamerTurn

进入玩家回合后，能点击什么由 Selection 决定。图里的“是什么单元格”是一次立即产生结果的判断，直接放到 Click 中调用 Inspect。需要等待下一次输入或动画结束的阶段才保留为状态。

打开 [GamerTurn.cs](<D:/projects/game mods/probably mods/M1-CrimeExpansion-Workbench/lab/NightScenes/NS_DEMO-AGENTS/Assets/Scripts/NightShift/GamerTurn.cs>)，从文件开头顺着读。自己重写时，把本节的各段从上到下接在同一个文件里。

> [!tip]- 读到生词时再查
> [[Codex output/CSharp/18 枚举与状态机 - Enums and State Machines#让输入受阶段约束/Guarded Transitions|让输入受阶段约束]] · [[Codex output/CSharp/18 枚举与状态机 - Enums and State Machines#内外两层如何配合/Hierarchical States|内外两层如何配合]]

### 记录当前选择/Declarations

现在把清单开头的两个 2 放在一起。点人以前和选好目的地以后，点数一样，下一次左键的含义一样吗？

GamerTurn.cs 第 1～20 行

```csharp
using System.Collections.Generic;
using UnityEngine;

namespace NightShift
{
    public enum Selection { Inactive, Choose, Selected, Menu, Executing, ConfirmEnd }

    public sealed class GamerTurn
    {
        private readonly CharacterManager actors;
        private readonly List<Vector3Int> path = new List<Vector3Int>();
        private int step;
        public ActionManager Actions { get; }
        public Selection State { get; private set; }
        public Vector3Int Target { get; private set; }
        public int AP { get; private set; }
        public bool Opened { get; private set; }
        public bool CanEnd => State == Selection.Choose || State == Selection.Selected;
        public bool HasSelection => State == Selection.Selected || State == Selection.Menu;

```

在纸上画三个方格 Choose（等选人）、Selected（等选目标）、Menu（等决定）。用硬币表示当前走到哪一步。`State` 只保存一个位置。`CanEnd` 和 `HasSelection` 是看硬币在哪儿后现算的答案。比如硬币在 Menu 时，前者是假，后者是真。

> [!info]- GamerTurn.cs 第 1～20 行的语法和细节
> Inactive 表示当前没有玩家输入权。path 是待执行路径，step 是下一步索引，Target 仅在菜单和执行阶段有意义。
> 
> CanEnd 从 Choose 和 Selected 推出，HasSelection 从 Selected 和 Menu 推出。Opened 跨轮保留，重开才清除。
>
> [[Codex output/CSharp/10 类与封装 - Classes and Encapsulation#常量、只读字段和计算属性/Constants Readonly Fields and Computed Properties|常量、只读字段和计算属性]] · [[Codex output/CSharp/18 枚举与状态机 - Enums and State Machines#命名有限的状态/Enum Values|命名有限的状态]]

### 创建动作查询器/GamerTurn

谁来准备查路线的工具？顺着 `Actions` 这个名字找它第一次得到值的地方。

GamerTurn.cs 第 21～26 行

```csharp
        public GamerTurn(MapData map, CharacterManager actors)
        {
            this.actors = actors;
            Actions = new ActionManager(map, actors);
        }

```

`actors` 保留下来是因为稍后要改玩家位置。把同一份名单和地图又交给 `new ActionManager(...)`，创建一个专门查路线和代价的对象。这里还没有选人，搜索留到点击那一刻。

> [!info]- GamerTurn.cs 第 21～26 行的语法和细节
> 把刚才创建的地图和名单给 ActionManager。本对象保留 actors 引用，执行移动时就可以写回同一个位置。
>
> [[Codex output/CSharp/10 类与封装 - Classes and Encapsulation#构造函数与当前实例/Constructors and This|构造函数与当前实例]]

### 进入行动选择/Begin

这次由外层说“轮到玩家了”。让手里的硬币回到 Choose，发点数。

GamerTurn.cs 第 27～32 行

```csharp
        public void Begin(int points)
        {
            AP = points;
            State = Selection.Choose;
        }

```

只写两项。重设点数、等待选人。开箱的 `Opened` 在这里没有被改过，所以跨轮仍旧保留。第一次进场就可以点“结束回合”，因为 `CanEnd` 读到了 Choose。

> [!info]- GamerTurn.cs 第 27～32 行的语法和细节
> 外层传 2 过来，AP 直接赋值。State 进入 Choose，用户现在可以立刻点结束回合，完全不需要先选人。
> 
> 不要在这里清空 Opened。
>
> [[Codex output/CSharp/02 变量与赋值 - Variables and Assignment#声明、初始化和赋值/Declaration, Initialization, and Assignment|声明、初始化和赋值]]

### 同一次左键在不同阶段有不同含义/Click

回到 Game。第一遍先点旁边空地，第二遍先点人再点同一块空地。顺着下面两条分支看，哪个 if 在哪一遍有机会成立？

GamerTurn.cs 第 33～48 行

```csharp
        public void Click(Vector3Int cell)
        {
            if (State == Selection.Choose && cell == actors.Player)
            {
                Actions.Search();
                State = Selection.Selected;
            }
            else if (State == Selection.Selected)
            {
                Actions.Inspect(cell, AP, Opened, out ActionKind kind, out _);
                if (kind == ActionKind.None) return;
                Target = cell;
                State = Selection.Menu;
            }
        }

```

| 进来时 | 点哪里 | 执行了什么 | 出去时 |
| --- | --- | --- | --- |
| Choose | (3,2) | 还没点人，两条分支都不走 | Choose |
| Choose | 玩家 (2,2) | Search 一次 | Selected |
| Selected | (3,2) | Inspect 给出 Move，保存目标 | Menu |

这三次 AP 全是 2。`out _` 说明暂时用不着保存报价，`kind` 却要留下决定是否进菜单。不要把点到一格就写成移动。现在还要给玩家反悔的机会。

> [!info]- GamerTurn.cs 第 33～48 行的语法和细节
> 未选人时只认玩家所在格，先搜索再切到 Selected。已选人时，调用 Inspect 检查目标，暂时只取 kind，费用用 out _ 略过。
> 
> 无法作为目标的格子不改变选择。可作为目标时记录 Target 并进入 Menu。
> 
> 用 else if 可以防止同一次点击连续走两条分支。
>
> [[Codex output/CSharp/07 条件分支 - Conditional Statements#条件判断/if and else|条件判断]] · [[Codex output/CSharp/09 方法 - Methods#忽略输出参数/Discarding Outputs|忽略输出参数]]

### 取消和退回/Cancel

点一下“放弃”。这次是放弃刚选的地格，还是连玩家也一起取消？

GamerTurn.cs 第 49～54 行

```csharp
        public void Cancel()
        {
            if (State == Selection.Menu) State = Selection.Selected;
            else if (State == Selection.Selected || State == Selection.ConfirmEnd) State = Selection.Choose;
        }

```

从 Menu 退一层到 Selected，可以马上改点另一个目标。此时再按右键才回 Choose。若是结束确认框，取消后直接回到 Choose。整段没有改写位置或 AP，不需要另外写退款逻辑。

> [!info]- GamerTurn.cs 第 49～54 行的语法和细节
> 在菜单里退回 Selected，便于改选目标。已选中时退回 Choose，取消结束确认也回到 Choose。
> 
> AP 和人物位置都没改变。
>
> [[Codex output/CSharp/07 条件分支 - Conditional Statements#条件判断/if and else|条件判断]]

### 申请结束/RequestEnd

回合刚开始，试着不走路直接按 Enter。把这次按键先当作询问。

GamerTurn.cs 第 55～59 行

```csharp
        public void RequestEnd()
        {
            if (CanEnd) State = Selection.ConfirmEnd;
        }

```

`CanEnd` 问的是当前处在哪一步。无论手里是 2 点还是 0 点，只要在 Choose 或 Selected，就能进入 ConfirmEnd。菜单中先放弃选定动作再按 Enter。

> [!info]- GamerTurn.cs 第 55～59 行的语法和细节
> 只有 CanEnd 为 true 才会弹出结束确认。动画中按下 Enter 不会让一条未执行完的路线中途换轮。
>
> [[Codex output/CSharp/18 枚举与状态机 - Enums and State Machines#让输入受阶段约束/Guarded Transitions|让输入受阶段约束]]

### 确认交接/End

“确认结束”才把这一轮交出去。假如现在误点的是“移动”，也调用到了这里，会发生什么？

GamerTurn.cs 第 60～67 行

```csharp
        public bool End()
        {
            if (State != Selection.ConfirmEnd) return false;
            State = Selection.Inactive;
            AP = 0;
            return true;
        }

```

处在 Menu 时第一行就返回 `false`，原来的点数还在。只有 ConfirmEnd 可以让后面的三句依次生效。先退出玩家输入，再把剩余点数清空，最后把成功的消息送给外层。

> [!info]- GamerTurn.cs 第 60～67 行的语法和细节
> 没有进入 ConfirmEnd 就返回 false。确认成功后禁用玩家状态机、清空剩余 AP、返回 true。
> 
> 把申请和提交拆开，取消就无需恢复点数。
>
> [[Codex output/CSharp/09 方法 - Methods#提前返回/Early Return|提前返回]]

### 提交动作并只扣一次/Commit

现在回头找清单中 2 变成 1 的那一瞬间。拿预览一格做例子，只圈出真正改变 AP 的那一行。

GamerTurn.cs 第 68～83 行

```csharp
        public bool Commit()
        {
            if (State != Selection.Menu) return false;
            Block reason = Actions.Inspect(Target, AP, Opened, out ActionKind kind, out int cost);
            if (reason != Block.None) return false;

            State = Selection.Executing;
            AP -= cost;
            if (kind == ActionKind.Open)
                Opened = true;
            else
                Actions.PathTo(Target, path);
            step = 0;
            return true;
        }

```

`Actions.Inspect` 重新确认目标是否合法，避免用过期报价执行。通过后先锁定为 Executing。此刻 `AP -= cost;` 展开读就是 `AP = AP - cost;`。把数字代进去，2 减 1，写回 1。若点的是两格远的 (3,3)，这里一次扣 2。

扣完才准备路径，`step = 0` 表示下一次从列表第一项开始。尚且没有播放一帧移动。若点的是合法箱子，就让 `Opened` 变真，不把箱格塞进移动路线。

> [!info]- GamerTurn.cs 第 68～83 行的语法和细节
> 先确认在 Menu，再读取最新的阻止原因、动作与费用。通过后先锁定 Executing 再扣点。
> 
> 开箱直接记录 Opened，移动则索取实际路径。step 清零，从路径第一项开始。
> 
> 连续点击时第二次会被状态检查拒绝。
>
> [[Codex output/CSharp/09 方法 - Methods#参数传递/Parameter Passing|参数传递]] · [[Codex output/CSharp/18 枚举与状态机 - Enums and State Machines#让输入受阶段约束/Guarded Transitions|让输入受阶段约束]]

### 推进一步或完成动作/Advance

一条两格的路线，为什么执行 `Advance` 要问三次？先把列表画成两个空格，依次写 (3,2)、(3,3)。

GamerTurn.cs 第 84～98 行

```csharp
        public bool Advance()
        {
            if (State != Selection.Executing) return false;
            if (step < path.Count)
            {
                actors.MovePlayer(path[step++]);
                return true;
            }
            path.Clear();
            Actions.Search();
            State = Selection.Selected;
            return false;
        }
    }
}
```

| 调用 | 进入时 step | 实际结果 | 返回 |
| --- | --- | --- | --- |
| 第一次 | 0 | 读 path[0]，人物记到 (3,2)，step 变 1 | true |
| 第二次 | 1 | 读 path[1]，人物记到 (3,3)，step 变 2 | true |
| 第三次 | 2 | 路径用完，清空、从新位置搜索、回 Selected | false |

`path[step++]` 用旧索引取格子，把计数加一。第一次学可以先在纸上拆开做。三次调用都没再扣 AP。开箱时列表从一开始就为空，因此第一次就走收尾。到这里可以保存整个玩家状态机。

> [!info]- GamerTurn.cs 第 84～98 行的语法和细节
> 调用一次只走一格。step++ 先用旧值取元素，再把索引加一。
> 
> 返回 true 表示这一格需要播放移动。下一次发现没有剩余格子，清路径并重算范围，回到 Selected，返回 false。
> 
> 开箱没有路径，同样走完成分支。零点时状态依然允许申请结束。
>
> [[Codex output/CSharp/04 运算符 - Operators#常见运算符/Common Operators|常见运算符]] · [[Codex output/CSharp/13 列表 - List#清空和固定路径快照/Clear and ToArray|清空和固定路径快照]]

## 8. 让整轮只有一个负责人/NightGame

外层有玩家、巡逻和失败三种阶段。玩家回合受内部状态机约束，巡逻按列表逐个结算。一切点数和生命先在这里及其持有的对象中确定，动画只展示已发生的结果。

打开 [NightGame.cs](<D:/projects/game mods/probably mods/M1-CrimeExpansion-Workbench/lab/NightScenes/NS_DEMO-AGENTS/Assets/Scripts/NightShift/NightGame.cs>)，从文件开头顺着读。自己重写时，把本节的各段从上到下接在同一个文件里。

> [!tip]- 读到生词时再查
> [[Codex output/CSharp/18 枚举与状态机 - Enums and State Machines#内外两层如何配合/Hierarchical States|内外两层如何配合]]

### 分清阶段和一步结果/Declarations

把视角拉远。刚才的硬币只表示玩家在做什么。再加一枚，专门表示轮到哪一方。

NightGame.cs 第 1～18 行

```csharp
using System.Collections.Generic;
using UnityEngine;

namespace NightShift
{
    public enum Phase { GamerTurn, Patrol, Defeat }
    public enum PatrolAction { Move, Interact, Wait, Finished }

    public sealed class NightGame
    {
        public const int Points = 2;
        public MapData Map { get; }
        public CharacterManager Actors { get; }
        public GamerTurn Turn { get; }
        public int Round { get; private set; }
        public Phase Phase { get; private set; }
        public int GuardIndex { get; private set; }

```

外层 `Phase` 有玩家回合、巡逻、失败。内层 `Selection` 管选择。两枚可以同时读成 `GamerTurn + Menu`。保安实际做了什么由 `PatrolAction` 送给画面播放，一次 Move 之后不必离开 Patrol。

> [!info]- NightGame.cs 第 1～18 行的语法和细节
> Phase 说明当前轮到谁，PatrolAction 说明这一次处理具体发生了什么。Points 是玩家和单名保安每轮的预算。
> 
> GuardIndex 指向当前处理的人，不能每动一格就换到下一名。
>
> [[Codex output/CSharp/10 类与封装 - Classes and Encapsulation#常量、只读字段和计算属性/Constants Readonly Fields and Computed Properties|常量、只读字段和计算属性]]

### 创建一局/NightGame

把已完成的五个文件连起来。先看这个构造函数的四行，用手指顺着参数走。

NightGame.cs 第 19～26 行

```csharp
        public NightGame(MapData map, int hp, IEnumerable<Vector3Int[]> patrols)
        {
            Map = map;
            Actors = new CharacterManager(map, hp, patrols);
            Turn = new GamerTurn(map, Actors);
            BeginRound();
        }

```

存下地图 → 用它建名单 → 把两者交给玩家回合 → 最后发第一轮点数。可以试着遮住第二行，看看第三行缺了哪样东西。把必须先有的对象列出来，就能找到编写顺序的理由。

> [!info]- NightGame.cs 第 19～26 行的语法和细节
> 先保留地图，再创建名单，然后把两者交给 GamerTurn。依赖已齐才 BeginRound。
> 
> 刚建好的 int 轮数从默认值 0 开始，因此第一次显示 1。
>
> [[Codex output/CSharp/01 数据类型 - Data Types#默认值/Default Values|默认值]] · [[Codex output/CSharp/10 类与封装 - Classes and Encapsulation#构造函数与当前实例/Constructors and This|构造函数与当前实例]]

### 同时补满本轮预算/BeginRound

轮数从 0 起。哪一行执行后，右栏才有第一轮可显示？

NightGame.cs 第 27～35 行

```csharp
        private void BeginRound()
        {
            Round++;
            Phase = Phase.GamerTurn;
            Turn.Begin(Points);
            foreach (Guard guard in Actors.Guards)
                guard.Begin(Points);
        }

```

一进来 `Round++`，0 成了 1。接下来依次让外层轮到玩家、内层等选人，再给每名保安补满 2 AP。试着只背第一行就能解释为什么一个空过的回合也会让轮次增加。

> [!info]- NightGame.cs 第 27～35 行的语法和细节
> 轮数加一，外层切回玩家，玩家内层进入 Choose。再给每名保安相同的 Points。
> 
> 补充行动力不会让他们在玩家思考时自行移动。
>
> [[Codex output/CSharp/08 循环语句 - Loops#遍历集合/foreach Loop|遍历集合]]

### 确认后进入安保阶段/ConfirmEnd

内层已经答应交出控制权，外层才动。这里有个容易读反的感叹号。

NightGame.cs 第 36～43 行

```csharp
        public bool ConfirmEnd()
        {
            if (!Turn.End()) return false;
            Phase = Phase.Patrol;
            GuardIndex = 0;
            return true;
        }

```

先算 `Turn.End()`。若它回答 false，前面的 `!` 把条件翻成 true，立即返回。若回答 true，才接着切到 Patrol，让 `GuardIndex = 0` 指向名单里的第一名。

> [!info]- NightGame.cs 第 36～43 行的语法和细节
> 先请内部状态机 End。只有它成功退出，外层才切换 Phase 并把 GuardIndex 归零。
> 
> 重复确认会得到 false。
>
> [[Codex output/CSharp/09 方法 - Methods#提前返回/Early Return|提前返回]]

### 结算保安的一次行动/StepGuard

把第 5 节留的书签翻出来。保安在 (4,5)，玩家在 (3,4)，保安还有 2 点。只看第一名，连续问两次 StepGuard。

NightGame.cs 第 44～72 行

```csharp
        public PatrolAction StepGuard()
        {
            if (Phase != Phase.Patrol) return PatrolAction.Finished;
            while (GuardIndex < Actors.Guards.Count && Actors.Guards[GuardIndex].AP == 0)
                GuardIndex++;
            if (GuardIndex == Actors.Guards.Count)
            {
                BeginRound();
                return PatrolAction.Finished;
            }

            Guard guard = Actors.Guards[GuardIndex];
            if (guard.MustInteract)
            {
                guard.Interact();
                Actors.Damage();
                if (Actors.HP == 0) Phase = Phase.Defeat;
                return PatrolAction.Interact;
            }
            if (guard.NextCell == Actors.Player || Actors.GuardAt(guard.NextCell))
            {
                guard.Begin(0);
                return PatrolAction.Wait;
            }
            guard.Move(Actors.Player);
            return PatrolAction.Move;
        }
    }
}
```

第一次不需要交互，下一格 (3,5) 空着。`guard.Move` 走到那里，留下 1 AP 和一个真标记，方法随即返回 Move。**它没有把 GuardIndex 直接加一。**

第二次先问还有没有 AP。因为还剩 1，仍取到同一位保安。进入 `MustInteract`，先用掉保安的点，再由 `Actors.Damage()` 把玩家生命从 5 改到 4。下一次调用才会跳过已经没点的第一名。若这次恰好从 1 减到 0，就切到 Defeat。

> [!tip]- 如果下一格恰好是玩家脚下呢？
> 这一次会执行 `guard.Begin(0)` 并返回 Wait，路线索引没推进。它还没有成功走到相邻格。到这里可以保存 NightGame.cs，接下来用有明确预期的测试核对。

> [!info]- NightGame.cs 第 44～72 行的语法和细节
> 先核对阶段。while 跳过已经耗尽 AP 的人，检查索引在前可以避免越界。
> 
> 全部处理完就开下一轮。否则先看 MustInteract，若为真必须交互、扣血并检查死亡，不能先移动。
> 
> 没有强制行动时再检查下一格是否被占，堵住便放弃余点，下次仍尝试原格。最后才移动一格。
> 
> 通过返回值通知画面该播哪段动画。
>
> [[Codex output/CSharp/04 运算符 - Operators#布尔运算与短路/Logical Operators and Short-Circuiting|布尔运算与短路]] · [[Codex output/CSharp/08 循环语句 - Loops#条件循环/while and do...while|条件循环]] · [[Codex output/CSharp/18 枚举与状态机 - Enums and State Machines#让输入受阶段约束/Guarded Transitions|让输入受阶段约束]]

## 不改脚本也能验证一次扣血/Check the First Guard

现在回到正式的 NightShift。拿一张纸写下玩家、保安 01、HP 三栏。今天只盯离出生点最近的那名保安。这里用的是此前在游戏里操作过的一条路线，和第二课去开箱的路线从第 2 轮起不同。

1. **第 1 轮**。从新局选玩家，点 (3,3)，确认移动。AP 用完后手动结束，再确认。你的角色停在 (3,3)。第一名保安从 (6,5) 经过 (5,5) 到 (4,5)，用完两点。
2. **第 2 轮**。只走到 (3,4)。还有 1 AP，这次把它留着，直接请求结束。看确认提示里的余点，再确认，把注意力放回第一名保安。
3. 他走到 (3,5)，这一次还有一点。你会看到他停在旁边，玩家短暂变红，生命从 5 变成 4。回头看一眼两个人的坐标，确认他们没有重叠。

> [!question]- 画面太快，没看清是走了一步还是两步
> 先核对最后的 HP 和保安停在哪里。在练习副本中选 Night Shift，尝试把 Night Scene Manager 的 Step Seconds 从 0.16 调到 0.5，再从新局重走。只改变了表现时间。要核对数值判定，可用下面的测试把移动和交互拆成两次调用。

## 9. 手算同一条巡逻路线/Trace the Same Patrol

```mermaid
flowchart TD
  A["玩家确认结束"] --> B{"还有保安未处理？"}
  B -- 否 --> C["轮数加一，玩家重新选择"]
  B -- 是 --> D{"当前 AP 大于 0？"}
  D -- 否 --> E["改看下一名保安"] --> B
  D -- 是 --> F{"MustInteract？"}
  F -- 是 --> G["原地用 1 AP，玩家减 1 HP"]
  G --> H{"HP 为 0？"}
  H -- 是 --> I["Defeat 立即停止"]
  H -- 否 --> B
  F -- 否 --> J{"下一格被人占用？"}
  J -- 是 --> K["余点归零，保留路线位置"] --> B
  J -- 否 --> L["走一格，AP 减一"]
  L --> M{"仍有 AP 且正交相邻？"}
  M -- 是 --> N["标记下一步必须交互"] --> B
  M -- 否 --> B
```

假设保安在 (0,2)，向右走，玩家有 5 HP。先用纸盖住最后两栏，自己算一次。这是规则测试的小棋盘，不需要在正式场景挪动人物。

| 玩家位置 | 保安第一步后 | 下一次处理 | 玩家结果 |
| --- | --- | --- | --- |
| (1,3) | 到 (1,2)，余 1 AP，正邻 | 留在原地交互 | 4 HP |
| (2,3) | 到 (1,2)，余 1 AP，斜邻 | 到 (2,2)，已无 AP | 5 HP |
| (1,2) | 下一格被占，本次 Wait | 只有一名保安，下一次就进入新轮，路线未跳格 | 5 HP |

打开 [TurnTests.cs](<D:/projects/game mods/probably mods/M1-CrimeExpansion-Workbench/lab/NightScenes/NS_DEMO-AGENTS/Assets/Tests/PlayMode/TurnTests.cs>)，定位 FirstStepForcesInteractionThenResumesTheSameRoute 和 LastStepOrInitialAdjacencyHasNoExtraDamage。Window → General → Test Runner → PlayMode，先只运行 TurnTests，预期 10 个测试用例通过。第二个方法用两组 TestCase，所以一个方法对应两个用例。若未出现测试，先检查测试程序集和 Console。[[Codex output/Unity/30 游戏测试与构建 - Testing and Building Games#从业务规则到断言/From Rules to Assertions|从业务规则到断言]]

**独立复述。** 为什么相邻时不能在 Move 里直接扣血？把第二行的玩家换到 (0,3)，先预测保安刚开始就相邻是否会扣血，再在 Test Runner 找到对应测试。请写下自己的解释、预测、实际输出、是否借助提示。能修改一个条件并独立验证以后再更新掌握记录。

下一步是[[Codex output/Crime Expansion 实战/02 从拖拽路线到回合移动 - Drag a Route and Take a Turn|从选格到开箱，再回到可操作的新一轮]]。
