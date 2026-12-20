---
domain: Unity
type: concept
status: done
tags: [Unity, 游戏引擎]
---

# 脚本化对象/ScriptableObject

想象你正在做一款游戏，里面有 50 只一模一样的史莱姆敌人。每只史莱姆身上都挂着一个 `Enemy` 脚本，里面写着“最大生命值 100”、“移动速度 3”、“掉落金币 10”等基础属性。如果把这些**所有史莱姆都相同的共享配置**直接存在每个场景对象的脚本字段里，场景里出现 100 只史莱姆，内存就要重复存 100 份完全一样的数字；日后想把史莱姆的基础血量统一调成 120 时，万一某些场景或预制件有各自覆盖的数值，改起来也很容易漏。

**脚本化对象（ScriptableObject）** 是 Unity 提供的一种**专门用来存放共享数据与轻量逻辑资产的纯资产类**。如果说普通脚本（`MonoBehaviour`）必须像“零件”一样贴在游戏对象（GameObject）上才能存在，那么 `ScriptableObject` 就像一张独立存放在项目窗口（Project）里的**“数值档案卡”（`.asset` 文件）**：它不依附于任何场景对象，也不占层级窗口（Hierarchy）位置，可以被多个预制件（Prefab）、多个场景里的任意脚本共同引用，全项目只存这一份数据。

**何时需要它**：
- 多个对象共享同一套基础配置（例如敌人属性表、武器/道具资料卡、技能参数、卡牌数据、关卡波次配置）。
- 希望把“数据”和“行为逻辑”拆开，让自己在项目窗口（Project）里像填卡片一样批量新建各种道具或敌人配置，而不必每种都做一套新脚本。
- 需要把项目资产（如精灵 `Sprite`、音效 `AudioClip`、预制件 `Prefab`）和数值一起在检查器（Inspector）里可视化配表。
- 需要在互不认识的预制件（Prefab）或跨场景对象之间，搭建解耦的事件频道（Event Channel）或可插拔行为策略。
- 其实你之前已经见过它的亲戚：[[Unity/15 瓦片资源 - Tile Assets|瓦片资源（Tile Assets）]] 里的 `Tile` 和 `TileBase`，以及新版输入系统的配置思路，底层都与 `ScriptableObject` 一脉相承。

**适用版本与前置条件**：本文基于 **Unity 2021.3**（内置在 `UnityEngine` 命名空间中，无需额外扩展包）。阅读前建议先熟悉 [[Unity/06 脚本生命周期 - MonoBehaviour Lifecycle|脚本生命周期（MonoBehaviour Lifecycle）]]、[[Unity/07 检查器序列化 - Inspector Serialization|检查器序列化（Inspector Serialization）]]、[[Unity/09 预制件 - Prefabs|预制件（Prefabs）]] 和 [[Unity/10 实例化与销毁 - Instantiation and Destruction|实例化与销毁（Instantiation and Destruction）]]。代码中的 `: ScriptableObject` 表示**继承**（让自定义类获得 Unity 数据资产的底层能力）。

## 与其他方案的对比选型/Choosing Between ScriptableObject and Alternatives

初学者经常分不清什么时候该用 `ScriptableObject`、什么时候用 `MonoBehaviour`、预制件（Prefab），或者干脆用 `JSON` / `static` 类。可以先看下面两张对照表建立边界感。

### 它与 MonoBehaviour、预制件的区别/ScriptableObject vs MonoBehaviour and Prefabs

| 对比项 | `MonoBehaviour` 脚本 | 预制件（Prefab） | `ScriptableObject` 数据资产 |
| --- | --- | --- | --- |
| 本质是什么 | 挂载到物体上的行为组件 | 完整游戏对象（含外观与组件）的模板 | 纯粹的数据/策略资产容器（`.asset`） |
| 能否直接挂到 `GameObject` 上 | 可以（作为组件） | 本身就是 `GameObject` 模板 | **不能**（只能被脚本字段引用） |
| 存放位置 | 附着在场景对象或预制件上 | 项目窗口（`.prefab`） | 项目窗口（`.asset`） |
| 典型用途 | 移动、攻击、当前血量等实例运行时逻辑 | 金币、子弹、敌人等实体模板 | 道具数值卡、敌人基础配置、事件频道 |

