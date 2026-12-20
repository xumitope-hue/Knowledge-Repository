---
domain: CSharp
type: concept
status: done
tags: [CSharp, 编程基础]
---

# 列表/List

在 [[CSharp/06 数组 - Arrays|数组（Arrays）]] 中，我们学过数组在创建时长度就固定死了——如果建了一个长度为 `3` 的数组，突然要放第 `4` 个元素，就只能手动 `new` 一个更大的新数组再把旧数据全部搬过去，非常麻烦。

**列表（`List<T>`）**就像一本**“可随时加页、撕页的活页笔记本”**：它和数组一样按顺序存放同一类型的元素，支持用从 `0` 开始的下标瞬间找到任意一项；不同的是，你可以随时往里追加新元素或删除旧元素，它会在后台自动帮你扩容，不用自己操心容量不够的问题。

- **什么时候用**：当你需要按顺序保存一组同类型数据，且数据数量会动态增加或减少（如背包里的物品、关卡里的敌人列表、搜出来的路径节点）时，优先用 `List<T>`。

使用 `List<T>` 前，通常在文件顶部导入命名空间 `using System.Collections.Generic;`。本文所有示例均为纯 C# 代码，带有完整 `class Program` 和 `Main`，可直接放进 C# 控制台应用（Console Application）的 `Program.cs` 中运行。

## 添加、按索引读取和反转/Adding, Indexing, and Reversing

列表里的位置编号叫做**索引（Index）**，从 `0` 开始计数。当前保存了多少个元素，由只读属性 `Count` 表示。因此，只要列表不为空（`Count > 0`），合法索引范围就是 `0` 到 `Count - 1`，最后一个元素的索引是 `Count - 1`。

下面是 `List<T>` 最常用的属性与方法（调用对象均为 `List<T>` 实例）：

| 成员 | 参数 | 返回值 | 作用与边界 |
| --- | --- | --- | --- |
| `Count`（属性） | 无 | `int` | 返回当前元素总数。空列表的 `Count` 为 `0`。 |
| `Add(T item)` | 要添加的元素 `item` | `void`（无） | 把元素追加到列表**末尾**，`Count` 加 1。 |
| `list[index]`（索引器） | 整数位置 `index` | `T`（读取）或赋值修改 | 读取或改写指定位置的元素。**边界**：若 `index < 0` 或 `index >= Count`，抛出 `ArgumentOutOfRangeException`。 |
| `Remove(T item)` | 要移除的值 `item` | `bool` | 移除列表中**第一个**匹配的元素；找到并移除返回 `true`，没找到返回 `false`。 |
| `RemoveAt(int index)` | 要移除的位置 `index` | `void`（无） | 移除指定位置的元素，后面的元素自动往前补位。**边界**：索引越界抛出 `ArgumentOutOfRangeException`。 |
| `Reverse()` | 无 | `void`（无） | **原地反转**当前列表的元素顺序（直接改动原列表，不生成新列表）。 |
| `Clear()` | 无 | `void`（无） | 清空所有元素，清空后 `Count` 变为 `0`。 |

注意区分一对容易混淆的状态：
- **空列表（Empty List）**：例如 `new List<int>()`，列表对象**真实存在**，只是里面有 `0` 个元素，访问 `Count` 会安全返回 `0`。
- **空引用（`null`）**：例如 `List<int> numbers = null;`，压根**没有创建列表对象**，此时访问 `numbers.Count` 或调用 `numbers.Add(1)` 会立刻抛出 `NullReferenceException`。

完整可运行示例：

```csharp
using System;
using System.Collections.Generic;

class Program
{
    static void Main()
    {
        // 创建列表并用集合初始化器放入初始元素 2
        var numbers = new List<int> { 2 };

        // 追加元素 5 到末尾，此时列表为 [2, 5]
        numbers.Add(5);
        Console.WriteLine($"Count: {numbers.Count}");

        // 原地反转，此时列表变为 [5, 2]
        numbers.Reverse();
        Console.WriteLine($"First: {numbers[0]}");

        // 如需逐个读取所有元素，可用 foreach 遍历
        foreach (int n in numbers)
        {
            Console.WriteLine($"Item: {n}");
        }
    }
}
```

