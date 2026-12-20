---
domain: Unity
type: concept
status: done
tags: [Unity, 游戏引擎]
---

# 检查器序列化/Inspector Serialization

写游戏时，我们经常要反复微调数值（比如角色移动速度、生命值上限）或者指定关联对象（比如“主角手里拿的是哪张图片”、“敌人死后生成哪个掉落物”）。如果每次调个数字都要改 C# 代码、等编译、再运行，效率会非常低；而且如果把同一个脚本挂在两个敌人身上，它们也无法拥有不同的血量。

Unity 提供的**字段序列化（Field Serialization）**机制解决了这个问题：它能把脚本里的字段暴露到检查器（Inspector）面板上，让你直接输入数字或拖入对象，并且把这些配置自动保存到场景或预制件文件里。

**何时需要它**：只要希望策划或自己在编辑器面板里直接调参数、拖拽绑定场景对象或项目资源，就应该使用检查器序列化（Inspector Serialization）。

**适用版本与前置条件**：本文基于 Unity 2021.3，无需额外扩展包。阅读前建议先熟悉 [[Unity/03 游戏对象与组件 - GameObjects and Components|游戏对象与组件（GameObjects and Components）]] 和 [[Unity/06 脚本生命周期 - MonoBehaviour Lifecycle|脚本生命周期（MonoBehaviour Lifecycle）]]。

## 序列化字段与检查器引用/Serialized Fields and Inspector References

在 C# 中，为了让代码安全，类里面的变量（字段 Field）通常习惯设为私有（`private`），防止别的脚本随便篡改。但默认情况下，Unity 只会自动序列化**公开的非静态字段（`public`）**。

如果既想**在代码里保持 `private` 封装**，又想**让 Unity 在检查器（Inspector）里显示并保存它**，最佳做法是在字段前面加上序列化字段特性（`[SerializeField]`）：

| 字段声明与用途 | 在检查器里怎么填 / 拖什么 |
| --- | --- |
| `[SerializeField] private float moveSpeed = 5f;` 调数值参数 | 直接在输入框打字，或在字段名上按住鼠标左右拖动调数。 |
| `[SerializeField] private Transform target;` 绑定场景里的某个目标 | 从层级窗口（Hierarchy）拖入任意游戏对象（Unity 会自动提取它的 `Transform`）。 |
| `[SerializeField] private Sprite icon;` 绑定一张 2D 图片 | 从项目窗口（Project）拖入精灵资源（Sprite）。 |
| `[SerializeField] private GameObject template;` 绑定运行时生成的模板 | 从项目窗口（Project）拖入预制件资源（Prefab）。 |

- **类型决定槽位能接收什么**：槽位只接受与声明类型匹配的对象或资源。例如 `Sprite` 槽位不能拖进音频文件。
- **`GameObject` 的双重来源**：`GameObject` 类型的字段既可以拖场景里的对象，也可以拖项目窗口里的预制件（Prefab），开发者应通过清晰的变量命名（如 `enemyPrefab` vs `sceneDoor`）区分职责。
- **支持的类型边界**：Unity 内置支持序列化基础类型（`int`、`float`、`bool`、`string`）、Unity 常用结构（`Vector2`、`Vector3`、`Color`）、数组与 `List<T>`，以及继承自 `UnityEngine.Object` 的引用（如 `GameObject`、`Transform`、`Sprite`、自定义 `MonoBehaviour` 脚本）。静态字段（`static`）、只读字段（`readonly`）和普通 C# 属性（`{ get; set; }`）不会被检查器直接序列化显示。

## 从检查器验证引用/Verifying References in the Inspector

按下面步骤亲手体验一次“写脚本 → 面板拖拽绑定 → 运行验证”的完整流程：

1. 新建脚本 `InspectorBindingDemo.cs`，写入以下代码并保存：

```csharp
using UnityEngine;

public class InspectorBindingDemo : MonoBehaviour
{
    [SerializeField] private Transform target;
    [SerializeField, Min(1)] private int sampleCount = 2;

    private void Start()
    {
        if (target != null)
        {
            Debug.Log("已绑定目标：" + target.name + "，数量：" + sampleCount, this);
        }
        else
        {
            Debug.LogWarning("尚未在检查器里绑定 Target！", this);
        }
    }
}
```

2. 在场景中创建一个空对象 `Binder`，挂上 `InspectorBindingDemo` 脚本。
3. 选中 `Binder`，观察检查器（Inspector）：你会看到自动美化过的字段名 `Target`（槽位显示 `None (Transform)`）和 `Sample Count`（默认值 `2`）。
4. 从层级窗口（Hierarchy）把 `Main Camera` 拖进 `Target` 槽位中松手。
5. 点击播放按钮（Play）进入运行模式（Play Mode），查看控制台（Console）。

**预期结果**：控制台输出 `已绑定目标：Main Camera，数量：2`。如果第 4 步故意不拖，控制台则会输出黄色警告 `尚未在检查器里绑定 Target！`。

## 设置数值下限/Min Attribute

有些参数在逻辑上绝对不能为负数或 0（比如生成数量、生命上限、冷却时间）。可以在字段上叠加最小值特性（`[Min(数值)]`）来给检查器（Inspector）加一道防呆护栏：

- **整数用法**：`[SerializeField, Min(1)] private int sampleCount = 2;`（检查器里最小只能输入 `1`）。
- **浮点数用法**：`[SerializeField, Min(0.01f)] private float interval = 0.5f;`（注意浮点数要加 `f` 后缀）。
- **动手验证**：选中上面挂了脚本的 `Binder`，在检查器里把 `Sample Count` 改成 `-5` 并按回车，界面会立刻把它自动拉回到 `1`。
- **重要边界**：`[Min]` **只在检查器面板输入时生效**。如果你在 C# 代码里直接写 `sampleCount = -10;`，它是不会拦截的；代码赋值需要自己用 `Mathf.Max(1, value)` 按业务规则兜底。

## 新手常见误区/Common Pitfalls

- **挂好脚本后去改代码里的默认值，发现检查器里的数字没变**：这是初学者最常困惑的现象！脚本一旦挂载到对象上，检查器就已经把当时的数值序列化存进场景里了；之后你再把代码里的 `= 2` 改成 `= 10`，**不会**覆盖场景里已经存好的 `2`。必须直接在检查器里修改，或点击组件右上角三个点选重置（Reset）才能刷新为新默认值。
- **忘记给槽位拖拽对象，运行时报红 `NullReferenceException`**：声明了 `[SerializeField] private Transform target;` 只是开了一个空槽位（`None`），必须手动在检查器里把目标拖进去，或者在脚本里像上例那样做好 `if (target != null)` 判空。
- **把 `[SerializeField]` 写在了 C# 属性（Property）上**：例如 `[SerializeField] public int Hp { get; set; }` 会提示特性无效，因为 `SerializeField` 只能加在字段（Field）上。

资料依据为 Unity 2021.3 的 Script Serialization、SerializeField 与 MinAttribute 脚本 API。