简单记法：**预制件管“长什么样、有什么组件”，`MonoBehaviour` 管“怎么动、当前状态是什么”，`ScriptableObject` 管“共享配置和可拖拽资产”。** 它们经常搭配使用：做一个“道具拾取物”预制件，上面挂 `ItemPickup`（`MonoBehaviour`），再把不同的 `ItemData`（`ScriptableObject`）拖进它的检查器槽位里，就能复用同一套逻辑表现几十种不同道具。

### 它与 JSON、CSV 及静态类的区别/ScriptableObject vs JSON, CSV, and Static Classes

| 对比项 | `ScriptableObject` | `JSON` / `CSV` 外部文本文件 | `static` 静态类/静态变量 |
| --- | --- | --- | --- |
| 在检查器（Inspector）可视化编辑 | **原生支持**，改完即生效 | 不支持（需用外部编辑器或表格） | 不支持 |
| 直接拖拽绑定 Unity 资源（`Sprite`、`AudioClip`、`Prefab`） | **原生支持**，改名/移动文件不丢引用 | 不支持（只能手写路径字符串） | 不支持 |
| 适合正式游戏的玩家存档 | **不适合**（打包后只读） | **适合**（可读写 `Application.persistentDataPath`） | 不适合（关游戏即清空） |
| 适合成百上千条策划表格批量导入或玩家 Mod | 单个资产手填较慢（常需配导入工具） | **非常适合** | 不适合 |

## 创建与配置数据资产/Creating and Configuring Data Assets

使用 `ScriptableObject` 的标准流程分两步：**先用 C# 代码定义“档案卡模板长什么样”，再在 Unity 编辑器里按模板创建出具体的 `.asset` 档案卡文件**。

### 第一步：定义数据类并添加创建菜单/Define the Data Class and CreateAssetMenu

1. 在项目窗口（Project）空白处右键 → **创建 → C# 脚本（Create → C# Script）**，命名为 `ItemData`（注意类名必须与 `.cs` 文件名完全一致）。
2. 双击打开 `ItemData.cs`，替换为以下代码并保存：

```csharp
using UnityEngine;

[CreateAssetMenu(fileName = "NewItem", menuName = "Game Data/Item Data", order = 1)]
public class ItemData : ScriptableObject
{
    [Header("基础信息")]
    [SerializeField] private string itemName = "未命名道具";
    [SerializeField, TextArea(2, 4)] private string description;
    [SerializeField] private Sprite icon;

    [Header("数值规则")]
    [SerializeField, Min(1)] private int maxStack = 1;
    [SerializeField, Min(0)] private int sellPrice = 10;

    // 对外只暴露只读属性，防止运行时逻辑误改共享配置
    public string ItemName => itemName;
    public string Description => description;
    public Sprite Icon => icon;
    public int MaxStack => maxStack;
    public int SellPrice => sellPrice;
}
```

关键语法说明：
- **`public class ItemData : ScriptableObject`**：把基类从默认的 `MonoBehaviour` 改成 `ScriptableObject`。改完后，这个脚本就不能再拖到游戏对象（GameObject）上了，而是变成数据资产模板。
- **`[CreateAssetMenu(...)]`**：创建资产菜单特性（CreateAssetMenuAttribute），位于 `UnityEngine` 命名空间。加上它之后，Unity 会把你的类加进顶部菜单 **资源 → 创建（Assets → Create）** 与项目窗口右键 **创建（Create）** 菜单里：
  - `fileName`：新建 `.asset` 文件时的默认文件名（这里是 `NewItem`）。
  - `menuName`：创建菜单中的路径，用 `/` 分层（这里会出现在 `Create → Game Data → Item Data`）。
  - `order`（可选整数）：控制该菜单项在同一级菜单中的上下排序位置，数值越小越靠上。
- **`[SerializeField]` + 只读属性（`public string ItemName => itemName;`）**：既能让私有字段在检查器（Inspector）里编辑保存，又禁止外部脚本在代码里直接改写它，从源头保护这份共享档案卡不被意外污染。

### 第二步：在项目窗口生成并填写资产/Create and Edit the Asset in Project

