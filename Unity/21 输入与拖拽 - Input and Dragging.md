---
domain: Unity
type: concept
status: done
tags: [Unity, 游戏引擎]
---

# 输入与拖拽/Input and Dragging

做游戏时，玩家通过鼠标点击、按住拖动或敲击键盘来下达指令。如果程序分不清“这一帧刚刚按下”和“一直按着没松手”，就会出现各种怪现象：比如按一下确认键却连续触发了 30 次行动，或者想按住右键拖拽规划路径，结果刚一按下就立刻结束了。

**输入与拖拽（Input and Dragging）** 讲的就是如何利用 Unity 内置的 **输入管理器（Input Manager）** 读取键盘和鼠标状态，并在每一帧里清晰地区分三个时刻：**刚按下（开始）**、**持续按住（进行中）** 和 **刚松开（结束）**，进而搭出干净可靠的拖拽交互状态机。

**什么时候用**：凡是需要响应鼠标点击、键盘确认、按住鼠标拖拽画线/框选/移动物体的 2D 或 3D 游戏逻辑，都会用到这些输入查询与拖拽状态管理方法。

**前提与环境**：本页基于 **Unity 2021.3** 的内置 **输入管理器（Input Manager）**（`UnityEngine.Input` 类，无需额外安装包）。如果你的项目安装并切换到了 [[Unity/28 新版输入系统 - Input System|新版输入系统（Input System）]]，请先在 **编辑 → 项目设置 → 播放器 → 其他设置 → 活动输入处理（Edit → Project Settings → Player → Other Settings → Active Input Handling）** 确认设置为 `Input Manager (Old)` 或 `Both`；若希望直接学习新版动作与多设备输入工作流，请直接阅读 [[Unity/28 新版输入系统 - Input System|新版输入系统（Input System）]]。

## 单帧按下和持续按住/Press and Hold

`Input` 类把按键和鼠标的整个按下过程拆成了三种精确查询，返回值都是布尔值（`bool`）：

| 要识别的信号 | 方法调用 | 触发时机与次数 |
| --- | --- | --- |
| 鼠标某键**本帧刚按下** | `Input.GetMouseButtonDown(int button)` | 仅在按下的**那一帧**返回 `true`，下一帧即使没松手也会变回 `false`。 |
| 鼠标某键**当前按住** | `Input.GetMouseButton(int button)` | 从按下的那一帧起，只要还没松手，**每一帧**都返回 `true`。 |
| 鼠标某键**本帧刚松开** | `Input.GetMouseButtonUp(int button)` | 仅在松开的**那一帧**返回 `true`。 |
| 键盘某键**本帧刚按下** | `Input.GetKeyDown(KeyCode key)` | 仅在按下的那一帧返回 `true`。如主键盘回车 `KeyCode.Return`、小键盘回车 `KeyCode.KeypadEnter`。 |
| 键盘某键**当前按住** | `Input.GetKey(KeyCode key)` | 按住期间每帧返回 `true`。 |
| 键盘某键**本帧刚松开** | `Input.GetKeyUp(KeyCode key)` | 仅在松开的那一帧返回 `true`。 |

**鼠标按键编号说明**：`0` 代表左键、`1` 代表右键、`2` 代表中键（滚轮按下）。

- 例如，查询右键本帧刚按下：`Input.GetMouseButtonDown(1)`；查询右键当前按住：`Input.GetMouseButton(1)`。
- 键盘回车键有两个键码：主键盘回车是 `KeyCode.Return`，右侧数字小键盘的回车是 `KeyCode.KeypadEnter`。如果希望两个回车都能触发确认，通常用逻辑或合并判断：`Input.GetKeyDown(KeyCode.Return) || Input.GetKeyDown(KeyCode.KeypadEnter)`。

### 放在哪里检测与帧序细节/Where to Poll and Frame Ordering

