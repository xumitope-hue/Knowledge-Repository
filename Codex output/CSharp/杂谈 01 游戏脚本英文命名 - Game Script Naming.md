# 游戏脚本英文命名/Game Script Naming

给脚本起名时，先确定它负责的对象或职责，再给方法写出调用者要做的事。例如，移动脚本叫 `PlayerMovement.cs`，类叫 `PlayerMovement`，调用 `SetMoveDirection` 可以设置移动方向。

## 文件名与类名/File and Class Names

- 文件名（File Name）沿用主要类型（Primary Type）的名称，再加 `.cs`。在 Unity 里，可挂载到游戏对象（GameObject）的脚本组件（Script Component）使用同名的文件和类，例如 `EnemySpawner.cs` 与 `EnemySpawner`。
- 类名（Class Name）用名词或名词短语，方法名（Method Name）用动词或动词短语，两者都采用帕斯卡命名（PascalCase），例如 `HealthBarView` 和 `SetHealth`。
- 后缀可以直接传达职责。控制器（Controller）负责协调操作，生成器（Spawner）负责生成对象，视图（View）负责展示。单个名词足够清楚时，也可以用 `Health`、`Inventory` 或 `Projectile`。

## 常见游戏脚本/Common Game Scripts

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

| 调用者想做什么 | 常用词 | 示例 |
| --- | --- | --- |
| 读取已有数据 | 获取（Get）、读取（Read） | `GetItemCount()`、`ReadMoveInput()` |
| 搜索匹配对象或计算结果 | 查找（Find）、计算（Calculate） | `FindNearestTarget()`、`CalculateJumpForce()` |
| 判断状态、条件或是否拥有 | 判断状态（Is）、判断能否（Can）、判断拥有（Has） | `IsGrounded()`、`CanJump()`、`HasItem(itemId)` |
| 尝试可能失败的操作 | 尝试（Try） | `TryAddItem(item)`、`TryGetItem(id, out item)` |
| 配置或更新已知对象 | 设置（Set）、刷新（Refresh）、重置（Reset） | `SetTarget(target)`、`RefreshHealthBar()`、`ResetState()` |
| 创建游戏对象或移出场景 | 生成（Spawn）、重生（Respawn）、移出场景（Despawn） | `SpawnEnemy()`、`RespawnPlayer()`、`DespawnProjectile()` |
| 控制流程 | 开始（Start）、暂停（Pause）、继续（Resume）、结束（End） | `StartRound()`、`PauseGame()`、`ResumeGame()`、`EndRound()` |
| 响应已经发生的事 | 处理（Handle） | `HandleHealthChanged()`、`HandleJumpInput()` |

- 尝试方法（Try Method）用布尔值（bool）报告预期的成功或失败。还要取回结果时，可以用输出参数（out），例如 `bool TryGetItem(int id, out Item item)`。
- 受伤（Take Damage）强调接收方扣自己的生命值，造成伤害（Deal Damage）强调发起方对目标施加伤害。把方法放在对应责任的类上，调用处就能读出方向。
- 拾取物（Pickup）是名词，适合 `ItemPickup`。拾取动作（Pick Up）是动词短语，适合 `TryPickUp` 或 `PickUpItem`。

## 事件与引擎回调/Events and Engine Callbacks

- 命令（Command）用动词说明要做的事，例如 `StartRound`。事件（Event）描述发生的事，事情完成后可用过去式名称，例如 `RoundStarted`、`HealthChanged`。订阅方可将处理方法命名为 `HandleRoundStarted` 或 `HandleHealthChanged`。
- Unity 消息（Unity Message）使用引擎规定的名称和签名，例如 `Awake`、`Start`、`Update` 和 `OnTriggerEnter2D`。自己调用的初始化方法可以用 `Initialize`，并在调用处明确传入所需依赖。

## 同一流程的命名示例/Naming a Pickup Workflow

1. 拾取物（Item Pickup）用 `ItemPickup.TryPickUp` 尝试把物品交给背包。
2. 背包（Inventory）用 `Inventory.TryAddItem` 尝试加入物品，成功后发出背包变更事件（InventoryChanged）。
3. 背包视图（Inventory View）在 `InventoryView.HandleInventoryChanged` 响应通知，再调用 `RefreshItems` 更新显示。

## 相关条目/Related Topics

- [[Codex output/CSharp/10 类与封装 - Classes and Encapsulation#类、对象与成员/Classes, Objects, and Members|类、对象与成员（Classes, Objects, and Members）]]
- [[Codex output/CSharp/09 方法 - Methods#参数传递/Parameter Passing|参数传递（Parameter Passing）]]
- [[Codex output/Unity/06 脚本生命周期 - MonoBehaviour Lifecycle#脚本组件/Script Components|脚本组件（Script Components）]]

资料依据为 Microsoft Learn 的 C# 标识符约定、.NET 类型与成员命名指南，以及 Unity 2021.3 的脚本创建和事件回调文档。表中的游戏命名是按职责给出的示例。
