# 编辑器界面/Editor Interface

## 打开以后，先认出自己选中了谁/Identify the Selected Object

在练习场景的 `Hierarchy` 空白处右键选 `Create Empty`。按 F2 命名为 `Probe`，点一下别处，再点回它。

先把眼睛从中间那块大画面移到右边。`Inspector` 顶部应该出现 Probe，能看到 Position、Rotation、Scale 三行。再点 `Project` 中的场景文件，右边的内容会换掉。

> [!tip]- 结果没对上时，先看这里
> 如果两次点选后右侧都还显示 Probe，看看 Inspector 右上角的小锁是不是锁上了。若面板关了，用 `Window > General > Inspector` 打开。停在你能用鼠标指出“正在看谁的属性”的地方。

Unity 2021.3 的编辑器界面（Editor Interface）把编排场景、查找资源、检查对象和运行验证分到不同窗口。

## 编辑器面板/Editor Windows

| 面板 | 查找或修改的内容 |
| --- | --- |
| 项目窗口（Project） | 项目资源，如场景文件、图片、材质（Material）和预制件（Prefab）。 |
| 层级窗口（Hierarchy） | 已打开场景里的游戏对象及其父子关系。 |
| 检查器（Inspector） | 当前所选对象、组件或资源的属性。 |
| 场景视图（Scene） | 摆放对象，编辑位置、旋转和缩放。 |
| 游戏视图（Game） | 预览摄像机（Camera）呈现的画面。 |
| 控制台（Console） | 查看日志、警告和错误。 |

有材质（Material）和场景对象时，可以分别在项目窗口（Project）和层级窗口（Hierarchy）选中它们。检查器（Inspector）会分别显示材质参数和对象上的组件清单。工具栏（Toolbar）提供运行控制（Play Controls），也可从这里的布局菜单（Layout）切换窗口安排。

## 查找场景与运行结果/Finding Scenes and Runtime Results

要创建、重开和保存场景，见 [[Codex output/Unity/02 场景 - Scenes|场景（Scenes）]]。要运行游戏或逐帧观察，见 [[Codex output/Unity/05 运行模式 - Play Mode|运行模式（Play Mode）]]。

## 第一次给物体挂脚本/Attach Your First Script

你想让场景里的一个对象在运行时写一行日志。先分清两扇窗口。Project 保存写好的脚本文件，Hierarchy 选出场景里这次要执行动作的对象。我们要把前者挂在后者上。

1. 在 Project 展开 Assets，进入练习文件夹。右键空白处选 `Create → C# Script`。第一次可以做 [[Codex output/Unity/06 脚本生命周期 - MonoBehaviour Lifecycle#最小验证示例/Lifecycle Verification Example|LifecycleProbe 示例]]，取名 `LifecycleProbe`，确认文件名为 `LifecycleProbe.cs`。扩展名通常由编辑器补好。
2. 双击脚本打开编辑器，Ctrl+A 选中模板，把那一页的一整段代码放进去。文件名和 `public class LifecycleProbe` 中类的名字保持一致。Ctrl+S 保存，回到 Unity 等编译完成。下面有红字就打开 `Window → General → Console`，双击第一条红色错误回到文件。
3. 在 Hierarchy 选要运行它的活动对象。把 Project 的脚本拖到这个对象的 Inspector 下方，或者用 `Add Component` 搜它的名字。两种操作选一次就够了。Inspector 新增了一个有启用勾的标题，说明你已经挂好了。
4. 如果看到 `None (Game Object)` 一类字段，先回示例看需要什么。引用场景里的东西通常从 Hierarchy 拖，音效、图片、模板等资产通常从 Project 拖。这个 LifecycleProbe 不需要拖任何额外资源。
5. 保存场景，按 Play。Console 出现 Awake、OnEnable、Start 后，试着关掉这个组件再打开，核对 [[Codex output/Unity/06 脚本生命周期 - MonoBehaviour Lifecycle#启用、停用与销毁/Enabling, Disabling, and Destruction|启用与停用时机]]。停下后确认练习结果。

> [!tip]- 脚本出现在 Project，却没法加到对象
> 先查 Console 编译错误。再核对类名和文件名大小写，是否继承了 MonoBehaviour，是否错放进只供编辑器编译的 Editor 文件夹。纯数据类、测试类和菜单工具有别的入口，不需要加到物体上。

建立第一张地图时，若找不到 Tilemap，打开 `Window → Package Manager` 查看当前工程的 2D Tilemap Editor。二维地图实验需要它以及一份可用的精灵素材。使用传统按钮的示例需要 Unity UI（uGUI），旧式鼠标示例依赖内置输入管理器。各例以 Unity 2021.3 为准。
