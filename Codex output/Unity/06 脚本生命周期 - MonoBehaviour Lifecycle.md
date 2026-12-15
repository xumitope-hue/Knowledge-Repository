# 脚本生命周期/MonoBehaviour Lifecycle

## 同一个组件第二次开起来，会重跑 Start 吗/Does Start Run Twice

在 `Project > Assets` 的练习目录右键选 `Create > C# Script`，命名为 `LifecycleProbe`。用本页完整代码替换模板，存盘，等 Unity 编译。把脚本拖到场景里的空对象，打开 `Window > General > Console`，关掉 Collapse，点 Clear。

进入 Play，先看同一个实例的 Awake、OnEnable、Start。不要停。把组件标题左边的勾关一次，再开一次，新增 OnDisable、OnEnable。把最后两行和开头三行放一起，看看哪两个名称没再出现。

> [!tip]- 结果没对上时，先看这里
> 若出现两套完整日志，检查是不是把脚本挂了两次或有两个对象。保持同一个实例，只切换组件。先把这五行对上，再看下面的完整时机表。

## 脚本组件/Script Components

脚本行为基类（MonoBehaviour）用于编写可挂载到游戏对象（GameObject）上的脚本组件（Script Component）。例如 `public class LifecycleProbe : MonoBehaviour` 定义一个组件类型。把脚本挂到对象后，Unity 能在不同运行时机调用组件中实现的事件回调（Event Callback）。代码里的 `using UnityEngine;` 引入 Unity 的命名空间（Namespace）。

