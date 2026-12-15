# 实例化与销毁/Instantiation and Destruction

## 为什么按一次 Play 就多出一个名字/Identify the New Instance

先做一个叫 Block 的 [[Codex output/Unity/09 预制件 - Prefabs#预制件与实例/Prefabs and Instances|预制件]]。再建空物体 Spawner，放到 `(2,0,0)`。给它挂本页的 `SpawnTemplate.cs`，从 Project 把 Block 资源拖到 Template。

脚本里的 `= null` 表示最初还没有指定模板。把资源拖进 Template 并保存时，Unity 会记录你选的引用，运行时会读到它。

运行后打开 Hierarchy，找 `Block(Clone)`。在 Console 点击对应日志，检查定位到的是新对象。选中它，看 X 是否为 2。停止后，运行时的副本消失，Project 里的模板仍留着。

> [!tip]- 结果没对上时，先看这里
> 若画面只看见一块，先在 Hierarchy 数对象，排除重叠。若提示模板未赋值，停止后重新检查 Spawner 上 Template 右侧是否仍是 None。

在运行时创建副本、决定对象放在哪里，或移除一个对象，都属于对象生命周期的操作。可复用模板的制作见 [[Codex output/Unity/09 预制件 - Prefabs|预制件（Prefabs）]]。

## 运行时实例化/Instantiate

实例化方法（Instantiate）根据传入的原对象创建副本，并返回新对象的引用（Reference）。常用重载接收对象、世界坐标和世界旋转。用单位四元数（Quaternion.identity）作为旋转参数，指定新对象的世界旋转为零旋转。

把下面的脚本保存为 `SpawnTemplate.cs`，通过添加组件（Add Component）挂到空对象（Empty GameObject）上。把项目窗口（Project）中的任意预制件拖到检查器（Inspector）的模板字段（Template）中。可以用一个含精灵渲染器（Sprite Renderer）的对象制作模板。

```csharp
using UnityEngine;

public class SpawnTemplate : MonoBehaviour
{
    [SerializeField] private GameObject template = null;

    private void Start()
    {
        GameObject instance = Instantiate(template, transform.position, Quaternion.identity);
        Debug.Log(instance.name, instance);
    }
}
```

进入运行模式（Play Mode）后，层级窗口（Hierarchy）会多出一个对象，其位置等于挂脚本的对象。控制台（Console）会输出新对象的名字。实例化方法（Instantiate）会随模板复制其组件、属性和子对象。若模板的游戏对象（GameObject）处于非活动状态，返回的副本也以该状态开始。

## 运行时销毁/Destroy

销毁方法（Destroy）接收要移除的对象或组件。`Destroy(gameObject)` 会安排销毁当前对象及其子对象，`Destroy(this)` 会安排移除当前脚本组件。调用后，实际移除在当前更新循环结束后、渲染之前进行，也可以通过第二个参数指定延迟秒数。

资料依据为 Unity 2021.3 的 Object.Instantiate、Object.Destroy 与运行时实例化预制件手册。
