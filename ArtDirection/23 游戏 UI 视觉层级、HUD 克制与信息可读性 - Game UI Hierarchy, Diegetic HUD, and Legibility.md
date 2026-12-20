---
domain: ArtDirection
type: concept
status: done
tags: [美术指导]
---

# 游戏 UI 视觉层级、HUD 克制与信息可读性/Game UI Hierarchy, Diegetic HUD, and Legibility

## 一、为什么“功能很全的游戏界面”，玩家打开却只想关掉/Why Feature-Rich UIs Exhaust Players

做独立游戏时，开发者的本能是把血量、行动力、负重、噪声值、警报等级、任务列表、小地图、快捷栏、时间日期全堆在屏幕上，生怕玩家漏看任何一条数据。

前 Epic Games 用户体验总监、认知心理学家 Celia Hodent 在经典著作《游戏大脑（The Gamer's Brain: How Neuroscience and UX Can Impact Video Game Design）》中给出了核心解释：**人类大脑是按“认知经济原则（Cognitive Economy）”进化的“懒惰器官”，工作记忆极其有限。任何不需要此刻就看的信息、混乱的排版、含义模糊的图标，都会变成消耗玩家心力的「认知噪音（Cognitive Noise）」。**

---

## 二、优秀游戏 UI 的四大底层原则/Four Core Principles of Game UI Design

### 1. 信息优先级分级（严格按“当下需不需要看”排座次）/Information Priority Hierarchy
把游戏里所有界面信息分成 3 档，绝不平起平坐：
- **第 1 档（常驻最高层级，一眼必看）**：直接决定生死和当前回合决策的数据——例如《RunAndSteal》里的 **当前剩余行动力（AP）、当前警报/隐蔽状态、快捷交互提示**。放在视觉最顺手处，字号与对比度最高。
- **第 2 档（按需弹出 / 情境显隐）**：背包格子、搜刮容器内容、交易界面、任务详情。平时收起来，只有玩家打开箱子或按快捷键时出现，保持主游戏画面极度清爽。
- **第 3 档（安静退居角落）**：版本号、设置图标、次要时间信息。低对比度、小字号，绝不抢戏。

### 2. 叙事性界面（Diegetic UI）与空间内嵌反馈/Diegetic UI and In-World Feedback
《死亡空间（Dead Space）》是游戏史最著名的 UX 教科书：它把血条直接做成主角宇航服脊柱上的发光管，把弹药数直接投影在枪口上方。
- **为什么极度省脑力**：玩家在紧张潜行或战斗时，**眼睛根本不需要离开屏幕中央的角色去扫角落 HUD**！
- **《RunAndSteal》的轻量落地**：
  - 警卫的警戒度直接显示在警卫头顶或视野扇区颜色上（白 → 黄 → 红）；
  - 角色的行动力消耗预估直接标在鼠标悬停的目标地砖旁边（例如移动预览路径上直接显示 `-2 AP`）；
  - 箱子是否还能搜直接靠开盖剪影和微光灯表现（参见 [[ArtDirection/14 道具、容器与可拾取物的功能造型设计 - Functional Prop, Container, and Loot Design|容器双态设计]]）。

### 3. 背包与搜刮界面的低摩擦设计/Low-Friction Inventory and Looting UX
搜刮撤离游戏里，玩家一半时间在看背包和战利品列表。想让玩家“翻箱倒柜很爽而不是像在填 Excel 表格”，记住 4 条：
1. **清晰的视觉分组**：按物品功能或价值底色微弱区分（例如普通消耗品浅灰框、工具零件工程橙角标、高价值赃物香槟金细边框），减少扫视成本；
2. **统一对齐的瑞士网格（Swiss Grid）**：图标居中、右下角统一放堆叠数字、价格/重量对齐同一列（呼应 [[ArtDirection/13 平面标识、字体排版与科幻界面美学 - Graphic Signage, Typography, and Sci-Fi UI|第 13 章网格排版]]）；
3. **高对比暗底板**：半透明深炭黑底板（如 `#12161E` 透明度 85%～92%）+ 1px 细冷灰描边，既能稳稳压住背后复杂的游戏场景，又不丢失科幻监控终端的冷峻质感；
4. **减少无意义二次确认**：快捷拾取、一键整理、悬停立刻显示核心属性（价值/占格/用途），把废话文本缩到最短。

### 4. 与世界观一致的界面“声音与材质”/World-Consistent UI Styling
- 既然你的世界观是 **NASA 朋克 + 磁带未来主义 + 阶级反差**，你的 UI 就不该用圆滚滚的可爱果冻按钮或中世纪羊皮纸框；
- 优先采用 **利落直角或极小切角（Chamfered Corners）、1px 精密细线、等宽数字字体（Monospace）、中性冷灰底板 + 唯一高饱和橙/绿/红状态色**——既省美术工作量，又瞬间拥有顶级独立科幻大作（如《信号》《公民沉睡者》《异形：隔离》）的工业高级感。

---

## 三、新手常见误区/Common Beginner Pitfalls

- **误区 1：在复杂动态游戏画面上直接飘纯白文字，不加暗底板或投影**
  - *后果*：角色一走到明亮地板或白墙旁边，UI 文字瞬间“隐身”。
  - *纠偏*：任何叠在场景上的文字和图标，必须配半透明暗色底框或清晰深色描边/投影，保证任何背景下都有足够明度对比。
- **误区 2：界面装饰边框画得太厚太花哨，抢走内容注意力**
  - *纠偏*：遵循 Dieter Rams“少即更好”——边框线条越克制（1px～2px），里面的物品图标和核心数字越清晰、整体越显贵。

---

## 参考理论来源/Theoretical References

- Celia Hodent，《The Gamer's Brain: How Neuroscience and UX Can Impact Video Game Design》（认知经济、认知负荷与游戏 UX 视觉层级）。
- Visceral Games（《Dead Space》）叙事性界面（Diegetic UI）设计案例分析。
- 关联前置知识：[[ArtDirection/13 平面标识、字体排版与科幻界面美学 - Graphic Signage, Typography, and Sci-Fi UI|平面标识、字体排版与科幻界面美学]]、[[ArtDirection/14 道具、容器与可拾取物的功能造型设计 - Functional Prop, Container, and Loot Design|道具、容器与可拾取物的功能造型设计]]。
