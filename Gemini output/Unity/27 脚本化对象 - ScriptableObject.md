# 脚本化对象/ScriptableObject

想象你正在做一款游戏，里面有 50 只一模一样的史莱姆敌人。每只史莱姆身上都挂着一个 `Enemy` 脚本，里面写着“最大生命值 100”、“移动速度 3”、“掉落金币 10”等基础属性。如果把这些**所有史莱姆都相同的共享配置**直接存在每个场景对象的脚本字段里，场景里出现 100 只史莱姆，内存就要重复存 100 份完全一样的数字；日后想把史莱姆的基础血量统一调成 120 时，万一某些场景或预制件有各自覆盖的数值，改起来也很容易漏。

**脚本化对象（ScriptableObject）** 是 Unity 提供的一种**专门用来存放共享数据的纯资产类**。如果说普通脚本（`MonoBehaviour`）必须像“零件”一样贴在游戏对象（GameObject）上才能存在，那么 `ScriptableObject` 就像一张独立存放在项目窗口（Project）里的**“数值档案卡”（`.asset` 文件）**：它不依附于任何场景对象，也不占层级窗口位置，可以被多个预制件（Prefab）、多个场景里的任意脚本共同引用，全项目只存这一份数据。

**何时需要它**：
- 多个对象共享同一套只读配置（例如敌人属性表、武器/道具资料卡、技能参数、卡牌数据、关卡配置）。
- 希望把“数据”和“行为逻辑”拆开，让自己在项目窗口（Project）里像填卡片一样批量新建各种道具或敌人配置，而不必每种都做一套新脚本。
- 其实你之前已经见过它的亲戚：[[Unity/15 瓦片资源 - Tile Assets|瓦片资源（Tile Assets）]] 里的 `Tile` 和 `TileBase`，底层正是继承自 `ScriptableObject`。

**适用版本与前置条件**：本文基于 **Unity 2021.3**，无需额外扩展包。阅读前建议先熟悉 [[Unity/06 脚本生命周期 - MonoBehaviour Lifecycle|脚本生命周期（MonoBehaviour Lifecycle）]]、[[Unity/07 检查器序列化 - Inspector Serialization|检查器序列化（Inspector Serialization）]] 和 [[Unity/09 预制件 - Prefabs|预制件（Prefabs）]]。代码中的 `: ScriptableObject` 表示“继承自 ScriptableObject，让这个普通类具备 Unity 数据资产的能力”。

## 它与 MonoBehaviour、预制件的区别/ScriptableObject vs MonoBehaviour and Prefabs

初学者经常分不清什么时候该用 `MonoBehaviour`、什么时候用预制件（Prefab）、什么时候用 `ScriptableObject`。可以用下面这张表快速区分：

| 对比项 | `MonoBehaviour` 脚本 | 预制件（Prefab） | `ScriptableObject` 数据资产 |
| --- | --- | --- | --- |
| 本质是什么 | 挂载到物体上的行为组件 | 完整游戏对象（含外观与组件）的模板 | 纯粹的数据容器（`.asset` 资产文件） |
| 能否直接挂到 `GameObject` 上 | 可以（作为组件） | 本身就是 `GameObject` 模板 | **不能**（只能被脚本字段引用） |
| 存放位置 | 附着在场景对象或预制件上 | 项目窗口（`.prefab`） | 项目窗口（`.asset`） |
| 典型用途 | 移动、攻击、碰撞响应等运行时逻辑 | 金币、子弹、敌人等实体模板 | 道具数值卡、角色基础属性、通用配置表 |

简单记法：**预制件管“长什么样、有什么组件”，`MonoBehaviour` 管“怎么动、做什么事”，`ScriptableObject` 管“纯数值和共享资料”。** 它们经常搭配使用：例如做一个“道具拾取物”预制件，上面挂一个 `ItemPickup`（`MonoBehaviour`），再把不同的 `ItemData`（`ScriptableObject`）拖进它的检查器槽位里，就能复用同一个逻辑表现不同的道具。

## 创建与配置数据资产/Creating and Configuring Data Assets

要使用 `ScriptableObject`，流程分两步：**先用 C# 代码定义“档案卡的模板长什么样”，再在 Unity 编辑器里按模板创建出具体的 `.asset` 档案卡文件**。

### 第一步：定义数据类并添加创建菜单/Define the Data Class and CreateAssetMenu

1. 在项目窗口（Project）新建脚本，命名为 `ItemData.cs`（注意类名必须与文件名完全一致）。
2. 写入以下代码并保存：