1. 回到 Unity 等待编译完成。在项目窗口（Project）新建文件夹 `Data/Items`，在文件夹空白处右键，选择 **创建 → Game Data → Item Data（Create → Game Data → Item Data）**。
2. 文件夹中会出现一个名为 `NewItem.asset` 的文件，把它重命名为 `HealthPotion`。
3. 单击选中 `HealthPotion`，查看右侧 **检查器（Inspector）**：你会看到分组清晰的 `Item Name`、`Description`、`Icon`、`Max Stack` 和 `Sell Price`。
4. 把 `Item Name` 改为 `生命药水`，`Max Stack` 改为 `5`，`Sell Price` 改为 `25`，并在 `Icon` 槽位里拖入任意一张精灵（Sprite）图片。
5. 用同样步骤再创建第二份资产 `IronSword`（`Item Name` 填 `铁剑`，`Max Stack` 填 `1`，`Sell Price` 填 `80`）。

**核心收获**：一份 `ItemData.cs` 模板脚本，可以衍生出几十上百份独立的 `.asset` 数据卡片，每张卡片各自保存独立的数值。

## 在脚本中读取数据资产/Reading Data Assets in Scripts

做好 `.asset` 卡片后，在任意 `MonoBehaviour` 脚本里声明一个 `ItemData` 字段，就可以像拖普通资源一样把卡片拖进去读取：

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

        Debug.Log($"拾取物：{itemData.ItemName}，最大堆叠：{itemData.MaxStack}，售价：{itemData.SellPrice}", this);
    }
}
```

2. 在场景中创建一个空对象（**游戏对象 → 创建空对象（GameObject → Create Empty）**），命名为 `PotionPickup`，挂载 `ItemPickup` 脚本。
3. 选中 `PotionPickup`，把项目窗口（Project）里的 `HealthPotion.asset` 拖进检查器（Inspector）的 `Item Data` 槽位。
4. 点击播放按钮（Play）进入运行模式（Play Mode），观察 **控制台（Console）**。

**预期结果**：控制台输出：

```text
拾取物：生命药水，最大堆叠：5，售价：25
```

如果你在场景里复制出 10 个 `PotionPickup` 并都引用 `HealthPotion.asset`，它们共享内存中同一份 `HealthPotion` 数据；退出运行模式后，只要把 `HealthPotion.asset` 的 `Max Stack` 改成 `10`，再次运行时全部 10 个对象都会立刻读到 `10`。

## 序列化能力与引用边界/Serialization Capabilities and Reference Boundaries

`ScriptableObject` 使用的正是 [[Unity/07 检查器序列化 - Inspector Serialization|检查器序列化（Inspector Serialization）]] 同一套序列化引擎，因此支持更复杂的嵌套数据，但也有一条非常严格的引用红线。

### 支持嵌套结构、列表与资产互相引用/Nested Structs, Lists, and Asset References

你可以在 `ScriptableObject` 里嵌套 `[System.Serializable]` 自定义类/结构体、`List<T>`（见 [[CSharp/13 列表 - List|列表（List）]]），还可以直接引用**另一份 `ScriptableObject`** 或预制件（Prefab）。例如下面这份敌人配置卡，引用了前面的 `ItemData` 作为掉落物：

```csharp
using System;
using System.Collections.Generic;
using UnityEngine;

[Serializable]
public struct DropEntry
{
    public ItemData item;
    [Range(0f, 1f)] public float dropChance;
}

[CreateAssetMenu(fileName = "NewEnemy", menuName = "Game Data/Enemy Data")]
public class EnemyData : ScriptableObject
{
    [SerializeField] private string enemyName = "史莱姆";
    [SerializeField, Min(1)] private int maxHp = 100;
    [SerializeField, Min(0f)] private float moveSpeed = 3f;
    [SerializeField] private List<DropEntry> dropTable = new List<DropEntry>();

    // 运行时临时缓存：加 [NonSerialized] 确保不会写入 .asset，重新加载时自动清空
    [NonSerialized] public int debugSpawnCount;