务必把所有输入查询放在 [[Unity/06 脚本生命周期 - MonoBehaviour Lifecycle#更新时机/Frame and Fixed Updates|帧更新（Update）]] 中。

假设玩家连续按住鼠标右键三帧：

- **第 1 帧**：`GetMouseButtonDown(1)` 为 `true`，`GetMouseButton(1)` 也为 `true`。
- **第 2 帧**：`GetMouseButtonDown(1)` 为 `false`，`GetMouseButton(1)` 为 `true`。
- **第 3 帧**：`GetMouseButtonDown(1)` 为 `false`，`GetMouseButton(1)` 为 `true`。
- **第 4 帧（松手）**：`GetMouseButtonUp(1)` 为 `true`，另外两个为 `false`。

注意第 1 帧的细节：**刚按下的那一帧，`Down` 和持续按住同时为 `true`**。如果它们属于同一个拖拽手势，建议先处理 `GetMouseButtonDown`（初始化拖拽并 `return` 结束本帧输入处理），从下一帧再进入 `GetMouseButton` 的持续更新分支，避免首帧重复执行两次逻辑。

## 拖拽状态/Drag State

想写出不抖动、不重复刷新的拖拽交互（例如按住鼠标右键拖过地图格子规划路线），核心思路是维护两个状态变量：**是否正在拖拽（`isDragging`）** 和 **上一次记录的目标（`lastTarget`）**。

标准三步流程如下：

1. **开始拖拽（按下瞬间）**：在允许开始拖拽的位置检测到按下事件时，把 `isDragging` 设为 `true`，记录起始目标并更新一次预览。
2. **持续拖拽（按住期间）**：如果 `isDragging` 为 `true` 且鼠标仍然按住，计算当前鼠标指向的目标；**只有当“当前目标 != 上次目标”时**才更新预览并刷新 `lastTarget`。例如一次拖动依次经过目标 `A → A → A → B`，只在首次到达 `A` 和移到 `B` 时更新，避免鼠标停在 `A` 上时每帧重复重算。
3. **结束拖拽（松手瞬间）**：检测到松开事件（或 `GetMouseButton` 不再为真）时，把 `isDragging` 设为 `false`，并根据业务需求决定是保留预览等待确认，还是立刻清除预览。

当拖拽的目标来自鼠标所在的屏幕像素坐标（`Input.mousePosition`）时，需要先借助 [[Unity/22 相机射线与平面拾取 - Camera Rays and Plane Picking|相机射线与平面拾取（Camera Rays and Plane Picking）]] 把屏幕坐标转换成世界坐标或格子坐标。

### 完整可运行示例：右键拖拽与回车确认/Runnable Example

下面的脚本演示如何在 `Update` 中区分右键按下、按住拖拽（按 50 像素格做变化去重）、右键松开以及回车确认。

**挂载与测试步骤**：

1. 在场景中新建空对象（游戏对象 → 创建空对象（GameObject → Create Empty）），命名为 `InputTester`。
2. 创建脚本 `DragInputExample.cs`，粘贴下方代码并挂到 `InputTester` 上。
3. 点击 **播放（Play）**，把鼠标移到游戏视图（Game）里，按住鼠标右键拖动一小段距离再松手，最后按主键盘或小键盘的回车键，观察控制台（Console）日志。

```csharp
using UnityEngine;

public class DragInputExample : MonoBehaviour
{
    private bool isDragging;
    private Vector2Int lastBucket;

    private void Update()
    {
        // 1. 回车键确认（兼容主键盘与小键盘回车）
        if (Input.GetKeyDown(KeyCode.Return) || Input.GetKeyDown(KeyCode.KeypadEnter))
        {
            Debug.Log("收到确认指令（Enter）", this);
        }

        // 2. 右键本帧刚按下：开始拖拽
        if (Input.GetMouseButtonDown(1))
        {
            isDragging = true;
            lastBucket = GetMouseBucket(Input.mousePosition);
            Debug.Log($"开始拖拽，起始区域：{lastBucket}", this);
            return; // 结束本帧处理，避免同帧又进持续按住分支
        }

        // 3. 右键持续按住：仅在目标区域变化时更新
        if (isDragging && Input.GetMouseButton(1))
        {
            Vector2Int currentBucket = GetMouseBucket(Input.mousePosition);
            if (currentBucket != lastBucket)
            {
                lastBucket = currentBucket;
                Debug.Log($"拖拽移动到新区域：{currentBucket}", this);
            }
        }

        // 4. 右键本帧刚松开：结束拖拽
        if (isDragging && Input.GetMouseButtonUp(1))
        {
            isDragging = false;
            Debug.Log($"结束拖拽，最终区域：{lastBucket}", this);
        }
    }

    // 将屏幕像素按 50x50 划成粗略区块，方便演示“目标变化才更新”
    private Vector2Int GetMouseBucket(Vector3 screenPos)
    {
        return new Vector2Int(
            Mathf.FloorToInt(screenPos.x / 50f),
            Mathf.FloorToInt(screenPos.y / 50f)
        );
    }
}
```

**预期日志**：

- 右键按下瞬间打印 1 条 `开始拖拽，起始区域：(...)`。
- 按住鼠标不动时控制台**不会刷屏**；每拖过一个新区块才打印 1 条 `拖拽移动到新区域：(...)`。
- 松开右键打印 1 条 `结束拖拽，最终区域：(...)`。
- 按回车键打印 `收到确认指令（Enter）`。

## 新手常见误区/Common Pitfalls

- **把 `GetKeyDown` / `GetMouseButtonDown` 写进 `FixedUpdate`**：`FixedUpdate` 按固定物理步长运行，可能一帧跑 0 次或跑 2 次；而单帧按下信号只在渲染帧（`Update`）里有效一次。写在 `FixedUpdate` 里会导致经常“按了键没反应”或“按一次触发两次”。**所有输入检测都应放在 `Update` 中**。
- **忘了 `GetMouseButtonDown` 那一帧 `GetMouseButton` 也是 `true`**：如果不加 `return` 或 `else if` 隔开，按下那一帧会先执行“开始拖拽”又立刻执行一次“持续拖拽”，容易造成重复记数。
- **点击在场景视图（Scene）里测试，却发现按键没反应**：运行模式（Play Mode）下，只有当 **游戏视图（Game）** 获得焦点时，`Input` 才会正常接收键盘和鼠标输入。测试前请确保鼠标点击在游戏视图内。
- **拖拽中途鼠标移出窗口导致漏掉 `GetMouseButtonUp`**：如果只依赖 `GetMouseButtonUp(1)` 来结束拖拽，极端情况下窗口失焦可能漏掉松手帧。更稳妥的做法是在 `isDragging` 为 `true` 时，只要 `!Input.GetMouseButton(1)` 就立刻结束拖拽。

资料依据为 Unity 2021.3 的 Input.GetMouseButtonDown、GetMouseButton 和 GetKeyDown 脚本 API。