```csharp
using UnityEngine;

[CreateAssetMenu(fileName = "NewItem", menuName = "Game Data/Item Data")]
public class ItemData : ScriptableObject
{
    [SerializeField] private string itemName = "未命名道具";
    [SerializeField, Min(1)] private int maxStack = 1;
    [SerializeField] private Sprite icon;

    public string ItemName => itemName;
    public int MaxStack => maxStack;
    public Sprite Icon => icon;
}
```

关键语法说明：
- **`public class ItemData : ScriptableObject`**：把基类从默认的 `MonoBehaviour` 改成 `ScriptableObject`。改完后，这个脚本就不能再往游戏对象上拖了，而是变成数据资产模板。
- **`[CreateAssetMenu(...)]`**：创建资产菜单特性（CreateAssetMenuAttribute）。加上它之后，Unity 会把你的类加进项目窗口的右键创建菜单里：
  - `fileName`：新建 `.asset` 文件时的默认文件名（这里是 `NewItem`）。
  - `menuName`：右键菜单中的路径（用 `/` 分层，这里会出现在 `Create → Game Data → Item Data`）。
  - 可选参数 `order`：整数，用于控制菜单项的上下排序位置。
- **只读属性封装（`public string ItemName => itemName;`）**：用 `[SerializeField]` 让私有字段可以在检查器（Inspector）里编辑，同时对外只提供只读属性（Getter），防止其他脚本在运行中不小心篡改这份共享档案卡里的基础配置。

### 第二步：在项目窗口生成并填写资产/Create and Edit the Asset in Project

1. 等待 Unity 编译完成后，在项目窗口（Project）空白处右键，选择 **创建 → Game Data → Item Data（Create → Game Data → Item Data）**。
2. 项目窗口里会出现一个名为 `NewItem.asset` 的文件，把它重命名为 `HealthPotion`。
3. 单击选中 `HealthPotion`，查看检查器（Inspector）：你会看到 `Item Name`、`Max Stack` 和 `Icon` 三个字段。
4. 把 `Item Name` 改为 `生命药水`，`Max Stack` 改为 `5`，并在 `Icon` 槽位里拖入任意一张精灵（Sprite）图片。

你可以用同样的方法再创建第二份资产 `IronSword`（`Item Name` 填 `铁剑`，`Max Stack` 填 `1`）。**一份 C# 模板文件，可以衍生出几十上百份独立的 `.asset` 数据卡片。**

## 在脚本中读取数据资产/Reading Data Assets in Scripts

做好数据资产后，就可以在场景对象的 `MonoBehaviour` 脚本里声明一个对应的字段来引用它：

1. 新建脚本 `ItemPickup.cs`，写入以下代码并保存：

```csharp
using UnityEngine;

public class ItemPickup : MonoBehaviour
{
    [SerializeField] private ItemData itemData;

    private void Start()
    {
        if (itemData == null)
        {
            Debug.LogWarning("尚未在检查器里绑定 ItemData！", this);
            return;
        }

        Debug.Log($"拾取物：{itemData.ItemName}，最大堆叠：{itemData.MaxStack}", this);
    }
}
```

2. 在场景中创建一个空对象 `PotionPickup`，挂载 `ItemPickup` 脚本。
3. 选中 `PotionPickup`，把项目窗口（Project）里的 `HealthPotion.asset` 拖进检查器（Inspector）的 `Item Data` 槽位。
4. 点击播放按钮（Play）进入运行模式（Play Mode），观察控制台（Console）。

**预期结果**：控制台输出 `拾取物：生命药水，最大堆叠：5`。如果你在场景里再放 10 个 `PotionPickup` 并都拖入 `HealthPotion.asset`，它们共享内存中同一份 `HealthPotion` 数据；把 `HealthPotion.asset` 的 `Max Stack` 改成 `10`，所有引用它的对象在下次运行时都会立刻读到 `10`。

## 运行时创建与生命周期/Runtime Creation and Lifecycle

除了在编辑器里提前建好 `.asset` 文件，有时你需要在游戏运行期间动态创建一份临时的 `ScriptableObject` 实例。

### 运行时创建实例/CreateInstance

- **调用方法**：`ScriptableObject.CreateInstance<T>()`（泛型版本，其中 `T` 是继承自 `ScriptableObject` 的自定义类型；也有接收 `Type` 或类名字符串的 `CreateInstance(Type)` 重载）。
- **返回值**：返回一个新创建的 `T` 类型实例，仅存在于当前内存中（不会自动保存成硬盘上的 `.asset` 文件）。
- **为什么不能用 `new ItemData()`**：`ScriptableObject` 继承自 `UnityEngine.Object`，必须由 Unity 引擎底层统一分配和跟踪生命周期。直接用 `new` 会绕过引擎初始化，Unity 会在控制台给出警告，且相关序列化与销毁行为都会出错。
- **销毁时机**：如果运行时动态创建了大量临时 `ScriptableObject` 实例且不再需要，调用 `Destroy(instance)` 即可释放它们。