    public string EnemyName => enemyName;
    public int MaxHp => maxHp;
    public float MoveSpeed => moveSpeed;
    public IReadOnlyList<DropEntry> DropTable => dropTable;
}
```

> **提示**：标记了 `[NonSerialized]`（需 `using System;`）的字段不会被 Unity 序列化进 `.asset` 文件，也不会显示在检查器里，非常适合存放运行时临时缓存或统计数据。

### 不能引用场景对象，只能引用项目资产/Project Assets Only, No Scene Objects

- **允许引用（项目资产）**：`Sprite`、`AudioClip`、`Material`、`TileBase`、**预制件资源（Project 里的 `.prefab`）**、以及**其他 `ScriptableObject` 资产（`.asset`）**。
- **禁止引用（场景对象）**：层级窗口（Hierarchy）里的任意游戏对象（GameObject）或组件（如场景里的 `Main Camera`、`Canvas`、某个 `Player` 实例）。

原因和预制件一样：`.asset` 是独立于所有场景的项目文件，如果今天在 `Level1` 场景里指向了某个物体，切换到 `Level2` 场景后那个物体根本不存在。因此 Unity 检查器会直接拒绝你把层级窗口（Hierarchy）里的对象拖进 `.asset` 的槽位。

## 静态配置与运行时状态分离/Separating Static Config from Runtime State

这是用好 `ScriptableObject` 最关键的设计原则：**不要把会随战斗不断变化的运行时状态直接写回共享的 `.asset` 字段里**。根据需求有两种标准做法：

### 做法一：配置卡只读，动态状态放在 MonoBehaviour（最常用）/Read-Only Asset + MonoBehaviour State

让 `EnemyData`（`ScriptableObject`）只存 `MaxHp`（最大血量）等不变模板，每只敌人身上的 `EnemyHealth`（`MonoBehaviour`）在 `Awake` 时按模板初始化自己独立的 `currentHp`：

```csharp
using UnityEngine;

public class EnemyHealth : MonoBehaviour
{
    [SerializeField] private EnemyData config;
    private int currentHp;

    private void Awake()
    {
        if (config != null)
        {
            currentHp = config.MaxHp;
        }
    }

    public void TakeDamage(int amount)
    {
        currentHp = Mathf.Max(0, currentHp - amount);
        Debug.Log($"{config.EnemyName} 剩余血量：{currentHp}/{config.MaxHp}", this);
    }
}
```

这样场景里 50 只史莱姆共享同一份 `Slime.asset`，但每只史莱姆各自扣血互不干扰，退出运行模式也不会弄脏原始 `.asset`。

### 做法二：用 Instantiate 克隆运行时副本/Cloning a Runtime Copy with Instantiate

如果某种物品/卡牌在局内可以被强化、附魔或消耗耐久，希望直接复用同一个 `ScriptableObject` 类的结构并在运行时安全修改它，可以用 `Instantiate(源资产)` 克隆出一份**仅存在于内存中的独立副本**：

```csharp
using UnityEngine;

public class RuntimeCardCloneDemo : MonoBehaviour
{
    [SerializeField] private ItemData sourceAsset;
    private ItemData runtimeCopy;

    private void Start()
    {
        if (sourceAsset == null) return;

        // 克隆一份独立内存副本：复制所有序列化字段，修改它不会影响硬盘上的 sourceAsset
        runtimeCopy = Instantiate(sourceAsset);
        runtimeCopy.name = sourceAsset.name + " (Runtime Copy)";
        Debug.Log($"已克隆运行时副本：{runtimeCopy.name}，原资产保持干净。", this);
    }

