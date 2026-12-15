# 从选中玩家到开箱后继续探索/From Player Selection to Free Exploration

当你按了“放弃”，屏幕上的金色路线消失了，小人却还可以马上选下一格。这个时候，程序忘了什么，又记住了什么？

今天从这一次反悔开始。你可以先完整玩一遍，再决定想拆开哪段代码。第一次坐下来，做到 **走两格、放弃一次结束确认** 就够了。若只想跟着走到金色货箱，直接跳到 [[Codex output/Crime Expansion 实战/02 从拖拽路线到回合移动 - Drag a Route and Take a Turn#12. 实测路线和边界/Verified Walkthrough and Boundaries|逐轮路线]]。随时回到 [[Codex output/Crime Expansion 实战/00 夜班仓库学习清单 - Night Shift Learning Checklist|学习清单]]。

从 Unity Hub 打开 [NS_DEMO-AGENTS](<D:/projects/game mods/probably mods/M1-CrimeExpansion-Workbench/lab/NightScenes/NS_DEMO-AGENTS>)，在 Project 双击 [Assets/Scenes/NightShift.unity](<D:/projects/game mods/probably mods/M1-CrimeExpansion-Workbench/lab/NightScenes/NS_DEMO-AGENTS/Assets/Scenes/NightShift.unity>)。上次画过墙的同学先核对 Hierarchy 顶部的场景名。这里需要原图。沿用旧文件名是为了让以前保存的链接仍能打开。新版用左键选地格、右键返回。

## 两次都选同一个目标/Two Attempts

**第一遍，练习反悔。** 进入 Play。点青色角色，等脚下亮起。打开全图时角色在下方。把光标从脚下向右上挪一格，再向左上挪一格，找顶栏 `X 03　Y 03`。这块地在画面上接近角色头顶。左键点下去。先别碰黄色按钮，把画面和下面这张图对一下。

![目标选在 (3,3)，金点经过 (3,2)，右栏行动力仍有 2 点](images/NS-Menu.png)

从图里找三处证据。顶栏是 **03、03**，右栏上面有 **2 / 2**，黄色按钮上方写着 **将消耗 2 AP**。把鼠标从地图移到“放弃”，注意路线还在。点一次“放弃”，再把鼠标放在右栏空白处。这时青色选区和玩家还在，预览的这条路消失了。

**第二遍，真的走过去。** 先别再点人。直接找刚才的 (3,3)，左键一次，点黄色的“移动”。小人先去 (3,2)，再落到 (3,3)。动作短，看不清没关系，先用两条证据验收，AP 已经是 0，右栏仍然是第 1 轮。

**最后，试着反悔另一件事。** 按 Enter，读确认提示，点“取消”。这一次连青色选区也没有了。再按 Enter，点“确认结束”。观察四名保安按先后移动，等右栏变成第 2 轮、2 AP 再进行新操作。

> [!example]- 两次反悔有什么分别？
> “放弃”撤掉这次目标，回到等你选下一格的 Selected。“取消”撤掉结束回合的申请，回到等你选人的 Choose。两次都没替你花点。若取消前已经走完两步，取消结束回合也不会把已经用掉的点退回来。

> [!tip]- 先别往下翻，试一次不用提示的复现
> 在第 2 轮试着选中玩家、预览相邻地格、放弃，最后用右键退到角色上方出现选择箭头。哪一次操作真正放下了玩家的选择？如果你能凭屏幕回答，今天这段就可以停了。

## 1. 先走一遍输入/Follow One Click

重新开始后，可以打开 [原始预览截图](<D:/projects/game mods/probably mods/M1-CrimeExpansion-Workbench/lab/NightScenes/验收/261212-NightShift/NS-Menu.png>) 对照。第一次读状态图，只需用手指走三个名字。`Choose` 是“我等你选人”，`Selected` 是“我等你给他挑目标”，`Menu` 是“这一步已经报了价，等你做决定”。问自己每一下之后，程序还在等谁。

为什么空地有时能点，有时不能？未选人时，点击问题是“我控制谁”。选中后，问题变为“我要对哪个位置行动”。同一份鼠标输入由内层状态机解释。对照 [原始状态机图](<D:/projects/game mods/probably mods/M1-CrimeExpansion-Workbench/design/261208-玩家回合状态机.drawio>)，看看下面每条边对应哪次操作。[[Codex output/CSharp/18 枚举与状态机 - Enums and State Machines#让输入受阶段约束/Guarded Transitions|让输入受阶段约束]]

```mermaid
stateDiagram-v2
    [*] --> Choose: Begin
    Choose --> Selected: 点玩家并搜索
    Selected --> Choose: 右键
    Selected --> Menu: 点目标并查询动作
    Menu --> Selected: 放弃
    Menu --> Executing: Commit 通过
    Executing --> Selected: Advance 完成并重算
    Choose --> ConfirmEnd: 结束回合
    Selected --> ConfirmEnd: 结束回合
    ConfirmEnd --> Choose: 取消确认
    ConfirmEnd --> Inactive: 确认并清零
    Inactive --> Choose: 巡逻结束且存活
    Inactive --> [*]: HP 归零
```

灰色选项不会通过 Commit。未选人点空地、点击墙或点击保安都保持当前阶段。开箱和移动共用 Executing，开箱没有移动路径。动画中收到的地图点击不会穿透到下一步。

**读图的停点。** 给 Menu 画两条不同颜色的线，一条沿“放弃”回 Selected，一条沿“提交”到 Executing。只有第二条经过了 [[Codex output/Crime Expansion 实战/01 创建一张棋盘地图 - Create a Board Map#提交动作并只扣一次/Commit|扣点的那一句]]。再把手指移回 Choose，找一条完全没经过移动就能进入安保回合的路。

## 先拆哪一个问题/Choose a Thread

- 我点到的是角色的头，怎么也算点中？先看 [[Codex output/Crime Expansion 实战/02 从拖拽路线到回合移动 - Drag a Route and Take a Turn#从屏幕点回到目标格/Pick|相机换算]]。
- 我从地图移去按按钮，路线怎么没有跑掉？看 [[Codex output/Crime Expansion 实战/02 从拖拽路线到回合移动 - Drag a Route and Take a Turn#清理并重画可操作范围/Paint|画提示的两种取值]]。
- 我按“移动”以后，谁先扣点，谁来播放？先沿 [[Codex output/Crime Expansion 实战/02 从拖拽路线到回合移动 - Drag a Route and Take a Turn#7. 把一条移动请求追到格心/Trace Movement to the Cell Center|时序图]]，再找 [[Codex output/Crime Expansion 实战/02 从拖拽路线到回合移动 - Drag a Route and Take a Turn#为同一个主按钮分派任务/Confirm|Confirm]]。
- 我想从空白文件开始。先完成 [[Codex output/Crime Expansion 实战/01 创建一张棋盘地图 - Create a Board Map#3. 从编辑器转到脚本/Prepare the Scripts|规则层]]，再跟第 2～6 节接场景。第 8～11 节的工具留到能说清场景里需要哪些对象后再写。

## 2. 搭好成品结构/Prepare the Components

先在 Hierarchy 检查对象，再到 [Assets/Scripts/NightShift](<D:/projects/game mods/probably mods/M1-CrimeExpansion-Workbench/lab/NightScenes/NS_DEMO-AGENTS/Assets/Scripts/NightShift>) 对照同名文件。在空白练习工程复现时，先准备第一课的规则脚本、[地图文本](<D:/projects/game mods/probably mods/M1-CrimeExpansion-Workbench/lab/NightScenes/NS_DEMO-AGENTS/Assets/Maps/Warehouse.txt>)、[原始图片和声音](<D:/projects/game mods/probably mods/M1-CrimeExpansion-Workbench/lab/NightScenes/NS_DEMO-AGENTS/Assets/Art/NightShift>)、2D Tilemap Editor 和 Unity UI。资源目录连同 .meta 保留，旧场景的脚本不用挂到新场景。

| 选中对象 | 在 Inspector 查看 | 引用应指向 |
| --- | --- | --- |
| Warehouse | Grid、Map Manager | 地图四层，Player、ABoxOfGoods、Selection Arrow、4 项 Guards、Board Camera |
| Night Shift | Night Scene Manager | Warehouse 上的 MapManager，HUD 上的 GUIManager，本对象的 AudioSource 和 4 个音效 |
| Night Shift | Input Manager | 同一对象上的 NightSceneManager |
| HUD | Canvas、Canvas Scaler、Graphic Raycaster、GUI Manager | Board Area、标题和数值、主要动作、放弃、结束、重开及视角按钮 |
| Board Camera | Camera、Audio Listener | 正交投影，Z 为 -10，场内只启用一个监听器 |
| EventSystem | Event System、Standalone Input Module | 传统 Input Manager 输入，避免重复提交 Enter |

```mermaid
flowchart LR
  Input["InputManager"] --> Scene["NightSceneManager"]
  UI["GUIManager 按钮"] --> Scene
  Scene --> Map["MapManager 读取和绘制"]
  Scene --> Game["NightGame 外层"]
  Game --> Turn["GamerTurn 内层"]
  Turn --> Actions["ActionManager 选项与路径"]
  Actions --> Data["MapData 固定地面"]
  Actions --> Actors["CharacterManager 动态占格"]
  Game --> Actors
  Scene --> Draw["刷新 UI 与播放动画"]
```

这张图说明职责。真实写入顺序是先完成规则，再写 MapManager、InputManager、GUIManager、NightSceneManager，最后写两个 Editor 工具。运行时的入口却在 NightSceneManager.Start。先写地图可以单独检查坐标。输入和 UI 都要引用控制器，所以这三个文件要一起保存再编译。工具之间也有相互依赖。若先保存其中一个，提示 CS0246 找不到 NightSceneManager，应先核对是否已写完控制器、命名空间和 asmdef。[[Codex output/Unity/28 编辑器自动化 - Editor Automation#程序集边界/Assembly Definitions|程序集边界]]

每个小节给出完整文件中连续的源码，按相同文件名从上往下拼接。第一段是导入、类型声明和字段，末段含关闭类与命名空间的括号。不要再保留创建 C# Script 时附带的模板类。

**这一轮只核对一条连线。** 先选 Night Shift。在 Night Scene Manager 的 Map 字段上单击已有引用，留意 Hierarchy 里哪个对象亮了一下。接着选 Warehouse，找到 Map Manager 的 Ground，再点它的引用。这样从“这一局”走到“读地面的那一层”只用了两次定位。自己搭建时，把对应物体从 Hierarchy 拖到这些字段。遇到 None，先补这条线，再查脚本。

> [!tip]- 初学时该在哪一刻保存？
> 使用成品时，不用另建同名类，直接在 VS Code 用 Ctrl+F 找方法名。练习重写时，在独立工程里按节建立同名文件。MapManager 只依赖已写好的规则，可以先单独编译。InputManager 和 GUIManager 都要用到 NightSceneManager，后者也会用前两者，所以把三份写全再以 Console 无编译错误为验收点。最后同样成对完成两个 Editor 文件。小节里的代码块按行号相接，保留花括号。

## 3. 把规则接到场景/MapManager

读取已保存的 Tilemap 和 Inspector 配置，把数据交给第一课写好的 NightGame。规则不知道颜色和精灵，换图时只要提供相同的格子信息。

打开 [MapManager.cs](<D:/projects/game mods/probably mods/M1-CrimeExpansion-Workbench/lab/NightScenes/NS_DEMO-AGENTS/Assets/Scripts/NightShift/MapManager.cs>)，从文件开头顺着读。自己重写时，把本节的各段从上到下接在同一个文件里。

> [!tip]- 读到生词时再查
> [[Codex output/Unity/14 瓦片地图 - Tilemap#网格与瓦片地图/Grid and Tilemap|网格与瓦片地图]] · [[Codex output/Unity/07 检查器序列化 - Inspector Serialization#序列化字段与检查器引用/Serialized Fields and Inspector References|序列化字段与检查器引用]]

### 准备图层和人物引用/Declarations

先回到 Inspector，找到 Warehouse 的 Guards，展开 Element 0。一个位置留给场上的身体，下面那一组数写走哪条路。现在让代码里也有地方存这两样东西。

MapManager.cs 第 1～26 行

```csharp
using System;
using System.Collections.Generic;
using UnityEngine;
using UnityEngine.Tilemaps;

namespace NightShift
{
    [Serializable]
    public sealed class Patrol
    {
        public SpriteRenderer body;
        public Vector3Int[] corners;
    }

    public sealed class MapManager : MonoBehaviour
    {
        public Tilemap ground, walls, marks, route;
        public Tile range, selected, hover, step, blocked, patrol, target;
        public SpriteRenderer player, box, pointer;
        public Sprite closed, opened;
        public Patrol[] guards;
        public Vector3Int spawn, goods;
        public Camera boardCamera;
        private readonly List<Vector3Int> path = new List<Vector3Int>();
        private bool focused;

```

`Patrol` 像一张登记卡，`body` 指场景里那一个 Sprite Renderer，`corners` 记要经过的几个拐点。`[Serializable]` 让这类记录可以在 Inspector 展开。`guards` 则把四张卡收在一起。

其余字段可按“从哪里拖进来”分组。场景里找地图、人物、摄像机。Project 里找 Tile 和 Sprite。`path` 给预览临时存路线，`focused` 记是否跟随玩家，这两项由运行时代码自己管理。

> [!info]- MapManager.cs 第 1～26 行的语法和细节
> 文件先声明可以展开编辑的 Patrol 记录，一项保存一个身体和一组拐点。MapManager 继承 MonoBehaviour 才能挂到对象上。
> 
> ground 和 walls 决定规则，marks 和 route 只负责提示。player、box 和 pointer 是 SpriteRenderer。
> 
> path 是画预览用的缓冲，与玩家实际提交的路径分开。
>
> [[Codex output/Unity/06 脚本生命周期 - MonoBehaviour Lifecycle#脚本组件/Script Components|脚本组件]] · [[Codex output/Unity/07 检查器序列化 - Inspector Serialization#在检查器编辑一组记录/Serializable Records|在检查器编辑一组记录]] · [[Codex output/Unity/11 精灵渲染器 - Sprite Renderer#核对绘制顺序/Checking Draw Order|核对绘制顺序]] · [[Codex output/CSharp/13 列表 - List#清空和固定路径快照/Clear and ToArray|清空和固定路径快照]]

### 地图就绪后再放置人物/Load

第一课在 (3,2) 画完墙，为什么重新按 Play 才见效？先找实际读取地面的入口，盯住 `cells.Add(cell)` 前面的判断。

MapManager.cs 第 27～47 行

```csharp
        public NightGame Load(int hp)
        {
            var cells = new List<Vector3Int>();
            foreach (Vector3Int cell in ground.cellBounds.allPositionsWithin)
                if (ground.HasTile(cell) && !walls.HasTile(cell))
                    cells.Add(cell);

            var patrols = new List<Vector3Int[]>();
            foreach (Patrol guard in guards)
                patrols.Add(guard.corners);

            var game = new NightGame(new MapData(cells, spawn, goods), hp, patrols);
            player.transform.position = Center(spawn);
            box.transform.position = Center(goods);
            box.sprite = closed;
            for (int i = 0; i < guards.Length; i++)
                guards[i].body.transform.position = Center(game.Actors.Guards[i].Cell);
            focused = false;
            return game;
        }

```

拿同一个格子填两次。画墙前，`ground.HasTile(cell)` 为真，`walls.HasTile(cell)` 为假。给后者加上 `!`，就能通过两项检查。画墙后第二项翻转，`Add` 被跳过。给一个图层换颜色不会改变这两句查询。

再拆开最长的 `new NightGame(new MapData(...), hp, patrols)`。里面先把清单交给 [[Codex output/Crime Expansion 实战/01 创建一张棋盘地图 - Create a Board Map#从合法地面扣掉货箱/MapData|MapData]]。等它返回一份能查地面的对象，外面的 `new NightGame` 才有了所需的三样输入。最后几句才按结果摆玩家、箱子和四名保安。

> [!question]- 已经填了 Spawn，为什么还是报 Invalid spawn？
> 在 Warehouse 上抄下 Spawn 和 Goods。确定两个地址不同，各自在 Ground 上有瓦片，且在 Walls 上为空。报错说明开局数据不符合这三条约定，先查对应图层。

> [!info]- MapManager.cs 第 27～47 行的语法和细节
> 每次开局读 ground 的 cellBounds，逐个判断地面存在且无墙。取各名保安拐点，创建 MapData 和 NightGame。
> 
> 这一步会验证角色、箱子和巡逻的合法性。随后用 Center 把身体对齐格心，把箱子还原为关闭状态，重置视角并返回新的一局。
> 
> 即使高亮层残留一格也不会改变通行规则。
>
> [[Codex output/Unity/19 瓦片查询与遍历 - Tilemap Queries and Iteration#读取单格瓦片/GetTile|读取单格瓦片]] · [[Codex output/Unity/19 瓦片查询与遍历 - Tilemap Queries and Iteration#格坐标范围与遍历/cellBounds and allPositionsWithin|格坐标范围与遍历]] · [[Codex output/Unity/07 检查器序列化 - Inspector Serialization#在检查器编辑一组记录/Serializable Records|在检查器编辑一组记录]]

### 统一使用格心/Center

刚才写 Load 时用了还没写出的 `Center`。现在补它。规则说“站在第二列第二行”以后，画面还缺哪一个数？

MapManager.cs 第 48～52 行

```csharp
        public Vector3 Center(Vector3Int cell)
        {
            return ground.GetCellCenterWorld(cell);
        }

```

把 `(2,2,0)` 交给 ground。它按自己所属的 Grid 和 Tile Anchor 算出世界位置。左边 `Vector3` 允许出现小数。直接写 `transform.position = new Vector3(2,2,0)` 会把两个整数当成世界位置，换了布局就很容易站偏。

> [!info]- MapManager.cs 第 48～52 行的语法和细节
> 输入逻辑坐标，GetCellCenterWorld 返回地面这一格中心的世界位置。地图是等距布局，自己给坐标加 0.5 容易忽略格子高度和父对象变换。
> 
> 移动、生成、相机都复用这一个转换。
>
> [[Codex output/Unity/13 网格布局与坐标 - Grid Layout and Coordinates#获取格心世界坐标/GetCellCenterWorld|获取格心世界坐标]] · [[Codex output/Unity/04 变换组件 - Transform#局部坐标与世界坐标/Local and World Space|局部坐标与世界坐标]]

### 记住视角选择/ToggleZoom

先按两次 F，看看哪次镜头跟住玩家。再从这两个结果倒推，只需记一个“是或否”。

MapManager.cs 第 53～57 行

```csharp
        public void ToggleZoom()
        {
            focused = !focused;
        }

```

第一次 `!false` 得到 true，第二次 `!true` 得到 false。把新值存回 `focused`，这一步就结束了。相机究竟摆在哪儿，由下一段每帧根据它计算。

> [!info]- MapManager.cs 第 53～57 行的语法和细节
> 点击顶栏或按 F 时把布尔值反转。这里只记录意图，下一次 Frame 统一更新相机，避免按钮和跟随逻辑各自写一次相机位置。
>
> [[Codex output/CSharp/04 运算符 - Operators#布尔运算与短路/Logical Operators and Short-Circuiting|布尔运算与短路]]

### 让棋盘适合可见区域/Frame

右侧那块操作栏要一直留出来。给镜头一张可以画画的长方形纸，它只在这张纸上安排地图。先找决定“在哪画”的那句，再找“画多大”的那句。

MapManager.cs 第 58～72 行

```csharp
        public void Frame(Rect area)
        {
            if (area.width < 1 || area.height < 1) return;
            boardCamera.pixelRect = area;
            BoundsInt cells = ground.cellBounds;
            Vector3 first = Center(cells.min);
            Vector3 last = Center(cells.max - Vector3Int.one);
            Vector3 center = focused ? player.transform.position : (first + last) / 2f;
            float width = (cells.size.x + cells.size.y) * 0.5f + 1;
            float aspect = area.width / area.height;
            boardCamera.orthographicSize = focused ? 3.3f : Mathf.Max(width * 0.26f, width * 0.5f / aspect);
            boardCamera.transform.position = center + new Vector3(0, 0.12f, -10);
            pointer.transform.position = player.transform.position + Vector3.up * (0.16f + Mathf.Sin(Time.time * 4) * 0.035f);
        }

```

1. `boardCamera.pixelRect = area` 限定可用范围。还没量到尺寸时先返回，避开用零作分母。
2. 格子上界不包含末端。24 × 16 的完整一层，最后一个地址是 (23,15,0)。用首尾格心的中点当作全图中心，近景则直接跟玩家。
3. `width` 按这张等距地图的尺寸估计为 (24 + 16) × 0.5 + 1 = 21。`aspect` 是宽高比。全图取两个限制中较大的半高，避免某一边放不下。3.3 和 0.26 是这一关用的取景参数。
4. 最后一行上下浮动的是选择箭头。只看箭头会以为人物也动了，核对 Player 的 Transform 就能把两件事分开。

> [!info]- MapManager.cs 第 58～72 行的语法和细节
> LateUpdate 给出不含界面条的像素矩形。无效宽高先跳过。
> 
> 最大边界不包含最后一格，所以要减 Vector3Int.one。算出首末格中点，普通视角显示全图，聚焦视角跟随玩家。
> 
> 宽度公式基于本关 1×0.5 的等距格，额外留边。orthographicSize 取能放下宽高的较大值。
> 
> 最后一行让提示箭头轻微上下移动。
>
> [[Codex output/Unity/22 相机射线与平面拾取 - Camera Rays and Plane Picking#正交相机、视口与深度/Orthographic Camera and Viewport|正交相机、视口与深度]] · [[Codex output/Unity/19 瓦片查询与遍历 - Tilemap Queries and Iteration#地图范围属性/Bounds Properties|地图范围属性]] · [[Codex output/Unity/24 逐帧移动 - Frame Movement#按固定时长插值/Timed Interpolation|按固定时长插值]]

### 从屏幕点回到目标格/Pick

这次从画面走回数据。先把鼠标停在角色的头上和脚下各点一次。两处像素不一样，我们希望选出来的是同一个人。

MapManager.cs 第 73～85 行

```csharp
        public Vector3Int Pick(Vector3 screen, Selection state)
        {
            screen.z = -boardCamera.transform.position.z;
            Vector3 world = boardCamera.ScreenToWorldPoint(screen);
            Vector3 offset = world - player.transform.position;
            if (state == Selection.Choose && Mathf.Abs(offset.x) < 0.22f && offset.y > 0 && offset.y < 0.45f)
                return ground.WorldToCell(player.transform.position);
            Vector3Int cell = ground.WorldToCell(world);
            if (state == Selection.Selected && (world - box.transform.position - Vector3.up * 0.16f).sqrMagnitude < 0.055f)
                return goods;
            return cell;
        }

```

第一步，鼠标告诉我们屏幕上的横纵坐标。相机在 z = -10 且朝正 Z，看向 z = 0 的棋盘，先补深度 10，再用 `ScreenToWorldPoint` 得到世界位置。

第二步，`offset` 是点击位置相对玩家脚下的偏移。还在 Choose，且左右没差到 0.22、向上偏移介于 0 和 0.45 之间，就按玩家脚下的格子算。已经选中时不用这条规则，因此可以选看起来在人物后面的地格。

第三步，普通位置用 `WorldToCell`。箱子画得比格心高一点，Selected 时给箱体附近留下命中区域。`sqrMagnitude` 是距离的平方，比较的 0.055 也是平方尺度。点中箱子只确定目标，距离和点数仍交给规则判断。

> [!info]- MapManager.cs 第 73～85 行的语法和细节
> 相机朝正 Z、棋盘在 z=0，屏幕深度取相机到棋盘距离。未选人时给角色上半身一个小的拾取范围，避免点击头部落到旁格。
> 
> 一般位置由 WorldToCell 换算。已选人时对箱子凸起部分也做补偿。
> 
> 试点 (3,2) 的格心，它不能替玩家完成选中。
>
> [[Codex output/Unity/22 相机射线与平面拾取 - Camera Rays and Plane Picking#正交相机、视口与深度/Orthographic Camera and Viewport|正交相机、视口与深度]] · [[Codex output/Unity/13 网格布局与坐标 - Grid Layout and Coordinates#世界坐标转格坐标/WorldToCell|世界坐标转格坐标]] · [[Codex output/Unity/24 逐帧移动 - Frame Movement#按固定时长插值/Timed Interpolation|按固定时长插值]]

### 清理并重画可操作范围/Paint

回忆刚才把鼠标移到“放弃”那一刻。鼠标离开棋盘，为什么路线还在？先把下面那个含 `turn.Target` 的表达式找出来。

MapManager.cs 第 86～118 行

```csharp
        public void Paint(NightGame game, Vector3Int cursor)
        {
            marks.ClearAllTiles();
            route.ClearAllTiles();
            GamerTurn turn = game.Turn;
            pointer.enabled = turn.State == Selection.Choose;
            box.sprite = turn.Opened ? opened : closed;
            if (!turn.Opened) marks.SetTile(goods, target);
            if (game.Phase != Phase.GamerTurn) return;

            if (turn.HasSelection)
            {
                foreach (Vector3Int cell in turn.Actions.Reachable(turn.AP))
                    marks.SetTile(cell, range);
                marks.SetTile(game.Actors.Player, selected);
            }
            foreach (Guard guard in game.Actors.Guards)
                if (guard.NextCell != game.Actors.Player)
                    route.SetTile(guard.NextCell, patrol);
            if (!turn.HasSelection) return;
            Vector3Int end = turn.State == Selection.Menu ? turn.Target : cursor;
            Block reason = turn.Actions.Inspect(end, turn.AP, turn.Opened, out ActionKind kind, out _);
            if (kind == ActionKind.None) return;
            if (kind == ActionKind.Move)
            {
                turn.Actions.PathTo(end, path);
                foreach (Vector3Int cell in path)
                    route.SetTile(cell, reason == Block.None ? step : blocked);
            }
            marks.SetTile(end, hover);
        }
    }
}
```

`Menu ? turn.Target : cursor` 可以读成“开着菜单用已经选好的地方，没开菜单才跟着鼠标”。两种情况分别想一次。预览时鼠标挪到另一格，路线跟着变。点下以后再把鼠标挪到右栏，刚才保存的目标仍是 (3,3)。

注意开头清理的是 `marks` 和 `route`。地面和墙没被清掉。接着画未开箱标记、范围、保安下一格和当前路径。后画的路线可能覆盖同层的保安标记。点放弃再移开鼠标，可以重新看见原标记。

> [!info]- MapManager.cs 第 86～118 行的语法和细节
> 先清两层提示，更新箭头和箱子图像。轮到玩家才画范围和下一巡逻格。
> 
> 菜单打开时固定使用 Target，鼠标移到按钮上也不会把目标改掉。只要目标属于移动就从前驱表取出路径。
> 
> 能走画金点，点数不足画深色点。警示标记表示下一巡逻格，并不保证保安还会走第二步。
>
> [[Codex output/Unity/20 瓦片修改与刷新 - Tilemap Editing and Refresh#清空提示层和收紧边界/ClearAllTiles and CompressBounds|清空提示层和收紧边界]] · [[Codex output/Unity/20 瓦片修改与刷新 - Tilemap Editing and Refresh#写入与刷新方法/Editing and Refresh Methods|写入与刷新方法]] · [[Codex output/CSharp/17 广度优先搜索 - Breadth-First Search#用队列搜索并记录前驱/Searching and Recording Predecessors|用队列搜索并记录前驱]]

**保存点。** 只有地图适配器依赖前一课的规则，保存它后可以先检查编译。已完成工程中选择 Warehouse，展开 Guards → Element 0 → Corners。按顺序读出 (6,5)、(2,5)、(2,9)、(6,9)。在 Scene 面板沿棋盘方向数四步到下一个转角。若要改路线，先确认每一段都不穿墙、箱子或空地。

## 4. 把真实按键翻译为游戏意图/InputManager

每一帧先问场景控制器能否接受输入。按钮和地图都走同一个场景入口，规则测试因此可以不依赖真实鼠标。这里使用工程已有的传统 Input Manager。

打开 [InputManager.cs](<D:/projects/game mods/probably mods/M1-CrimeExpansion-Workbench/lab/NightScenes/NS_DEMO-AGENTS/Assets/Scripts/NightShift/InputManager.cs>)，从文件开头顺着读。自己重写时，把本节的各段从上到下接在同一个文件里。

> [!tip]- 读到生词时再查
> [[Codex output/Unity/21 输入与拖拽 - Input and Dragging#单帧按下和持续按住/Press and Hold|单帧按下和持续按住]] · [[Codex output/Unity/06 脚本生命周期 - MonoBehaviour Lifecycle#更新时机/Frame and Fixed Updates|更新时机]]

### 用一个无效坐标表示视口外/Declarations

把鼠标移到右栏，输入系统怎么说“现在没有指着棋盘”？先给它一个不可能和真实地面混淆的地址。

InputManager.cs 第 1～11 行

```csharp
using UnityEngine;
using UnityEngine.EventSystems;

namespace NightShift
{
    public sealed class InputManager : MonoBehaviour
    {
        public static readonly Vector3Int Outside = new Vector3Int(-1, -1, -1);
        public NightSceneManager scene;
        private Vector3Int cursor = Outside;

```

本关所有地格的 z 都是 0。用 `(-1,-1,-1)` 表示 Outside，`cursor` 先从这里开始。若用默认 (0,0,0)，开局时就可能把左下角的有效格误作“没有目标”。

> [!info]- InputManager.cs 第 1～11 行的语法和细节
> Outside 的 z 为 -1，本关地面全部在 z=0，不会混淆出生格。scene 引用由建场景工具连接。
> 
> 记录上次光标所在格，避免同一格内的细微移动不断重画高亮。
>
> [[Codex output/Unity/07 检查器序列化 - Inspector Serialization#序列化字段与检查器引用/Serialized Fields and Inspector References|序列化字段与检查器引用]] · [[Codex output/Unity/13 网格布局与坐标 - Grid Layout and Coordinates#格坐标与世界坐标/Cell and World Coordinates|格坐标与世界坐标]]

### 每帧只发出允许的指令/Update

现在只用一根手指追一次左键。先把 F、右键和 Enter 的分支用纸挡住，剩下哪几行会走？

InputManager.cs 第 12～41 行

```csharp
        private void Update()
        {
            if (!scene.AcceptsInput) return;
            MapManager map = scene.map;
            GamerTurn turn = scene.Game.Turn;
            if (Input.GetKeyDown(KeyCode.F)) map.ToggleZoom();
            if (Input.GetMouseButtonDown(1) || Input.GetKeyDown(KeyCode.Escape))
            {
                scene.Cancel();
                return;
            }
            if (Input.GetKeyDown(KeyCode.Return) || Input.GetKeyDown(KeyCode.KeypadEnter))
            {
                scene.EndTurn();
                return;
            }

            bool overBoard = map.boardCamera.pixelRect.Contains(Input.mousePosition)
                && !EventSystem.current.IsPointerOverGameObject();
            Vector3Int cell = overBoard ? map.Pick(Input.mousePosition, turn.State) : Outside;
            if (cell != cursor)
            {
                cursor = cell;
                scene.Hover(cell);
            }
            if (overBoard && Input.GetMouseButtonDown(0))
                scene.Click(cell);
        }
    }
}
```

先确认 `AcceptsInput`。接着检查鼠标在相机范围内，又没有指着可接收点击的界面，两个条件同时成立才请 Pick 换算。格子变了会发 Hover，左键刚按下才会发 Click。鼠标放在同一格再点，虽然不用发新的 Hover，Click 仍可发生。

再揭开挡住的几行。按 Esc 或右键，调用 Cancel 后立即返回。换成 Enter，调用 EndTurn 后返回。这是为了防止同一帧后面的地图处理继续把另一个动作也送出去。想分清“按下”和“按住”，先试 [[Codex output/Unity/21 输入与拖拽 - Input and Dragging#单帧按下和持续按住/Press and Hold|两条输入日志]]。

> [!info]- InputManager.cs 第 12～41 行的语法和细节
> 没输入权立即返回。F 切换视角。
> 
> 右键或 Escape 取消，Enter 或数字键盘回车请求结束，处理后就返回。再检查相机范围和 EventSystem，鼠标在 UI 上时不拾取地面。
> 
> 悬停换格才 Hover，左键单次按下才 Click。状态机自己判断点击的是角色、移动格还是货箱。
>
> [[Codex output/Unity/21 输入与拖拽 - Input and Dragging#单帧按下和持续按住/Press and Hold|单帧按下和持续按住]] · [[Codex output/Unity/27 画布与按钮 - Canvas and Buttons#点击回调与输入隔离/Button Callbacks and Pointer Blocking|点击回调与输入隔离]] · [[Codex output/Unity/06 脚本生命周期 - MonoBehaviour Lifecycle#更新时机/Frame and Fixed Updates|更新时机]]

## 5. 让界面显示规则的结果/GUIManager

之前的简易文字框适合观察数字。这里要显示禁用按钮、阻断误点和切换确认菜单，因此选择 uGUI 的 Canvas 与 Button。代价是需要维护控件层级、字体和回调绑定。

打开 [GUIManager.cs](<D:/projects/game mods/probably mods/M1-CrimeExpansion-Workbench/lab/NightScenes/NS_DEMO-AGENTS/Assets/Scripts/NightShift/GUIManager.cs>)，从文件开头顺着读。自己重写时，把本节的各段从上到下接在同一个文件里。

> [!tip]- 读到生词时再查
> [[Codex output/Unity/27 画布与按钮 - Canvas and Buttons#创建画布和按钮/Canvas and Button|创建画布和按钮]] · [[Codex output/Unity/27 画布与按钮 - Canvas and Buttons#点击回调与输入隔离/Button Callbacks and Pointer Blocking|点击回调与输入隔离]]

### 逐一确认控件的用途/Declarations

现在指着右栏的“2 / 2”。它是一块文字，下面两条绿色短线才是图片。把需要随时更新的部分留下引用。

GUIManager.cs 第 1～16 行

```csharp
using UnityEngine;
using UnityEngine.UI;

namespace NightShift
{
    public sealed class GUIManager : MonoBehaviour
    {
        public RectTransform viewport;
        public Text round, health, points, phase, objective, detail, hint, message, coordinate;
        public Text primaryText, cancelText;
        public UnityEngine.UI.Button end, primary, cancel, restart, zoom;
        public UnityEngine.UI.Image[] pips;
        public RectTransform healthBar;
        private readonly Vector3[] corners = new Vector3[4];
        private Font font;

```

`points` 改显示的数字，`pips` 分别给两条短线换色。`primary` 是能接收点击的按钮，`primaryText` 是上面的字。把按钮和字分开，才能在同一位置显示“移动”“打开货箱”“确认结束”。

> [!info]- GUIManager.cs 第 1～16 行的语法和细节
> Text 字段保存文字对象，Button 字段负责点击，pips 是两段 AP 色条，healthBar 改变生命条宽度。corners 只分配一次，供每帧读取矩形。
> 
> font 保存本控制器额外创建的系统字体。
>
> [[Codex output/Unity/27 画布与按钮 - Canvas and Buttons#锚点、轴心和缩放/Anchors Pivots and Scaling|锚点、轴心和缩放]] · [[Codex output/Unity/27 画布与按钮 - Canvas and Buttons#文字、配色和状态/Labels Colors and Control States|文字、配色和状态]]

### 只在场景开始时连接一次/Connect

现在按钮会变色了，但程序还不知道点击以后叫谁来。找出让黄色主按钮认识场景控制器的那一行。

GUIManager.cs 第 17～28 行

```csharp
        public void Connect(NightSceneManager scene)
        {
            font = Font.CreateDynamicFontFromOSFont(new[] { "Microsoft YaHei", "SimHei", "Arial" }, 28);
            foreach (Text label in GetComponentsInChildren<Text>(true))
                label.font = font;
            primary.onClick.AddListener(scene.Confirm);
            cancel.onClick.AddListener(scene.Cancel);
            end.onClick.AddListener(scene.EndTurn);
            restart.onClick.AddListener(scene.Restart);
            zoom.onClick.AddListener(scene.map.ToggleZoom);
        }

```

`primary.onClick.AddListener(scene.Confirm);` 可以分三步念。找到主要按钮，打开它点击时要通知的名单，把场景里的 Confirm 方法交过去。结尾没有写 `Confirm()`，因为现在只是登记，等你点才执行。用 [[Codex output/CSharp/21 委托与事件 - Delegates and Events#传递方法和订阅/Method Groups and Subscriptions|事件的小例子]] 能单独验证这件事。

开头把没显示出来的标签也换成能显示中文的字体。若字全是方框，核对系统里是否存在所列中文字体。若字能看见但点不动，先查按钮监听和 EventSystem。

> [!info]- GUIManager.cs 第 17～28 行的语法和细节
> 在 Windows 上依次尝试中文字体和备用字体，把当前隐藏的标签也更新。每个 onClick 用 AddListener 注册场景方法。
> 
> 写 scene.Confirm 表示交出这个方法，后面不接括号。重新开始只重建一局的数据，不再次注册按钮。
>
> [[Codex output/CSharp/21 委托与事件 - Delegates and Events#传递方法和订阅/Method Groups and Subscriptions|传递方法和订阅]] · [[Codex output/Unity/27 画布与按钮 - Canvas and Buttons#点击回调与输入隔离/Button Callbacks and Pointer Blocking|点击回调与输入隔离]] · [[Codex output/Unity/27 画布与按钮 - Canvas and Buttons#文字、配色和状态/Labels Colors and Control States|文字、配色和状态]]

### 释放自己创建的字体/OnDestroy

那份运行时创建的字体由谁收拾？沿着 `font =` 找到创建者，就近放好清理方法。

GUIManager.cs 第 29～33 行

```csharp
        private void OnDestroy()
        {
            if (font != null) Destroy(font);
        }

```

`OnDestroy` 在这个组件销毁时处理自己创建的字体。`font != null` 让初始化未完成的情况也能安全跳过。点“重新开始”时场景对象还在，字体和按钮可以继续用。

> [!info]- GUIManager.cs 第 29～33 行的语法和细节
> 对象销毁时检查 font 是否存在，再销毁动态创建的资源。项目里共享的图片、声音仍由资源系统管理。
>
> [[Codex output/Unity/06 脚本生命周期 - MonoBehaviour Lifecycle#启用、停用与销毁/Enabling, Disabling, and Destruction|启用、停用与销毁]] · [[Codex output/Unity/10 实例化与销毁 - Instantiation and Destruction#运行时销毁/Destroy|运行时销毁]]

### 拿到棋盘可用的像素矩形/BoardRect

给刚才的 Frame 补上那张长方形纸。先在 Hierarchy 找到 HUD 下的 Board Area，想象沿四个角写下坐标。

GUIManager.cs 第 34～39 行

```csharp
        public Rect BoardRect()
        {
            viewport.GetWorldCorners(corners);
            return Rect.MinMaxRect(corners[0].x, corners[0].y, corners[2].x, corners[2].y);
        }

```

`GetWorldCorners(corners)` 把四个角写进预先准备的数组。取第 0 个左下角和第 2 个右上角，拼成矩形。这里使用屏幕覆盖模式的 Canvas。换到世界空间画布时，还要检查世界位置和屏幕像素能否直接对应。

> [!info]- GUIManager.cs 第 34～39 行的语法和细节
> 用 GetWorldCorners 写入四角，取索引 0 与 2 建立矩形。这个算法以 Screen Space - Overlay 为前提，修改 Canvas 模式后要重新验证相机与按钮的位置。
>
> [[Codex output/Unity/27 画布与按钮 - Canvas and Buttons#锚点、轴心和缩放/Anchors Pivots and Scaling|锚点、轴心和缩放]] · [[Codex output/Unity/22 相机射线与平面拾取 - Camera Rays and Plane Picking#正交相机、视口与深度/Orthographic Camera and Viewport|正交相机、视口与深度]]

### 根据同一份状态刷新所有控件/Draw

这个方法很长，第一次只读三个地方。第 50 行找到还剩几分，第 57 行看坐标从哪儿来，第 74 行看主按钮能不能点。用开头那张截图当答案。

GUIManager.cs 第 40～81 行

```csharp
        public void Draw(NightGame game, int maxHP, string log, Vector3Int cursor)
        {
            GamerTurn turn = game.Turn;
            bool lost = game.Phase == Phase.Defeat;
            bool patrolling = game.Phase == Phase.Patrol;
            bool choosing = turn.State == Selection.Menu;
            bool asking = turn.State == Selection.ConfirmEnd;
            round.text = game.Round.ToString("00");
            health.text = $"{game.Actors.HP} / {maxHP}";
            healthBar.localScale = new Vector3((float)game.Actors.HP / maxHP, 1, 1);
            points.text = $"{turn.AP} / {NightGame.Points}";
            for (int i = 0; i < pips.Length; i++)
                pips[i].color = i < turn.AP ? new Color32(73, 231, 203, 255) : new Color32(50, 68, 85, 255);
            phase.text = lost ? "行动失败" : patrolling ? "安保巡逻" : "玩家回合";
            objective.text = turn.Opened ? "已取得货物  1 / 1" : "打开货箱  0 / 1";
            detail.text = turn.Opened ? "目标完成，可继续自由探索。" : $"前往金色货箱 ({game.Map.Box.x}, {game.Map.Box.y})\n在上下左右相邻格花 1 AP 开箱。";
            message.text = log;
            Vector3Int cell = choosing ? turn.Target : cursor;
            coordinate.text = game.Map.CanStand(cell) || cell == game.Map.Box ? $"X {cell.x:00}   Y {cell.y:00}" : "X  --   Y  --";
            end.interactable = turn.CanEnd;
            primary.gameObject.SetActive(choosing || asking || lost);
            cancel.gameObject.SetActive(choosing || asking);
            restart.interactable = !patrolling && turn.State != Selection.Executing;
            primary.interactable = true;
            cancelText.text = asking ? "取消" : "放弃";
            primaryText.text = lost ? "重新开始" : "确认结束";
            if (lost) hint.text = "生命值归零，行动终止。";
            else if (patrolling) hint.text = "保安按编号依次行动…";
            else if (asking) hint.text = $"结束本轮？剩余 {turn.AP} AP 将清零。";
            else if (turn.State == Selection.Executing) hint.text = "正在执行行动…";
            else if (choosing)
            {
                Block reason = turn.Actions.Inspect(cell, turn.AP, turn.Opened, out ActionKind kind, out int cost);
                primaryText.text = kind == ActionKind.Open ? "打开货箱" : "移动";
                primary.interactable = reason == Block.None;
                hint.text = Describe(reason, cost);
            }
            else if (turn.AP == 0) hint.text = "行动力已用完，请结束回合。";
            else if (turn.State == Selection.Choose) hint.text = "左键选择带箭头的青色角色。";
            else hint.text = "选择目标格，再确认行动。";
        }

```

| 这一次读哪里 | 把截图里的数据代进去 |
| --- | --- |
| 42～46 行 | 选好地格，`choosing` 为真，`asking` 为假 |
| 47～56 行 | 第 1 轮显示 01，HP 为 5 / 5，AP 为 2 / 2。两个短条的索引 0 和 1 均小于 2 |
| 57～65 行 | 已选目标用 (3,3)，主按钮与放弃出现。结束回合暂不可用 |
| 66～80 行 | 进入 choosing，Inspect 给出 Move、2、None，于是按键可用，提示“将消耗 2 AP” |

然后只把场景换成刚受到一次伤害。为什么生命条要先写 `(float)`？把 4 除以 5，整数除法得到 0，浮点除法得到 0.8。后者才能让横条剩下八成。

> [!info]- GUIManager.cs 第 40～81 行的语法和细节
> 先把阶段归纳成四个布尔条件。写轮数、生命、AP，生命条先转 float 再除，避免 4/5 被截断。
> 
> 目标完成后显示已取得货物。菜单时坐标锁定目标。
> 
> 主按钮可用于动作、结束确认或失败重开，每次刷新先恢复可用性，再按具体条件禁用。选择动作时复用 Inspect 的费用与原因，避免界面允许规则拒绝的动作。
>
> [[Codex output/CSharp/03 类型转换 - Type Conversions#隐式与显式转换/Implicit and Explicit Conversions|隐式与显式转换]] · [[Codex output/CSharp/05 字符串 - Strings#字符串插值/String Interpolation|字符串插值]] · [[Codex output/Unity/27 画布与按钮 - Canvas and Buttons#文字、配色和状态/Labels Colors and Control States|文字、配色和状态]] · [[Codex output/CSharp/04 运算符 - Operators#条件运算符/Conditional Operator|条件运算符]]

### 把阻止原因翻译给玩家/Describe

现在只看一句提示。点了箱子，程序怎样告诉人是太远、已空，还是点数不够？

GUIManager.cs 第 82～93 行

```csharp
        private static string Describe(Block reason, int cost)
        {
            switch (reason)
            {
                case Block.AlreadyOpen: return "货箱已空，可继续探索。";
                case Block.TooFar: return "请先走到货箱的正交邻格。";
                case Block.NoPoints: return $"需要 {cost} AP，行动力不足。";
                default: return $"执行此行动将消耗 {cost} AP。";
            }
        }
    }
}
```

把 `Block.TooFar` 当输入，手指沿 switch 找同名 case，走到 return 就结束。换成 `NoPoints` 时把 `cost = 4` 代进字符串。玩家读到要花 4 点，程序里用的依然是便于比较的枚举。

> [!info]- GUIManager.cs 第 82～93 行的语法和细节
> switch 按 Block 值选提示，几种不可执行情况分别说明。其余可提交动作显示费用。
> 
> 墙、角色占格和无路在 Click 阶段就被过滤，不会走到菜单。
>
> [[Codex output/CSharp/07 条件分支 - Conditional Statements#多分支选择/switch|多分支选择]]

## 6. 把一局数据和画面接起来/NightSceneManager

现在才让 Unity 驱动整轮。这个控制器负责等待与反馈，NightGame 负责结果。两者分开可以让测试直接连续走十几轮，也可以在实际画面里逐格播放。

打开 [NightSceneManager.cs](<D:/projects/game mods/probably mods/M1-CrimeExpansion-Workbench/lab/NightScenes/NS_DEMO-AGENTS/Assets/Scripts/NightShift/NightSceneManager.cs>)，从文件开头顺着读。自己重写时，把本节的各段从上到下接在同一个文件里。

> [!tip]- 读到生词时再查
> [[Codex output/Unity/06 脚本生命周期 - MonoBehaviour Lifecycle#回调速查/Lifecycle Callback Reference|回调速查]] · [[Codex output/Unity/23 协程 - Coroutines#启动协程/StartCoroutine|启动协程]]

### 定义运行时入口/Declarations

地图会换算、输入会发请求、按钮也能显示了。还缺一个知道“这次是新开一局，还是同一局还在走”的对象。

NightSceneManager.cs 第 1～20 行

```csharp
using System.Collections;
using UnityEngine;

namespace NightShift
{
    public sealed class NightSceneManager : MonoBehaviour
    {
        public MapManager map;
        public GUIManager ui;
        public AudioSource audioSource;
        public AudioClip foot, take, hit, turnSound;
        [Min(1)] public int startingHP = 5;
        [Min(0.01f)] public float stepSeconds = 0.16f;

        private string message;
        private Vector3Int cursor;
        private bool busy;
        public NightGame Game { get; private set; }
        public bool AcceptsInput => Game != null && !busy && Game.Phase == Phase.GamerTurn;

```

先把字段分成两组。`map、ui、audioSource` 指向场景中已有组件，由 Inspector 提供。`Game` 则是这次游玩的一份数据。写出 `public NightGame Game { get; private set; }` 只给它留了位置，刚开始还没有一局可用。沿代码往下找，哪一句把值交给了它？

> [!info]- NightSceneManager.cs 第 1～20 行的语法和细节
> 地图、界面、音源和四个声音由 Inspector 绑定。Min 提醒可编辑数值的最低范围。
> 
> busy 表示动画没播完，AcceptsInput 还会检查是否已有游戏和是否轮到玩家。这样既能锁鼠标，也能保护按钮直接调用的处理方法。
>
> [[Codex output/Unity/07 检查器序列化 - Inspector Serialization#设置数值下限/Min Attribute|设置数值下限]] · [[Codex output/Unity/29 短音效播放 - One-Shot Audio#连接音源与播放/AudioSource and PlayOneShot|连接音源与播放]] · [[Codex output/CSharp/10 类与封装 - Classes and Encapsulation#常量、只读字段和计算属性/Constants Readonly Fields and Computed Properties|常量、只读字段和计算属性]]

### 先接按钮再开始第一局/Start

从现在开始沿 Play 的真实顺序读。前面那些文件可以暂时折起来。这个方法只有两行。

NightSceneManager.cs 第 21～26 行

```csharp
        private void Start()
        {
            ui.Connect(this);
            Restart();
        }

```

第一行把当前 NightSceneManager，也就是 `this`，交给界面登记按钮。第二行才开始新局。以后点重开直接去第二行对应的方法。若在 Restart 里每次都重复登记，连续重开后会把一次点击交给多个回调。

> [!info]- NightSceneManager.cs 第 21～26 行的语法和细节
> Unity 首次启用该脚本后调用 Start。Connect 绑定方法，Restart 创建新数据。
> 
> 顺序重要，玩家在第一帧看到的文字需要先有字体和控件。
>
> [[Codex output/Unity/06 脚本生命周期 - MonoBehaviour Lifecycle#初始化/Initialization|初始化]] · [[Codex output/Unity/27 画布与按钮 - Canvas and Buttons#点击回调与输入隔离/Button Callbacks and Pointer Blocking|点击回调与输入隔离]]

### 新建运行数据/Restart

找到了，`Game = map.Load(startingHP);` 就是刚才留下的位置第一次真正指向一局的地方。

NightSceneManager.cs 第 27～35 行

```csharp
        public void Restart()
        {
            if (busy) return;
            Game = map.Load(startingHP);
            cursor = InputManager.Outside;
            message = "从装卸区进入仓库。红色菱形标出保安下一格。";
            Refresh();
        }

```

先从 Inspector 拿到 5，进入 MapManager.Load。它读取图层，创建地图和一局数据，重摆各个身体，最后返回对象。等右边整件事做完才轮到等号交给 Game。旧局的轮数和开箱结果不再用于绘制。`cursor` 先退到棋盘外，改完提示，再让 Refresh 把它们画出来。

> [!info]- NightSceneManager.cs 第 27～35 行的语法和细节
> 若正在播放动作就返回。Load 重建地图规则、角色列表和内外状态，不重载整个场景。
> 
> 清空光标与提示并刷新。若未来有独立计时器和全局数据，也要把它们加入重开验收。
>
> [[Codex output/CSharp/10 类与封装 - Classes and Encapsulation#构造函数与当前实例/Constructors and This|构造函数与当前实例]] · [[Codex output/Unity/07 检查器序列化 - Inspector Serialization#从检查器验证引用/Verifying References in the Inspector|从检查器验证引用]]

### 移动完再摆镜头/LateUpdate

按 F 以后，停在原地和正在移动时都要让镜头对准。选择每帧较晚的时机读取刚更新的位置。

NightSceneManager.cs 第 36～40 行

```csharp
        private void LateUpdate()
        {
            if (Game != null) map.Frame(ui.BoardRect());
        }

```

先问 Game 是否已经存在。再读括号里面的 `ui.BoardRect()`，得到矩形，最后交给 `map.Frame`。如果右栏挡住了一部分地图，沿这两处从可用区域开始查。

> [!info]- NightSceneManager.cs 第 36～40 行的语法和细节
> LateUpdate 在 Update 之后读取界面实际可用矩形并交给 Frame。切换 Game 视图尺寸或打开聚焦视角后，镜头会跟随当前画面位置。
>
> [[Codex output/Unity/06 脚本生命周期 - MonoBehaviour Lifecycle#更新时机/Frame and Fixed Updates|更新时机]] · [[Codex output/Unity/22 相机射线与平面拾取 - Camera Rays and Plane Picking#正交相机、视口与深度/Orthographic Camera and Viewport|正交相机、视口与深度]]

### 统一刷新地图与面板/Refresh

同一个动作要同时改变地图和右栏，谁来通知这两处？

NightSceneManager.cs 第 41～46 行

```csharp
        private void Refresh()
        {
            map.Paint(Game, cursor);
            ui.Draw(Game, startingHP, message, cursor);
        }

```

`map.Paint` 和 `ui.Draw` 收到同一局。开箱后，前者让画面变成空箱，后者把 0 / 1 改成 1 / 1。如果一处对、一处没变，先问两者是否都执行了，再看各自读取的字段。

> [!info]- NightSceneManager.cs 第 41～46 行的语法和细节
> 地图读取同一局的状态画出提示，UI 再显示 AP、HP、目标和反馈。这个方法不修改行动点，重复刷新不会多扣一次。
>
> [[Codex output/Unity/20 瓦片修改与刷新 - Tilemap Editing and Refresh#写入与刷新方法/Editing and Refresh Methods|写入与刷新方法]] · [[Codex output/Unity/27 画布与按钮 - Canvas and Buttons#文字、配色和状态/Labels Colors and Control States|文字、配色和状态]]

### 保存光标所在格/Hover

手还没有按下去，只是从 (3,2) 挪到了 (3,3)。现在允许改什么？

NightSceneManager.cs 第 47～53 行

```csharp
        public void Hover(Vector3Int cell)
        {
            if (!AcceptsInput) return;
            cursor = cell;
            Refresh();
        }

```

只记录新的光标地址并刷新。这里没有 `Turn.Click` 或 `Commit`。因此同一格上来回悬停十次，看得到路线变化，手里的两点都还在。

> [!info]- NightSceneManager.cs 第 47～53 行的语法和细节
> 接收 InputManager 换算好的格子。允许操作时才替换 cursor，并刷新预览。
> 
> cursor 可以变化，已经选中的 Target 不会跟着变化。
>
> [[Codex output/Unity/13 网格布局与坐标 - Grid Layout and Coordinates#世界坐标转格坐标/WorldToCell|世界坐标转格坐标]]

### 把一次点击交给状态机/Click

这次按下鼠标。和刚才的 Hover 并排看，中间最关键的一句换成了什么？

NightSceneManager.cs 第 54～60 行

```csharp
        public void Click(Vector3Int cell)
        {
            if (!AcceptsInput) return;
            Game.Turn.Click(cell);
            Refresh();
        }

```

`Game.Turn.Click(cell)` 把问题交给 [[Codex output/Crime Expansion 实战/01 创建一张棋盘地图 - Create a Board Map#同一次左键在不同阶段有不同含义/Click|玩家回合的 Click]]，再回来 Refresh。同一个格子在 Choose 和 Selected 会引发不同动作，控制器只管把这次点击送过去。

> [!info]- NightSceneManager.cs 第 54～60 行的语法和细节
> 确认现在轮到玩家，再让 Turn.Click 按状态解释这格的含义。最后刷新，用户能看到选中范围或者行动菜单。
>
> [[Codex output/CSharp/18 枚举与状态机 - Enums and State Machines#让输入受阶段约束/Guarded Transitions|让输入受阶段约束]]

### 让取消只退一层/Cancel

右键和“放弃”来自两处，在这里会合。怎么确保一次只退一层？

NightSceneManager.cs 第 61～67 行

```csharp
        public void Cancel()
        {
            if (!AcceptsInput) return;
            Game.Turn.Cancel();
            Refresh();
        }

```

只调用一次 `Game.Turn.Cancel()`。分支留在同一个回合对象里判断。若你在 Selected 看见光标又画出一条路线，那是重新悬停的预览。把鼠标挪到空白的右栏，观察选择是否还在。

> [!info]- NightSceneManager.cs 第 61～67 行的语法和细节
> Cancel 把退回逻辑交给 Turn.Cancel。此处没有改变轮数或点数。
> 
> 用右键从菜单退回，第二次右键再取消角色。
>
> [[Codex output/CSharp/18 枚举与状态机 - Enums and State Machines#让输入受阶段约束/Guarded Transitions|让输入受阶段约束]]

### 打开结束确认/EndTurn

Enter 和“结束回合”也共用一个入口。先推演玩家一格没走的情况。

NightSceneManager.cs 第 68～74 行

```csharp
        public void EndTurn()
        {
            if (!AcceptsInput) return;
            Game.Turn.RequestEnd();
            Refresh();
        }

```

初始 Choose，`RequestEnd` 把内层状态切成 ConfirmEnd。Refresh 显示“剩余 2 AP 将清零”。真正清零留给确认按钮，这时候点取消还来得及。

> [!info]- NightSceneManager.cs 第 68～74 行的语法和细节
> EndTurn 只提出申请。即使当前仍有 2 AP，Choose 状态下也允许进入确认。
> 
> 模拟手滑时点“取消”，核对 AP 不变。
>
> [[Codex output/CSharp/18 枚举与状态机 - Enums and State Machines#让输入受阶段约束/Guarded Transitions|让输入受阶段约束]]

### 为同一个主按钮分派任务/Confirm

黄色按钮上的字会变，连接的方法却始终只有这一个。把“移动”和“确认结束”分别代进去走一遍。

NightSceneManager.cs 第 75～86 行

```csharp
        public void Confirm()
        {
            if (busy) return;
            if (Game.Phase == Phase.Defeat)
            {
                Restart();
                return;
            }
            if (Game.ConfirmEnd()) StartCoroutine(PatrolPhase());
            else if (Game.Turn.Commit()) StartCoroutine(PlayerAction());
        }

```

| 按下时 | 首先尝试的分支 | 接着做什么 |
| --- | --- | --- |
| Menu 中点移动 | ConfirmEnd 得到 false，仍可提交动作 | Commit 成功，启动 PlayerAction |
| ConfirmEnd 中确认 | ConfirmEnd 得到 true，玩家交权 | 启动 PatrolPhase，跳过后面分支 |
| 已经 Defeat | 调用 Restart 后返回 | 不尝试移动或结束 |

如果 `busy` 已为真，第一句就挡住重复提交。位置对、按钮也能变色时，沿这张表找到第一处没有发生的调用。

> [!info]- NightSceneManager.cs 第 75～86 行的语法和细节
> 先拦住动画中的重复提交。失败时重开，其他情况下先尝试确认结束，只有该分支失败才尝试提交玩家动作。
> 
> 两条路径用 if 与 else if 分隔，成功后只会启动一条协程。
>
> [[Codex output/Unity/23 协程 - Coroutines#启动协程/StartCoroutine|启动协程]] · [[Codex output/CSharp/07 条件分支 - Conditional Statements#条件判断/if and else|条件判断]]

### 执行开箱或逐格移动/PlayerAction

关键处到了。选择两格以后，画面要慢慢走两步。我们给重复推进找一个可以停下来等待的方法。

NightSceneManager.cs 第 87～103 行

```csharp
        private IEnumerator PlayerAction()
        {
            busy = true;
            bool opening = Game.Turn.Target == Game.Map.Box;
            if (opening)
            {
                message = "获得 1 件货物。仓库仍可探索。";
                audioSource.PlayOneShot(take);
            }
            Refresh();
            if (opening) yield return new WaitForSeconds(stepSeconds);
            while (Game.Turn.Advance())
                yield return Travel(map.player.transform, Game.Actors.Player, 1f);
            busy = false;
            Refresh();
        }

```

先按移动来读。进入这里时 Commit 已经成功，手里的两个点已经用掉。第一次 `Advance()` 改规则位置，再 `yield return Travel(...)` 等身体走完这一格。第二次照做。第三次 Advance 回答 false，才把 busy 放下并刷新。

再按开箱来读。`opening` 为真，换消息、播放一次音效，Refresh 把空箱画出来。等一小会儿后询问 Advance，因为没有行走路径而直接收尾。想看清“等一会儿以后从哪继续”，去做 [[Codex output/Unity/23 协程 - Coroutines#启动协程/StartCoroutine|三句日志实验]]。

> [!info]- NightSceneManager.cs 第 87～103 行的语法和细节
> Commit 已经扣点。协程第一件事是设 busy，开箱时给反馈、播放音效并等待。
> 
> 移动时每次 Advance 先写入一个逻辑格，随后 yield return Travel 等身体走完。循环结束后才解锁并刷新下一次可选范围。
> 
> 按住按钮也不能在途中再次付款。
>
> [[Codex output/Unity/23 协程 - Coroutines#等待时间与嵌套协程/Waiting and Nested Coroutines|等待时间与嵌套协程]] · [[Codex output/Unity/29 短音效播放 - One-Shot Audio#连接音源与播放/AudioSource and PlayOneShot|连接音源与播放]] · [[Codex output/CSharp/08 循环语句 - Loops#条件循环/while and do...while|条件循环]]

### 按顺序播放四人的行动/PatrolPhase

换到保安的时间，先让第一名从 (4,5) 走向 (3,5)，玩家在 (3,4)。把下面每一次循环都当作你问“接下来发生了什么”。

NightSceneManager.cs 第 104～136 行

```csharp
        private IEnumerator PatrolPhase()
        {
            busy = true;
            bool damaged = false;
            message = "安保开始巡逻。";
            Refresh();
            while (Game.Phase == Phase.Patrol)
            {
                PatrolAction action = Game.StepGuard();
                if (action == PatrolAction.Finished) break;
                int index = Game.GuardIndex;
                Guard guard = Game.Actors.Guards[index];
                if (action == PatrolAction.Move)
                {
                    yield return Travel(map.guards[index].body.transform, guard.Cell, 0.75f);
                }
                else if (action == PatrolAction.Interact)
                {
                    damaged = true;
                    message = $"保安 {index + 1} 与你相邻，消耗 1 AP。生命值 -1。";
                    audioSource.PlayOneShot(hit);
                    map.player.color = new Color32(255, 96, 88, 255);
                    ui.Draw(Game, startingHP, message, cursor);
                    yield return new WaitForSeconds(0.25f);
                    map.player.color = Color.white;
                }
            }
            busy = false;
            if (!damaged) message = "巡逻结束。保安移到邻格且还有 AP 时会扣你 1 HP。";
            if (Game.Phase != Phase.Defeat) audioSource.PlayOneShot(turnSound, 0.5f);
            Refresh();
        }

```

第一次 StepGuard 回答 Move，读出编号 0，等身体走到新格。第二次回答 Interact，生命已经由规则改好。这里把画面短暂染红，更新右栏，等 0.25 秒，再复原颜色。它没有再次扣血。

为什么在取编号之前先判断 Finished？最后一名也用光时，编号可能已等于人数。直接下标访问就越界。若生命已到 0，Phase 不再是 Patrol，循环退出，刷新后显示失败和重开按钮。

> [!info]- NightSceneManager.cs 第 104～136 行的语法和细节
> 循环每次只问 StepGuard 一个结果。Finished 必须先退出，否则 GuardIndex 可能等于人数。
> 
> Move 等移动结束，Interact 播音效、显示扣血、把人物暂时染色。Wait 不生成移动动画，下一次调用会跳过该人。
> 
> 致命伤让 Phase 变为 Defeat，后续保安不再执行。最后解锁并刷新，普通换轮才播放回合声。
>
> [[Codex output/CSharp/08 循环语句 - Loops#跳过一轮与退出循环/break and continue|跳过一轮与退出循环]] · [[Codex output/Unity/23 协程 - Coroutines#等待时间与嵌套协程/Waiting and Nested Coroutines|等待时间与嵌套协程]] · [[Codex output/Unity/29 短音效播放 - One-Shot Audio#连接音源与播放/AudioSource and PlayOneShot|连接音源与播放]] · [[Codex output/Unity/27 画布与按钮 - Canvas and Buttons#文字、配色和状态/Labels Colors and Control States|文字、配色和状态]]

### 让身体在规定时间抵达/Travel

只追一格的前半程。假设出发计时是 0，持续时间 0.16 秒，到了 0.08 秒身体应该在哪儿？

NightSceneManager.cs 第 137～152 行

```csharp
        private IEnumerator Travel(Transform body, Vector3Int cell, float speedFactor)
        {
            Vector3 start = body.position;
            Vector3 finish = map.Center(cell);
            float duration = Mathf.Max(0.01f, stepSeconds * speedFactor);
            audioSource.PlayOneShot(foot, 0.45f);
            for (float elapsed = 0; elapsed < duration; elapsed += Time.deltaTime)
            {
                float t = elapsed / duration;
                body.position = Vector3.Lerp(start, finish, t) + Vector3.up * (0.045f * Mathf.Sin(t * Mathf.PI));
                yield return null;
            }
            body.position = finish;
        }
    }
}
```

`t = 0.08 / 0.16`，进度是 0.5。`Lerp` 先取起终点的中间，正弦项再抬高 0.045 个世界单位，下一帧从循环里接着走。到最后单独写 `body.position = finish`，保证恰好站在目标格心。

> [!example]- 把 Step Seconds 加倍，伤害和消耗会跟着变吗？
> 只会看见动画变慢。Travel 收到的是身体、目的格和时长倍率。它没碰到 AP 或 HP。比较 [[Codex output/Unity/24 逐帧移动 - Frame Movement#以固定速度靠近目标/MoveTowards|固定速度]] 和 [[Codex output/Unity/24 逐帧移动 - Frame Movement#按固定时长插值/Timed Interpolation|固定时间]]，需求变成走得越远耗时越多时，再重新选哪一种合适。

> [!info]- NightSceneManager.cs 第 137～152 行的语法和细节
> 传入要移动的 Transform、新格和时长倍率。玩家默认 0.16 秒一格，保安为 0.12 秒。
> 
> 保存起点后逐帧计算进度，Lerp 得到平移，Sin 加一点起伏。末尾直接写终点保证精确对齐。
> 
> 这里不改 AP，帧数再多也只消耗一次。
>
> [[Codex output/Unity/24 逐帧移动 - Frame Movement#按固定时长插值/Timed Interpolation|按固定时长插值]] · [[Codex output/Unity/04 变换组件 - Transform#局部坐标与世界坐标/Local and World Space|局部坐标与世界坐标]] · [[Codex output/Unity/23 协程 - Coroutines#启动协程/StartCoroutine|启动协程]]

## 7. 把一条移动请求追到格心/Trace Movement to the Cell Center

```mermaid
sequenceDiagram
    actor P as 玩家
    participant I as InputManager
    participant M as MapManager
    participant S as NightSceneManager
    participant T as GamerTurn
    participant A as ActionManager
    participant UI as GUIManager
    P->>I: 左键点击
    I->>M: Pick 换算格坐标
    M-->>I: 返回目标格
    I->>S: Click
    S->>T: Click
    alt 还没选人
        T->>A: 点中 Player 才 Search
    else 已经选人
        T->>A: Inspect 取动作
    end
    S->>UI: Draw 更新选项
    P->>UI: 按移动
    UI->>S: Confirm
    S->>T: Commit
    T->>A: Inspect 复核并 PathTo
    loop 每一格
        S->>T: Advance 先更新逻辑坐标
        S->>S: Travel 逐帧更新 Transform
    end
    T->>A: 重算可达格
    S->>UI: Draw 新点数与操作提示
```

拿开头的第二遍沿图走一次。设玩家在 (2,2)，目标为 (3,3)。每到一行，先把纸上的 AP 和脚下位置改好，再去看下一行。

| 暂停的位置 | 规则记录的格子 | 画面里的人 | 剩余 AP |
| --- | --- | --- | --- |
| Menu 预览 | (2,2) | 在 (2,2) | 2 |
| Commit 成功，刚扣完 | (2,2) | 尚未出发 | 0 |
| 第一次 Advance 返回 true | (3,2) | 准备从 (2,2) 向 (3,2) 走 | 0 |
| 第一次 Travel 刚结束 | (3,2) | 已在 (3,2) | 0 |
| 第二次 Travel 刚结束 | (3,3) | 已在 (3,3) | 0 |
| 再问一次 Advance | (3,3) | 仍在原地，重新等选目标 | 0 |

第一次读，先用纸上的顺序走，不需要准备调试器。上表写的是规则值，画面的数字等 Refresh 才跟上。想在代码里停住观察，断点（Breakpoint）就是让程序在某句**执行前**停下。第一次用，先跟 [[Codex output/Unity/08 日志与控制台 - Logging and Console#在一行代码前停下来/Breakpoints in VS Code|附加调试器并让程序停一次]] 做个小练习。用 VS Code 打开对应文件，单击行号左侧让红点出现。在已配置 Unity 调试支持的工程里附加到当前 Unity Editor，继续运行用 F5，单步越过用 F10。观察赋值后的结果要先越过这条语句。

从新局开始，把断点依次放在 Commit 的扣点行、Advance 的 MovePlayer 调用处、Travel 最后一次赋值。只走到 (3,3)，停在申请结束回合以前。第一处只命中一次，第二处与第三处各命中两次。此时请移除最后一处断点，保安的移动也会调用同一份 Travel。观察第一次进入 Travel 时，逻辑坐标已经是 (3,2)，身体还在上一格。这段短暂差异由 busy 保护。若 Play 运行没问题但断点不命中，先检查 VS Code 是否已附加到当前工程的 Unity Editor。[[Codex output/Unity/06 脚本生命周期 - MonoBehaviour Lifecycle#更新时机/Frame and Fixed Updates|更新时机]] · [[Codex output/Unity/23 协程 - Coroutines#等待时间与嵌套协程/Waiting and Nested Coroutines|等待时间与嵌套协程]]

**保存点。** 现在保存输入、UI、控制器三个文件。在现成场景 Play，选人后点最远的一格，检查费用提示与禁用状态。右键返回，改选近处。打开菜单后按 Enter 不应把未经确认的动作变成结束回合。若是从空工程开始，先检查编译，完成下面两节后再运行这组操作。

## 8. 为什么把批量搭建留在编辑器/Build Once in the Editor

一种做法是每次 Play 从文件创建所有对象和按钮，另一种做法是让工具提前生成可保存的场景。前者适合运行时外部关卡，后者打开 Hierarchy 就能逐个查引用。这里采用后者，代价是手改文本后需要重新生成。工具生成的地图可以在 Tile Palette 中继续编辑，手工修改在再次重建前需保留副本。

在 Assets/Scripts/NightShift/Editor 中准备 [NightShift.Editor.asmdef](<D:/projects/game mods/probably mods/M1-CrimeExpansion-Workbench/lab/NightScenes/NS_DEMO-AGENTS/Assets/Scripts/NightShift/Editor/NightShift.Editor.asmdef>)，只勾 Editor，引用 NightShift 和 UnityEngine.UI。运行时的 [NightShift.asmdef](<D:/projects/game mods/probably mods/M1-CrimeExpansion-Workbench/lab/NightScenes/NS_DEMO-AGENTS/Assets/Scripts/NightShift/NightShift.asmdef>) 只需引用 UnityEngine.UI。先别点击重建。[[Codex output/Unity/28 编辑器自动化 - Editor Automation#程序集边界/Assembly Definitions|程序集边界]]

```mermaid
flowchart TD
    A["手绘 Warehouse.txt 与 PNG、WAV"] --> B["WarehouseBuilder.Create"]
    B --> C["相机、音源、控制器、Grid"]
    C --> D["Paint 逐格铺地和墙"]
    D --> E["Actors 绑定身体和路线"]
    E --> F{"Load 校验通过？"}
    F -- 否 --> X["读第一条异常，改布局或拐点"]
    X --> A
    F -- 是 --> G["HudBuilder.Create 绑定按钮与事件系统"]
    G --> H["保存场景，更新 Build Settings"]
    H --> I["Play 读取已保存的 Tilemap"]
```

## 9. 把手绘布局保存为正式场景/WarehouseBuilder

下面两个文件放到 Editor 子目录。它们是一次性的编辑工具，普通 Play 不执行。地点和入口由人手绘制，工具只翻译字符、生成对象并保存引用。重建会覆盖 NightShift 场景，先在副本练习。

打开 [WarehouseBuilder.cs](<D:/projects/game mods/probably mods/M1-CrimeExpansion-Workbench/lab/NightScenes/NS_DEMO-AGENTS/Assets/Scripts/NightShift/Editor/WarehouseBuilder.cs>)，从文件开头顺着读。自己重写时，把本节的各段从上到下接在同一个文件里。

> [!tip]- 读到生词时再查
> [[Codex output/Unity/28 编辑器自动化 - Editor Automation#菜单入口和场景保存/Menu Items and Scene Saving|菜单入口和场景保存]] · [[Codex output/Unity/28 编辑器自动化 - Editor Automation#程序集边界/Assembly Definitions|程序集边界]]

### 固定资源位置/Declarations

如果你现在只想玩，可以直接跳到第 12 节。想知道 384 个格子是怎么放进去的，先找到两个位置，一处放素材，一处放最后的场景。

WarehouseBuilder.cs 第 1～15 行

```csharp
using System;
using System.Collections.Generic;
using System.IO;
using UnityEditor;
using UnityEditor.SceneManagement;
using UnityEngine;
using UnityEngine.Tilemaps;

namespace NightShift.Editor
{
    public static class WarehouseBuilder
    {
        private const string Art = "Assets/Art/NightShift/";
        private const string ScenePath = "Assets/Scenes/NightShift.unity";

```

把 `Art` 后面的末尾斜杠圈出来，它会和文件名拼在一起。`ScenePath` 是正式保存位置。即使你正在看 PracticeBoard，执行这个工具时也会按这里写死的路径落盘。先在独立的练习工程里读和试。

> [!info]- WarehouseBuilder.cs 第 1～15 行的语法和细节
> System.IO 提供文件读写，UnityEditor 和 EditorSceneManagement 提供场景写入能力。常量保存精灵目录和场景路径，避免多处字符串拼写不一致。
>
> [[Codex output/CSharp/10 类与封装 - Classes and Encapsulation#常量、只读字段和计算属性/Constants Readonly Fields and Computed Properties|常量、只读字段和计算属性]] · [[Codex output/CSharp/22 逐行读取文本 - Reading Text Files#行列和原点/Rows Columns and Origin|行列和原点]] · [[Codex output/Unity/28 编辑器自动化 - Editor Automation#菜单入口和场景保存/Menu Items and Scene Saving|菜单入口和场景保存]]

### 按依赖顺序搭好一整关/Create

工具入口看起来有很多行。先把它当成一张操作清单，按空行分组。在读到还没写的 Paint、Actors、HudBuilder.Create 时，先给它们分别写上“铺地”“放人”“做界面”。

WarehouseBuilder.cs 第 16～58 行

```csharp
        [MenuItem("Tools/Night Shift/Rebuild Warehouse")]
        public static void Create()
        {
            if (!Application.isBatchMode && File.Exists(ScenePath) &&
                !EditorUtility.DisplayDialog("Night Shift", "Rebuild NightShift.unity from Warehouse.txt? Manual scene edits will be replaced.", "Rebuild", "Cancel")) return;
            if (!Application.isBatchMode && !EditorSceneManager.SaveCurrentModifiedScenesIfUserWantsTo()) return;
            var scene = EditorSceneManager.NewScene(NewSceneSetup.EmptyScene, NewSceneMode.Single);
            var camera = new GameObject("Board Camera", typeof(AudioListener)).AddComponent<Camera>();
            camera.tag = "MainCamera";
            camera.orthographic = true;
            camera.orthographicSize = 6;
            camera.transform.position = new Vector3(2, 5, -10);
            camera.clearFlags = CameraClearFlags.SolidColor;
            camera.backgroundColor = new Color32(13, 24, 36, 255);

            var root = new GameObject("Night Shift");
            var manager = root.AddComponent<NightSceneManager>();
            root.AddComponent<InputManager>().scene = manager;
            manager.audioSource = root.AddComponent<AudioSource>();
            manager.audioSource.playOnAwake = false;
            manager.foot = AssetDatabase.LoadAssetAtPath<AudioClip>(Art + "Foot.wav");
            manager.take = AssetDatabase.LoadAssetAtPath<AudioClip>(Art + "Take.wav");
            manager.hit = AssetDatabase.LoadAssetAtPath<AudioClip>(Art + "Hit.wav");
            manager.turnSound = AssetDatabase.LoadAssetAtPath<AudioClip>(Art + "Turn.wav");

            var grid = new GameObject("Warehouse").AddComponent<Grid>();
            grid.cellLayout = GridLayout.CellLayout.Isometric;
            grid.cellSize = new Vector3(1, 0.5f, 1);
            var map = grid.gameObject.AddComponent<MapManager>();
            map.boardCamera = camera;
            manager.map = map;
            Paint(map);
            Actors(map);
            map.Load(manager.startingHP);
            manager.ui = HudBuilder.Create();
            if (!EditorSceneManager.SaveScene(scene, ScenePath)) throw new IOException(ScenePath);
            var scenes = new List<EditorBuildSettingsScene>(EditorBuildSettings.scenes);
            scenes.RemoveAll(item => item.path == ScenePath);
            scenes.Insert(0, new EditorBuildSettingsScene(ScenePath, true));
            EditorBuildSettings.scenes = scenes.ToArray();
            AssetDatabase.SaveAssets();
        }

```

| 代码位置 | 手工做时对应的动作 | 这一段做完能拿到什么 |
| --- | --- | --- |
| 16～22 | 点击菜单，确认是否替换，处理当前工作 | 一张新的空场景，取消时在此以前返回 |
| 23～29 | 新建正交相机和听者 | Board Camera |
| 31～39 | 放入口、输入、音源，指定四段音频 | Night Shift 对象和引用 |
| 41～46 | 建 Grid，设置等距格尺寸，接好相机 | Warehouse 和 MapManager |
| 47～50 | 铺地图、摆角色、试读配置、建右栏 | 已经检查过一遍出生和路径的场景 |
| 51～56 | 保存，安排构建列表，保存资源 | 场景文件、构建顺序、资源改动 |

只想验证能安全退出，可以在练习工程有同名场景时先选 Cancel。留意命令行批处理没有交互弹窗。调用 `map.Load` 那次是搭建时的校验，后来按 Play 还会重新创建本局数据。

> [!info]- WarehouseBuilder.cs 第 16～58 行的语法和细节
> MenuItem 注册入口。已有同名场景时先给覆盖提示，再确认当前改动的处理方式。
> 
> 新建场景，创建正交相机和 AudioListener，然后搭建 Night Shift 根节点，给输入和控制器互相需要的字段赋值。创建 Grid 后先 Paint，再 Actors，随后用 Load 检查和摆放，最后接 HudBuilder。
> 
> 保存成功后把这个场景放到构建列表首位，保留其他场景。还缺 HudBuilder 时先不要运行菜单。
>
> [[Codex output/Unity/28 编辑器自动化 - Editor Automation#菜单入口和场景保存/Menu Items and Scene Saving|菜单入口和场景保存]] · [[Codex output/Unity/03 游戏对象与组件 - GameObjects and Components#在脚本中查找和添加组件/GetComponent and AddComponent|在脚本中查找和添加组件]] · [[Codex output/Unity/29 短音效播放 - One-Shot Audio#连接音源与播放/AudioSource and PlayOneShot|连接音源与播放]] · [[Codex output/Unity/13 网格布局与坐标 - Grid Layout and Coordinates#网格字段/Grid Properties|网格字段]] · [[Codex output/Unity/30 游戏测试与构建 - Testing and Building Games#构建和启动检查/Build and Smoke Test|构建和启动检查]] · [[Codex output/CSharp/21 委托与事件 - Delegates and Events#临时条件与匿名函数/Lambda Expressions|临时条件与匿名函数]]

### 把一张图片准备为精灵/SpriteAsset

先从一张图片开始。把 name 暂时替换成 Agent，再顺着这几行走。

WarehouseBuilder.cs 第 59～73 行

```csharp
        private static Sprite SpriteAsset(string name)
        {
            string path = Art + name + ".png";
            var importer = (TextureImporter)AssetImporter.GetAtPath(path);
            importer.textureType = TextureImporterType.Sprite;
            importer.spriteImportMode = SpriteImportMode.Single;
            importer.spritePixelsPerUnit = 128;
            importer.alphaIsTransparency = true;
            importer.mipmapEnabled = false;
            importer.textureCompression = TextureImporterCompression.Uncompressed;
            importer.filterMode = FilterMode.Bilinear;
            importer.SaveAndReimport();
            return AssetDatabase.LoadAssetAtPath<Sprite>(path);
        }

```

`Art + name + ".png"` 拼出 `Assets/Art/NightShift/Agent.png`。在 Project 选中它，对照 Texture Type、Sprite Mode 和 Pixels Per Unit。调整导入器并重新导入后，最后一行才按 Sprite 类型取资源。若找不到，先核对路径和扩展名。

> [!info]- WarehouseBuilder.cs 第 59～73 行的语法和细节
> 给名称拼上相对路径。把导入器设成单张精灵、128 像素每单位、透明通道、关闭压缩与多级纹理，再保存导入。
> 
> 返回 Sprite 给调用者。资源缺失时先检查文件名和后缀。
>
> [[Codex output/Unity/28 编辑器自动化 - Editor Automation#导入精灵和创建瓦片/Importing Sprites and Creating Tiles|导入精灵和创建瓦片]] · [[Codex output/CSharp/03 类型转换 - Type Conversions#隐式与显式转换/Implicit and Explicit Conversions|隐式与显式转换]]

### 复用或创建一份瓦片/TileAsset

知道 Wall.png 放在哪儿了，还要让它成为画笔能放进格子的 Wall.asset。第二次运行应不应该多生一份？

WarehouseBuilder.cs 第 74～88 行

```csharp
        private static Tile TileAsset(string name)
        {
            string path = Art + name + ".asset";
            Tile tile = AssetDatabase.LoadAssetAtPath<Tile>(path);
            if (tile == null)
            {
                tile = ScriptableObject.CreateInstance<Tile>();
                AssetDatabase.CreateAsset(tile, path);
            }
            tile.sprite = SpriteAsset(name);
            tile.colliderType = Tile.ColliderType.None;
            EditorUtility.SetDirty(tile);
            return tile;
        }

```

先按路径找现有资产。找得到就继续用原来那一份，找不到才创建并保存。把刚才取得的精灵交给 `tile.sprite`。这张地图靠名单判断能否通行，所以这里选 None。`SetDirty` 标记改动，等创建工具最后统一保存。

> [!info]- WarehouseBuilder.cs 第 74～88 行的语法和细节
> 按名称读取已有 Tile，缺少才新建，保留其他引用。绑定前一步的精灵，把碰撞类型设为 None。
> 
> 这里由格子集合判断能否通行，不依赖物理碰撞。SetDirty 标记资产需要保存。
>
> [[Codex output/Unity/28 编辑器自动化 - Editor Automation#导入精灵和创建瓦片/Importing Sprites and Creating Tiles|导入精灵和创建瓦片]] · [[Codex output/Unity/15 瓦片资源 - Tile Assets#精灵、颜色与碰撞类型/Sprite, Color, and Collider Type|精灵、颜色与碰撞类型]]

### 生成独立的瓦片层/Layer

地面、墙和提示层都要做同一组动作。先写好创建一层的步骤，后面换名字和顺序就可以用了。

WarehouseBuilder.cs 第 89～96 行

```csharp
        private static Tilemap Layer(Transform parent, string name, int order)
        {
            var layer = new GameObject(name, typeof(Tilemap), typeof(TilemapRenderer));
            layer.transform.SetParent(parent, false);
            layer.GetComponent<TilemapRenderer>().sortingOrder = order;
            return layer.GetComponent<Tilemap>();
        }

```

把参数当成 Warehouse、Walls、1。`new GameObject` 一次带上数据和渲染两个组件。挂到父对象下面，写好排序值。最后交回的是 Tilemap，下一步正好能对它调用 SetTile。

> [!info]- WarehouseBuilder.cs 第 89～96 行的语法和细节
> 新对象同时带 Tilemap 和 TilemapRenderer。SetParent 的 false 使局部变换相对父对象，sortingOrder 决定前后。
> 
> 返回 Tilemap 是为了后续能直接 SetTile。
>
> [[Codex output/Unity/04 变换组件 - Transform#更换父对象/SetParent|更换父对象]] · [[Codex output/Unity/17 瓦片地图渲染 - Tilemap Rendering#渲染器字段/Renderer Properties|渲染器字段]] · [[Codex output/Unity/12 二维绘制顺序 - Sorting in 2D#先比较层，再比较层内顺序/Sorting Layers and Order|先比较层，再比较层内顺序]]

### 逐行抄写人的地图/Paint

回到第一课从上数第 14 行、从左数第 4 个字符。把这个点从文本跟到 Tilemap。先只追它，其他 383 个格子都按同样的办法处理。

WarehouseBuilder.cs 第 97～138 行

```csharp
        private static void Paint(MapManager map)
        {
            map.ground = Layer(map.transform, "Ground", 0);
            map.walls = Layer(map.transform, "Walls", 1);
            map.marks = Layer(map.transform, "Action Range", 2);
            map.route = Layer(map.transform, "Preview", 3);
            map.selected = TileAsset("Selected");
            map.range = TileAsset("Range");
            map.hover = TileAsset("Hover");
            map.step = TileAsset("Step");
            map.blocked = TileAsset("Bad");
            map.patrol = TileAsset("Patrol");
            map.target = TileAsset("Target");
            var floor = new[] { TileAsset("Deck0"), TileAsset("Deck1"), TileAsset("Deck2"), TileAsset("Deck3") };
            Tile wall = TileAsset("Wall");
            string[] rows = File.ReadAllLines("Assets/Maps/Warehouse.txt");
            int players = 0, boxes = 0;
            for (int i = 0; i < rows.Length; i++)
            {
                if (rows[i].Length != rows[0].Length) throw new FormatException($"Row {i + 1} has a different width.");
                int y = rows.Length - 1 - i;
                for (int x = 0; x < rows[i].Length; x++)
                {
                    char symbol = rows[i][x];
                    var cell = new Vector3Int(x, y, 0);
                    int style = y == 3 ? 2 : y < 3 ? 3 : (x + y) % 2;
                    map.ground.SetTile(cell, floor[style]);
                    switch (symbol)
                    {
                        case '#': map.walls.SetTile(cell, wall); break;
                        case 'P': map.spawn = cell; players++; break;
                        case 'B': map.goods = cell; boxes++; break;
                        case '.': break;
                        default: throw new FormatException($"Unknown tile {symbol} at {cell}.");
                    }
                }
            }
            if (players != 1 || boxes != 1) throw new FormatException("Place one P and one B.");
            map.ground.CompressBounds();
            map.walls.CompressBounds();
        }

```

1. 99～111 行把四层和画笔准备好。`map.ground` 指向 Ground，`map.walls` 指向 Walls。四种 Deck 只改变外观。
2. 112～121 行进入行号索引 `i = 13`，算出 `y = 16 - 1 - 13 = 2`。取列索引 `x = 3`，得到 `rows[13][3]`，也就是那个点。
3. 122～131 行先铺普通地面。点号那一支立即结束。如果改成 `#`，还要在同一个地址多铺一块墙。试着把手指挪到左边的 P，看看哪一个计数器多了 1。
4. 134～136 行检查全图出生点和箱子各一个，收紧边界。若给某行多打了一个空格，先读第 116 行的行宽报错。它告诉你的是人从 1 开始数的第几行。

> [!info]- WarehouseBuilder.cs 第 97～138 行的语法和细节
> 先创建地面、墙、范围和路线层，再载入提示瓦片。读取文本后检查行宽。
> 
> y 由总行数减一再减行号得到，x 直接使用字符索引。每格先铺普通地面，警示条纹和深浅只改外观。
> 
> 遇到 # 叠墙，P 与 B 记录坐标和数量。未知字符或数量不对立即报错，最后收紧边界。
>
> [[Codex output/CSharp/22 逐行读取文本 - Reading Text Files#行列和原点/Rows Columns and Origin|行列和原点]] · [[Codex output/Unity/20 瓦片修改与刷新 - Tilemap Editing and Refresh#写入与刷新方法/Editing and Refresh Methods|写入与刷新方法]] · [[Codex output/Unity/20 瓦片修改与刷新 - Tilemap Editing and Refresh#清空提示层和收紧边界/ClearAllTiles and CompressBounds|清空提示层和收紧边界]] · [[Codex output/CSharp/07 条件分支 - Conditional Statements#多分支选择/switch|多分支选择]] · [[Codex output/CSharp/20 异常处理 - Exception Handling#选择异常类型/Choosing Exception Types|选择异常类型]]

### 给实体放上图像/Body

人的图像会动。怎么让一名保安换位置时不用擦掉整层地图？

WarehouseBuilder.cs 第 139～147 行

```csharp
        private static SpriteRenderer Body(Transform root, string name, Sprite sprite, int order)
        {
            SpriteRenderer body = new GameObject(name).AddComponent<SpriteRenderer>();
            body.transform.SetParent(root, false);
            body.sprite = sprite;
            body.sortingOrder = order;
            return body;
        }

```

给他单独建 GameObject，接上 SpriteRenderer，放在地图根对象下面。返回这个渲染器以后，就能从 `body.transform` 找到位置，受伤反馈还能单独改颜色。

> [!info]- WarehouseBuilder.cs 第 139～147 行的语法和细节
> 在 Grid 下创建子对象，设置 SpriteRenderer 的图片和绘制次序。返回组件引用，后面把它交给场景中的 MapManager。
>
> [[Codex output/Unity/03 游戏对象与组件 - GameObjects and Components#在脚本中查找和添加组件/GetComponent and AddComponent|在脚本中查找和添加组件]] · [[Codex output/Unity/11 精灵渲染器 - Sprite Renderer#核对绘制顺序/Checking Draw Order|核对绘制顺序]]

### 用四个拐点描述巡逻/Loop

从一个长方形的两个对角，怎样得到四个顺序正确的拐点？拿保安 01 的参数在纸上连一圈。

WarehouseBuilder.cs 第 148～160 行

```csharp
        private static Patrol Loop(MapManager map, Sprite sprite, string name, int x, int y, int farX, int farY)
        {
            return new Patrol
            {
                body = Body(map.transform, name, sprite, 6),
                corners = new[]
                {
                    new Vector3Int(x, y, 0), new Vector3Int(farX, y, 0),
                    new Vector3Int(farX, farY, 0), new Vector3Int(x, farY, 0)
                }
            };
        }

```

从 (6,5) 出发，先只改 x 到 (2,5)，再只改 y 到 (2,9)，改回 x 到 (6,9)。结束时保留四个点。回到起点的最后一段交给 [[Codex output/Crime Expansion 实战/01 创建一张棋盘地图 - Create a Board Map#验证线段并逐格展开/Guard|Guard 构造函数]] 去补。

> [!info]- WarehouseBuilder.cs 第 148～160 行的语法和细节
> 两个对角点可以展开成四个拐角。这个工厂方法返回一条 Patrol 配置，身体来自 Body，路径是四个 Vector3Int。
> 
> 保安类随后会逐格展开。这一版编辑器默认画矩形，运行时仍能接收由多段水平和竖直线组成的闭合路线。
>
> [[Codex output/Unity/07 检查器序列化 - Inspector Serialization#在检查器编辑一组记录/Serializable Records|在检查器编辑一组记录]] · [[Codex output/CSharp/06 数组 - Arrays#创建与访问/Creation and Access|创建与访问]]

### 摆好角色与唯一货箱/Actors

这一次把角色真正放进场景。四名保安都可以用同一张图片，什么东西必须各自一份？

WarehouseBuilder.cs 第 161～178 行

```csharp
        private static void Actors(MapManager map)
        {
            map.player = Body(map.transform, "Player", SpriteAsset("Agent"), 7);
            map.pointer = Body(map.transform, "Selection Arrow", SpriteAsset("Focus"), 8);
            map.closed = SpriteAsset("Box");
            map.opened = SpriteAsset("Empty");
            map.box = Body(map.transform, "ABoxOfGoods", map.closed, 5);
            Sprite guard = SpriteAsset("Guard");
            map.guards = new[]
            {
                Loop(map, guard, "Guard 01", 6, 5, 2, 9),
                Loop(map, guard, "Guard 02", 9, 9, 13, 5),
                Loop(map, guard, "Guard 03", 21, 9, 16, 5),
                Loop(map, guard, "Guard 04", 9, 11, 13, 14)
            };
        }
    }
}
```

`SpriteAsset("Guard")` 取得同一张图。每次 Loop 都调用 Body 创建自己的物体，并配上独立拐点数组。打开 Warehouse 的 Guards 展开前两项，对照一个从 (6,5) 出发，另一个从 (9,9) 出发。两个 Body 字段如果指向同一个物体，画面会像少了一个人。

> [!info]- WarehouseBuilder.cs 第 161～178 行的语法和细节
> 建立青色玩家、箭头、关闭及开启两张箱子图，红色保安复用一张精灵。每个 Loop 单独生成身体和路线。
> 
> 检查第 1 人从 (6,5) 向 (2,5) 出发，第 3 人从 (21,9) 向 (16,9) 出发。所有引用会保存到场景中。
>
> [[Codex output/Unity/07 检查器序列化 - Inspector Serialization#从检查器验证引用/Verifying References in the Inspector|从检查器验证引用]] · [[Codex output/Unity/12 二维绘制顺序 - Sorting in 2D#先比较层，再比较层内顺序/Sorting Layers and Order|先比较层，再比较层内顺序]]

## 10. 从按钮需要的功能反推布局/HudBuilder

先用可重复调用的小方法画面板和标签，再给按钮添加状态色。把相机区域、状态栏、按钮和事件系统都建好并交给 GUIManager，运行时只改内容和状态。

打开 [HudBuilder.cs](<D:/projects/game mods/probably mods/M1-CrimeExpansion-Workbench/lab/NightScenes/NS_DEMO-AGENTS/Assets/Scripts/NightShift/Editor/HudBuilder.cs>)，从文件开头顺着读。自己重写时，把本节的各段从上到下接在同一个文件里。

> [!tip]- 读到生词时再查
> [[Codex output/Unity/27 画布与按钮 - Canvas and Buttons#创建画布和按钮/Canvas and Button|创建画布和按钮]]

### 集中声明颜色和类型别名/Declarations

右栏先只盯那两个绿色短条。以后要在很多地方用同一种绿色，先给它起一个读得懂的名字。

HudBuilder.cs 第 1～14 行

```csharp
using UnityEngine;
using UnityEngine.EventSystems;
using UnityEngine.UI;
using Button = UnityEngine.UI.Button;
using Image = UnityEngine.UI.Image;

namespace NightShift.Editor
{
    public static class HudBuilder
    {
        private const string Ink = "#0D1824", Panel = "#142537", Muted = "#ADC2D6";
        private const string Mint = "#57E8CD", White = "#EDF5F8", Amber = "#FFD083";
        private const string Slate = "#293F55", Red = "#FF9381";

```

找 `Mint`，它对应 `#57E8CD`。以后看到 `Bar(..., Mint, ...)` 就知道在用这份颜色。开头两个 `using ... = ...` 把 Button 和 Image 指向明确的类型，避免在较多组件同名时认错。

> [!info]- HudBuilder.cs 第 1～14 行的语法和细节
> Button 和 Image 指向 UnityEngine.UI 中的完整类型。把反复使用的底色、文字色、玩家色、目标色声明为常量，方便整套替换。
>
> [[Codex output/CSharp/11 命名空间 - Namespaces#用别名区分同名类型/Using Aliases|用别名区分同名类型]] · [[Codex output/Unity/27 画布与按钮 - Canvas and Buttons#文字、配色和状态/Labels Colors and Control States|文字、配色和状态]]

### 解析颜色文字/Tint

画笔有了色号，Image.color 接受的却是颜色值。先帮它们转一次。

HudBuilder.cs 第 15～20 行

```csharp
        private static Color Tint(string hex)
        {
            ColorUtility.TryParseHtmlString(hex, out Color color);
            return color;
        }

```

`TryParseHtmlString` 用 out 交出 Color，也用返回值告诉你成败。这里只处理文件内固定并核对过的色号，省略了失败分支。如果以后让玩家自己填色号，要接住返回值，失败就显示默认色并给出提示。

> [!info]- HudBuilder.cs 第 15～20 行的语法和细节
> 调用 TryParseHtmlString 得到 Color。这里的输入全部来自本文件已知的常量。
> 
> 如果用户能输入任意颜色，应检查返回的布尔值并设置备用颜色。
>
> [[Codex output/Unity/27 画布与按钮 - Canvas and Buttons#文字、配色和状态/Labels Colors and Control States|文字、配色和状态]] · [[Codex output/CSharp/09 方法 - Methods#参数传递/Parameter Passing|参数传递]]

### 约定从左上角量位置/RectOf

拿一张 1600 × 900 的纸画顶栏。若一个按钮距右边 32，宽 148，左边相对右边要退多少？

HudBuilder.cs 第 21～31 行

```csharp
        private static RectTransform RectOf(Transform parent, string name, float x, float y, float w, float h)
        {
            var rect = (RectTransform)new GameObject(name, typeof(RectTransform)).transform;
            rect.SetParent(parent, false);
            rect.pivot = new Vector2(0, 1);
            rect.anchorMin = rect.anchorMax = new Vector2(x < 0 ? 1 : 0, 1);
            rect.anchoredPosition = new Vector2(x, -y);
            rect.sizeDelta = new Vector2(w, h);
            return rect;
        }

```

退 180，所以“重新开始”传 `x = -180`。方法看到负数，就把水平锚点放在父区域右边。竖向统一从上边量，传入向下的 21，实际写成 -21。先记这是一套由当前方法约定的参数，再到 Inspector 对照锚点和轴心。

> [!info]- HudBuilder.cs 第 21～31 行的语法和细节
> 创建带 RectTransform 的子对象。pivot 在左上角，x 小于零时把锚点放到右侧，便于右栏贴住边缘。
> 
> y 取负，让正输入表示向下量的距离。传入的宽高先作为 sizeDelta，后面需要拉伸的控件再改锚点。
>
> [[Codex output/Unity/27 画布与按钮 - Canvas and Buttons#锚点、轴心和缩放/Anchors Pivots and Scaling|锚点、轴心和缩放]] · [[Codex output/Unity/04 变换组件 - Transform#更换父对象/SetParent|更换父对象]]

### 创建不拦鼠标的色条/Bar

先画一根只给人看的短条，暂时不接按钮。

HudBuilder.cs 第 32～40 行

```csharp
        private static Image Bar(Transform parent, string name, string hex, float x, float y, float w, float h)
        {
            var rect = RectOf(parent, name, x, y, w, h);
            var image = rect.gameObject.AddComponent<Image>();
            image.color = Tint(hex);
            image.raycastTarget = false;
            return image;
        }

```

`RectOf` 先量出矩形，`AddComponent<Image>` 再把底色涂上。装饰条把 `raycastTarget` 关掉，这样鼠标点中它时不会把下面真正要处理的输入拦下来。

> [!info]- HudBuilder.cs 第 32～40 行的语法和细节
> 复用 RectOf，再加 Image 并指定颜色。默认关闭射线命中，让装饰图形不挡输入。
> 
> 只有真正的按钮才会重新打开这个开关。
>
> [[Codex output/Unity/27 画布与按钮 - Canvas and Buttons#点击回调与输入隔离/Button Callbacks and Pointer Blocking|点击回调与输入隔离]]

### 建立一个文字标签/Label

在短条附近写上“行动力 AP”。一个文字标签想显示出来，要填哪些空？

HudBuilder.cs 第 41～55 行

```csharp
        private static Text Label(Transform parent, string value, float x, float y, float w, float h,
            int size, string color = White, bool bold = false)
        {
            var rect = RectOf(parent, value, x, y, w, h);
            var label = rect.gameObject.AddComponent<Text>();
            label.font = Resources.GetBuiltinResource<Font>("Arial.ttf");
            label.text = value;
            label.fontSize = size;
            label.alignment = TextAnchor.MiddleLeft;
            label.fontStyle = bold ? FontStyle.Bold : FontStyle.Normal;
            label.color = Tint(color);
            label.raycastTarget = false;
            return label;
        }

```

先有矩形和 Text，依次给字体、内容、字号、对齐、字重和颜色。`color = White`、`bold = false` 是省略相应参数时采用的默认值。先看本页的文字怎么摆，运行时字体由 GUIManager.Connect 统一处理。

> [!info]- HudBuilder.cs 第 41～55 行的语法和细节
> 使用内置字体作编辑期占位，运行时由 Connect 换上系统字体。设字号、字体样式、对齐、颜色和是否阻挡点击。
> 
> 默认参数让大部分标签只需传入文字和位置。
>
> [[Codex output/Unity/27 画布与按钮 - Canvas and Buttons#文字、配色和状态/Labels Colors and Control States|文字、配色和状态]] · [[Codex output/CSharp/09 方法 - Methods#可选参数与命名实参/Optional Parameters and Named Arguments|可选参数与命名实参]]

### 把图形变成按钮/Control

绿色短条能看，黄色主按钮还要能点。沿着刚才的 Bar 往下补，只找出哪句恢复了点击。

HudBuilder.cs 第 56～72 行

```csharp
        private static Button Control(Transform parent, string title, float x, float y, float w, float h,
            string bg, string fg, out Text label)
        {
            Image plate = Bar(parent, title, bg, x, y, w, h);
            plate.raycastTarget = true;
            var button = plate.gameObject.AddComponent<Button>();
            button.targetGraphic = plate;
            ColorBlock colors = button.colors;
            colors.highlightedColor = new Color(1.22f, 1.22f, 1.22f, 1);
            colors.pressedColor = new Color(0.7f, 0.8f, 0.8f, 1);
            colors.disabledColor = new Color(0.64f, 0.68f, 0.75f, 0.55f);
            button.colors = colors;
            label = Label(plate.transform, title, 0, 0, w, h, 20, fg, true);
            label.alignment = TextAnchor.MiddleCenter;
            return button;
        }

```

在 `plate.raycastTarget = true` 处停一次。先给底图恢复命中，再加 Button。`ColorBlock` 是值类型，改完局部变量 colors 后还得写回 `button.colors`。末尾一次交出两个东西，`return` 交按钮给主要字段，`out` 交里面的文字，以后才能把“确认”换成“移动”。

> [!info]- HudBuilder.cs 第 56～72 行的语法和细节
> 用 Bar 做底板，恢复 raycastTarget，再给同一对象添加 Button。取出颜色块修改悬停、按下和不可用的颜色，再整体写回。
> 
> 用 out 把文字组件也带回去，运行时就能让同一个主按钮显示“移动”或“打开货箱”。
>
> [[Codex output/Unity/27 画布与按钮 - Canvas and Buttons#点击回调与输入隔离/Button Callbacks and Pointer Blocking|点击回调与输入隔离]] · [[Codex output/Unity/27 画布与按钮 - Canvas and Buttons#文字、配色和状态/Labels Colors and Control States|文字、配色和状态]] · [[Codex output/CSharp/09 方法 - Methods#参数传递/Parameter Passing|参数传递]]

### 一次性组装画布与引用/Create

打开 Hierarchy 里的 HUD。左手只看层级里的 Header、Controls、Operations，右手顺着下面的空行找对应位置。第一遍把那些像素数字留到需要微调时再看。

HudBuilder.cs 第 73～138 行

```csharp
        public static GUIManager Create()
        {
            var canvas = new GameObject("HUD", typeof(RectTransform), typeof(Canvas), typeof(CanvasScaler),
                typeof(GraphicRaycaster)).GetComponent<Canvas>();
            canvas.renderMode = RenderMode.ScreenSpaceOverlay;
            var scaler = canvas.GetComponent<CanvasScaler>();
            scaler.uiScaleMode = CanvasScaler.ScaleMode.ScaleWithScreenSize;
            scaler.referenceResolution = new Vector2(1600, 900);
            scaler.screenMatchMode = CanvasScaler.ScreenMatchMode.Expand;
            var events = new GameObject("EventSystem", typeof(EventSystem), typeof(StandaloneInputModule));
            events.GetComponent<EventSystem>().sendNavigationEvents = false;
            var ui = canvas.gameObject.AddComponent<GUIManager>();
            Transform root = canvas.transform;
            ui.viewport = RectOf(root, "Board Area", 0, 0, 0, 0);
            ui.viewport.anchorMin = Vector2.zero;
            ui.viewport.anchorMax = Vector2.one;
            ui.viewport.offsetMin = new Vector2(0, 64);
            ui.viewport.offsetMax = new Vector2(-360, -90);

            RectTransform top = Bar(root, "Header", Panel, 0, 0, 0, 90).rectTransform;
            top.anchorMax = Vector2.one;
            Bar(top, "Signal", Mint, 34, 22, 6, 46);
            Label(top, "夜班仓库", 56, 13, 250, 58, 32, White, true);
            Label(top, "NIGHT SHIFT     /     01", 232, 19, 315, 46, 18, Muted, true);
            ui.coordinate = Label(top, "X  --    Y  --", -712, 22, 184, 46, 20, Muted);
            ui.zoom = Control(top, "切换视角  F", -524, 21, 148, 48, Slate, White, out _);
            ui.restart = Control(top, "重新开始", -180, 21, 148, 48, Slate, White, out _);
            Label(top, "仓库   /   24 × 16", -332, 20, 152, 50, 16, Muted);

            RectTransform bottom = Bar(root, "Controls", Panel, 0, 0, 0, 64).rectTransform;
            bottom.pivot = Vector2.zero;
            bottom.anchorMin = Vector2.zero;
            bottom.anchorMax = Vector2.right;
            Label(bottom, "左键   选择与执行        /        右键   返回        /        Enter   结束回合", 36, 4, 820, 54, 19, Muted);
            Label(bottom, "◆   保安下一格", -682, 4, 200, 54, 19, Red, true);
            Label(bottom, "◆   货箱", -490, 4, 130, 54, 19, Amber, true);

            RectTransform panel = Bar(root, "Operations", Panel, -360, 90, 360, 0).rectTransform;
            panel.anchorMin = Vector2.right;
            panel.sizeDelta = new Vector2(360, -154);
            Bar(panel, "Accent", Mint, 28, 8, 48, 4);
            Label(panel, "回合   /   ROUND", 28, 26, 220, 32, 17, Muted, true);
            ui.round = Label(panel, "01", 26, 48, 126, 80, 56, White, true);
            ui.phase = Label(panel, "玩家回合", 164, 60, 166, 56, 26, Mint, true);
            Bar(panel, "Separator", Slate, 28, 137, 304, 2);
            Label(panel, "生命   HP", 28, 151, 150, 36, 18, Red, true);
            Label(panel, "行动力   AP", 188, 151, 150, 36, 18, Mint, true);
            ui.health = Label(panel, "5 / 5", 28, 182, 142, 46, 30, White, true);
            ui.points = Label(panel, "2 / 2", 188, 182, 142, 46, 30, White, true);
            Bar(panel, "HP Track", Slate, 28, 237, 132, 5);
            ui.healthBar = Bar(panel, "HP", Red, 28, 237, 132, 5).rectTransform;
            ui.pips = new[] { Bar(panel, "AP 1", Mint, 188, 237, 68, 5), Bar(panel, "AP 2", Mint, 264, 237, 68, 5) };
            ui.objective = Label(panel, "打开货箱", 28, 265, 304, 46, 25, Amber, true);
            ui.detail = Label(panel, "目标说明", 28, 314, 310, 64, 18, Muted);
            Bar(panel, "Separator", Slate, 28, 394, 304, 2);
            ui.message = Label(panel, "行动记录", 28, 404, 304, 82, 18, Muted);
            ui.hint = Label(panel, "操作提示", 28, 484, 310, 78, 21, White, true);
            ui.primary = Control(panel, "确认", 28, 574, 194, 56, Amber, Ink, out ui.primaryText);
            ui.cancel = Control(panel, "返回", 234, 574, 98, 56, Slate, White, out ui.cancelText);
            ui.end = Control(panel, "结束回合    ENTER", 28, 655, 304, 64, Mint, Ink, out _);
            foreach (Transform element in canvas.GetComponentsInChildren<Transform>(true))
                element.gameObject.layer = 5;
            return ui;
        }
    }
}
```

| 代码位置 | 在 Hierarchy 找什么 | 为什么在这个时候做 |
| --- | --- | --- |
| 75～85 | HUD 和 EventSystem | 先有承载物和点击分发，控件才有地方放 |
| 86～90 | Board Area | 先预留右边 360、顶部 90、底部 64，留下棋盘矩形 |
| 92～100 | Header | 放坐标、镜头和重开，保存要在运行时改变的引用 |
| 102～108 | Controls | 底部放按键与图例，随父物体横向拉伸 |
| 110～124 | Operations 的上半部 | 放轮数、生命、点数和两条短条 |
| 125～132 | 目标、记录、提示和三个按钮 | 后面还要换文字，所以把引用交给 ui |
| 133～138 | 整个画布层级 | 设为 UI 层，交回 GUIManager，依次合上方法、类和命名空间 |

现在沿一条线验收。`ui.primary = Control(...)` 拿到按钮，与此同时 `out ui.primaryText` 拿到文字。Connect 让按键能找到 Confirm，Draw 决定这次显示“移动”还是“打开货箱”。看到这三个位置连起来，就可以保存两个 Editor 文件，回到 Unity 等编译。

> [!info]- HudBuilder.cs 第 73～138 行的语法和细节
> 按空行分段读。第一段创建 Canvas、缩放器、射线检测和事件系统，关闭默认导航避免回车重复提交。
> 
> 下一段保留顶栏 90、底栏 64、侧栏 360 的空间。随后设置顶栏、底栏、侧栏。
> 
> 两个 AP 色条与生命条分别赋给 GUIManager，主按钮和取消按钮保留文字引用。最后统一使用 UI 层并返回控制器。
> 
> 保存这两个 Editor 文件，等 Console 清空编译错误，再打开重建菜单。
>
> [[Codex output/Unity/27 画布与按钮 - Canvas and Buttons#创建画布和按钮/Canvas and Button|创建画布和按钮]] · [[Codex output/Unity/27 画布与按钮 - Canvas and Buttons#锚点、轴心和缩放/Anchors Pivots and Scaling|锚点、轴心和缩放]] · [[Codex output/Unity/27 画布与按钮 - Canvas and Buttons#点击回调与输入隔离/Button Callbacks and Pointer Blocking|点击回调与输入隔离]] · [[Codex output/Unity/28 编辑器自动化 - Editor Automation#程序集边界/Assembly Definitions|程序集边界]]

## 11. 生成、检查和运行/Generate Inspect and Run

**使用成品时双击场景即可。** 只有在复现建场景过程或调整文本时，才需要在工程副本中执行 Tools → Night Shift → Rebuild Warehouse。已有同名场景会弹出替换提示，先另存手改版本。保存脚本并等编译完成，菜单仍不出现时检查工具是否只在 Editor 中编译，优先读 Console 第一条红色错误。

执行后在 Project 检查 Assets/Scenes/NightShift.unity，回到第 2 节逐行核对引用。进入 Play 后看 1 轮、5 HP、2 AP。选中时按 F，人物应移到视口中央，再按 F 看全图。移动过程中连续点地图或尝试结束，确认 AP 只改变一次。开局完全不用移动就能选择结束。确认后轮数加一，HP 是否变化由保安到达的位置决定。

## 12. 实测路线和边界/Verified Walkthrough and Boundaries

先定一个容易找到的停点。走到第 8 轮的 (17,3)，停在库房入口外面。走完这段再读后半程。下表从“重新开始”的第一轮算起。

以新局开始。每轮先选青色人物，左键点下表落点再点“移动”。前 11 轮结束时点“结束回合”并确认。每次都等回到玩家阶段再操作。中间若多空过一轮，巡逻位置会不同，先重新开始再对照。

| 第几轮 | 在这一轮点的目标 | 确认移动后，先看这里 |
| --- | --- | --- |
| 1 | (3,3) | 经过 (3,2)，AP 用完 |
| 2 | (5,3) | y 保持 3，x 多 2 |
| 3 | (7,3) | 仍在同一排 |
| 4 | (9,3) | 继续走同一条通道 |
| 5 | (11,3) | 确认 y 仍是 3 |
| 6 | (13,3) | x 到 13，别点成旁边的墙 |
| 7 | (15,3) | 下一轮再走两格就到转角 |
| 8 | (17,3) | 到达第一个停点，下一步要改 y |

**转弯以前看看右栏。** 正常按表走，结束第 8 轮后应是第 9 轮，生命仍是 5。若你看见 0 AP，先看轮数，可能还没确认结束。若轮数比表格多了，保安位置也会有差别。自由探索没关系，想精确复现时从新局重来。

| 第几轮 | 目标 | 这次观察什么 |
| --- | --- | --- |
| 9 | (17,5) | 这次 x 保持 17，向左上走两格进入库房 |
| 10 | (17,7) | 结束以后给下一轮留出 2 点 |
| 11 | (18,8) | 先尝试点箱子，确认距离不够，点放弃。结束并确认，保安 03 从 (19,9) 到 (18,9)，余 1 点用于交互。生命变为 4 |
| 12 | (19,8) | 花 1 点移动。还在 Selected，直接点 (20,8) 的金色箱子，按“打开货箱”用掉最后 1 点。先停一下，别结束 |
| 13 | (19,9) | 上一轮结束并确认后，重新选人，走这一格，剩下 1 AP。检查目标仍然完成 |

**第 12 轮的停点。** 先用手遮住下面的截图。箱子变空以后，小人脚下究竟是 (19,8) 还是 (20,8)？把鼠标挪开再指向角色脚下。记下格子、生命、行动力和货物数，才对照 [开箱实测原图](<D:/projects/game mods/probably mods/M1-CrimeExpansion-Workbench/lab/NightScenes/验收/261212-NightShift/NS-Open.png>)。

![第 12 轮开箱后，生命 4，行动力 0，已取得货物 1 / 1](images/NS-Open.png)

截图顶栏显示横杠，是因为当时没有悬停在有效地格上。图里可以直接核对右栏三项，脚下的坐标要自己移动鼠标去看。你应当仍在 (19,8)。这里交互花了一点，人物没有走进箱格。现在结束第 12 轮，再按表完成最后一行。在第 13 轮仍能移动，才亲自验证了“开箱后继续探索”。最后点“重新开始”，找回 5 HP、2 AP 和尚未开启的货箱。

```mermaid
flowchart TD
    A["点货箱"] --> B{"选中了玩家？"}
    B -- 否 --> C["保持等待选人"]
    B -- 是 --> D{"未开箱、正交相邻且有 1 AP？"}
    D -- 否 --> E["说明原因，禁用按钮，不扣点"]
    D -- 是 --> F["点击打开货箱并复核"]
    F --> G["扣 1 AP，Opened 设为 true"]
    G --> H["切空箱图，播放声音，目标变 1 / 1"]
    H --> I["回到已选中，可继续探索或结束"]
    I --> J{"巡逻后 HP 大于 0？"}
    J -- 是 --> K["新一轮，保留 Opened"]
    J -- 否 --> L["Defeat 禁止继续操作"]
    K --> M["重新开始"]
    L --> M
    M --> N["新建一局，恢复 5 HP、2 AP、未开箱"]
```

**几个会暴露错误的小实验。** 在 (18,8) 点击箱子，距离过远。走到 (19,8) 后如果先结束本轮，下一轮拿满 2 AP 仍可开箱。继续点击已空的箱子不应再获货。走近保安时，只有保安自己移动到相邻格且仍有点数才会触发扣血。红色菱形标出下一格，路径预览点覆盖它时可以先把鼠标挪开。

## 先分清是哪一步没接上/Find the First Difference

| 你看见什么 | 先观察一件小事 | 对上以后再追 |
| --- | --- | --- |
| 选得中人，点空地却没有移动菜单 | 顶栏是不是 X --，或点到了保安占的格 | Inspect 是否给了 None |
| 按钮灰着 | 读右侧提示，分别记需要几点、还剩几点 | GUIManager.Describe 和 ActionManager.Inspect |
| 预览正确，点移动没反应 | 点时是否变色，Console 有无红色错误 | EventSystem、Connect、Confirm |
| 逻辑格变了，人还没跟上 | 等这一小段动画结束后再比较 | Advance、Travel、Step Seconds |
| 重开一次，再点出现两次响应 | 数一数按钮注册发生了几次 | Start 连一次，Restart 只建新局 |

例如你点箱子，按钮是灰的。先把人物位置和箱子位置写在纸上。若横纵差加起来是 2，去找 TooFar。如果是 1，再看 AP 和是否已开。用这一条信息就能把第一处怀疑从绘图移到规则或反过来。

## 13. 把验收交给可复现的测试/Run the Regression Tests

打开 Window → General → Test Runner → PlayMode，先打开 [测试程序集](<D:/projects/game mods/probably mods/M1-CrimeExpansion-Workbench/lab/NightScenes/NS_DEMO-AGENTS/Assets/Tests/PlayMode/NightShift.Tests.asmdef>) 查看它引用的组件。测试代码不放进正式玩家程序集。初次导入时出现过重复运行器引用，解决方法是保留 TestAssemblies 提供的测试依赖，移除重复手写的运行器引用。[[Codex output/Unity/30 游戏测试与构建 - Testing and Building Games#从业务规则到断言/From Rules to Assertions|从业务规则到断言]]

- [TurnTests.cs](<D:/projects/game mods/probably mods/M1-CrimeExpansion-Workbench/lab/NightScenes/NS_DEMO-AGENTS/Assets/Tests/PlayMode/TurnTests.cs>) 建立小棋盘，(1,1) 留空。用 NewGame 只改玩家位置和血量。先看 Assert 左边期待什么、右边实际读了什么。判断某个阶段是否允许某次点击时，除了 AP，还要检查位置、选择状态和下一巡逻格。
- [SceneTests.cs](<D:/projects/game mods/probably mods/M1-CrimeExpansion-Workbench/lab/NightScenes/NS_DEMO-AGENTS/Assets/Tests/PlayMode/SceneTests.cs>) 中的 ReachBoxAndKeepPlaying 打开正式关卡，从世界坐标换回屏幕再拾取，使用 EventSystem 的点击处理器触发按钮。Ready 等动画结束，最多等 8 秒。断言包括地面 384 格、保安 4 名、扣血、开箱、后续移动和重开。测试把一步动画临时缩短到 0.02 秒，正常 Play 的默认值仍是 0.16 秒。
- LethalGuardStopsTheOtherThreeAndRestartRecovers 在测试运行中的场景把玩家放到 (5,6)，初始 HP 改为 1，空过第一轮。第一个保安移动到 (5,5) 后交互，其他保安不得继续走。失败界面重开应恢复该测试配置的 1 HP。此修改不会写回正式场景。

项目上一次保存的 Play Mode 验收记录为 12 项通过，失败 0 项。这里验证了规则和按钮处理链，真实鼠标的按下、移出、释放与音量听感仍需亲自操作。测试中的离屏画面使用临时相机与渲染纹理，方便对照布局。[[Codex output/Unity/30 游戏测试与构建 - Testing and Building Games#运行、记录与复测/Run Record and Retest|运行、记录与复测]]

## 多写一个等号会怎样/Break and Restore One Rule

你已经看过“点数正好够用就能走”。现在用一次很小的改动，验证工程里到底有没有人替我们守着这句话。若没有单独的代码练习工程，直接用下面的纸面追踪完成练习。**另存场景仍然共用同一份 C# 文件。** 改脚本的实验要在独立代码副本内做，保留原工程作为对照。

1. 在 Test Runner 的 PlayMode 展开 NightShift.Tests 下的 TurnTests，找 `PathCostIncludesDetourAndNeverTraversesBlockedCells`，选中它再运行该项。先看当前版本有没有通过。若起点已经是红色，先停在首条错误，别急着改条件。
2. 在 VS Code 打开刚才的 TurnTests.cs，Ctrl+F 搜这个方法名。小棋盘从 (0,0) 出发。先选 (2,1)，至少需要三步，测试要求提交失败、仍有 2 点。接下来选 (2,0)，恰好两步，测试要求第一次提交成功。请在纸上分别写下 `3 > 2` 和 `2 > 2`。
3. 打开练习工程中的 `ActionManager.cs`，找到 [[Codex output/Crime Expansion 实战/01 创建一张棋盘地图 - Create a Board Map#给目标报出代价/Inspect|Inspect 的最后一个比较]]。原文是 `cost > ap`，现在**只给大于号右边加一个等号**，让它变成大于等于。先写下预测，Ctrl+S，切回 Unity 等编译结束，重新运行同一项。
4. 先读第一条失败断言，点进去核对究竟是哪一次提交。结果对上以后，把刚才加的等号拿掉，恢复原文，保存、等待编译、重跑原测试。最后跑一次完整回归。这样才知道是这个改动引起了差异。

> [!example]- 先自己算，再看我会从哪一行查
> 第一笔需要 3 点，手里有 2 点，无论有没有等号都太贵。第二笔正好需要手里的 2 点，原条件给出假，允许提交。改完给出真，判成 NoPoints，所以预期最先失败的是 (2,0) 之后那次要求 Commit 为真的断言。这次在临时副本中实际跑了一遍。原条件下 10 个规则用例通过。加上等号后，目标测试停在 `TurnTests.cs` 第 72 行，`Expected: True`，`But was: False`。去掉等号后再跑，10 个用例全部通过。这里直接调用规则测试，未启动 Unity 编辑器。

继续追原测试。紧挨着的下一次 Commit 应当失败，此刻正在执行，无法重复扣款。接下来连续三次 Advance 是真、真、假。你已经可以用一串测试结果，讲出一个人怎样走完两格，又为什么还需要问第三次。

### 怎么保留下次还能用的证据/Keep a Reproducible Record

把下面第一行当作示范。第二行留着，等自己跑过再写。看到失败时，先描述数据和发生时刻，暂时别猜是哪份脚本坏了。

| 起始条件 | 只改哪一处 | 预计 | 观察到 | 复测 |
| --- | --- | --- | --- | --- |
| 规则用例中有 2 AP，目标要走 2 格 | 比较式加一个等号 | 刚好够点时提交会失败 | Commit 返回 false，断言停在第 72 行 | 还原比较式后 10 个规则用例通过 |
| 我选的起点和目标 | ＿＿ | ＿＿ | ＿＿ | ＿＿ |

这次也用工程里的规则脚本、Warehouse.txt 和四条拐点记录走完了表中的路径。第 11 轮安保 03 交互后剩 4 HP，第 12 轮取得货物后剩 0 AP，第 13 轮移动后剩 1 AP，货物仍在。它能证明数据变化。按钮位置、鼠标命中、动画和声音请按前面的场景步骤另外检查。

## 14. 构建和学习复盘/Build and Reflect

参照 [[Codex output/Unity/31 从需求到可玩版本 - From Requirements to a Playable Build#分阶段实现与回归/Implementation and Regression|分阶段实现与回归]] 检查交付顺序。此前项目验收留有 [Play Mode 测试结果](<D:/projects/game mods/probably mods/M1-CrimeExpansion-Workbench/lab/NightScenes/验收/261212-NightShift/NightShift.xml>) 和 [笔记校验脚本](<D:/projects/game mods/probably mods/M1-CrimeExpansion-Workbench/lab/NightScenes/验收/261212-NightShift/Verify-Notes.ps1>)。前者保存运行断言，后者逐段比较讲义、代码和链接，不会启动游戏。

File → Build Settings。确保 Scenes In Build 第一项是 NightShift，平台 Windows，架构 x86_64。选择独立的输出目录构建。[本轮生成的 Windows 版本](<D:/projects/game mods/probably mods/M1-CrimeExpansion-Workbench/lab/NightScenes/NS_DEMO-AGENTS/Build/NightShift/NightShift.exe>) 需要同目录数据文件。开发时已做过构建和后台启动检查。这次课程改写沿用原验收记录。常规游玩请直接运行程序，或打开 Unity 场景按 Play。[[Codex output/Unity/30 游戏测试与构建 - Testing and Building Games#构建和启动检查/Build and Smoke Test|构建和启动检查]]

**用自己的话复述。** 左键点空地时，哪个类把屏幕位置换成格子？谁决定这格是否可走？为什么动画有十几帧也只扣两点？开箱后哪些数据跨轮保留，重新开始又清掉了哪些？

**独立变体。** 在场景副本中选 Night Shift，把 Starting HP 从 5 改成 2。预先写下第 11 轮结束后的生命值与开箱后的剩余 AP，再走第 12 节的路线。用自己的话记录预测、实际、第一处差异和复现步骤。掌握状态由你实际完成的部分决定。若能独立复现，再尝试给一条巡逻路线换起点并重新预测。

复习入口为[[Codex output/Crime Expansion 实战/01 创建一张棋盘地图 - Create a Board Map#9. 手算同一条巡逻路线/Trace the Same Patrol|第一课的巡逻手算]]。
