---
domain: Unity
type: concept
status: done
tags: [Unity, 游戏引擎]
---

# 编辑器界面/Editor Interface

刚打开 Unity 2021.3 时，满屏窗口和按钮很容易让人无从下手。其实可以把编辑器界面（Editor Interface）想象成拍电影时的片场工作台：有的区域放道具库，有的区域列出演员名单，有的区域用来摆机位，还有一块监视器用来看最终拍出来的画面。Unity 把“管理文件、摆放物体、修改参数、看画面、查报错”拆分到不同窗口，就是为了让你同时处理这些事而不会互相打架。

**何时需要它**：只要打开 Unity 项目做任何开发，第一步就是认识这些核心面板的分工，知道“想找东西去哪看、想改数值在哪改”。

**适用版本与前置条件**：本文基于 Unity 2021.3，使用默认内置布局，无需额外安装扩展包（Package）或资源。

## 编辑器面板/Editor Windows

在默认布局（Default Layout）下，界面由顶部的工具栏（Toolbar）和六个最常用的核心窗口组成：

| 面板 | 类比 | 查找或修改的内容 |
| --- | --- | --- |
| 项目窗口（Project） | 仓库 / 道具库 | 整个工程硬盘里的所有文件（资源，Asset），例如场景文件、图片、脚本、材质（Material）和预制件（Prefab）。 |
| 层级窗口（Hierarchy） | 场记单 / 演员表 | **当前已打开场景**中实际摆出来的游戏对象（GameObject）以及它们的父子层级关系。 |
| 检查器（Inspector） | 属性详情卡 | 当前在层级窗口（Hierarchy）或项目窗口（Project）里选中的对象、组件（Component）或资源的全部可调参数。 |
| 场景视图（Scene） | 片场搭景台 | 开发者专用的编辑画布，可以自由缩放、平移视角，直接拖动、旋转、缩放游戏对象。 |
| 游戏视图（Game） | 摄影机监视器 | 预览场景里摄像机（Camera）真正拍到的画面，也就是玩家运行游戏时会看到的画面。 |
| 控制台（Console） | 调试日志本 | 显示脚本输出的调试日志、警告（Warning）和报错（Error），排错时必看。 |

顶部还有一行**工具栏（Toolbar）**：
- 中间的三个按钮是**运行控制（Play Controls）**：播放（Play）、暂停（Pause）和单步（Step），用来启动和调试游戏。
- 右上角的**布局菜单（Layout）**可以切换或重置窗口排布（例如选 `Default` 恢复默认布局）。

### 动手认识各面板/Hands-On Tour of the Windows

你可以按下面步骤做一次 1 分钟的对照操作，直观感受几个窗口如何联动：

1. **查看场景对象**：在层级窗口（Hierarchy）中点击默认的 `Main Camera`（主摄像机）。
2. **观察检查器变化**：看右侧的检查器（Inspector），这里立刻列出了 `Main Camera` 身上的组件（例如 `Transform`、`Camera`、`Audio Listener`）以及它们的参数。
3. **对照场景与游戏视图**：在场景视图（Scene）里可以看到一个摄像机图标和它的视野框；切换到游戏视图（Game）标签页，看到的则是该摄像机拍出的纯色背景画面。
4. **查看项目文件**：在底部项目窗口（Project）点开 `Assets` 文件夹，选中里面的 `Scenes` 文件夹，可以看到当前场景文件（后缀为 `.unity`）。选中任意文件时，检查器（Inspector）也会切换为显示该资源的导入或配置参数。
5. **定位控制台**：点击项目窗口（Project）旁边的控制台（Console）标签页；如果没有看到它，可通过顶部菜单窗口 → 常规 → 控制台（Window → General → Console）重新打开。

**预期结果**：选中层级窗口（Hierarchy）里的对象时，检查器（Inspector）显示组件清单；选中项目窗口（Project）里的文件时，检查器（Inspector）显示资源属性。

## 查找场景与运行结果/Finding Scenes and Runtime Results

- 想新建、保存和切换不同关卡的场景文件，见 [[Unity/02 场景 - Scenes|场景（Scenes）]]。
- 想了解层级窗口（Hierarchy）里每一个对象和组件的关系，见 [[Unity/03 游戏对象与组件 - GameObjects and Components|游戏对象与组件（GameObjects and Components）]]。
- 想点击播放按钮测试游戏或逐帧观察画面，见 [[Unity/05 运行模式 - Play Mode|运行模式（Play Mode）]]。

## 新手常见误区/Common Pitfalls

- **不小心把某个窗口拖乱或关掉了，不知道怎么找回**：点击编辑器右上角的布局菜单（Layout）→ 选择默认（Default），所有窗口会立刻恢复出厂排布；也可以通过顶部菜单窗口（Window）重新打开单个面板。
- **混淆项目窗口（Project）与层级窗口（Hierarchy）**：项目窗口（Project）里的图片或预制件只是“存放在仓库里的素材”，不会自动出现在游戏画面里；必须把它们拖进层级窗口（Hierarchy）或场景视图（Scene），才成为当前场景中实际存在的对象。
- **把场景视图（Scene）当成游戏视图（Game）**：在场景视图（Scene）里用鼠标滚轮缩放视角，只是移动开发者自己的“上帝视角”，并不会改变玩家看到的画面；玩家看到的画面永远以游戏视图（Game）中摄像机（Camera）拍到的为准。

资料依据为 Unity 2021.3 的编辑器界面（Unity's interface）与常用窗口手册。
