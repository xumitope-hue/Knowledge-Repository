---
domain: CSharp
type: concept
status: done
tags: [CSharp, 编程基础]
---

# 字典/Dictionary

假设你保存了一万名玩家的积分，现在要查玩家 `"Ada"` 考了多少分。如果只用 [[CSharp/13 列表 - List|列表（List）]] 存，你只能从索引 `0` 开始一个个往后翻，最坏情况要翻一万次才能找到；更麻烦的是，列表的索引只能是 `0, 1, 2...` 这样的连续整数，没法直接用 `"Ada"` 这个名字当作索引去查。

**字典（`Dictionary<TKey, TValue>`）**就像一本**“按名字查找的手机通讯录”**（或者现实中的词典）：每条记录都由一个**键（Key，如人名、物品编号）**和一个对应的**值（Value，如电话号码、积分）**配对组成。只要你给出唯一的键，字典几乎能在瞬间（接近常数时间）直接定位到对应的值，不用从头到尾挨个翻找。

- **什么时候用**：当你需要通过某种唯一标识（名字、ID、坐标等）快速查找、修改或统计对应数据时，就用 `Dictionary<TKey, TValue>`。

使用 `Dictionary<TKey, TValue>` 前，通常在文件顶部导入命名空间 `using System.Collections.Generic;`。本文所有示例均为纯 C# 代码，带有完整 `class Program` 和 `Main`，可直接放进 C# 控制台应用（Console Application）的 `Program.cs` 中运行。

## 添加与查找/Add, ContainsKey, and TryGetValue

字典有两个泛型类型参数：`TKey` 指定“键的类型”，`TValue` 指定“值的类型”。例如 `Dictionary<string, int>` 表示“用 `string` 当键，查对应的 `int` 值”。

字典有一条铁律：**同一个字典里，键（Key）必须是唯一的，不能重复**（但不同的键可以对应相同的值，比如两个玩家分数都是 `100`）。

下面是 `Dictionary<TKey, TValue>` 最常用的属性与方法（调用对象均为字典实例）：

| 成员 | 参数 | 返回值 | 作用与边界 |
| --- | --- | --- | --- |
| `Count`（属性） | 无 | `int` | 返回当前存储的键值对总数。 |
| `Add(TKey key, TValue value)` | 键 `key`、值 `value` | `void`（无） | 添加一条新记录。**边界**：若 `key` **已经存在**，立刻抛出 `ArgumentException`；若 `key` 为 `null`，抛出 `ArgumentNullException`。 |
| `dict[key] = value`（索引器写入） | 键 `key`、值 `value` | 无（赋值语句） | 若 `key` 不存在则**新增**记录；若 `key` 已存在则**覆盖更新**旧值，不会因重复键报错。 |
| `dict[key]`（索引器读取） | 键 `key` | `TValue` | 直接读取对应的值。**边界**：若 `key` **不存在**，立刻抛出 `KeyNotFoundException`。 |
| `ContainsKey(TKey key)` | 键 `key` | `bool` | 判断字典里是否包含该键，存在返回 `true`，否则返回 `false`。 |
| `TryGetValue(TKey key, out TValue value)` | 键 `key`、输出参数 `out value` | `bool` | **最推荐的安全查找方式**：找到则返回 `true` 并把结果写入 `value`；没找到则返回 `false` 并把 `value` 设为类型默认值，绝不抛异常。 |
| `Remove(TKey key)` | 键 `key` | `bool` | 删除指定键的记录；删除成功返回 `true`，键原本就不存在则返回 `false`（不报错）。 |

完整可运行示例：

```csharp
using System;
using System.Collections.Generic;

class Program
{
    static void Main()
    {
        var scores = new Dictionary<string, int>();

        // 1. Add 新增记录
        scores.Add("Ada", 3);

        // 2. 索引器赋值：键不存在时新增，键已存在时更新
        scores["Lin"] = 10;
        scores["Ada"] = 8; // 把 Ada 的分数从 3 更新为 8

        // 3. 安全查找：用 TryGetValue 一次完成“检查是否存在 + 取出值”
        if (scores.TryGetValue("Ada", out int adaScore))
        {
            Console.WriteLine($"Ada: {adaScore}");
        }

        // 4. 检查键是否存在
        Console.WriteLine($"Has Kai: {scores.ContainsKey("Kai")}");

        // 5. 遍历字典中的每一组键值对（KeyValuePair<string, int>）
        foreach (var pair in scores)
        {
            Console.WriteLine($"{pair.Key} -> {pair.Value}");
        }
    }
}
```

**代码说明**：
- `scores.TryGetValue("Ada", out int adaScore)` 用到了输出参数（`out`），它只需查一次字典就能同时告诉你“有没有”和“值是多少”，比先 `ContainsKey` 再 `scores["Ada"]` 更高效也更安全。关于 `out` 参数的详细规则，见 [[CSharp/09 方法 - Methods#参数传递/Parameter Passing|参数传递（Parameter Passing）]]。
- 遍历字典时，`foreach` 每次取出的 `pair` 包含两个属性：`pair.Key`（键）和 `pair.Value`（值）。

**预期输出**：
```text
Ada: 8
Has Kai: False
Ada -> 8
Lin -> 10
```

## 新手常见误区/Common Pitfalls

1. **用 `Add` 添加重复的键导致崩溃**：如果 `"Ada"` 已经在字典里了，再次调用 `scores.Add("Ada", 5)` 会立刻抛出 `ArgumentException`。如果你想实现“没有就添加、有了就覆盖”，直接写 `scores["Ada"] = 5;`；如果确实只想在不存在时添加，先用 `ContainsKey` 检查。
2. **不检查就直接写 `scores["不存在的键"]`**：索引器读取遇到不存在的键时，**不会**返回 `0` 或 `null`，而是直接抛出 `KeyNotFoundException` 崩溃。不确定键在不在时，一律优先使用 `TryGetValue`。
3. **把 `null` 当作键放进字典**：C# 的 `Dictionary<TKey, TValue>` 不允许键为 `null`，传入 `null` 键会抛出 `ArgumentNullException`（但**值**可以是 `null`，例如 `Dictionary<string, string>` 里允许把值设为 `null`）。
4. **忽略字符串键的大小写敏感性**：默认情况下，`"Ada"` 和 `"ada"` 会被字典当成**两个完全不同的键**。查找时大小写不一致会导致查不到。
5. **依赖字典的遍历顺序**：虽然刚加完几条数据时遍历顺序看起来像插入顺序，但只要发生过删除和再插入，顺序就可能不再严格等于插入顺序。如果需要严格按顺序存放，请使用 [[CSharp/13 列表 - List|列表（List）]]。

资料依据为 Microsoft Learn 的 `Dictionary<TKey, TValue>` 文档。