**代码说明**：
- `new List<int> { 2 }` 先创建空列表再自动把 `2` 加进去。
- `numbers.Reverse()` 没有返回值，它直接把 `numbers` 内部的 `[2, 5]` 翻转成 `[5, 2]`，所以随后读 `numbers[0]` 得到的是 `5`。
- 按顺序逐个访问所有元素时，可使用 [[CSharp/08 循环语句 - Loops#遍历集合/foreach Loop|集合遍历（foreach）]]。

**预期输出**：
```text
Count: 2
First: 5
Item: 5
Item: 2
```

## 只读列表接口/IReadOnlyList

有时候你想把自己的列表交给别人查看（比如让界面模块读取背包内容去显示），但**不希望对方顺手调用 `Add`、`Remove` 或 `Clear` 把你的数据改乱**。这时可以把方法参数或返回类型声明为**只读列表接口（`IReadOnlyList<T>`）**。

`IReadOnlyList<T>` 只暴露两样东西：
1. 只读数量 `Count`；
2. 只读索引器 `this[int index]`（以及支持 `foreach` 遍历）。
它没有 `Add`、`Remove`、`Clear` 等任何修改方法。

```csharp
using System;
using System.Collections.Generic;

class Program
{
    // 参数接收 IReadOnlyList<int>：方法内部只能读，不能调用 Add/Clear
    static void PrintAll(IReadOnlyList<int> items)
    {
        for (int i = 0; i < items.Count; i++)
        {
            Console.WriteLine($"[{i}] = {items[i]}");
        }
        // items.Add(99); // 编译错误：IReadOnlyList<int> 没有 Add 方法
    }

    static void Main()
    {
        var scores = new List<int> { 10, 20 };
        PrintAll(scores); // List<int> 实现了 IReadOnlyList<int>，可以直接传入

        // 持有原 List<int> 引用的代码依然可以修改它
        scores.Add(30);
        Console.WriteLine($"Updated Count: {scores.Count}");
    }
}
```

**重要边界**：
- `IReadOnlyList<T>` 提供的是**“只读视角”**，而不是“复制一份冻结副本”。`PrintAll` 和 `Main` 看到的是同一个列表对象；只要持有原始 `List<int>` 的代码修改了它，通过 `IReadOnlyList<int>` 读到的内容也会同步变化。

**预期输出**：
```text
[0] = 10
[1] = 20
Updated Count: 3
```

## 新手常见误区/Common Pitfalls

1. **访问越界索引**：把 `numbers[numbers.Count]` 当成最后一个元素去读，或者对空列表直接读 `numbers[0]`，都会立刻抛出 `ArgumentOutOfRangeException`。读取前一定要确认 `index >= 0 && index < numbers.Count`。
2. **在 `foreach` 遍历列表时执行 `Add` 或 `Remove`**：C# 禁止在 `foreach` 遍历期间增删列表元素，否则运行时会立刻抛出 `InvalidOperationException`（集合已修改）。如果需要在遍历时删除元素，请改用**倒序 `for` 循环**（从 `Count - 1` 递减到 `0`），或者先记下要删的元素，遍历结束后再统一删除。
3. **把数组的 `Length` 错写成列表的 `Length`**：数组用 `arr.Length`，列表用 `list.Count`，两者名字不同。
4. **误以为 `list.Reverse()` 会返回一个新列表**：`List<T>.Reverse()` 返回类型是 `void`，它是直接改动原列表的。写成 `var reversed = list.Reverse();` 会编译报错。
5. **只声明变量忘了 `new`**：写了 `List<int> items;` 却没写 `= new List<int>();`，直接调用 `items.Add(1)` 会因为对象是 `null` 而抛出 `NullReferenceException`。

资料依据为 Microsoft Learn 的 `List<T>` 和 `IReadOnlyList<T>` 文档。