    private void OnDestroy()
    {
        // 运行时克隆或 CreateInstance 产生的副本，不再使用时务必手动销毁
        if (runtimeCopy != null)
        {
            Destroy(runtimeCopy);
        }
    }
}
```

## 运行时创建、JSON 覆写与生命周期/Runtime Creation, JSON Overwrite, and Lifecycle

### 核心 API 速查与边界/Core API Reference and Boundaries

| 调用方式 | 参数 | 返回值 | 说明与边界 |
| --- | --- | --- | --- |
| `ScriptableObject.CreateInstance<T>()` | 泛型类型 `T`（继承自 `ScriptableObject`） | 新建的 `T` 实例 | 在内存中创建全新实例并触发 `Awake`、`OnEnable`；不会自动保存成硬盘 `.asset` 文件。也有 `CreateInstance(Type)` 与 `CreateInstance(string)` 重载。 |
| `Object.Instantiate(T original)` | 已有的 `ScriptableObject` 资产或实例 | 新的 `T` 克隆副本 | 拷贝所有序列化字段到新内存实例，避免污染原 `.asset`。 |
| `Object.Destroy(Object obj)` | 运行时创建的 `ScriptableObject` 实例 | `void` | 释放不再需要的运行时实例，触发 `OnDisable` 与 `OnDestroy`。切勿对硬盘里的原始 `.asset` 调用 `Destroy`。 |
| `JsonUtility.ToJson(object obj)` | `ScriptableObject` 实例 | `string`（JSON 文本） | 将序列化字段导出为 JSON 字符串（可用于调试或存档数据转换）。 |
| `JsonUtility.FromJsonOverwrite(string json, object target)` | JSON 字符串与**已创建**的实例 | `void` | 将 JSON 数据覆盖写入已有 `ScriptableObject` 实例。**不能用 `JsonUtility.FromJson<MySO>(json)`**，因为 `ScriptableObject` 不能用普通 `new` 构造。 |

> **为什么绝对不能写 `new ItemData()`？** `ScriptableObject` 继承自 `UnityEngine.Object`，必须由 Unity C++ 引擎层统一分配对象句柄并跟踪序列化与生命周期。直接 `new` 会绕过引擎层初始化，控制台会输出警告，且后续序列化与销毁行为都会异常。

下面演示如何安全地用 `CreateInstance` 配合 `JsonUtility.FromJsonOverwrite` 创建并填充运行时实例：

```csharp
// 正确：先用 CreateInstance<T>() 申请实例，再用 FromJsonOverwrite 填充数据
ItemData tempItem = ScriptableObject.CreateInstance<ItemData>();
string json = "{\"itemName\":\"临时火把\",\"maxStack\":3,\"sellPrice\":5}";
JsonUtility.FromJsonOverwrite(json, tempItem);

Debug.Log($"反序列化结果：{tempItem.ItemName}，堆叠上限：{tempItem.MaxStack}");

// 不再需要时显式释放
Destroy(tempItem);
```

### 生命周期回调与编辑器校验/Lifecycle Callbacks and Editor Validation

`ScriptableObject` **没有** `Start`、`Update`、`FixedUpdate`、`LateUpdate` 等与场景帧循环绑定的回调，它只响应与“资源加载、卸载、销毁和编辑器校验”相关的少数回调：

| 回调方法 | 触发时机 | 次数与边界 | 常见用途 |
| --- | --- | --- | --- |
| `Awake` | `CreateInstance` 创建实例时，或 `.asset` 首次加载进内存时 | 每个实例加载周期触发 1 次；**编辑器里若资产已在内存中，再次进运行模式不一定重触发** | 初始化轻量运行时状态（在资产上通常更常用 `OnEnable`）。 |
| `OnEnable` | 实例创建后、资产加载进内存、脚本重新编译后域重载（Domain Reload），或开启域重载进入运行模式时 | 每次重载/加载触发 | 初始化运行时缓存（如把 `List` 转成 `Dictionary`）、准备默认状态。 |
| `OnDisable` | 资产从内存卸载、脚本重新编译前、退出运行模式重载前或销毁前 | 与 `OnEnable` 成对触发 | 清理运行时缓存、取消订阅。 |
| `OnDestroy` | 调用 `Destroy` 销毁实例、资源被彻底卸载或关闭编辑器/游戏时 | 销毁时触发 1 次 | 释放手动申请的非托管资源。 |
| `OnValidate` | **仅限 Unity 编辑器**：在检查器修改任意字段、加载脚本或重新编译时 | 每次编辑字段时触发；**打包成正式游戏（Build）后永远不会执行** | 自动修正互相约束的配置（如确保上限 >= 下限、同步自动生成的 ID）。 |
| `Reset` | **仅限 Unity 编辑器**：刚创建资产或在检查器右上角点击 `Reset` 时 | 手动重置时触发 | 恢复自定义默认字段值。 |

#### OnValidate 实战示例：防止配置填反/OnValidate Example

当一张配置卡里同时存在“最小攻击力”和“最大攻击力”时，`[Min]` 只能分别限制单个数字的下限，无法保证“最大值 >= 最小值”。此时写一个 `OnValidate()` 就能在编辑器里自动纠错：

```csharp
using UnityEngine;

