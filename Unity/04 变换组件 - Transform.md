---
domain: Unity
type: concept
status: done
tags: [Unity, 游戏引擎]
---

# 变换组件/Transform

在游戏世界里，每个物体都必须回答三个基本问题：**它在哪（位置 Position）、它朝哪（旋转 Rotation）、它多大（缩放 Scale）**。在 Unity 中，专门负责记录这三个信息的零件就是**变换组件（Transform）**。

每一个游戏对象（GameObject）天生都带有一个变换组件（Transform），且无法被移除。除此之外，变换组件（Transform）还负责维护层级窗口（Hierarchy）中的**父子关系**：当你把一把剑拖到角色对象下面作为子对象时，角色往前走，剑就会自动跟着一起走，省去了你手动同步坐标的麻烦。

**何时需要它**：只要你想摆放物体、用代码让角色移动/转向/放大缩小，或者把多个物体绑在一起整体移动，都离不开变换组件（Transform）。

**适用版本与前置条件**：本文基于 Unity 2021.3，变换组件（Transform）为内置基础组件，无需额外包。在 2D 游戏中，通常只需要关注 X 轴（左右）和 Y 轴（上下），Z 轴一般保持 `0`。

## 局部坐标与世界坐标/Local and World Space

当一个对象没有父对象（处于层级窗口最顶层）时，它的位置是相对于整个游戏世界原点 `(0, 0, 0)` 来算的。一旦它成为另一个对象的子对象，就出现了两种视角：

- **世界坐标（World Space）**：以整个场景的绝对原点 `(0, 0, 0)` 为基准。就像地球上的经纬度，不管你在不在车里，经纬度都是绝对的。
- **局部坐标（Local Space）**：以**父对象**的位置、旋转和缩放为基准。就像你在火车车厢里的“第 2 排座位”，火车开动时你在车厢里的座位号没变，但你在地球上的经纬度变了。

| 属性 | 类型 | 表示什么 |
| --- | --- | --- |
| 世界位置（`transform.position`） | `Vector3` | 对象在世界坐标系中的绝对位置。 |
| 局部位置（`transform.localPosition`） | `Vector3` | 对象相对于父对象的位置（无父对象时与世界位置相同）。检查器（Inspector）中显示的 `Position` 实际上就是局部位置。 |
| 世界旋转（`transform.rotation`） / 局部旋转（`transform.localRotation`） | `Quaternion` | 相对世界坐标轴或相对父对象的旋转（代码常用欧拉角 `eulerAngles` / `localEulerAngles` 查看角度）。 |
| 局部缩放（`transform.localScale`） | `Vector3` | 以父对象为参照的缩放倍率，默认 `(1, 1, 1)`。 |

### 动手验证父子坐标换算/Hands-On Parent-Child Verification

1. 在层级窗口（Hierarchy）右键 → 创建空对象（Create Empty），改名为 `ParentObj`。在检查器（Inspector）里把它的 `Position` 设为 `(3, 0, 0)`，保持 `Rotation` 为 `(0, 0, 0)`、`Scale` 为 `(1, 1, 1)`。
2. 再创建一个空对象改名为 `ChildObj`，在层级窗口（Hierarchy）里把 `ChildObj` 拖到 `ParentObj` 名字上松手，使其成为子对象。
3. 选中 `ChildObj`，在检查器（Inspector）把它的 `Position`（即局部位置 `localPosition`）设为 `(2, 0, 0)`。
4. 此时 `ChildObj` 在世界坐标系中的实际位置是父对象 `3` + 局部偏移 `2` = **`(5, 0, 0)`**。
5. 选中 `ParentObj`，在场景视图（Scene）里把它向右拖动到 X = `10`：观察 `ChildObj` 的检查器，你会发现它的局部位置依然是 `(2, 0, 0)`，但它在世界里已经跟着移到了 `(12, 0, 0)`。

## 更换父对象/SetParent

在游戏运行过程中，有时需要动态建立或解除父子关系（例如角色捡起地面上的武器，把武器挂到角色手上；或者丢掉武器时解除父子关系）。这时调用变换组件上的 `SetParent` 方法：

- **调用对象**：要移动归属的子对象 `Transform`（例如 `weapon.transform.SetParent(...)`）。
- **参数 1（`Transform parent`）**：新的父对象变换组件；传入 `null` 表示解除父子关系，回到场景最顶层。
- **参数 2（`bool worldPositionStays`）**：可选参数，默认值为 `true`。
  - 传入 `true`（或省略）：**保持子对象在画面里的世界位置、旋转和缩放不变**，Unity 会自动反算出新的局部坐标。适合“原地把物体挂到新父节点下，不想让它突然瞬移”。
  - 传入 `false`：**保持子对象当前的局部坐标数值不变**，让它直接套用到新父对象的坐标系下，因此物体在世界中的位置会立刻跳到新父对象旁边。适合“把 UI 或预设好相对偏移的装备精准贴到挂点上”。
- **返回值**：无（`void`）。

```csharp
// 例 1：把 weapon 挂到 playerHand 下，并保持 weapon 原来的世界位置不动
weapon.transform.SetParent(playerHand, true);

// 例 2：把 weapon 挂到 playerHand 下，保留 weapon 原本的局部坐标（如 (0, 0, 0) 直接贴合手心）
weapon.transform.SetParent(playerHand, false);

// 例 3：解除父子关系，回到场景顶层
weapon.transform.SetParent(null);
```

## 新手常见误区/Common Pitfalls

- **试图直接给 `transform.position.x` 赋值**：初学者常写 `transform.position.x = 5f;`，这会直接导致 **C# 编译报错**。因为 `position` 是一个属性（Property），返回的是结构体 `Vector3` 的一份临时副本，改副本毫无意义。正确做法是先取出整个向量、修改分量再整体赋回去，或者直接赋一个新 `Vector3`：
  ```csharp
  Vector3 pos = transform.position;
  pos.x = 5f;
  transform.position = pos;
  ```
- **误把检查器（Inspector）里的 `Position` 当成世界坐标**：当对象有父对象时，检查器里显示的永远是**局部坐标（`localPosition`）**。如果发现检查器里写着 `(0, 0, 0)` 但物体不在世界原点，检查一下它是不是有父对象。
- **给父对象设置了不均匀缩放（Non-Uniform Scale），导致子对象变形**：如果把父对象的 `Scale` 设为 `(2, 1, 1)`，子对象旋转时会被拉扁变歪。通常建议用来做分组或挂点的父对象保持缩放为 `(1, 1, 1)`。

资料依据为 Unity 2021.3 的 Transform、localPosition 与 SetParent 脚本 API。
