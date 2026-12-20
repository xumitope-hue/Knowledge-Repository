---
domain: CSharp
type: concept
status: done
tags: [CSharp, 编程基础]
---

# 迭代器/Iterators

假设你要写一个方法，用来生成一连串数据——比如从 `1` 数到 `1000000`，或者把一个复杂结构里的所有节点一个个吐出来。如果按普通方法的做法，你只能先 `new` 一个装满一百万个数字的 `List<int>`，全部算完塞满内存后，再一次性 `return` 出去。万一调用方其实只打算看前 `3` 个数字就停下来，那剩下 `999997` 个数字的计算和内存就全白费了。

**迭代器（Iterator）**就像**“一边读书、一边夹书签暂停”**：它不是一口气把所有结果都算好打包给你，而是你每要一个，它就算一个交给你，同时在当前代码行**夹一张书签暂停**（手里记住的局部变量全部原样保留）；等你下次再要下一个时，它直接翻回书签那一行接着往下跑。

- **什么时候用**：当你需要按需逐项产出序列、节省内存，或者需要让一段逻辑“分步暂停、稍后从断点恢复”时，就用迭代器。

使用泛型枚举接口前，通常在文件顶部导入 `using System.Collections.Generic;`。本文所有示例均为纯 C# 代码，带有完整 `class Program` 和 `Main`，可直接放进 C# 控制台应用（Console Application）的 `Program.cs` 中运行。

## 暂停后继续/Yield Return

在 C# 里，只要一个方法的返回类型是**可枚举对象（`IEnumerable<T>` / `IEnumerable`）**或**枚举器（`IEnumerator<T>` / `IEnumerator`）**，并且方法体内使用了 `yield return` 或 `yield break`，编译器就会把它变成一个**迭代器方法（Iterator Method）**。

核心关键字只有两个：
- **`yield return 值;`**：把当前值交出去，并**在当前位置暂停**。下次调用方请求下一项时，代码从紧跟在 `yield return` 后面的下一行继续执行，之前的局部变量值完全保留。
- **`yield break;`**：立刻提前结束整个迭代（就像普通循环里的 `break`，告诉调用方“后面没有更多数据了”）。如果没遇到 `yield break`，代码走到方法末尾时也会自然结束迭代。

```csharp
using System;
using System.Collections.Generic;

class Program
{
    static IEnumerable<int> CountUpTo(int max)
    {
        for (int i = 1; i <= max; i++)
        {
            if (i > 3)
            {
                yield break; // 最多只产出 3 个，超过就提前结束迭代
            }

            yield return i;  // 交出当前的 i，并暂停在这里等待下次请求
        }
    }

    static void Main()
    {
        // foreach 每次循环都会推动迭代器往前走一步
        foreach (int value in CountUpTo(10))
        {
            Console.WriteLine(value);
        }
    }
}
```

**代码说明**：
- 虽然传入 `max = 10`，但当 `i` 变成 `4` 时触发了 `yield break;`，所以整个序列只产出了 `1`、`2`、`3`。
- 每次暂停再恢复时，局部变量 `i` 并没有重置回 `1`，而是保持着暂停前的值继续 `i++`。

**预期输出**：
```text
1
2
3
```

## 延迟执行与手动推进/Deferred Execution and Manual Iteration

理解迭代器最关键的一个特性，叫做**延迟执行（Deferred Execution）**：

> **调用迭代器方法的那一刻，方法体里的代码一行都不会执行！** 它只是返回一个“准备就绪的迭代器对象”。只有当你真正开始遍历（进入 `foreach`），或者手动调用枚举器的 `MoveNext()` 时，方法体才会从头开始执行到第一个 `yield return` 并暂停。

在底层，`foreach` 其实是自动帮你操作了一个**枚举器（`IEnumerator<T>`）**，核心只有两个成员（调用对象为 `IEnumerator<T>` 或 `IEnumerator` 实例）：
- **`MoveNext()`**：无参数，返回 `bool`。把迭代器向前推进到下一个 `yield return`。如果成功产出下一项，返回 `true`；如果已经走到末尾或遇到 `yield break`，返回 `false`。
- **`Current`**（只读属性）：返回当前停在 `yield return` 处交出来的那个值。

