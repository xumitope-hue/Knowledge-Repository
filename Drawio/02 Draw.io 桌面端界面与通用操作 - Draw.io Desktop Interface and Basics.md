---
domain: Drawio
type: concept
status: done
tags: [制图建模, Drawio]
---

# Draw.io 桌面端界面与通用操作/Draw.io Desktop Interface and Basics

刚开始打开 Draw.io Desktop（英文界面）时，左右两边密密麻麻全是面板、图形和按钮，很容易不知道从哪里下手：图形找不到去哪开？连线总是歪歪扭扭怎么办？画好之后怎样放到 Obsidian 笔记里又能以后继续改？

这一篇把所有图种都会反复用到的**界面分区、图形库开关、连线与箭头设置、容器分组、排版对齐和导出格式**一次讲清。先把这套通用基本功练熟，后面学 8 种具体程序图时，你就能把精力完全放在“设计语义”而不是“找按钮”上。

## 启动与界面分区/Startup and Interface Layout

打开 Draw.io Desktop 后，启动弹窗会提供两个主要按钮：
- **新建图表（Create New Diagram）**：输入文件名、选择 `Blank Diagram`（空白画布）或模板，点击 `Create` 并选择保存位置。
- **打开已有图表（Open Existing Diagram）**：打开本地的 `.drawio`、`.drawio.svg` 或 `.drawio.png` 文件。

进入主界面后，窗口分为五个固定区域：

| 区域 | 英文原名与位置 | 主要用途 |
| --- | --- | --- |
| 菜单栏 | Menu Bar（顶部） | 文件新建/打开/保存/导出（`File`）、编辑（`Edit`）、视图显示开关（`View`）、排列对齐（`Arrange`）、附加项（`Extras`）。 |
| 工具栏 | Toolbar（菜单栏下方） | 缩放、撤销/重做、删除、图层前后移、快速改填充色/边框色、快速选连线样式与插入图形（`+`）。 |
| 左侧图形面板 | Shapes Panel（左侧） | 顶部有 `Search Shapes` 搜索框；下方按类别折叠展示各种图形库；最底部有 **`+ More Shapes...`** 按钮用来增删图形库。 |
| 中央画布与页签 | Canvas & Page Tabs（中间与底部） | 绘制区域。底部可点击 `+` 新增多个页面（`Page-1`、`Page-2`），适合把同一个系统的多张图放在一个文件里。 |
| 右侧格式面板 | Format Panel（右侧） | **最重要、使用频率最高**。没选中任何元素时控制画布属性（`Diagram`、`Style`）；选中图形或连线时自动切换为 `Style`（外观与箭头）、`Text`（文字）、`Arrange`（尺寸位置与对齐）。 |

> 如果不小心把左侧图形面板或右侧格式面板关掉了，可以在顶部菜单点击 **`视图 → 图形（View → Shapes）`** 或 **`视图 → 格式面板（View → Format Panel）`**（快捷键 `Ctrl + Shift + P`）重新打开。

## 开启与搜索图形库/Enabling and Searching Shape Libraries

画不同的程序图需要不同的专用图形（例如画流程图要 `Flowchart`，画类图和时序图要 `UML`，画 ER 图要 `Entity Relation`）。如果左侧面板里没看到对应分组，按下面步骤打开：

1. 点击左侧图形面板最底部的 **`+ More Shapes...`**。
2. 在弹出的 `Shapes` 窗口左侧选择 `Software` 或 `Standard` 分类，勾选本次需要的图形库：
   - **通用基础（General）**：矩形、圆角矩形、文本、椭圆等（默认已开启）。
   - **高级容器（Advanced）**：泳道（Horizontal/Vertical Pool & Swimlane）、分组容器。
   - **流程图（Flowchart）**：起止框、判断菱形、输入输出、数据库等。
   - **统一建模语言（UML）**：类框、接口、参与者火柴人、用例椭圆、生命线、激活条、状态框、`alt`/`loop` 框等。
   - **实体关系（Entity Relation）**：数据表实体框与主外键行模板。
3. 点击右下角的 **`Apply`** 生效，左侧面板就会立刻出现新勾选的分组。

**高频技巧**：懒得一层层翻找时，直接点左侧顶部的 **`Search Shapes`** 输入英文关键词按回车（例如搜 `actor`、`lifeline`、`table`、`diamond`、`swimlane`），Draw.io 会跨库把匹配的图形全部列出来。

## 添加图形与编辑文字/Adding Shapes and Editing Text

- **拖放添加**：从左侧面板按住某个图形拖到画布上松手即可。
- **快速插入**：双击画布空白处，会弹出迷你图形选择框，可直接点选常用形状或选 `Text` 添加纯文字。
- **编辑文字**：选中图形后**直接打字**，或**双击图形**进入编辑状态。
  - 在框内换行：按 `Shift + Enter`（或 `Enter`，取决于当前焦点模式；想结束编辑按 `Esc` 或点击画布空白处）。
  - 文字溢出边框时：选中图形，在右侧 `Format Panel → Text` 中勾选 **`Word Wrap`**（自动换行），文字就会自动折行适配边框宽度。
