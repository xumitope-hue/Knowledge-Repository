---
domain: Unity
type: concept
status: done
tags: [Unity, 游戏引擎]
---

# 瓦片地图碰撞/Tilemap Collision

画好漂亮的墙壁和地面后，如果你直接把带物理移动的角色放进场景，会发现角色直接穿墙而过、掉出地图。因为 **瓦片地图渲染器（Tilemap Renderer）只管“画出来”**，物理引擎并不知道哪些格子是硬邦邦的墙、哪些格子是可以踩的地面。

**瓦片地图碰撞体（Tilemap Collider 2D）** 就是把地图层里已经摆放好的瓦片，自动转换成 2D 物理碰撞形状的组件。它不需要你手动给每一块砖头都去放一个矩形碰撞体（Box Collider 2D）——只要在地图上刷了墙，碰撞体就会自动长出来；擦掉墙，碰撞体也会自动消失。

**什么时候用**：当你需要让墙壁阻挡角色移动、让平台地面托住跳跃的角色，或者让某些危险瓦片（如岩浆、尖刺）触发受伤检测时，就给对应的地图层添加瓦片地图碰撞体（Tilemap Collider 2D）。

**前提与环境**：本页以 **Unity 2021.3** 为参考，依赖 **2D 瓦片地图编辑器（2D Tilemap Editor）** 与 Unity 内置的 **2D 物理（Physics 2D）** 系统。为了清晰区分碰撞与装饰，建议把“需要碰撞的墙体/地面”和“不需要碰撞的背景地板”放在**不同的瓦片地图（Tilemap）子对象**上。

## 生成和合并碰撞形状/Generating and Composing Shapes

### 第一步：生成基础瓦片碰撞体/Step 1: Add Tilemap Collider 2D

1. 在层级窗口（Hierarchy）中选中需要阻挡角色的地图层对象（例如 `Walls` 或 `Ground`）。
2. 在检查器（Inspector）底部点击 **添加组件（Add Component）**，搜索并添加 **瓦片地图碰撞体（Tilemap Collider 2D）**。
3. 此时在场景视图（Scene）中，你可以看到每一块参与碰撞的瓦片周围都出现了一圈亮绿色的细线——这就是生成的 2D 碰撞轮廓。

### 第二步：用复合碰撞体合并相邻格子（强烈推荐）/Step 2: Merge Shapes with Composite Collider 2D

如果只挂一个 `Tilemap Collider 2D`，相邻的 10 块地板砖会被生成为 **10 个各自独立的绿色小方框**。这会带来两个麻烦：
- 性能开销更大（物理引擎要检测很多零碎的边）。
- **卡缝问题**：角色在平坦的地面上滑动时，偶尔会被相邻两块砖接缝处的微小棱角“绊住”突然停下。

解决方法是把相邻格子的碰撞轮廓合并成一整块光滑的大多边形：

1. 在同一个地图层对象的检查器（Inspector）中，继续点击 **添加组件（Add Component）**，添加 **复合碰撞体（Composite Collider 2D）**。
2. 注意看检查器：添加 `Composite Collider 2D` 时，Unity 会**自动顺带添加一个 2D 刚体（Rigidbody 2D）** 组件。
3. **立刻把刚体改成静态（非常关键）**：在刚自动出现的 **Rigidbody 2D** 组件中，把 **刚体类型（Body Type）** 从默认的 `Dynamic`（动态）改为 **`Static`（静态）**。
4. 回到 **Tilemap Collider 2D** 组件，勾选 **用于复合体（Used by Composite）**。
5. 观察场景视图（Scene）：原来每格之间密密麻麻的绿色分隔线瞬间消失，只剩下整片相连瓦片最外圈的一条完整绿色轮廓线，说明合并成功。

## 核对碰撞来源/Checking Collider Sources

当某一格瓦片“应该挡人却没挡住”或“不应该挡人却把人卡住了”时，按以下顺序核对：

1. **格子上真的有瓦片吗**：用瓦片调色板（Tile Palette）的 **选择工具（Select Tool）** 点该格，确认瓦片字段（Tile）不是 `None`。
2. **该瓦片资源的碰撞体类型（Collider Type）是什么**：在项目窗口（Project）选中对应的 [[Unity/15 瓦片资源 - Tile Assets|瓦片资源（Tile Assets）]]，查看 **碰撞体类型（Collider Type）**：
   - **无（None）**：彻底跳过该瓦片，不会生成任何碰撞形状。
   - **格子轮廓（Grid）**：按整个网格单元的方框/六边形边界生成碰撞形状，最适合规整的地面和墙壁。
   - **精灵轮廓（Sprite）**：按精灵图的像素轮廓（或自定义物理形状）生成碰撞形状，适合斜坡和不规则障碍。
3. **碰撞体组件本身是否勾选了触发器（Is Trigger）**：如果勾选了 `Is Trigger`（使用了复合碰撞体时看 `Composite Collider 2D` 上的 `Is Trigger`），物理引擎只会发送穿过事件，不会产生实体阻挡。

### 动手验证/Quick Verification

1. 在新建的 `Ground` 地图层上铺一排 5 格宽的地板，确保地板瓦片资源的碰撞体类型（Collider Type）为 `Grid`。
2. 按上文步骤为 `Ground` 添加 `Tilemap Collider 2D`、`Composite Collider 2D`，将自动附带的 `Rigidbody 2D` 改为 `Static`，并勾选 `Used by Composite`。
3. 在场景中创建一个测试方块（游戏对象 → 2D 对象 → 精灵 → 方形（GameObject → 2D Object → Sprites → Square）），放到地板正上方，给它添加 **Rigidbody 2D**（保持 `Dynamic`）和 **Box Collider 2D**。
4. 点击播放（Play）：如果地板稳稳不动且测试方块落到地板上停住，说明地图碰撞配置完全成功。

## 新手常见误区/Common Pitfalls

- **添加 `Composite Collider 2D` 后整张地图一运行就往下掉**：这是最经典的新手坑。添加 `Composite Collider 2D` 时，Unity 会自动附加一个 `Rigidbody 2D`，且其 **Body Type 默认是 `Dynamic`（受重力影响）**。进入运行模式（Play Mode）后整张地图会像石头一样直接坠落！务必第一时间把 `Rigidbody 2D` 的 `Body Type` 改为 **`Static`**。
- **勾选了 `Composite Collider 2D` 却发现每格之间还是绿线密布**：这是因为漏掉了最后一步——没有在 `Tilemap Collider 2D` 组件上勾选 **用于复合体（Used by Composite）**。
- **修改了瓦片资源的碰撞体类型（Collider Type），但场景里的绿线没立刻更新**：在编辑器里修改资源后，若未触发重新生成，可以取消再重新勾选一次 `Tilemap Collider 2D` 组件的启用复选框，或调用运行时刷新方法。
- **把背景和墙壁画在了同一张瓦片地图里，然后直接挂了碰撞体**：如果背景草地瓦片的 `Collider Type` 默认是 `Sprite` 而不是 `None`，整片草地都会变成实心墙把主角卡死。最佳实践是**把可行走背景和不可穿过障碍分成两张独立的 Tilemap**，只给障碍层挂碰撞体；同时把装饰瓦片的 `Collider Type` 设为 `None`。

资料依据为 Unity 2021.3 的 Tile Asset 和 Tilemap Collider 2D 手册。
