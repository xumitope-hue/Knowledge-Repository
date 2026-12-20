---
domain: Unity
type: index
status: done
tags: [Unity, 游戏引擎]
---

# Unity 知识目录/Unity Topic Index

每个目录项对应一个独立专题，按零基础自学顺序编排：先熟悉编辑器界面与场景基础，再掌握脚本生命周期与对象复用，接着进入 2D 显示与瓦片地图工作流，最后学习运行时输入、射线拾取、协程、移动、即时调试显示、数据资产复用与现代输入系统扩展包。本目录所有笔记均以 **Unity 2021.3** 为主要参考。

## 编辑器与场景基础/Editor and Scene Fundamentals

1. [[Unity/01 编辑器界面 - Editor Interface|编辑器界面（Editor Interface）]]
2. [[Unity/02 场景 - Scenes|场景（Scenes）]]
3. [[Unity/03 游戏对象与组件 - GameObjects and Components|游戏对象与组件（GameObjects and Components）]]
4. [[Unity/04 变换组件 - Transform|变换组件（Transform）]]
5. [[Unity/05 运行模式 - Play Mode|运行模式（Play Mode）]]

## 脚本与对象复用/Scripting and Object Reuse

6. [[Unity/06 脚本生命周期 - MonoBehaviour Lifecycle|脚本生命周期（MonoBehaviour Lifecycle）]]
7. [[Unity/07 检查器序列化 - Inspector Serialization|检查器序列化（Inspector Serialization）]]
8. [[Unity/08 日志与控制台 - Logging and Console|日志与控制台（Logging and Console）]]
9. [[Unity/09 预制件 - Prefabs|预制件（Prefabs）]]
10. [[Unity/10 实例化与销毁 - Instantiation and Destruction|实例化与销毁（Instantiation and Destruction）]]

## 二维显示与瓦片地图/2D Graphics and Tilemaps

11. [[Unity/11 精灵渲染器 - Sprite Renderer|精灵渲染器（Sprite Renderer）]]
12. [[Unity/12 二维绘制顺序 - Sorting in 2D|二维绘制顺序（Sorting in 2D）]]
13. [[Unity/13 网格布局与坐标 - Grid Layout and Coordinates|网格布局与坐标（Grid Layout and Coordinates）]]
14. [[Unity/14 瓦片地图 - Tilemap|瓦片地图（Tilemap）]]
15. [[Unity/15 瓦片资源 - Tile Assets|瓦片资源（Tile Assets）]]
16. [[Unity/16 瓦片调色板与绘制 - Tile Palette and Painting|瓦片调色板与绘制（Tile Palette and Painting）]]
17. [[Unity/17 瓦片地图渲染 - Tilemap Rendering|瓦片地图渲染（Tilemap Rendering）]]
18. [[Unity/18 瓦片地图碰撞 - Tilemap Collision|瓦片地图碰撞（Tilemap Collision）]]
19. [[Unity/19 瓦片查询与遍历 - Tilemap Queries and Iteration|瓦片查询与遍历（Tilemap Queries and Iteration）]]
20. [[Unity/20 瓦片修改与刷新 - Tilemap Editing and Refresh|瓦片修改与刷新（Tilemap Editing and Refresh）]]

## 输入、移动与运行时显示/Input, Movement, and Runtime Display

21. [[Unity/21 输入与拖拽 - Input and Dragging|输入与拖拽（Input and Dragging）]]
22. [[Unity/22 相机射线与平面拾取 - Camera Rays and Plane Picking|相机射线与平面拾取（Camera Rays and Plane Picking）]]
23. [[Unity/23 协程 - Coroutines|协程（Coroutines）]]
24. [[Unity/24 逐帧移动 - Frame Movement|逐帧移动（Frame Movement）]]
25. [[Unity/25 线条渲染 - Line Renderer|线条渲染（Line Renderer）]]
26. [[Unity/26 即时界面 - IMGUI|即时界面（IMGUI）]]

## 数据资产/Data Assets

27. [[Unity/27 脚本化对象 - ScriptableObject|脚本化对象（ScriptableObject）]]

## 事件与现代工作流/Events and Modern Workflows

28. [[Unity/28 新版输入系统 - Input System|新版输入系统（Input System）]]
29. [[Unity/29 Unity 事件 - UnityEvent|Unity 事件（UnityEvent）]]

