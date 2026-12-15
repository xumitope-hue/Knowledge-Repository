# 检查器序列化/Inspector Serialization

## 做两张登记卡，给每张填不同的人/Assign Two Different Actors

在练习场景准备三个空物体，分别叫 Routes、A、B。找到本页的 `RouteList.cs`，把完整脚本挂在 Routes 上。等右侧可以展开 Routes 数组，再把 Size 设成 2。

展开 Element 0，把 A 从 Hierarchy 拖给 Actor。展开 Element 1，把 B 拖给 Actor。保存场景，重开一次，重新点两个 Actor 引用，观察窗口定位的是谁。

> [!tip]- 结果没对上时，先看这里
> 两个位置都是 A 时，先手动重新指定第二个。数组增加长度时可能带入旧内容。看到 None 表示尚未指定对象，看到 Missing 时沿引用检查原对象是否已丢失。

检查器（Inspector）里的可编辑字段适合设置参数、连接场景对象和绑定项目资源。使用字段序列化（Field Serialization）来保存这些配置。

## 序列化字段与检查器引用/Serialized Fields and Inspector References

用序列化字段特性（SerializeField）标记受支持的私有字段，Unity 可以保存字段上的值或对象引用，并在检查器（Inspector）中呈现可编辑的槽位。

| 字段与用途 | 选择对象 |
| --- | --- |
| `[SerializeField] private Transform target;` 绑定场景目标 | 从层级窗口（Hierarchy）拖入有变换组件（Transform）的对象。 |
| `[SerializeField] private Sprite icon;` 绑定图片 | 从项目窗口（Project）拖入精灵资源（Sprite）。 |
| `[SerializeField] private GameObject template;` 绑定运行时实例化用的模板 | 从项目窗口（Project）拖入预制件资源（Prefab）。 |

声明的类型决定可接受的引用。`GameObject` 字段也能接收场景对象，使用者应根据该字段的职责选择来源。这里的特性（SerializeField）用于字段（Field），代码内访问范围仍由 `private` 控制。 Unity 会保存符合条件的公开非静态字段（Public Non-static Field）。需要保留私有访问范围时，可以用序列化字段特性（SerializeField）标记符合条件的字段。

## 从检查器验证引用/Verifying References in the Inspector

挂载脚本后在检查器（Inspector）找到字段槽，按声明类型选择合适对象。绑定场景引用时，从层级窗口（Hierarchy）拖入对象。绑定项目资源时，从项目窗口（Project）拖入对应资源。进入运行模式（Play Mode）后，可在首次启动回调（Start）输出引用的名字来确认绑定结果。

## 设置数值下限/Min Attribute

最小值特性（Min）用于给检查器（Inspector）中的整数和浮点数字段设置输入下限。例如 `[SerializeField, Min(1)] private int sampleCount = 2;` 保存字段值，并把检查器里的最小值设为 `1`。浮点数可以写成 `[Min(0.01f)]`。

要核对设置，可挂载脚本后通过检查器给示例字段输入低于下限的值，确认界面把它限制在最小值。代码直接赋值时，需要在赋值处按业务规则检查或限制输入。

资料依据为 Unity 2021.3 的 SerializeField 和 MinAttribute 脚本 API。

## 在检查器编辑一组记录/Serializable Records

需要给多个对象分别保存一组参数时，可以对普通 C# 类标注 [System.Serializable]，在 MonoBehaviour 中声明该类型的公开数组。Unity 使用受支持的字段进行序列化。脚本写在 RouteList.cs 中，挂到空对象，再在 Inspector 展开 routes，设置 Size 为 2，分别拖入两个 Transform，在各自的 corners 中输入不同坐标。保存场景后重开，两组配置都应保留。

```csharp
using UnityEngine;

[System.Serializable]
public class RouteRecord
{
    public Transform actor;
    public Vector3Int[] corners;
}

public class RouteList : MonoBehaviour
{
    public RouteRecord[] routes;
}
```

普通类保存这条记录的数据，Transform 保存对场景对象的引用。数组扩容可能复制最后一项，检查是否意外引用了同一角色。运行时修改字段通常不会在退出 Play 后留在场景里。
