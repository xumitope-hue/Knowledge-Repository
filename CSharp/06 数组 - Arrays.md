---
domain: CSharp
type: concept
status: done
tags: [CSharp, 编程基础]
---

# 数组/Arrays

假设你要记录一个班级 5 个学生的成绩，如果全用单个变量来存，就得写 `score1`、`score2`、`score3`、`score4`、`score5`；要是变成 100 个学生，代码根本没法维护，也没法统一求总分或找最高分。

**数组（Array）**就是为了解决“批量存放多个同类型数据”而生的。你可以把它想象成一排连在一起、编好号的储物柜：
- **所有柜子装的是同一种类型的数据**（比如全是 `int`，或全是 `string`）。
- **柜子的总数量在创建时就固定下来**，不能直接增加或删掉一个柜子（如果后续需要动态增删元素，可以学习 [[CSharp/13 列表 - List|列表（List）]]）。
- **编号从 `0` 开始**（称为**索引（Index）**），而不是从 `1` 开始！如果一共有 3 个柜子，它们的索引分别是 `0`、`1`、`2`，最后一个有效索引总是 `长度 - 1`。

本文所有示例均为纯 C# 代码，可直接放进 C# 控制台应用（Console Application）的 `Program.cs` 中运行。

## 创建与访问/Creation and Access

声明一个数组时，在元素类型后面加上方括号 `[]`，例如 `int[]` 表示“整数数组”，`string[]` 表示“字符串数组”。常见创建方式有两种：

1. **直接给出初始元素**：`int[] quantities = { 2, 4, 6 };`（编译器会自动数出长度是 `3`）。
2. **先按长度开空柜子，稍后再填值**：`int[] scores = new int[3];`（创建 3 个位置，里面的值全部初始化为该类型的默认值，对 `int` 来说就是 `0`）。

读写某个位置的元素时，用 `数组名[索引]`；查看数组总共有多少个位置，读取只读属性 `Length`：
- **调用对象**：具体的数组变量（如 `quantities.Length`）。
- **返回值**：`int`，表示数组的元素总数。
- **边界**：对 `null` 数组访问 `Length` 会抛 `NullReferenceException`；访问小于 `0` 或大于等于 `Length` 的索引会抛**索引越界异常（IndexOutOfRangeException）**。

### 最小可运行示例/Minimal Runnable Example

```csharp
using System;

class Program
{
    static void Main()
    {
        // 1. 创建并初始化包含 3 个整数的数组（索引为 0、1、2）
        int[] quantities = { 2, 4, 6 };

        // 2. 修改第 2 个元素（索引是 1，不是 2！）
        quantities[1] = 8;

        // 3. 读取长度和指定位置的元素
        Console.WriteLine(quantities.Length);  // 3
        Console.WriteLine(quantities[0]);      // 2（第 1 个）
        Console.WriteLine(quantities[1]);      // 8（第 2 个）
        Console.WriteLine(quantities[2]);      // 6（最后一个，索引 = Length - 1）

        // 4. 先指定长度创建，元素自动为默认值 0
        int[] emptySlots = new int[2];
        Console.WriteLine(emptySlots[0]);      // 0
    }
}
```

**代码说明**：
- `quantities[1] = 8;` 改的是第 2 个元素（原来的 `4` 变成了 `8`）。
- 最后一个元素的索引是 `quantities.Length - 1`，即 `2`。如果你尝试写 `quantities[3]`，程序会在运行时直接报错崩溃。

**预期输出**：
```text
3
2
8
6
0
```

## 引用与遍历/References and Iteration