## 界面、音频与工程交付/UI, Audio, and Delivery

30. [[Unity/30 画布与按钮 - Canvas and Buttons|画布与按钮（Canvas and Buttons）]]
31. [[Unity/31 编辑器自动化 - Editor Automation|编辑器自动化（Editor Automation）]]
32. [[Unity/32 短音效播放 - One-Shot Audio|短音效播放（One-Shot Audio）]]
33. [[Unity/33 游戏测试与构建 - Testing and Building Games|游戏测试与构建（Testing and Building Games）]]
34. [[Unity/34 从需求到可玩版本 - From Requirements to a Playable Build|从需求到可玩版本（From Requirements to a Playable Build）]]

## 按 API 和操作定位/Lookup by API and Operation

遇到具体的 Unity 类、方法、组件或编辑器操作时，可按以下对照表快速定位到对应主页面：

| 新出现的知识 | 主页面 | 判断依据 |
| --- | --- | --- |
| `GetComponent<T>`、`AddComponent<T>` | [[Unity/03 游戏对象与组件 - GameObjects and Components#在脚本中查找和添加组件/GetComponent and AddComponent\|游戏对象与组件（GameObjects and Components）]] | 查找或改变对象的组件构成。 |
| `[RequireComponent]` | [[Unity/03 游戏对象与组件 - GameObjects and Components#自动添加所需组件/RequireComponent\|自动添加所需组件（RequireComponent）]] | 在添加脚本时自动补齐同一对象的依赖组件。 |
| `Transform.SetParent`、`localPosition` | [[Unity/04 变换组件 - Transform\|变换组件（Transform）]] | 处理对象的父子关系和局部/世界空间位置。 |
| `Awake`、`Start`、`OnEnable`、`Update`、`FixedUpdate`、`OnDisable` 等 | [[Unity/06 脚本生命周期 - MonoBehaviour Lifecycle\|脚本生命周期（MonoBehaviour Lifecycle）]] | 问的是脚本实例在某阶段何时被 Unity 调用。 |
| `[SerializeField]`、可在检查器配置的引用 | [[Unity/07 检查器序列化 - Inspector Serialization\|检查器序列化（Inspector Serialization）]] | 问的是怎么在检查器中暴露、保存或绑定字段。 |
| `[Min]` | [[Unity/07 检查器序列化 - Inspector Serialization#设置数值下限/Min Attribute\|设置数值下限（Min Attribute）]] | 限制检查器中的数值输入下限。 |
| `Debug.Log`、`Debug.LogWarning` | [[Unity/08 日志与控制台 - Logging and Console\|日志与控制台（Logging and Console）]] | 排查运行中的日志输出与定位对象。 |
| 创建模板、预制件覆盖项（Overrides） | [[Unity/09 预制件 - Prefabs\|预制件（Prefabs）]] | 维护项目里的可复用对象模板。 |
| `Instantiate`、`Destroy` | [[Unity/10 实例化与销毁 - Instantiation and Destruction\|实例化与销毁（Instantiation and Destruction）]] | 运行时创建或移除游戏对象与组件。 |
| 渲染层（Sorting Layer）、层内顺序（Order in Layer） | [[Unity/12 二维绘制顺序 - Sorting in 2D\|二维绘制顺序（Sorting in 2D）]] | 比较不同 2D 渲染器谁画在前、谁画在后。 |
| `WorldToCell`、`CellToWorld`、`GetCellCenterWorld` | [[Unity/13 网格布局与坐标 - Grid Layout and Coordinates\|网格布局与坐标（Grid Layout and Coordinates）]] | 在世界空间坐标和整数格坐标之间换算。 |
| `Grid`、`Tilemap`、`layoutGrid`、`tileAnchor` | [[Unity/14 瓦片地图 - Tilemap\|瓦片地图（Tilemap）]] | 理解网格与地图层结构及整层属性配置。 |
| `Tile`、`TileBase`、碰撞体类型（Collider Type） | [[Unity/15 瓦片资源 - Tile Assets\|瓦片资源（Tile Assets）]] | 创建与配置可复用的瓦片资产及碰撞形状来源。 |
| 画笔（Brush Tool）、矩形填充、活动瓦片地图（Active Tilemap） | [[Unity/16 瓦片调色板与绘制 - Tile Palette and Painting\|瓦片调色板与绘制（Tile Palette and Painting）]] | 在编辑器里建调色板、选目标层和手绘地图。 |
| 分块与逐瓦片模式（Chunk、Individual）、分块裁剪边界 | [[Unity/17 瓦片地图渲染 - Tilemap Rendering\|瓦片地图渲染（Tilemap Rendering）]] | 调整瓦片地图渲染器的合批方式与交错遮挡。 |
| 瓦片地图碰撞体（Tilemap Collider 2D）、复合碰撞体（Composite Collider 2D） | [[Unity/18 瓦片地图碰撞 - Tilemap Collision\|瓦片地图碰撞（Tilemap Collision）]] | 为地图层生成与合并 2D 物理碰撞形状。 |
| `GetTile`、`HasTile`、`cellBounds`、`allPositionsWithin`、`GetTilesBlock` | [[Unity/19 瓦片查询与遍历 - Tilemap Queries and Iteration\|瓦片查询与遍历（Tilemap Queries and Iteration）]] | 读取单格瓦片、统计或遍历地图范围。 |
| `SetTile`、`SetTilesBlock`、`SetColor`、`TileFlags`、`CompressBounds`、`RefreshTile` | [[Unity/20 瓦片修改与刷新 - Tilemap Editing and Refresh\|瓦片修改与刷新（Tilemap Editing and Refresh）]] | 运行时写入、染色、清空、收紧边界或刷新地图。 |
| `Input.GetMouseButtonDown`、`GetMouseButton`、`GetMouseButtonUp`、`GetKeyDown` | [[Unity/21 输入与拖拽 - Input and Dragging\|输入与拖拽（Input and Dragging）]] | 区分单帧按下、持续按住、松手与拖拽状态管理。 |
| `Camera.ScreenPointToRay`、`Plane.Raycast`、`Ray.GetPoint` | [[Unity/22 相机射线与平面拾取 - Camera Rays and Plane Picking\|相机射线与平面拾取（Camera Rays and Plane Picking）]] | 将屏幕像素点投射到指定世界平面并求交点。 |
| `StartCoroutine`、`StopCoroutine`、`StopAllCoroutines`、`IEnumerator`、`WaitForSeconds` | [[Unity/23 协程 - Coroutines\|协程（Coroutines）]] | 让 Unity 管理跨帧等待与分步推进流程。 |
| `Vector3.MoveTowards`、`Time.deltaTime` 用于位移 | [[Unity/24 逐帧移动 - Frame Movement\|逐帧移动（Frame Movement）]] | 按每帧经过的时间匀速推进世界位置。 |
| `LineRenderer.positionCount`、`SetPosition`、`SetPositions`、`Texture Mode` | [[Unity/25 线条渲染 - Line Renderer\|线条渲染（Line Renderer）]] | 把一组坐标点画成折线或虚线并配置材质与排序。 |
| `OnGUI`、`GUI.Box`、`GUI.Label`、`GUI.Button`、`Rect` | [[Unity/26 即时界面 - IMGUI\|即时界面（IMGUI）]] | 在即时界面回调中绘制状态框与快速调试控件。 |
| `ScriptableObject`、`[CreateAssetMenu]`、`CreateInstance<T>`、`OnValidate`、`JsonUtility.FromJsonOverwrite`、事件频道（Event Channel） | [[Unity/27 脚本化对象 - ScriptableObject\|脚本化对象（ScriptableObject）]] | 创建与引用脱离场景对象的共享数据资产（`.asset`）、运行时克隆、编辑器校验与跨预制件解耦模式。 |
| `InputAction`、`InputActionAsset`、`PlayerInput`、`CallbackContext`、`ReadValueAsButton`、`Keyboard.current`、`Mouse.current`、`Pointer.current` | [[Unity/28 新版输入系统 - Input System\|新版输入系统（Input System）]] | 配置动作资产与多设备按键绑定、理解鼠标点击值与指针坐标分离、监听 `started`/`performed`/`canceled` 回调或切换动作表。 |
| `UnityEvent`、`UnityEvent<T>`、`AddListener`、`RemoveListener`、`RemoveAllListeners`、`Invoke` | [[Unity/29 Unity 事件 - UnityEvent\|Unity 事件（UnityEvent）]] | 在检查器可视化绑定动态/静态事件回调、用代码管理运行时监听与权衡 C# `event`。 |
| `Canvas`、`Button`、`EventSystem`、`GraphicRaycaster`、锚点与轴心 | [[Unity/30 画布与按钮 - Canvas and Buttons\|画布与按钮（Canvas and Buttons）]] | 搭建 UGUI 按钮界面、响应点击回调并防止 UI 与场景输入串扰。 |
| `[MenuItem]`、`Editor` 程序集、资源导入与自动生成 | [[Unity/31 编辑器自动化 - Editor Automation\|编辑器自动化（Editor Automation）]] | 编写编辑器菜单脚本、批量导入精灵/瓦片并隔离编辑器程序集边界。 |
| `AudioSource`、`AudioClip`、`AudioListener`、`PlayOneShot` | [[Unity/32 短音效播放 - One-Shot Audio\|短音效播放（One-Shot Audio）]] | 为点击、移动与交互事件播放不互相打断的短音效。 |
| Unity Test Runner、EditMode/PlayMode 测试与构建冒烟检查 | [[Unity/33 游戏测试与构建 - Testing and Building Games\|游戏测试与构建（Testing and Building Games）]] | 为核心规则写自动化断言、区分编辑器测试与独立构建验收。 |
| 验收标准（Acceptance Criteria）、职责划分与分阶段回归 | [[Unity/34 从需求到可玩版本 - From Requirements to a Playable Build\|从需求到可玩版本（From Requirements to a Playable Build）]] | 把“能跑”升级为可复现检查清单、小步迭代与结构化复盘。 |

## 预留主题/Planned Topics

这些专题各自有独立的使用需求。学到对应内容时，在相应位置建页，并把实战课链接到具体条目。

| 已确定的主题 | 归到这里的内容 | 放在 |
| --- | --- | --- |
| 运行时场景管理（Runtime Scene Management） | `SceneManager.LoadScene`、场景叠加和异步加载 | 场景和脚本之后。 |
| 二维刚体与碰撞体（Rigidbody and Collider in 2D） | 刚体（Rigidbody2D）、碰撞体（Collider2D）、施力（Rigidbody2D.AddForce）及模拟设置 | 游戏对象和 2D 基础之后。 |
| 二维碰撞与触发事件（Collision and Trigger Events in 2D） | `OnCollisionEnter2D`、`OnTriggerEnter2D` 及触发所需组件 | 二维刚体与碰撞体之后。 |
| 二维物理查询（2D Physics Queries） | `Physics2D.Raycast`、`OverlapCircle`、层掩码（LayerMask） | 二维物理基础之后。 |
| 动画控制（Animation Control） | `Animator.SetBool`、动画控制器（Animator Controller）、状态过渡 | 脚本和精灵显示之后。 |

## 杂谈/Miscellaneous

1. [[Unity/杂谈 01 瓦片数据资产成熟模板 - Tile Data ScriptableObject Templates|瓦片数据资产成熟模板（Tile Data ScriptableObject Templates）]]

## 跨领域联动/Cross-Domain Bridges

- **C# 语言底座与手把手棋盘实战**：[[CSharp/00 知识目录 - CSharp Topic Index|C# 知识目录]] · [[Crime Expansion 实战/00 实战目录 - Crime Expansion Lessons Index|Crime Expansion 实战目录]]
- **2D 俯视渲染风格、开源资产统一化与 HUD 可读性**：[[ArtDirection/12 俯视 2D 像素与风格化渲染选型指南 - Top-Down 2D, Pixel Art, and Rendering Style Guide|ArtDirection 12 俯视 2D 渲染选型]] · [[ArtDirection/23 游戏 UI 视觉层级、HUD 克制与信息可读性 - Game UI Hierarchy, Diegetic HUD, and Legibility|ArtDirection 23 游戏 UI 层级]] · [[ArtDirection/28 开源免费与低成本资产的统一化改造指南 - Unifying Free and Mixed Game Assets|ArtDirection 28 开源资产统一改造]]
- **软件测试、架构设计与 UML 建模**：[[SE/00 知识目录 - Software Engineering Topic Index|SE 软件工程目录]] · [[Drawio/00 知识目录 - Drawio Diagramming Topic Index|Draw.io 制图目录]]
- **返回全库总入口**：[[00 知识库总览 - Knowledge Library Home|知识库总览（Knowledge Library Home）]]

资料依据为 Unity 2021.3 官方手册与脚本 API 目录结构。
