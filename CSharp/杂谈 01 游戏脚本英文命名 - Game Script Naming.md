---
domain: CSharp
type: misc
status: done
tags: [CSharp, 编程基础, 杂谈]
---

# 游戏脚本英文命名/Game Script Naming

刚接触写代码或做游戏时，很多初学者会给脚本起出类似 `Test1.cs`、`Player2.cs`、`Manager.cs`、`DoSomething()` 这样的名字。当时自己好像记得住，但只要隔两天回头看，或者项目里的脚本涨到二三十个，你就会彻底忘了 `Player2.cs` 到底是管移动还是管扣血、`DoSomething()` 点下去到底会发生什么，只能一个个打开文件从头翻代码。

好的英文命名就像给抽屉贴上**“一看就懂的标签”**：不用打开文件，光看文件名就知道它管哪一件事；光看方法名就知道调用它会产生什么效果。起名其实有一套非常简单的公式：**先想清楚这个脚本“是谁 / 负责什么”（用名词给文件和类起名），再想清楚调用者“想让它干什么”（用动词给方法起名）**。例如，负责玩家移动的脚本叫 `PlayerMovement.cs`，类叫 `PlayerMovement`，设置移动方向的方法叫 `SetMoveDirection`。

- **什么时候用**：每次新建 C# 脚本、起类名、写方法名、定义事件名或整理已有脚本职责时，都可以对照本页的词表和规则直接选用。

## 文件名与类名/File and Class Names

1. **文件名与主类名完全一致**：文件名（File Name）直接沿用主要类型（Primary Type）的名称，再加 `.cs` 后缀。在 Unity 中这是一条硬性规定——可挂载到游戏对象（GameObject）的脚本组件（Script Component）**必须**保持文件名和类名一字不差（包括大小写），例如 `EnemySpawner.cs` 里面声明 `public class EnemySpawner`，否则挂载时会报错。
2. **类名用名词，方法名用动词，统一大驼峰（PascalCase）**：
   - **大驼峰命名法（PascalCase）**：每个英文单词首字母都大写，不加空格和下划线，例如 `HealthBarView`、`SetHealth`。C# 的类名、文件名、方法名、属性名都用大驼峰。
   - **小驼峰命名法（camelCase）**：第一个单词首字母小写，后面单词首字母大写，例如 `moveSpeed`、`currentHealth`。C# 的局部变量和方法形参通常用小驼峰。
3. **用常见职责后缀一眼说明角色**：
   - 控制器（`Controller`）：负责协调多个动作或状态，如 `PlayerController`。
   - 生成器（`Spawner`）：负责在场景中创建对象，如 `EnemySpawner`。
   - 视图（`View`）：只负责把数据展示到界面上，如 `HealthBarView`。
   - 服务（`Service`）：负责提供跨场景或系统级功能，如 `SaveGameService`。
   - 如果单个名词已经把职责说得很清楚，完全不需要硬凑后缀，直接叫 `Health`、`Inventory` 或 `Projectile` 反而更干净。

## 常见游戏脚本/Common Game Scripts

不知道某个常见游戏功能怎么用英文表达时，可以直接参考下表：

| 职责 | 文件名 | 类名 | 常用方法名 |
| --- | --- | --- | --- |
| 玩家输入（Player Input） | `PlayerInputReader.cs` | `PlayerInputReader` | `ReadMoveInput`、`ReadAimInput` |
| 角色移动（Character Movement） | `CharacterMovement.cs` | `CharacterMovement` | `SetMoveDirection`、`Move`、`TryJump` |
| 敌人巡逻（Enemy Patrol） | `EnemyPatrol.cs` | `EnemyPatrol` | `SetPatrolRoute`、`MoveToNextWaypoint` |
| 生命值（Health） | `Health.cs` | `Health` | `TakeDamage`、`Heal`、`RestoreFullHealth` |
| 投射物（Projectile） | `Projectile.cs` | `Projectile` | `Launch`、`HandleImpact`、`Despawn` |
| 敌人生成（Enemy Spawning） | `EnemySpawner.cs` | `EnemySpawner` | `SpawnEnemy`、`TrySpawnEnemy` |
| 物品拾取（Item Pickup） | `ItemPickup.cs` | `ItemPickup` | `TryPickUp` |
| 背包（Inventory） | `Inventory.cs` | `Inventory` | `TryAddItem`、`RemoveItem`、`HasItem` |
| 摄像机跟随（Camera Follow） | `CameraFollower.cs` | `CameraFollower` | `SetTarget`、`FollowTarget` |
| 生命条显示（Health Bar View） | `HealthBarView.cs` | `HealthBarView` | `SetHealth`、`SetVisible` |
| 回合流程（Round Flow） | `GameSession.cs` | `GameSession` | `StartRound`、`EndRound`、`RestartRound` |
| 游戏存档（Game Save） | `SaveGameService.cs` | `SaveGameService` | `SaveGame`、`LoadGame` |

## 按行为选择方法名/Choosing Method Names by Behavior

起方法名时，问自己一句：“调用这段代码的人，想让对象做什么？”然后按意图挑对应的动词前缀：