```csharp
// 正确：通过引擎工厂方法在运行时创建临时实例
ItemData tempData = ScriptableObject.CreateInstance<ItemData>();
Debug.Log("临时实例名称：" + tempData.ItemName);

// 不再需要时显式销毁
Destroy(tempData);
```

### 生命周期回调/Lifecycle Callbacks

`ScriptableObject` **没有** `Update`、`FixedUpdate`、`Start` 等与场景帧循环绑定的回调，它只响应与“资源加载、销毁和编辑器校验”相关的少数回调：

| 回调方法 | 触发时机 | 常见用途 |
| --- | --- | --- |
| `Awake` | 通过 `CreateInstance` 创建实例，或首次加载该资产时调用一次 | 初始化运行时临时容器（如字典、缓存列表）。 |
| `OnEnable` | 资产被加载进内存、重新编译脚本后重载，或进入运行模式激活时触发 | 订阅事件、准备默认状态（比 `Awake` 更常用于资产）。 |
| `OnDisable` | 资产从内存卸载、脚本重新编译前或对象被销毁前触发 | 取消事件订阅、清理临时状态。 |
| `OnDestroy` | 调用 `Destroy` 销毁实例或退出时触发 | 释放手动申请的非托管资源。 |
| `OnValidate` | **仅在 Unity 编辑器中**：当检查器里的字段被修改或脚本重新编译时触发 | 自动校验并修正不合理的配置组合（例如确保“上限值 >= 下限值”）。 |

## 常见应用场景与边界/Common Use Cases and Boundaries

1. **配置数据表（最推荐）**：武器属性、怪物数值、技能配置、对话文本、商店商品清单。把不变的基础参数放进 `ScriptableObject`，既方便策划/自己调数，又省内存。
2. **可扩展的行为策略**：结合面向对象的多态（不同子类重写同一个虚方法），把技能效果或 AI 策略也做成可拖拽的 `.asset` 资产，在检查器里自由拼装组合。
3. **跨场景共享轻量数据**：因为 `.asset` 是项目资产而不是场景物体，切换场景时只要有脚本或资源管理器引用着它，里面的引用就不会随旧场景卸载而丢失。

## 新手常见误区/Common Pitfalls

- **在运行模式（Play Mode）修改了 `ScriptableObject` 的字段，退出后改动竟然没有还原！**
  - 这是初学者踩过最多、也最惊讶的坑！场景里的游戏对象在退出运行模式时会自动还原；但 `ScriptableObject` 是项目窗口里的**资产文件**，在 Unity 编辑器里运行游戏时如果代码改写了它的序列化字段，**修改会直接保留下来**（甚至可能污染原始配置）。
  - **正确做法**：`ScriptableObject` 里只放“最大血量 `maxHp`”这种**只读基础配置**；会随战斗不断变化的“当前血量 `currentHp`”，请存放在角色身上挂载的 `MonoBehaviour` 实例字段里。
- **误以为打包成正式游戏（Build）后，修改 `ScriptableObject` 能自动存档**
  - 恰恰相反！编辑器里能留住修改是因为编辑器直接读写工程目录的 `.asset`；**打包成正式游戏（如 `.exe`、手机安装包）后，所有内置资产都是只读的，游戏关闭后内存里的改动会全部清空**。正式游戏的存档功能必须使用 JSON/二进制文件写入 `Application.persistentDataPath` 等可写路径。
- **试图把 `ScriptableObject` 脚本直接拖到场景对象上，或者用 `new` 创建它**
  - 它不是组件，不能挂在 `GameObject` 上；运行中动态生成必须用 `ScriptableObject.CreateInstance<T>()`。
- **脚本类名和 `.cs` 文件名不一致，导致检查器显示 `Missing (Mono Script)`**
  - 和 `MonoBehaviour` 规则一样，继承 `ScriptableObject` 的类名必须与 `.cs` 文件名完全相同，且每个文件只放一个这样的类，否则右键菜单无法正常生成资产，或已有 `.asset` 文件会丢失脚本关联。

资料依据为 Unity 2021.3 的 ScriptableObject 手册、ScriptableObject 与 CreateAssetMenuAttribute 脚本 API。