- **调整大小与等比缩放**：拖动图形四周的蓝色控制点改变宽高；按住 `Shift` 拖动角点可保持原始比例。

## 连线、连接点与箭头样式/Connectors, Connection Points, and Arrow Styles

程序设计图里，**连线的样式和箭头形状承载着核心语义**（比如实线 vs 虚线、实心箭头 vs 空心三角箭头）。Draw.io 里连线最顺手的三种画法：

1. **悬停连线（最推荐）**：把鼠标移到源图形边缘，看到边缘出现**绿色高亮圈或小叉点（连接点 Connection Points）**后，按住左键直接拖到目标图形边缘（出现蓝色外框高亮表示自动吸附到图形，出现绿色小圆点表示锁定到具体连接点），松手即完成连线。
2. **悬停蓝色箭头克隆连线**：选中或悬停一个图形时，图形上下左右会出现浅蓝色方向箭头。鼠标悬停在蓝色箭头上会预览“自动复制并连出一个新图形”，点击即可一气呵成。
3. **给连线加标签文字**：选中连线后**直接打字**（或双击连线中间），就能给连线加上文字标签（例如 `Yes`、`No`、`<<include>>`、`onClick()`）。标签可以直接用鼠标拖到线上更舒服的位置，避免压线。

### 在右侧 Format Panel 调整线型与箭头/Configuring Line Style and Arrowheads

选中任意一条连线，切换到右侧 **`Format Panel → Style`**，重点认识这四个下拉框（后面学类图、时序图、ER 图全靠它们）：

| 设置项 | 常见选项 | 典型用途 |
| --- | --- | --- |
| **折线方式（Waypoints）** | `Orthogonal`（直角正交折线）、`Straight`（直线）、`Curved`（曲线） | 流程图、类图、架构图首选 `Orthogonal`；用例图、时序图消息首选 `Straight`。 |
| **线型（Line Pattern）** | 实线（Solid）、虚线（Dashed）、点线（Dotted） | 实线表常规流程/关联/调用；虚线表依赖、接口实现、时序图返回消息、`<<include>>`。 |
| **起点端点（Line Start）** | `None`、`Open Diamond`（空心菱形）、`Diamond`（实心菱形）、ER 乌鸦脚端点 | 类图的聚合/组合、ER 图双向基数。 |
| **终点端点（Line End）** | `Classic`（实心经典箭头）、`Open Arrow`（开放折线箭头）、`Block`（实心三角）、`Open Block`（空心三角）、ER 乌鸦脚端点 | 流程图指向、时序图同步/异步消息、类图继承与实现、ER 图基数。 |

> **小技巧（跳线桥接 Line Jumps）**：当两条连线实在避不开交叉时，选中其中一条线，在 `Format Panel → Style` 下方的 `Line jumps` 下拉框里选择 `Arc`（小拱桥），交叉点会自动画出一个半圆跨过另一条线，读者一眼就能分清两条线没有相交连通。

## 容器、分组与排版对齐/Containers, Grouping, and Alignment

画图美观清晰的关键不是配色多花哨，而是**对齐、间距均匀、层次分明**。

### 1. 分组与容器的区别/Group vs. Container
- **组合（Group，`Ctrl + G`）**：选中多个元素后按 `Ctrl + G` 捆绑成一个整体一起移动；按 `Ctrl + Shift + U` 取消组合（Ungroup）。适合把图标和外部文字绑在一起。
- **容器（Container / Swimlane）**：例如泳道框、系统边界框、分层大框。把子图形拖进容器里时，容器边框会高亮提示“已放入内部”；此后拖动容器，里面的所有子图形都会自动跟着走，而且容器标题栏和内容区天然分离。

### 2. 对齐与均匀分布/Align and Distribute
同时框选多个需要排整齐的图形，在右侧 **`Format Panel → Arrange`** 中使用：
- **对齐（Align）**：左对齐（Left）、水平居中（Center）、右对齐（Right）、顶对齐（Top）、垂直居中（Middle）、底对齐（Bottom）。
- **均匀分布（Distribute）**：水平等距（Horizontal）、垂直等距（Vertical），一键消除忽宽忽窄的空隙。
- **统一尺寸**：选中多个图形后，在 `Arrange` 里直接输入相同的 `Width` 和 `Height`，所有同级方框瞬间齐整。

### 3. 画布辅助设置/Canvas Settings
点击画布空白处，在右侧 **`Format Panel → Diagram`** 中建议保持勾选：
- **`Grid`**（网格吸附，默认 `10 pt`）：拖动图形自动对齐网格；临时想微调时按住 `Alt` 拖动即可忽略网格。
- **`Guides`**（红色智能参考线）：拖动图形靠近其他图形边缘或中心时，自动出现辅助对齐红线。
- **`Page View`**（分页边界线）：如果打算导出 PDF 打印就开着；如果只在电脑和 Obsidian 里看，取消勾选可以让画布无限延展，少掉分页虚线干扰。