| 调用者想做什么 | 常用词 | 示例 |
| --- | --- | --- |
| 读取已有数据 | 获取（`Get`）、读取（`Read`） | `GetItemCount()`、`ReadMoveInput()` |
| 搜索匹配对象或计算结果 | 查找（`Find`）、计算（`Calculate`） | `FindNearestTarget()`、`CalculateJumpForce()` |
| 判断状态、条件或是否拥有 | 判断状态（`Is`）、判断能否（`Can`）、判断拥有（`Has`） | `IsGrounded()`、`CanJump()`、`HasItem(itemId)` |
| 尝试可能失败的操作 | 尝试（`Try`） | `TryAddItem(item)`、`TryGetItem(id, out item)` |
| 配置或更新已知对象 | 设置（`Set`）、刷新（`Refresh`）、重置（`Reset`） | `SetTarget(target)`、`RefreshHealthBar()`、`ResetState()` |
| 创建游戏对象或移出场景 | 生成（`Spawn`）、重生（`Respawn`）、移出场景（`Despawn`） | `SpawnEnemy()`、`RespawnPlayer()`、`DespawnProjectile()` |
| 控制流程 | 开始（`Start`）、暂停（`Pause`）、继续（`Resume`）、结束（`End`） | `StartRound()`、`PauseGame()`、`ResumeGame()`、`EndRound()` |
| 响应已经发生的事 | 处理（`Handle`） | `HandleHealthChanged()`、`HandleJumpInput()` |

**三条高频细节**：
- **尝试方法（Try Method）**：当一个操作本来就可能失败（比如背包满了加不进去、查不到某件物品）时，用 `Try` 开头并返回布尔值（`bool`）报告成功或失败。如果成功时还要顺带把查到的东西交出来，就搭配输出参数（`out`），例如 `bool TryGetItem(int id, out Item item)`。
- **分清动作方向**：受伤（`TakeDamage`）强调**自己挨打扣血**，适合写在 `Health` 类上（`enemyHealth.TakeDamage(10)`）；造成伤害（`DealDamage`）强调**发起方打别人**，适合写在武器或投射物上（`sword.DealDamage(enemyHealth)`）。读起来像一句通顺的英文，方向就不会搞反。
- **分清名词与动词短语**：拾取物（`Pickup`，连写）是**名词**，指地上可捡的道具，适合做类名 `ItemPickup`；拾取动作（`PickUp`，分开大写 `U`）是**动词短语**，适合做方法名 `TryPickUp` 或 `PickUpItem`。

## 事件与引擎回调/Events and Engine Callbacks

- **命令用动词原形，事件用过去式，响应方法用 `Handle` 开头**：
  - **命令（Command）**表示“现在去做这件事”，用动词原形，例如 `StartRound()`。
  - **事件（Event）**表示“这件事刚刚发生了”，通常用过去式，例如 `RoundStarted`、`HealthChanged`。
  - **响应方法（Handler）**表示“收到这个事件后我该如何处理”，通常写成 `HandleRoundStarted` 或 `HandleHealthChanged`。
- **Unity 引擎回调必须严格拼写**：Unity 消息（Unity Message）是引擎按固定名字自动调用的回调，例如 `Awake`、`Start`、`Update` 和 `OnTriggerEnter2D`，拼错一个字母（比如写成 `update` 或 `OnTriggerEnter2d`）就不会被引擎触发。而你自己手动调用的初始化方法建议命名为 `Initialize`，不要和引擎的 `Start` 混为一谈，并在调用处把所需依赖当作参数传进去。

## 同一流程的命名示例/Naming a Pickup Workflow

把上面的规则串起来看一个完整的“玩家捡起道具”流程，你会发现光读类名和方法名就能还原整条逻辑：

1. 地面上的拾取物（Item Pickup）在玩家碰到时，调用 `ItemPickup.TryPickUp(inventory)` 尝试把物品交给背包。
2. 背包（Inventory）调用 `Inventory.TryAddItem(item)` 尝试加入物品；如果背包有空位并加入成功，就发出背包变更事件（`InventoryChanged`）。
3. 界面上的背包视图（Inventory View）收到事件后，在 `InventoryView.HandleInventoryChanged()` 里响应通知，再调用 `RefreshItems()` 刷新界面图标。

## 新手常见误区/Common Pitfalls

1. **用拼音、中英混拼或无意义编号起名**：例如 `WanJiaMove.cs`、`Test3.cs`、`NewBehaviourScript.cs`。项目稍大后不仅自己看不懂，也无法顺畅查资料或与别人协作。拿不准英文单词时查一下词典，用最简单直白的英文词即可。
2. **给所有类都起名叫 `Manager`**：把移动、存档、音效、UI 全塞进一个 `GameManager.cs`，或者建一堆 `PlayerManager`、`BulletManager`、`HpManager`。`Manager` 含义过于宽泛，容易让一个类越膨胀越大；优先用具体职责命名（如 `EnemySpawner`、`Health`、`SaveGameService`）。
3. **改了 Unity 脚本文件名却忘了同步改里面的类名**：在文件夹里把 `NewBehaviourScript.cs` 重命名为 `PlayerMovement.cs`，但代码里依然写着 `public class NewBehaviourScript`，结果拖到物体上时 Unity 报错无法挂载。两者必须同步修改。
4. **把布尔方法或布尔变量起成模糊名字**：例如方法叫 `Jump()` 却返回 `bool` 表示“能不能跳”，或者变量叫 `ground` 让人猜不出 `true` 代表“在地面”还是“不是地面”。返回布尔值的判断方法一律用 `Is`、`Can`、`Has` 开头（如 `IsGrounded()`、`CanJump()`）。

## 相关条目/Related Topics

- [[CSharp/10 类与封装 - Classes and Encapsulation#类、对象与成员/Classes, Objects, and Members|类、对象与成员（Classes, Objects, and Members）]]
- [[CSharp/09 方法 - Methods#参数传递/Parameter Passing|参数传递（Parameter Passing）]]
- [[Unity/06 脚本生命周期 - MonoBehaviour Lifecycle#脚本组件/Script Components|脚本组件（Script Components）]]

资料依据为 Microsoft Learn 的 C# 标识符约定、.NET 类型与成员命名指南，以及 Unity 2021.3 的脚本创建和事件回调文档。表中的游戏命名是按职责给出的示例。