[CreateAssetMenu(fileName = "NewWeapon", menuName = "Game Data/Weapon Data")]
public class WeaponData : ScriptableObject
{
    [SerializeField, Min(1)] private int minDamage = 5;
    [SerializeField, Min(1)] private int maxDamage = 10;

    public int MinDamage => minDamage;
    public int MaxDamage => maxDamage;

    private void OnValidate()
    {
        // 只要在检查器里把 maxDamage 改得比 minDamage 小，立刻自动纠正
        if (maxDamage < minDamage)
        {
            maxDamage = minDamage;
        }
    }
}
```

**动手验证**：创建一份 `WeaponData` 资产，先把 `Min Damage` 设为 `20`，再把 `Max Damage` 改成 `5` 并按回车——你会看到 `Max Damage` 立刻自动弹回 `20`。

## 进阶实战模式/Common Architectural Patterns

除了“存数值的档案卡”，在正式 Unity 项目中，`ScriptableObject` 还有三种非常经典且实用的架构用法。

### 模式一：跨预制件与跨场景的事件频道/ScriptableObject Event Channels

在 [[Unity/29 Unity 事件 - UnityEvent|Unity 事件（UnityEvent）]] 中我们提到过一个痛点：如果 `Player` 预制件和 `ScoreHUD`（界面预制件）彼此不在同一个预制件里、甚至在不同场景里，没办法在检查器里直接互相拖引用。

**解决思路**：建一张只负责“转发广播”的 `ScriptableObject` 资产作为**公共广播站（Event Channel）**。发布者和订阅者各自在检查器里拖入同一份 `.asset` 文件，彼此完全零耦合！

1. 新建脚本 `IntEventChannelSO.cs`（事件频道模板）：

```csharp
using System;
using UnityEngine;

[CreateAssetMenu(fileName = "NewIntEvent", menuName = "Events/Int Event Channel")]
public class IntEventChannelSO : ScriptableObject
{
    // C# 事件：不在检查器里序列化，仅在运行时供脚本订阅/退订
    public event Action<int> OnEventRaised;

    public void RaiseEvent(int value)
    {
        OnEventRaised?.Invoke(value);
    }
}
```

2. 在项目窗口右键 **创建 → Events → Int Event Channel（Create → Events → Int Event Channel）**，命名为 `OnScoreAddedEvent`。
3. 新建发布者脚本 `ScoreSender.cs` 和监听者脚本 `ScoreListener.cs`：

```csharp
// ScoreSender.cs —— 只引用事件频道，完全不知道谁在听
using UnityEngine;

public class ScoreSender : MonoBehaviour
{
    [SerializeField] private IntEventChannelSO onScoreAdded;
    [SerializeField] private int pointsPerPress = 10;

    private void Update()
    {
        if (Input.GetKeyDown(KeyCode.Space))
        {
            onScoreAdded?.RaiseEvent(pointsPerPress);
        }
    }
}
```

```csharp
// ScoreListener.cs —— 只引用同一个事件频道，完全不知道是谁发的
using UnityEngine;

public class ScoreListener : MonoBehaviour
{
    [SerializeField] private IntEventChannelSO onScoreAdded;
    private int totalScore;

    private void OnEnable()
    {
        if (onScoreAdded != null)
        {
            onScoreAdded.OnEventRaised += HandleScoreAdded;
        }
    }

    private void OnDisable()
    {
        if (onScoreAdded != null)
        {
            onScoreAdded.OnEventRaised -= HandleScoreAdded;
        }
    }

