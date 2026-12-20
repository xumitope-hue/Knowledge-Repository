---
domain: Unity
type: concept
status: done
tags: [Unity, 游戏引擎]
---

# 场景/Scenes

如果把一款游戏比作一部舞台剧，**场景（Scene）**就是其中的一幕戏：主菜单是一幕，第一关是一幕，结算画面又是另一幕。每一幕都有自己独立的舞台布置、灯光和演员。如果没有场景（Scene），所有菜单、关卡和弹窗都只能堆在同一个画面里，既难管理又占内存。

在 Unity 中，场景（Scene）是保存一组游戏内容的独立文件（扩展名为 `.unity`）。它记录了层级窗口（Hierarchy）里所有游戏对象（GameObject）的父子结构、挂载的组件（Component）和参数配置，并引用项目窗口（Project）中的图片、脚本等资源（Asset）。

**何时需要它**：每当你准备搭建新关卡、拆分主菜单与游戏界面，或者想单独建一个“实验场地”来测试某个新功能时，都应该新建一个场景（Scene）。

**适用版本与前置条件**：本文基于 Unity 2021.3，无需额外扩展包。阅读前建议先认识 [[Unity/01 编辑器界面 - Editor Interface|编辑器界面（Editor Interface）]] 中的项目窗口（Project）和层级窗口（Hierarchy）。

## 新建并保存场景/Create and Save a Scene

刚打开 Unity 时，默认会有一个示例场景（通常叫 `SampleScene`）。按以下步骤可以亲手创建并保存一个属于自己的新场景：

1. **打开新建窗口**：点击顶部菜单文件 → 新建场景（File → New Scene），弹出场景模板列表。
2. **选择模板**：2D 项目通常选择 `Basic (2D)`（基础 2D 模板，默认自带一个正交主摄像机 `Main Camera`）；3D 项目选择 `Basic (Built-in)`。点击创建（Create）。
   - 此时层级窗口（Hierarchy）顶部会显示 `Untitled`（未命名），表示这个新场景目前只在内存里，还没有保存到硬盘。
3. **首次保存并命名**：点击文件 → 另存为（File → Save As），在弹出的对话框里选择项目的 `Assets/Scenes/` 文件夹，将文件名设为 `PracticeScene` 并保存。
4. **后续快速保存**：以后每次修改场景后，可以用文件 → 保存（File → Save），或在 Windows 上直接按快捷键 `Ctrl+S`。

**场景模板（Scene Template）**的作用是为新场景提供现成的初始布置（例如默认灯光或 2D 摄像机），避免每次都从零搭建。

### 动手验证/Hands-On Verification

1. 在项目窗口（Project）中进入 `Assets/Scenes/`，确认出现了一个带有 Unity 立方体图标的 `PracticeScene.unity` 文件。
2. 在层级窗口（Hierarchy）空白处右键，选择创建空对象（Create Empty），把新对象改名为 `Marker`。注意看层级窗口（Hierarchy）中 `PracticeScene` 名字右侧会出现一个星号 `*`，代表“有未保存的改动”。
3. 按 `Ctrl+S` 保存，星号 `*` 消失。
4. 在项目窗口（Project）中双击原来的 `SampleScene` 切换过去，再双击 `PracticeScene` 切回来。

**预期结果**：重新打开 `PracticeScene` 时，刚才创建的 `Marker` 对象依然完好地留在层级窗口（Hierarchy）中。

## 场景文件与运行/Scene Assets and Play

保存后的 `.unity` 文件就是项目窗口（Project）中的**场景资源（Scene Asset）**。
- **编辑场景**：在项目窗口（Project）中双击某个 `.unity` 文件即可打开它，层级窗口（Hierarchy）和场景视图（Scene）会同步切换成该场景的内容。
- **测试运行**：打开目标场景后，点击工具栏的播放按钮（Play）进入 [[Unity/05 运行模式 - Play Mode|运行模式（Play Mode）]]，即可在游戏视图（Game）中测试当前场景的画面与脚本逻辑。

## 新手常见误区/Common Pitfalls

- **忘记保存场景就关闭编辑器或切换场景**：只要层级窗口（Hierarchy）里场景名后面还带着星号 `*`，说明改动尚未写入硬盘。养成随时按 `Ctrl+S` 的习惯。
- **以为修改一个场景会影响其他场景**：每个 `.unity` 场景文件都是互相独立的。你在 `PracticeScene` 里移动或删除的对象，不会改变 `SampleScene` 里的任何布置（除非你直接修改了项目窗口里的共享资源，如预制件）。
- **在 Windows 文件管理器里直接重命名或移动 `.unity` 文件**：Unity 依靠配套的 `.meta` 文件追踪资源引用。删除、重命名或移动场景文件时，务必在 Unity 的项目窗口（Project）内部操作，不要在系统文件夹里直接改。

资料依据为 Unity 2021.3 的场景（Scenes）与场景模板（Scene Templates）手册。
