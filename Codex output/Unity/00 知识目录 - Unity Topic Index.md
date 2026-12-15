# Unity 知识目录/Unity Topic Index

刚打开 Unity，哪一扇窗口都像能点。今天可以只找一件事做完，比如让一个空物体在运行时移动，再亲眼看一次停止之后它回到哪里。下面的操作以 Unity 2021.3 为准。

## 先给自己留一张练习场景/Prepare a Practice Scene

先保存手上的场景。要从空白练起，在个人练习用的 2D 项目里打开 `File > New Scene`，选空场景或基础 2D 场景，按 Ctrl+S，存到 `Assets` 下，叫 `FirstRoom`。如果刚建的场景没有相机，先在 `Scene` 窗口做物体实验。想看 `Game` 里的成像，再建 `GameObject > Camera`，将相机放在 `(0,0,-10)`，旋转归零，`Projection` 选 `Orthographic`。

1. 在 `Hierarchy` 空白处右键选 `Create Empty`，把新对象改名为 `Probe`。选中它，看右侧 `Inspector > Transform > Position`，把 X 填 `1`，按回车，保存。
2. 点上方三角形 `Play`，再次选 `Probe`，把 X 改为 `4`。先别退出，读一下输入框的数字。空对象尚未添加可见图像，`Game` 里看不到它也能完成这一步。
3. 再点 `Play` 停下，回到同一字段。看到 `1`，就能解释为什么刚才看着改成功了，重新运行却没有保留。