事件回调（Event Callback）由 Unity 在满足条件时触发。脚本按需要实现相关回调。协程的启动和暂停见 [[Codex output/Unity/23 协程 - Coroutines|协程（Coroutines）]]。物理回调的归属可查 [[Codex output/Unity/00 知识目录 - Unity Topic Index#预留主题/Planned Topics|预留主题（Planned Topics）]]。

## 回调速查/Lifecycle Callback Reference

| 要做的事 | 回调 | 何时调用 |
| --- | --- | --- |
| 初始化自身状态、缓存自身组件 | 初始化回调（Awake） | 活动对象上的脚本实例初始化时，每个实例一次。对象初始未激活时，等它激活后调用。 |
| 在第一次常规更新前做准备 | 首次启动回调（Start） | 实例首次启用后的常规更新前，最多一次。 |
| 每次启用时订阅事件或恢复功能 | 启用回调（OnEnable） | 组件进入启用且对象在层级中活动的状态时。 |
| 每次停用时解除订阅或暂停功能 | 停用回调（OnDisable） | 活动组件变为禁用，或其对象变为非活动状态时。 |
| 按帧更新普通游戏逻辑 | 帧更新回调（Update） | 活动且启用时，每帧一次。 |
| 按固定时间步更新物理逻辑 | 固定步更新回调（FixedUpdate） | 活动且启用时，每个固定时间步一次。 |
| 在帧更新结束后跟随目标 | 帧后更新回调（LateUpdate） | 同一帧的常规更新（Update）后。 |
| 在销毁时释放实例持有的资源 | 销毁回调（OnDestroy） | 已经活动过的对象上的组件被销毁时。 |

表中的次数按单个脚本实例计算。对象停用再启用时，可以重复收到停用回调（OnDisable）和启用回调（OnEnable）。

## 初始化/Initialization

初始化回调（Awake）适合缓存自身的变换组件（Transform）或读取已序列化的字段。游戏对象（GameObject）处于活动状态时，即使该脚本组件被禁用，初始化回调（Awake）也可以执行。同一个实例先执行初始化回调（Awake），再执行启用回调（OnEnable）。

同一组件的初始化回调（Awake）先于启用回调（OnEnable）。随场景加载且已经活动的对象，先完成这两个阶段，再进入启动回调（Start）。跨对象回调的顺序要以 Unity 文档的保证或显式配置为准。运行时才实例化的对象有自己的启动时间，依赖可以等对象可用后显式传入。

读取序列化字段（Serialized Field）或缓存组件，适合放在初始化回调（Awake）；组件构造函数（Constructor）执行时尚不能假定序列化字段已经恢复。

### 首次启动回调/Start

启动回调（Start）适合在脚本第一次常规更新前完成一次性准备，例如读取已经绑定的引用，再生成初始状态。组件初始禁用时，Unity 会等它启用。已经执行过启动回调（Start）的同一个实例重新启用时，能收到启用回调（OnEnable），并继续它的更新流程。

最常见的签名是 `private void Start()`。查看 [[#最小验证示例/Lifecycle Verification Example|生命周期验证示例（Lifecycle Verification Example）]] 可以观察首次启用和再次启用时各有哪些日志。

## 启用、停用与销毁/Enabling, Disabling, and Destruction

事件订阅可以成对放在启用回调（OnEnable）和停用回调（OnDisable）中。组件每次恢复功能时重新订阅，停止功能时解除订阅。组件的启用属性（enabled）描述组件开关，游戏对象的层级活动属性（activeInHierarchy）还会反映父对象是否活动。两者都满足时，常规更新才会运行。

销毁回调（OnDestroy）适合做实例结束时的清理。它的适用条件包括对象曾处于活动状态。生命周期里反复启停所需的清理，放在每次都可触发的停用回调（OnDisable）里。调试时若刚完成脚本编译并触发了重新加载（Script Reload），也可能先看到停用回调（OnDisable），再看到启用回调（OnEnable）。

## 更新时机/Frame and Fixed Updates

- 帧更新回调（Update）适合按渲染帧推进的逻辑。按秒移动时可以把速度乘以帧间隔（Time.deltaTime），得到本帧的位移量。
- 固定步更新回调（FixedUpdate）适合随物理步执行的逻辑，例如对刚体（Rigidbody）施力。一个渲染帧内可能执行零次、一次或多次固定步更新。
- 帧后更新回调（LateUpdate）适合等帧更新回调（Update）完成后再读取结果。例如目标已在本帧移动，摄像机（Camera）随后更新跟随位置。

组件执行顺序的配置范围见 [[#脚本执行顺序/Script Execution Order|脚本执行顺序（Script Execution Order）]]。

## 最小验证示例/Lifecycle Verification Example

在新场景中，用游戏对象 → 创建空对象（GameObject → Create Empty）创建一个活动对象。将下面的脚本保存为 `LifecycleProbe.cs`，通过添加组件（Add Component）挂上，并保持组件已启用。

```csharp
using UnityEngine;

public class LifecycleProbe : MonoBehaviour
{
    private void Awake()
    {
        Debug.Log("Awake");
    }

    private void OnEnable()
    {
        Debug.Log("OnEnable");
    }

    private void Start()
    {
        Debug.Log("Start");
    }

    private void OnDisable()
    {
        Debug.Log("OnDisable");
    }
}
```

1. 进入运行模式（Play Mode）。在默认场景重载设置下，控制台（Console）中该组件依次输出 `Awake`、`OnEnable`、`Start`。
2. 取消检查器（Inspector）里该组件的启用勾选，观察新增的 `OnDisable` 日志。
3. 再勾选组件。控制台（Console）新增一条 `OnEnable`，此前的初始化流程在同一个实例上已经完成。

## 脚本执行顺序/Script Execution Order

项目设置中的脚本执行顺序（Script Execution Order）用于配置不同脚本类型的执行先后。同一类型的不同实例各自触发回调。需要确保某个对象在另一对象之前准备好时，可以显式传入依赖，并在依赖可用后调用初始化方法。

资料依据为 Unity 2021.3 的脚本行为基类（MonoBehaviour）、事件函数执行顺序（Order of Execution for Event Functions）和各回调的脚本 API。
