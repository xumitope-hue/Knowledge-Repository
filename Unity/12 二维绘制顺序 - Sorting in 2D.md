---
domain: Unity
type: concept
status: done
tags: [Unity, 游戏引擎]
---

# 二维绘制顺序/Sorting in 2D

在 3D 游戏里，两个物体谁离摄像机更近，谁就自然挡住另一个。但在 2D 游戏中，背景、地板、树木、主角和头顶特效通常都平铺在同一个平面（`Z = 0`）上——如果不管绘制顺序，Unity 就不知道该先画地板还是先画主角，结果可能出现“地板盖住了主角”或者“两个图片重叠处疯狂闪烁”的画面错误。

**二维绘制顺序（Sorting in 2D）**就是一套专门给 2D 画面排“前后次序”的规则：就像贴贴纸或画水彩画，先画的在最底层，后画的会盖在先画的上面。你可以在精灵渲染器（Sprite Renderer）和瓦片地图渲染器（Tilemap Renderer，负责绘制格子地图的组件）的检查器（Inspector）中，通过**渲染层（Sorting Layer）**和**层内顺序（Order in Layer）**精确控制谁在前、谁在后。

**何时需要它**：只要 2D 场景里存在两张以上的图片或地图层重叠（例如背景 + 地面 + 角色 + 前景特效），就需要规划二维绘制顺序（Sorting in 2D）。

**适用版本与前置条件**：本文基于 Unity 2021.3，无需额外扩展包。阅读前建议先熟悉 [[Unity/11 精灵渲染器 - Sprite Renderer|精灵渲染器（Sprite Renderer）]]。

## 先比较层，再比较层内顺序/Sorting Layers and Order

Unity 决定两个 2D 渲染器谁画在前面，严格遵循**“先比大层，再比层内数字”**的两级规则：

1. **第一优先级：渲染层（Sorting Layer）**
   - 用来按大类把画面分层，例如：`Background`（背景）→ `Ground`（地面）→ `Characters`（角色）→ `Effects`（特效）。
   - 在项目的渲染层列表中，**排在越下面的层，越晚绘制，也就越靠前（盖住排在上面的层）**。
2. **第二优先级：层内顺序（Order in Layer）**
   - **只有当两个对象处于同一个渲染层（Sorting Layer）时**，才会比较它们的层内顺序（Order in Layer，一个整数，可正可负，默认 `0`）。
   - **数字越大，越晚绘制，也就越靠前**（例如 `Order in Layer = 5` 会盖住 `Order in Layer = 1`，而 `-1` 会被 `0` 盖住）。

### 手把手配置并验证遮挡关系/Step-by-Step Setup and Verification

1. **添加自定义渲染层（Sorting Layer）**：
   - 在场景里创建两个重叠的 2D 方形对象，分别命名为 `Floor`（颜色设为灰色，适当放大）和 `Player`（颜色设为蓝色，摆在 `Floor` 正中间）。
   - 选中 `Player`，在检查器（Inspector）展开精灵渲染器（Sprite Renderer）的 **Additional Settings（附加设置）**，点击 `Sorting Layer` 下拉框 → 选择 **Add Sorting Layer...**。
   - 在打开的标签与层（Tags and Layers）面板里，展开 `Sorting Layers`，点击右下角的 `+` 号依次添加 `Ground` 和 `Characters`（确认 `Characters` 排在 `Ground` 下方）。
2. **验证“跨层比较”**：
   - 把 `Floor` 的 `Sorting Layer` 设为 `Ground`，把 `Player` 的 `Sorting Layer` 设为 `Characters`。
   - **预期画面**：蓝色 `Player` 稳稳显示在灰色 `Floor` 上方。即使你故意把 `Floor` 的 `Order in Layer` 改成 `999`，只要 `Player` 在更靠后的 `Characters` 层，`Player` 依然盖住 `Floor`。
3. **验证“同层比较”**：
   - 再复制一个蓝色对象改名为 `Hat`（颜色设为红色），同样放在 `Characters` 层，并与 `Player` 重叠。
   - 把 `Player` 的 `Order in Layer` 设为 `0`，把 `Hat` 的 `Order in Layer` 设为 `1`。
   - **预期画面**：红色 `Hat` 盖住蓝色 `Player`；把 `Hat` 改成 `-1`，红色 `Hat` 立刻躲到蓝色 `Player` 后面。

## 逐格瓦片与其他精灵/Interleaving Tiles and Sprites

有些俯视角或等距视角游戏（例如 RPG 里的树林或墙壁），需要角色“走到树前面时挡住树，绕到树后面时被树挡住”，也就是让地图中不同格子的瓦片与角色按 Y 轴高低动态交错绘制。这种进阶需求需要在 [[Unity/17 瓦片地图渲染 - Tilemap Rendering|瓦片地图渲染（Tilemap Rendering）]] 中查看分块模式（Chunk）与逐瓦片模式（Individual）的区别与配置。

## 新手常见误区/Common Pitfalls

- **疯狂调大 `Order in Layer` 却毫无反应**：最常见的原因是两个对象根本不在同一个 `Sorting Layer`！记住规则：**`Sorting Layer` 永远优先于 `Order in Layer`**。排在后面的层就算 `Order in Layer = -100`，也会盖住排在前面层里 `Order in Layer = 100` 的物体。
- **两个重叠精灵的 `Sorting Layer` 和 `Order in Layer` 完全相同**：当两者优先级打成平手时，谁盖住谁是不确定的，移动镜头时甚至可能出现画面闪烁。只要两张图会重叠，就应明确区分它们的层或层内顺序。
- **在 2D 中试图靠改 `Transform.position.z` 来控制前后遮挡**：一旦设置了不同的 `Sorting Layer` 或 `Order in Layer`，Z 轴深度通常不会覆盖二维排序规则；反而把 Z 轴乱改一通容易把图片移到摄像机后面导致消失。2D 遮挡统一用 `Sorting Layer` + `Order in Layer` 管理。

资料依据为 Unity 2021.3 的 2D Sorting、Sprite Renderer 与 Tilemap Renderer 手册。