数组（Array）是**引用类型（Reference Type）**（概念回顾见 [[CSharp/01 数据类型 - Data Types#值类型与引用类型/Value and Reference Types|值类型与引用类型（Value and Reference Types）]]）。把一个数组变量赋给另一个变量，并不会复制出一份新数组，而是让两个变量指向内存里的**同一排储物柜**。通过任何一个变量修改里面的元素，另一个变量读到的也会跟着变。

当你需要把数组里的每个元素挨个读出来处理时（比如全部打印或求和），不需要手动写一堆 `arr[0]`、`arr[1]`、`arr[2]`，可以配合循环语句逐项遍历，详细写法见 [[CSharp/08 循环语句 - Loops#遍历集合/foreach Loop|遍历集合（foreach）]] 和 [[CSharp/08 循环语句 - Loops#计数循环/for Loop|计数循环（for）]]。

```csharp
using System;

class Program
{
    static void Main()
    {
        int[] original = { 10, 20, 30 };
        int[] alias = original;  // 复制的是引用，指向同一个数组

        alias[0] = 99;
        Console.WriteLine(original[0]);  // 99
    }
}
```

**预期输出**：
```text
99
```

## 查找数组元素/Searching Elements

如果你想在数组里找到**第一个满足某个条件的元素**，除了自己写循环一个个找，还可以直接调用 .NET 提供的静态方法 `Array.Find`：

- **调用对象**：类型名 `Array`（位于 `System` 命名空间，静态方法）。
- **参数**：
  1. `T[] array`：要查找的数组（`T` 表示数组元素的类型，如 `int[]` 或 `string[]`）。
  2. `Predicate<T> match`：一个“判断条件”。对初学者来说，最简单的写法是用 `x => 条件表达式`（叫做 Lambda 表达式），意思是“对于数组里的每一个元素 `x`，检查它是否满足后面的条件”。
- **返回值**：返回数组中**第一个**让条件成立的元素；如果找遍整个数组都没找到，则返回该元素类型的**默认值**（例如 `int` 返回 `0`，`string` 返回 `null`，详见 [[CSharp/01 数据类型 - Data Types#默认值/Default Values|默认值（Default Values）]]）。
- **边界**：
  - 如果传入的 `array` 或 `match` 为 `null`，会抛出 `ArgumentNullException`。
  - 对于值类型数组（比如 `int[]`），如果数组本身就可能包含 `0`，那么 `Array.Find` 返回 `0` 时，你无法单靠返回值区分“找到了元素 `0`”还是“没找到所以返回了默认值 `0`”。这种场景应改用 `Array.FindIndex`（没找到返回 `-1`）或自己写循环。

### 最小可运行示例/Minimal Runnable Example

```csharp
using System;

class Program
{
    static void Main()
    {
        int[] scores = { 45, 72, 88, 60 };

        // 查找第一个大于等于 60 的分数
        int firstPass = Array.Find(scores, x => x >= 60);
        Console.WriteLine(firstPass);  // 72

        // 查找第一个大于 95 的分数（找不到，返回 int 默认值 0）
        int topScore = Array.Find(scores, x => x > 95);
        Console.WriteLine(topScore);   // 0

        // 在字符串数组中查找包含 "Map" 的第一项
        string[] names = { "Hero", "WorldMap", "MiniMap" };
        string found = Array.Find(names, name => name.Contains("Map"));
        Console.WriteLine(found);      // WorldMap
    }
}
```

**代码说明**：
- `scores` 里 `72`、`88`、`60` 都满足 `>= 60`，`Array.Find` 按从前到后的顺序只返回**第一个**匹配项 `72`。
- `names` 中找不到匹配项时会返回 `null`，实际使用时建议先判空再操作结果。

**预期输出**：
```text
72
0
WorldMap
```

## 新手常见误区/Common Pitfalls

1. **把长度当成最后一个元素的索引（越界 1 位）**：
   长度为 `3` 的数组，有效索引只有 `0`、`1`、`2`。写 `arr[arr.Length]` 一定会触发 `IndexOutOfRangeException`，最后一个元素必须是 `arr[arr.Length - 1]`。
2. **从 `1` 开始数数组元素**：
   新手常以为 `arr[1]` 是第 1 个元素，实际上 `arr[0]` 才是第 1 个，`arr[1]` 是第 2 个。
3. **试图动态给数组“加一个元素”**：
   数组创建后长度就彻底固定了，没有 `Add` 方法，也不能直接往 `arr[arr.Length]` 赋值来扩容。需要频繁增删元素时，应使用 [[CSharp/13 列表 - List|列表（List）]]。
4. **误以为 `int[] b = a;` 会拷贝出一份独立数组**：
   这只是复制了引用，改 `b[0]` 会同时改掉 `a[0]`。若确实需要独立副本，应创建新数组并复制元素（如使用 `Array.Copy`）。
5. **用 `Array.Find` 在 `int[]` 中查找时，忽略“没找到返回 `0`”的歧义**：
   如果 `0` 本身是合法业务数据，不要直接用 `result == 0` 判断“没找到”，改用 `Array.FindIndex(arr, x => ...)` 并检查返回值是否等于 `-1`。

## 相关主题/Related Topics

- [[CSharp/01 数据类型 - Data Types#值类型与引用类型/Value and Reference Types|值类型与引用类型（Value and Reference Types）]]：理解数组赋值共享同一份数据的底层原因。
- [[CSharp/08 循环语句 - Loops|循环语句（Loops）]]：学习用 `for` 和 `foreach` 批量读取和修改数组元素。
- [[CSharp/13 列表 - List|列表（List）]]：当数据个数不固定、需要随时增删元素时，使用 `List<T>` 替代数组。

资料依据为 Microsoft Learn 的 C# 数组与 `System.Array.Find` 文档。