    private void HandleScoreAdded(int delta)
    {
        totalScore += delta;
        Debug.Log($"收到加分广播 +{delta}，当前总分：{totalScore}", this);
    }
}
```

4. 在场景里分别创建两个独立空对象 `PlayerMock`（挂 `ScoreSender`）和 `HudMock`（挂 `ScoreListener`），把同一份 `OnScoreAddedEvent.asset` 分别拖进两者的 `On Score Added` 槽位。
5. 进入运行模式（Play Mode）后按两次空格键。

**预期结果**：控制台依次输出 `收到加分广播 +10，当前总分：10` 和 `收到加分广播 +10，当前总分：20`。即使把 `PlayerMock` 和 `HudMock` 分别做成两个独立预制件、放在不同场景里，这条连线也依然牢固有效。注意务必遵循 `OnEnable` 订阅、`OnDisable` 退订（见 [[CSharp/18 委托与事件 - Delegates and Events|委托与事件（Delegates and Events）]] 与 [[Unity/29 Unity 事件 - UnityEvent#Unity 生命周期内的订阅铁律/Lifecycle Subscription Rules|Unity 生命周期内的订阅铁律]]）。

### 模式二：可插拔行为策略/Pluggable Behavior Strategies

`ScriptableObject` 不只能存数字，还可以写方法！借助面向对象的**多态**（简单说，就是父类定义一个抽象的“占位方法”，不同子类各自实现不同的具体做法，调用方只管调用父类方法，就能自动执行不同效果），你可以把“技能效果”或“道具效果”做成可拖拽的 `.asset` 模块：

1. 先定义抽象基类 `ItemEffectSO.cs`（抽象类本身不能直接创建资产，所以不加 `[CreateAssetMenu]`）：

```csharp
using UnityEngine;

public abstract class ItemEffectSO : ScriptableObject
{
    public abstract void Apply(GameObject user);
}
```

2. 再编写一个具体效果子类 `HealEffectSO.cs`：

```csharp
using UnityEngine;

[CreateAssetMenu(fileName = "NewHealEffect", menuName = "Game Data/Effects/Heal Effect")]
public class HealEffectSO : ItemEffectSO
{
    [SerializeField, Min(1)] private int healAmount = 20;

    public override void Apply(GameObject user)
    {
        Debug.Log($"{user.name} 使用了治疗效果，恢复 {healAmount} 点生命！", user);
    }
}
```

3. 此后你可以在 `ItemData` 或玩家脚本里声明一个 `[SerializeField] private ItemEffectSO effect;` 槽位。只要把 `HealEffectSO` 资产拖进去，点击使用就调用 `effect.Apply(gameObject);`；以后新增 `SpeedBoostEffectSO`、`ShieldEffectSO` 时，**完全不用修改调用方的任何一行 `if / else` 代码**，直接新建子类和 `.asset` 拖进槽位即可！

### 模式三：资产数据库/Asset Database Registry

当游戏里有几十份 `ItemData` 资产，需要在运行时按编号查找某件道具（例如读档时根据存档里的 `itemId = "potion_hp"` 找回对应配置）时，可以建一份总表 `ItemDatabaseSO`：

```csharp
using System.Collections.Generic;
using UnityEngine;

[CreateAssetMenu(fileName = "ItemDatabase", menuName = "Game Data/Item Database")]
public class ItemDatabaseSO : ScriptableObject
{
    [SerializeField] private List<ItemData> items = new List<ItemData>();