下面的示例直接展示**延迟执行**以及**不用 `foreach`，手动调用 `MoveNext()` 和 `Current`** 的完整过程：

```csharp
using System;
using System.Collections.Generic;

class Program
{
    static IEnumerable<string> MakeSteps()
    {
        Console.WriteLine("  [内部] 开始执行，准备第 1 步");
        yield return "Step 1";

        Console.WriteLine("  [内部] 恢复执行，准备第 2 步");
        yield return "Step 2";

        Console.WriteLine("  [内部] 全部结束");
    }

    static void Main()
    {
        Console.WriteLine("A. 调用 MakeSteps()");
        IEnumerable<string> sequence = MakeSteps(); // 注意：此时方法体一行都没跑！

        Console.WriteLine("B. 获取枚举器，准备手动推进");
        IEnumerator<string> enumerator = sequence.GetEnumerator();

        Console.WriteLine("C. 第 1 次调用 MoveNext()");
        if (enumerator.MoveNext())
        {
            Console.WriteLine($"拿到: {enumerator.Current}");
        }

        Console.WriteLine("D. 第 2 次调用 MoveNext()");
        if (enumerator.MoveNext())
        {
            Console.WriteLine($"拿到: {enumerator.Current}");
        }

        Console.WriteLine("E. 第 3 次调用 MoveNext()");
        bool hasMore = enumerator.MoveNext();
        Console.WriteLine($"还有下一项吗: {hasMore}");
    }
}
```

**代码说明**：
- 仔细看输出顺序：`A` 和 `B` 都打印完了，`[内部] 开始执行` 还没出现——这就是**延迟执行（Deferred Execution）**的铁证。
- 直到 `C` 调用第 1 次 `MoveNext()`，方法体才跑起来并在 `yield return "Step 1"` 暂停；`D` 调用第 2 次 `MoveNext()`，它才从暂停处恢复并跑完第 2 步；`E` 调用第 3 次 `MoveNext()`，跑完末尾打印 `[内部] 全部结束` 并返回 `False`。

**预期输出**：
```text
A. 调用 MakeSteps()
B. 获取枚举器，准备手动推进
C. 第 1 次调用 MoveNext()
  [内部] 开始执行，准备第 1 步
拿到: Step 1
D. 第 2 次调用 MoveNext()
  [内部] 恢复执行，准备第 2 步
拿到: Step 2
E. 第 3 次调用 MoveNext()
  [内部] 全部结束
还有下一项吗: False
```

在游戏引擎里，这种“每次推进一点、遇到 `yield return` 就暂停把控制权交还给调用方”的机制非常有用。Unity 如何用枚举器（`IEnumerator`）管理帧间等待，见 [[Unity/23 协程 - Coroutines#启动协程/StartCoroutine|协程（Coroutines）]]。

## 新手常见误区/Common Pitfalls

1. **调用了迭代器方法却忘了遍历，疑惑“为什么代码没运行”**：因为延迟执行，只写一句 `MakeSteps();` 而不放进 `foreach` 或调用 `MoveNext()`，里面的打印、计算全都不会发生。
2. **在同一个方法里混用 `return` 和 `yield return`**：在迭代器方法里，想提前结束必须写 `yield break;`，不能写普通的 `return 值;` 或 `return;`，否则编译器会直接报错。
3. **在第一次调用 `MoveNext()` 之前就去读 `Current`**：枚举器刚拿到手时，指针停在“第 1 个元素之前”的位置，此时 `Current` 还没指向有效数据（拿到的是默认值或未定义行为）。一定要先调用 `MoveNext()` 且确认为 `true` 后，再去读取 `Current`。
4. **重复遍历同一个 `IEnumerable<T>` 以为会缓存结果**：如果对同一个 `sequence` 写两次 `foreach`，每次都会重新执行一遍迭代器方法体。如果计算很耗时且需要反复读取，可以先把结果收进 `List<T>` 存起来。

资料依据为 Microsoft Learn 的 C# 迭代器、`yield` 语句与 `IEnumerable<T>` / `IEnumerator<T>` 文档。
