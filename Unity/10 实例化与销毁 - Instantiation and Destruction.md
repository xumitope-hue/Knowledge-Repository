---
domain: Unity
type: concept
status: done
tags: [Unity, 游戏引擎]
---

# 实例化与销毁/Instantiation and Destruction

在玩游戏时，很多东西并不是一开始就摆死在场景里的：玩家按下开火键要凭空射出一颗子弹，每隔三秒要在地图边缘刷出一只怪物；而子弹击中墙壁后需要立刻消失，敌人阵亡后也要从场景里清理掉，否则内存会被越积越多的废弃对象撑爆。

在 Unity 中，**运行时动态创建对象**叫做**实例化（Instantiate）**，**运行时移除对象**叫做**销毁（Destroy）**。它们通常和 [[Unity/09 预制件 - Prefabs|预制件（Prefabs）]] 搭配使用：先在编辑模式做好模板，再在运行模式用代码按需生成和清理。

**何时需要它**：生成子弹、掉落物、动态刷怪、弹出特效，以及在物体完成使命后把它从场景中移除时使用。

**适用版本与前置条件**：本文基于 Unity 2021.3，无需额外扩展包。阅读前建议先完成 [[Unity/07 检查器序列化 - Inspector Serialization|检查器序列化（Inspector Serialization）]] 和 [[Unity/09 预制件 - Prefabs|预制件（Prefabs）]]。

## 运行时实例化/Instantiate

`Instantiate` 方法会根据你传入的原对象（通常是预制件资源，也可以是场景中已有的对象）克隆出一份全新的副本放进当前场景。

### 常用 API 说明/Instantiate API Reference

最常用的重载签名是：`Instantiate(original, position, rotation)`
- **调用对象**：静态方法 `Object.Instantiate`；在继承自 `MonoBehaviour` 的脚本里可以直接写 `Instantiate(...)`。
- **参数 1（`T original`）**：要克隆的模板（例如 `GameObject` 预制件，或某个组件引用）。
- **参数 2（`Vector3 position`）**：新对象诞生时的**世界坐标**。
- **参数 3（`Quaternion rotation`）**：新对象诞生时的**世界旋转**。不需要旋转时，直接传单位四元数 `Quaternion.identity`（代表零旋转 `(0, 0, 0)`）。
- **可选参数 4（`Transform parent`）**：如果想让新生成的对象直接挂在某个父对象下面，可以传第 4 个参数 `parent`。
- **返回值**：返回刚创建好的新对象引用（类型与 `original` 一致）。**注意**：一定要用变量接住返回值，才能紧接着对新生成的对象做初始化（改名字、设速度等）。
- **边界行为**：`Instantiate` 会完整复制模板的所有组件、属性值和子对象；如果模板本身处于未激活状态，克隆出的副本一开始也是未激活的。

### 动手验证/Hands-On Verification

1. 先按 [[Unity/09 预制件 - Prefabs|预制件（Prefabs）]] 准备一个带精灵渲染器（Sprite Renderer）的预制件（例如 `Coin.prefab`）。
2. 在场景中创建一个空对象 `Spawner`，把它的 `Position` 设为 `(2, 1, 0)`。
3. 新建脚本 `SpawnTemplate.cs`，写入以下代码并挂载到 `Spawner` 上：

```csharp
using UnityEngine;

public class SpawnTemplate : MonoBehaviour
{
    [SerializeField] private GameObject template;

    private void Start()
    {
        if (template == null)
        {
            Debug.LogWarning("请先在检查器里拖入预制件模板！", this);
            return;
        }

        // 在 Spawner 自身的世界位置生成一份零旋转副本
        GameObject instance = Instantiate(template, transform.position, Quaternion.identity);
        Debug.Log("已生成对象：" + instance.name, instance);

        // 3 秒后自动销毁刚生成的副本
        Destroy(instance, 3f);
    }
}
```

4. 选中 `Spawner`，把项目窗口（Project）中的 `Coin.prefab` 拖进检查器（Inspector）的 `Template` 槽位。
5. 点击播放按钮（Play）进入运行模式（Play Mode）。

**预期结果**：
- 层级窗口（Hierarchy）立刻多出一个名为 `Coin(Clone)` 的对象，出现在 `(2, 1, 0)` 位置，控制台（Console）输出 `已生成对象：Coin(Clone)`。
- 等待 3 秒后，`Coin(Clone)` 自动从层级窗口（Hierarchy）和画面中消失。

## 运行时销毁/Destroy

`Destroy` 方法用于安排移除场景中的游戏对象或单个组件。

- **调用对象**：静态方法 `Object.Destroy`；在 `MonoBehaviour` 脚本里直接写 `Destroy(...)`。
- **参数 1（`Object obj`）**：要销毁的目标对象或组件。
  - `Destroy(gameObject)`：销毁**当前整个游戏对象以及它的全部子对象**。
  - `Destroy(this)`：**只移除当前这一份脚本组件**，游戏对象本身和其他组件（如图片渲染器）还会留在场景里！
- **参数 2（`float t = 0.0f`）**：可选的延迟销毁秒数（例如 `Destroy(instance, 3f)` 表示 3 秒后销毁）。
- **返回值**：无（`void`）。
- **执行时机边界**：调用 `Destroy(obj)` **并不会在这一行代码瞬间把对象删掉**，而是给它贴上“待销毁”标签，由 Unity 在**当前帧的更新循环结束后、画面渲染之前**统一执行真正的销毁（同时触发 `OnDisable` 和 `OnDestroy`）。

## 新手常见误区/Common Pitfalls

- **误把预制件资源（Prefab Asset）本身传给 `Destroy()`**：比如写成了 `Destroy(template)` 而不是 `Destroy(instance)`！Unity 会直接报错阻止你销毁项目资产（`Destroying assets is not permitted to avoid data loss`）。**永远只销毁场景里实例化出来的副本，不要销毁模板本身**。
- **想删整个物体，却写成了 `Destroy(this)`**：`this` 指的是当前 C# 脚本组件自己，不是游戏对象！删物体必须写 `Destroy(gameObject)`。
- **调用 `Destroy(obj)` 后立刻在下一行判断 `obj == null`**：因为真正销毁要等到当前帧末尾，紧挨着下一行代码时对象依然存在、`obj == null` 仍为 `false`。不要在同一帧里依赖销毁后的结果。
- **忘记保存 `Instantiate` 的返回值，误去修改 `template`**：如果你写了 `Instantiate(template, ...);` 没接返回值，后面又去改 `template.transform.position`，改的其实是项目里的模板，而不是刚生成出来的场景副本！

资料依据为 Unity 2021.3 的 Object.Instantiate、Object.Destroy 与运行时实例化预制件手册。