## 常用快捷键速查/Essential Shortcuts (Windows)

| 快捷键 | 功能 |
| --- | --- |
| `Ctrl + 滚轮` | 放大 / 缩小画布 |
| `空格 + 左键拖动` 或 `右键拖动` | 平移画布 |
| `Ctrl + D` | 原地快速复制选中图形（Duplicate） |
| `Ctrl + Z` / `Ctrl + Y` | 撤销 / 重做 |
| `Ctrl + G` / `Ctrl + Shift + U` | 组合（Group）/ 取消组合（Ungroup） |
| `Ctrl + Shift + F` / `Ctrl + Shift + B` | 置于顶层（To Front）/ 置于底层（To Back） |
| `Alt + 拖动` | 临时关闭网格吸附进行精细微调 |
| `Shift + 拖动` | 锁定水平或垂直方向移动，或等比缩放 |
| `Ctrl + S` | 保存当前文件 |

## 保存与导出：配合 Obsidian 的最佳实践/Saving and Exporting for Obsidian

Draw.io Desktop 支持多种保存和导出格式，做个人知识库（尤其是 Obsidian）时，强烈推荐认识这三种：

| 格式 | 操作路径 | 特点与适用场景 |
| --- | --- | --- |
| **`.drawio`** | `File → Save`（`Ctrl + S`） | 原生工程文件，双击直接用 Draw.io 桌面端打开；但 Obsidian 原生无法直接渲染预览。 |
| **`.drawio.svg`**（最推荐） | `File → Export as → SVG...` → 勾选 **`Include a copy of my diagram`** → 保存为 `名称.drawio.svg` | **一鱼两吃**：Obsidian 里用 `![[路径/名称.drawio.svg]]` 直接渲染清晰无锯齿矢量图；想修改时用 Draw.io 桌面端 `File → Open...` 直接打开，所有图形和连线完好无损。 |
| **`.drawio.png`** | `File → Export as → PNG...` → 建议设 `Zoom: 200%` 并勾选 **`Include a copy of my diagram`** | 适合发给微信/PPT/网页等不支持 SVG 的场合，同时保留二次编辑能力。 |

> **导出清晰度检查**：导出 SVG 或 PNG 时，建议勾选 **`Border Width`** 给四周留出 `10` 到 `20` 像素边距，并按需要选择浅色不透明背景（例如白色 `#FFFFFF`），防止 Obsidian 切换到深色主题（Dark Mode）时黑色线条和文字看不清。

## 动手练手示例/Hands-On Practice Example

打开下面这个最小练手文件，用 3 分钟亲手试一遍本节全部通用操作：
1. 在 Draw.io Desktop 中点击 `File → Open...` 打开 `02-drawio-basics-practice.drawio`。
2. 选中中间的绿色方框，在右侧 `Format Panel → Style` 里试着改一次填充色（Fill）和圆角（Rounded）。
3. 选中从 `Parse Input` 指向 `Render Result` 的连线，在 `Style` 里把 `Waypoints` 从 `Orthogonal` 切到 `Straight` 再切回 `Orthogonal`，并把文字标签拖动到线上方。
4. 框选容器里的三个主步骤框，在 `Format Panel → Arrange` 点一次垂直居中（Middle）和水平分布（Horizontal）。
5. 试着执行 `File → Export as → SVG...`，勾选 `Include a copy of my diagram`，导出自己的测试 `.drawio.svg`。

![[Drawio/examples/02-drawio-basics-practice.drawio.svg]]

- **可编辑 Draw.io 原文件**：`Drawio/examples/02-drawio-basics-practice.drawio`
- **可预览与编辑的 SVG 文件**：`Drawio/examples/02-drawio-basics-practice.drawio.svg`

## 新手常见误区/Common Pitfalls

1. **连线没有真正“吸附”到图形上**：
   只是把线头拖到图形附近松手，看上去连上了，但一移动图形，线却留在原地。**判断标准**：拖动线头靠近图形时，必须看到**蓝色外框高亮**或**绿色连接点圆圈**再松手；连好后轻轻挪一下图形，连线跟着走才算吸附成功。
2. **导出 SVG/PNG 时忘记勾选 `Include a copy of my diagram`**：
   漏勾这个选项导出来的只是普通静态图片，以后再也无法用 Draw.io 重新编辑里面的图形和文字。养成习惯：要么同时保留 `.drawio` 原文件，要么导出 `.drawio.svg` 时必勾此项。
3. **透明背景导致深色主题下看不见黑线黑字**：
   Obsidian 很多用户开着深色主题。如果导出透明背景的 SVG 且图里是纯黑线条，放进深色主题后连线会直接隐身。导出时显式设置白色或浅灰画布背景最稳妥。
4. **手动一像素一像素肉眼对齐**：
   不仅慢，放大看依然参差不齐。善用 `Grid` 网格吸附、`Guides` 红线以及 `Format Panel → Arrange` 的 `Align` 和 `Distribute`，几秒就能排得像印刷品一样整齐。