如果找不到字段，先看 [[Codex output/Unity/01 编辑器界面 - Editor Interface#编辑器面板/Editor Windows|常用面板]]。如果数值是对的却看不到物体，去 [[Codex output/Unity/11 精灵渲染器 - Sprite Renderer#核对绘制顺序/Checking Draw Order|检查图像]]。练习脚本可以先照着 [[Codex output/Unity/01 编辑器界面 - Editor Interface#第一次给物体挂脚本/Attach Your First Script|创建并挂载脚本]] 走一遍。编辑器菜单和测试脚本有各自的目录，按对应章节操作。

## 按眼前的问题找路/Start with a Symptom

- [ ] 选中物体，能说出改的是场景中的实例还是模板。先看 [[Codex output/Unity/03 游戏对象与组件 - GameObjects and Components#添加组件/Add Component|组件]]，再看 [[Codex output/Unity/09 预制件 - Prefabs#预制件与实例/Prefabs and Instances|同一模板的两个实例]]。
- [ ] 小人偏了半格。拿一格做 [[Codex output/Unity/13 网格布局与坐标 - Grid Layout and Coordinates#获取格心世界坐标/GetCellCenterWorld|格心换算]]，跟 [[Codex output/Unity/04 变换组件 - Transform#局部坐标与世界坐标/Local and World Space|世界位置]] 对照。
- [ ] 画上墙却还走得过去。先确认 [[Codex output/Unity/16 瓦片调色板与绘制 - Tile Palette and Painting#创建调色板并选择目标/Create a Palette and Select a Target|当前绘制目标]]，再用 [[Codex output/Unity/19 瓦片查询与遍历 - Tilemap Queries and Iteration#读取单格瓦片/GetTile|单格查询]] 区分“看得见”和“有数据”。
- [ ] 点一下动了很多次。按住鼠标，数一数 [[Codex output/Unity/21 输入与拖拽 - Input and Dragging#单帧按下和持续按住/Press and Hold|按下和按住]] 各发生几次，再检查 [[Codex output/Unity/27 画布与按钮 - Canvas and Buttons#点击回调与输入隔离/Button Callbacks and Pointer Blocking|按钮绑定]]。
- [ ] 站位已经改变，图像还没到。先看 [[Codex output/Unity/23 协程 - Coroutines#启动协程/StartCoroutine|暂停前后两条日志]]，再看 [[Codex output/Unity/24 逐帧移动 - Frame Movement#按固定时长插值/Timed Interpolation|插值的进度]]。
- [ ] 想把自己改过的一个条件交给别人复现。用 [[Codex output/Unity/31 从需求到可玩版本 - From Requirements to a Playable Build#写出可观察的规则/Acceptance Criteria|验收句]] 写清前提，用 [[Codex output/Unity/30 游戏测试与构建 - Testing and Building Games#从业务规则到断言/From Rules to Assertions|断言]] 留下判断依据。

走到哪里卡住就查哪一段。暂时用不上物理碰撞、拖拽、线条或即时界面时，可以直接跳过这几篇。

## 编辑器与场景基础/Editor and Scene Fundamentals

- [ ] 01　[[Codex output/Unity/01 编辑器界面 - Editor Interface|编辑器界面（Editor Interface）]]　选一次场景对象、一次项目资源，看右侧跟着谁改变。
- [ ] 02　[[Codex output/Unity/02 场景 - Scenes|场景（Scenes）]]　做两份场景，只在第二份改一个物体名。
- [ ] 03　[[Codex output/Unity/03 游戏对象与组件 - GameObjects and Components|游戏对象与组件（GameObjects and Components）]]　关掉一个组件，再关整个物体，找出不同的开关。
- [ ] 04　[[Codex output/Unity/04 变换组件 - Transform|变换组件（Transform）]]　父对象平移 2 个单位，预测孩子的两种坐标。
- [ ] 05　[[Codex output/Unity/05 运行模式 - Play Mode|运行模式（Play Mode）]]　在暂停和停止两个时刻记录同一个字段。

## 脚本与对象复用/Scripting and Object Reuse

- [ ] 06　[[Codex output/Unity/06 脚本生命周期 - MonoBehaviour Lifecycle|脚本生命周期（MonoBehaviour Lifecycle）]]　看同一个组件再次启用时少了哪两行日志。
- [ ] 07　[[Codex output/Unity/07 检查器序列化 - Inspector Serialization|检查器序列化（Inspector Serialization）]]　展开两条记录，保存再重开，核对各自指向谁。
- [ ] 08　[[Codex output/Unity/08 日志与控制台 - Logging and Console|日志与控制台（Logging and Console）]]　把合并的消息展开，在一条语句之前停下来。
- [ ] 09　[[Codex output/Unity/09 预制件 - Prefabs|预制件（Prefabs）]]　只让右边实例换颜色，再撤回这一项。
- [ ] 10　[[Codex output/Unity/10 实例化与销毁 - Instantiation and Destruction|实例化与销毁（Instantiation and Destruction）]]　从日志定位新生成的那一个副本。

## 二维显示与瓦片地图/2D Graphics and Tilemaps

- [ ] 11　[[Codex output/Unity/11 精灵渲染器 - Sprite Renderer|精灵渲染器（Sprite Renderer）]]　只调透明度，分清物体丢了还是图看不见了。
- [ ] 12　[[Codex output/Unity/12 二维绘制顺序 - Sorting in 2D|二维绘制顺序（Sorting in 2D）]]　只换一个排序值，让红色盖到蓝色前面。
- [ ] 13　[[Codex output/Unity/13 网格布局与坐标 - Grid Layout and Coordinates|网格布局与坐标（Grid Layout and Coordinates）]]　移动一点点，找到不同世界位置落入同一格的例子。
- [ ] 14　[[Codex output/Unity/14 瓦片地图 - Tilemap|瓦片地图（Tilemap）]]　同一位置画两层，分别关掉一层观察另一层。
- [ ] 15　[[Codex output/Unity/15 瓦片资源 - Tile Assets|瓦片资源（Tile Assets）]]　擦掉三块砖中间的一块，确认资源仍可复用。
- [ ] 16　[[Codex output/Unity/16 瓦片调色板与绘制 - Tile Palette and Painting|瓦片调色板与绘制（Tile Palette and Painting）]]　刷一格，立即反查这笔落到了哪层。
- [ ] 17　[[Codex output/Unity/17 瓦片地图渲染 - Tilemap Rendering|瓦片地图渲染（Tilemap Rendering）]]　关掉地图的渲染器，再用脚本读相同的格。
- [ ] 18　[[Codex output/Unity/18 瓦片地图碰撞 - Tilemap Collision|瓦片地图碰撞（Tilemap Collision）]]　观察方块落下，比较添加碰撞体前后的结果。
- [ ] 19　[[Codex output/Unity/19 瓦片查询与遍历 - Tilemap Queries and Iteration|瓦片查询与遍历（Tilemap Queries and Iteration）]]　先读一块确定有图的格，再读它的空邻居。
- [ ] 20　[[Codex output/Unity/20 瓦片修改与刷新 - Tilemap Editing and Refresh|瓦片修改与刷新（Tilemap Editing and Refresh）]]　在一次 Start 里看同一格先空、再有、再空。

## 输入、移动与运行时显示/Input, Movement, and Runtime Display

- [ ] 21　[[Codex output/Unity/21 输入与拖拽 - Input and Dragging|输入与拖拽（Input and Dragging）]]　分别短按、长按，核对按下次数和持续帧数。
- [ ] 22　[[Codex output/Unity/22 相机射线与平面拾取 - Camera Rays and Plane Picking|相机射线与平面拾取（Camera Rays and Plane Picking）]]　点屏幕中心，验证相机前的交点。
- [ ] 23　[[Codex output/Unity/23 协程 - Coroutines|协程（Coroutines）]]　把三句日志排好，再用帧编号检查。
- [ ] 24　[[Codex output/Unity/24 逐帧移动 - Frame Movement|逐帧移动（Frame Movement）]]　把速度加倍，比较抵达时间和终点。
- [ ] 25　[[Codex output/Unity/25 线条渲染 - Line Renderer|线条渲染（Line Renderer）]]　挪动中间一个点，让折线从另一边绕。
- [ ] 26　[[Codex output/Unity/26 即时界面 - IMGUI|即时界面（IMGUI）]]　把窗口缩窄，确认状态框是否仍在中央。

## 项目开发实践/Project Development

- [ ] 27　[[Codex output/Unity/27 画布与按钮 - Canvas and Buttons|画布与按钮（Canvas and Buttons）]]　自己接一次按钮，确认点击一次只加一。
- [ ] 28　[[Codex output/Unity/28 编辑器自动化 - Editor Automation|编辑器自动化（Editor Automation）]]　保持编辑状态，读出当前场景名字。
- [ ] 29　[[Codex output/Unity/29 短音效播放 - One-Shot Audio|短音效播放（One-Shot Audio）]]　让同一段短音效只在开头播放一次。
- [ ] 30　[[Codex output/Unity/30 游戏测试与构建 - Testing and Building Games|游戏测试与构建（Testing and Building Games）]]　故意写错一条预期，看懂失败信息，再恢复。
- [ ] 31　[[Codex output/Unity/31 从需求到可玩版本 - From Requirements to a Playable Build|从需求到可玩版本（From Requirements to a Playable Build）]]　把一句主观感受改成另一个人可以照做的检查。

## 按 API 和操作定位/Lookup by API and Operation

| 新出现的知识 | 主页面 | 判断依据 |
| --- | --- | --- |
| `GetComponent<T>`、`AddComponent<T>` | [[Codex output/Unity/03 游戏对象与组件 - GameObjects and Components#在脚本中查找和添加组件/GetComponent and AddComponent\|游戏对象与组件（GameObjects and Components）]] | 查找或改变对象的组件构成。 |
| `Transform.SetParent`、`localPosition` | [[Codex output/Unity/04 变换组件 - Transform\|变换组件（Transform）]] | 处理对象的父子关系和空间位置。 |
| `Awake`、`Start`、`OnEnable`、`Update` 等 | [[Codex output/Unity/06 脚本生命周期 - MonoBehaviour Lifecycle\|脚本生命周期（MonoBehaviour Lifecycle）]] | 问的是脚本实例在某阶段何时被 Unity 调用。 |
| `[SerializeField]`、可在检查器配置的引用 | [[Codex output/Unity/07 检查器序列化 - Inspector Serialization\|检查器序列化（Inspector Serialization）]] | 问的是怎么保存或绑定字段。 |
| `Debug.Log`、`Debug.LogWarning` | [[Codex output/Unity/08 日志与控制台 - Logging and Console\|日志与控制台（Logging and Console）]] | 排查运行中的输出。 |
| 创建模板、预制件覆盖项（Overrides） | [[Codex output/Unity/09 预制件 - Prefabs\|预制件（Prefabs）]] | 维护项目里的可复用模板。 |
| `Instantiate`、`Destroy` | [[Codex output/Unity/10 实例化与销毁 - Instantiation and Destruction\|实例化与销毁（Instantiation and Destruction）]] | 创建或移除运行时对象。 |
| 渲染层（Sorting Layer）、层内顺序（Order in Layer） | [[Codex output/Unity/12 二维绘制顺序 - Sorting in 2D\|二维绘制顺序（Sorting in 2D）]] | 比较不同渲染器谁先绘制。 |
| `WorldToCell`、`CellToWorld`、`GetCellCenterWorld` | [[Codex output/Unity/13 网格布局与坐标 - Grid Layout and Coordinates\|网格布局与坐标（Grid Layout and Coordinates）]] | 在世界空间和格坐标之间换算。 |
| `GetTile`、`HasTile`、`cellBounds`、`GetTilesBlock` | [[Codex output/Unity/19 瓦片查询与遍历 - Tilemap Queries and Iteration\|瓦片查询与遍历（Tilemap Queries and Iteration）]] | 获取格子、范围或瓦片内容。 |
| `SetTile`、`SetTilesBlock`、`RefreshTile` | [[Codex output/Unity/20 瓦片修改与刷新 - Tilemap Editing and Refresh\|瓦片修改与刷新（Tilemap Editing and Refresh）]] | 写入、替换或刷新地图。 |
| 画笔（Brush Tool）、活动瓦片地图（Active Tilemap） | [[Codex output/Unity/16 瓦片调色板与绘制 - Tile Palette and Painting\|瓦片调色板与绘制（Tile Palette and Painting）]] | 在编辑器里选目标层和绘制工具。 |
| 分块与逐瓦片模式（Chunk、Individual） | [[Codex output/Unity/17 瓦片地图渲染 - Tilemap Rendering\|瓦片地图渲染（Tilemap Rendering）]] | 调整瓦片地图渲染器自身的画法。 |
| 碰撞体类型（Collider Type）、瓦片地图碰撞体（Tilemap Collider 2D） | [[Codex output/Unity/15 瓦片资源 - Tile Assets\|瓦片资源（Tile Assets）]] · [[Codex output/Unity/18 瓦片地图碰撞 - Tilemap Collision\|瓦片地图碰撞（Tilemap Collision）]] | 资源设置形状类型，地图组件生成和合并形状。 |
| `[Min]` | [[Codex output/Unity/07 检查器序列化 - Inspector Serialization#设置数值下限/Min Attribute\|设置数值下限（Min Attribute）]] | 限制检查器中的数值输入。 |
| `[RequireComponent]` | [[Codex output/Unity/03 游戏对象与组件 - GameObjects and Components#自动添加所需组件/RequireComponent\|自动添加所需组件（RequireComponent）]] | 在添加脚本时补齐同一对象的依赖。 |
| `Input.GetMouseButtonDown`、`GetMouseButton`、`GetKeyDown` | [[Codex output/Unity/21 输入与拖拽 - Input and Dragging\|输入与拖拽（Input and Dragging）]] | 区分开始按下、持续按住和手势状态。 |
| `Camera.ScreenPointToRay`、`Plane.Raycast`、`Ray.GetPoint` | [[Codex output/Unity/22 相机射线与平面拾取 - Camera Rays and Plane Picking\|相机射线与平面拾取（Camera Rays and Plane Picking）]] | 求屏幕点在指定世界平面上的交点。 |
| `StartCoroutine`、`StopCoroutine`、逐帧等待 | [[Codex output/Unity/23 协程 - Coroutines\|协程（Coroutines）]] | 让 Unity 管理跨帧流程。 |
| `Vector3.MoveTowards`、`Time.deltaTime` 用于位移 | [[Codex output/Unity/24 逐帧移动 - Frame Movement\|逐帧移动（Frame Movement）]] | 按每帧经过的时间推进世界位置。 |
| `LineRenderer.positionCount`、`SetPosition`、`Texture Mode` | [[Codex output/Unity/25 线条渲染 - Line Renderer\|线条渲染（Line Renderer）]] | 把一组位置画成折线并配置样式。 |
| `OnGUI`、`GUI.Box` | [[Codex output/Unity/26 即时界面 - IMGUI\|即时界面（IMGUI）]] | 在界面事件中绘制状态和控件。 |
| Canvas、Button、Text、EventSystem、RectTransform | [[Codex output/Unity/27 画布与按钮 - Canvas and Buttons#创建画布和按钮/Canvas and Button\|创建画布和按钮]] | 画布与按钮。 |
| MenuItem、AssetDatabase、.asmdef | [[Codex output/Unity/28 编辑器自动化 - Editor Automation#菜单入口和场景保存/Menu Items and Scene Saving\|菜单入口和场景保存]] | 编辑器自动化。 |
| AudioSource.PlayOneShot、AudioListener | [[Codex output/Unity/29 短音效播放 - One-Shot Audio#连接音源与播放/AudioSource and PlayOneShot\|连接音源与播放]] | 短音效播放。 |
| Test Runner、UnityTest、Build Settings | [[Codex output/Unity/30 游戏测试与构建 - Testing and Building Games#从业务规则到断言/From Rules to Assertions\|从业务规则到断言]] | 游戏测试与构建。 |
| 验收条件、时序图、阶段检查和复盘 | [[Codex output/Unity/31 从需求到可玩版本 - From Requirements to a Playable Build#区分职责与时序/Responsibilities and Sequence\|区分职责与时序]] | 从一个可观察结果安排开发步骤。 |
| 断点、单步执行、查看变量 | [[Codex output/Unity/08 日志与控制台 - Logging and Console#在一行代码前停下来/Breakpoints in VS Code\|在一行代码前停下来]] | 在 VS Code 观察 Unity 当前实例。 |

## 预留主题/Planned Topics

这些专题各自有独立的使用需求。学到对应内容时，在相应位置建页，并把案例链接到具体条目。

| 已确定的主题 | 归到这里的内容 | 放在 |
| --- | --- | --- |
| 运行时场景管理（Runtime Scene Management） | `SceneManager.LoadScene`、场景叠加和异步加载 | 场景和脚本之后。 |
| 二维刚体与碰撞体（Rigidbody and Collider in 2D） | 刚体（Rigidbody2D）、碰撞体（Collider2D）、施力（Rigidbody2D.AddForce）及模拟设置 | 游戏对象和 2D 基础之后。 |
| 二维碰撞与触发事件（Collision and Trigger Events in 2D） | `OnCollisionEnter2D`、`OnTriggerEnter2D` 及触发所需组件 | 二维刚体与碰撞体之后。 |
| 二维物理查询（2D Physics Queries） | `Physics2D.Raycast`、`OverlapCircle`、层掩码（LayerMask） | 二维物理基础之后。 |
| 动画控制（Animation Control） | `Animator.SetBool`、动画控制器（Animator Controller）、状态过渡 | 脚本和精灵显示之后。 |
