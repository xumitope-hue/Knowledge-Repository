---
domain: CrimeExpansion
type: index
status: done
tags: [Unity实战, 棋盘战棋]
---

# Crime Expansion 实战目录/Crime Expansion Lessons Index

本目录存放面向初学者的 **Unity + C# 战棋棋盘实战课程**，以 Unity **2021.3.45f2c1** 练习工程 `NS_DEMO-GPT` 为唯一源码蓝本，采用手把手、按函数精讲的方式带你从空场景搭出等距棋盘地图，再接通拖拽寻路预览与回合制移动。

> [!info] 练习工程本地路径说明/Local Project Path Note
> 课程正文中的源码路径统一以工程根目录 `NS_DEMO-GPT/` 相对表示（原开发机参考路径：`D:/projects/game mods/probably mods/M1-CrimeExpansion-Workbench/lab/NightScenes/NS_DEMO-GPT`）。若更换电脑或目录，只需将 `NS_DEMO-GPT/` 对应到你的本地工程目录即可，无需修改笔记链接。

## 课程列表/Lesson Sequence

1. [[Crime Expansion 实战/01 创建一张棋盘地图 - Create a Board Map|第 01 课：创建一张棋盘地图（Create a Board Map）]] — 搭建等距瓦片地图（Isometric Tilemap）、区分地面层与墙层、选定出生格，并用脚本判断某格能否站人以及把角色放到格心世界坐标。
2. [[Crime Expansion 实战/02 从拖拽路线到回合移动 - Drag a Route and Take a Turn|第 02 课：从拖拽路线到回合移动（Drag a Route and Take a Turn）]] — 串联 `GridPathfinder`、`Player`、`PathPreview` 与 `RoundManager` 四个脚本，实现右键拖拽寻路、虚线路径预览与回合制逐格移动。

## 按当前任务快速定位/Quick Lookup by Task

| 你现在想做什么 | 跳转位置 | 关联通用知识 |
| --- | --- | --- |
| 认识项目/层级/检查器窗口并铺出 `3×3` 等距地面 | [[Crime Expansion 实战/01 创建一张棋盘地图 - Create a Board Map#1. 认识资源和场景并刷第一格/1. Inspect Assets and Paint the First Cell\|01 刷出第一块地面]] | [[Unity/14 瓦片地图 - Tilemap\|瓦片地图]] · [[Unity/16 瓦片调色板与绘制 - Tile Palette and Painting\|瓦片调色板]] |
| 用脚本查格子是否可走并把角色放到格心 | [[Crime Expansion 实战/01 创建一张棋盘地图 - Create a Board Map#3. 检查一格能否站人/Check Whether a Cell Is Walkable\|01 查格与落点]] | [[Unity/13 网格布局与坐标 - Grid Layout and Coordinates\|网格坐标]] · [[Unity/19 瓦片查询与遍历 - Tilemap Queries and Iteration\|瓦片查询]] |
| 看懂广度优先搜索如何算出棋盘最短路线 | [[Crime Expansion 实战/02 从拖拽路线到回合移动 - Drag a Route and Take a Turn#1. 先读一格，再写最短路/Check a Cell, Then Find a Path\|02 最短路实现]] | [[CSharp/17 广度优先搜索 - Breadth-First Search\|广度优先搜索]] · [[CSharp/14 队列 - Queue\|队列]] |
| 用协程让角色按路径逐格平滑移动 | [[Crime Expansion 实战/02 从拖拽路线到回合移动 - Drag a Route and Take a Turn#2. 先让角色站对格，再让它走/Place and Move the Player\|02 角色逐格移动]] | [[Unity/23 协程 - Coroutines\|协程]] · [[Unity/24 逐帧移动 - Frame Movement\|逐帧移动]] |
| 用线条渲染器把规划好的路径画成折线预览 | [[Crime Expansion 实战/02 从拖拽路线到回合移动 - Drag a Route and Take a Turn#3. 先画已知折线，再接颜色/Draw a Known Path\|02 路径预览]] | [[Unity/25 线条渲染 - Line Renderer\|线条渲染]] |
| 接通右键拖拽输入、回合切换与场景引用验收 | [[Crime Expansion 实战/02 从拖拽路线到回合移动 - Drag a Route and Take a Turn#4. 接上开局、右键和回合/Connect Startup, Right-Click Input, and Turns\|02 输入与回合控制]] | [[Unity/21 输入与拖拽 - Input and Dragging\|输入与拖拽]] · [[Unity/22 相机射线与平面拾取 - Camera Rays and Plane Picking\|射线拾取]] |

## 留给下一次打开笔记的复盘模板/Self-Check Note Template

每次做完一小节实验后，可用下面几个问题检验是否真正掌握：

- 我刚学完的概念（中文 / English）：`________`
- 如果用大白话讲给朋友听，它解决什么问题：`________`
- 我在 Unity 哪个场景、面板或 `.cs` 脚本里看到它：`________`
- 我试着只改动了一处 `________`，预计现象是 `________`，实际看到的是 `________`
- 关掉笔记重做一遍，哪一步还需要回头查：`________`

## 配套通用知识库/Companion Reference Domains

- 查 C# 语法、集合与算法：[[CSharp/00 知识目录 - CSharp Topic Index|C# 知识目录（C# Topic Index）]]
- 查 Unity 界面、组件与 2D 瓦片地图：[[Unity/00 知识目录 - Unity Topic Index|Unity 知识目录（Unity Topic Index）]]
- 查类图与时序图画法（梳理脚本职责）：[[Drawio/00 知识目录 - Drawio Diagramming Topic Index|Draw.io 制图目录（Drawio Diagramming Topic Index）]]
- 返回全库总入口：[[00 知识库总览 - Knowledge Library Home|知识库总览（Knowledge Library Home）]]