    public ItemData FindByName(string targetName)
    {
        for (int i = 0; i < items.Count; i++)
        {
            if (items[i] != null && items[i].ItemName == targetName)
            {
                return items[i];
            }
        }

        return null;
    }
}
```

这样不需要把资源塞进容易拖慢启动的 `Resources` 文件夹，只要管理器引用这一份 `ItemDatabase.asset`，就能在运行时统一查询全项目注册过的道具。数据量很大时，还可以在 `OnEnable()` 里把 `items` 列表建立成一个 `[NonSerialized]` 字典（见 [[CSharp/15 字典 - Dictionary|字典（Dictionary）]]）来加速查找。

## 内存加载与卸载机制/Memory Loading and Unloading

了解 `ScriptableObject` 何时进出内存，能帮你避开跨场景开发里最隐蔽的一类 Bug：

- **何时加载**：当某个已加载的场景、预制件或活跃脚本直接/间接引用了这份 `.asset` 时，Unity 会自动把它加载进内存，并触发 `OnEnable`。
- **何时卸载**：只要当前场景或常驻对象（如 `DontDestroyOnLoad` 的管理器）中**还有至少一个引用指向它**，它就会一直留在内存里，跨场景也不会重置。
- **隐藏陷阱（无引用时被悄悄卸载）**：如果你在 `SceneA` 里修改了某个 `ScriptableObject` 的运行时字段，接着切换到 `SceneB`，而 **`SceneB` 中没有任何对象引用这份资产**，Unity 切换场景时会自动执行一次 `Resources.UnloadUnusedAssets()`——这份资产会被卸载出内存；等你再切回 `SceneA` 重新加载它时，之前内存里改过的运行时状态会**悄无声息地全部重置回磁盘初始值**！
  - **防坑办法**：如果确实希望某份运行时共享数据资产跨所有场景常驻，让一个跨场景常驻管理器（`DontDestroyOnLoad`）持有对它的字段引用即可。

## 新手常见误区/Common Pitfalls

- **在运行模式（Play Mode）修改了 `ScriptableObject` 的字段，退出后改动没有还原**
  - 这是初学者踩过最多、也最惊讶的坑！场景里的游戏对象退出运行模式时会自动还原；但 `ScriptableObject` 是项目窗口里的**资产文件**，在编辑器里运行游戏时如果代码改写了它的序列化字段，**修改会直接保留下来**，甚至弄脏原本调好的数值。
  - **正确做法**：`ScriptableObject` 里只放“最大血量 `maxHp`”这类**只读基础配置**；会随游玩变化的“当前血量 `currentHp`”，存放在角色 `MonoBehaviour` 上，或用 `Instantiate(sourceAsset)` 克隆出独立内存副本再修改。
- **误以为打包成正式游戏（Build）后，修改 `ScriptableObject` 能自动存档**
  - 恰恰相反！编辑器里能留住修改是因为编辑器直接读写工程目录的 `.asset`；**打包成正式游戏（如 `.exe`、手机安装包）后，所有内置资产都是只读的，游戏关闭后内存里的改动会全部清空**。正式游戏的存档必须把可序列化数据结构转成 JSON/二进制写入 `Application.persistentDataPath` 等可写路径。
- **试图把层级窗口（Hierarchy）里的场景对象拖进 `.asset` 的检查器槽位**
  - 拖不进去是正常的！`.asset` 文件脱离于具体场景存在，只能引用项目窗口（Project）里的资产（如预制件、精灵、音效、其他 `ScriptableObject`）。需要和场景对象联动时，请使用上面的**事件频道（Event Channel）**或在运行时由场景脚本把自身引用传给方法参数。
- **试图把 `ScriptableObject` 脚本拖到游戏对象上，或用 `new` 创建它**
  - 它不是组件，不能挂在 `GameObject` 上；运行中动态生成必须用 `ScriptableObject.CreateInstance<T>()`，复制已有资产用 `Instantiate(asset)`。
- **脚本类名和 `.cs` 文件名不一致，或一个文件里写了多个 `ScriptableObject` 子类**
  - 和 `MonoBehaviour` 规则一样，每个继承 `ScriptableObject` 的类必须单独存放在同名的 `.cs` 文件中，否则右键菜单无法正常生成资产，或已有 `.asset` 文件会在检查器里变成 `Missing (Mono Script)`。
- **用 `JsonUtility.FromJson<MySO>(json)` 反序列化时报错**
  - `JsonUtility.FromJson<T>` 只支持普通 C# 类和结构体，不能直接创建 `ScriptableObject`；必须先 `CreateInstance<MySO>()` 再调用 `JsonUtility.FromJsonOverwrite(json, instance)`。
- **把游戏正式运行必需的初始化逻辑写在了 `OnValidate()` 里**
  - `OnValidate()` **只在 Unity 编辑器中运行**，打包成正式游戏（Build）后根本不会执行。正式逻辑的初始化与兜底校验必须放在运行时回调（如 `OnEnable()` 或调用方脚本的 `Awake()`）中。

资料依据为 Unity 2021.3 的 ScriptableObject 官方手册、ScriptableObject 与 CreateAssetMenuAttribute 脚本 API、JsonUtility.FromJsonOverwrite 脚本 API 及 Unity 官方模块化架构指南（Create Modular Game Architecture with ScriptableObjects）。
