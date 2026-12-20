---
domain: CSharp
type: concept
status: done
tags: [CSharp, 编程基础]
---

# 循环语句/Loops

假设你想在控制台打印从 1 到 100 的数字，或者把一个包含 500 个商品价格的数组全部加起来。如果没有循环，你就得把同一段代码复制粘贴 500 遍——不仅手酸，只要需求稍微一改（比如变成 600 个），整段代码就得重写。

**循环语句（Iteration Statement）**让电脑按照你定好的规则，自动把同一段代码重复执行很多次，直到满足停止条件为止。写循环时只需要想清楚两件事：**按什么规则重复**（选哪种循环），以及**什么时候跳过一轮或提前结束**。

本文所有示例均为纯 C# 代码，可直接放进 C# 控制台应用（Console Application）的 `Program.cs` 中运行。

## 按需求选择循环/Choosing a Loop

C# 提供了 4 种常见循环，初学者按场景对号入座即可：

| 你的需求 | 推荐写法 | 典型例子 |
| --- | --- | --- |
| 明确知道要重复多少次，或需要索引编号/步长 | 计数循环（`for`） | 打印 0 到 9、按索引修改数组元素、每隔 2 个取一次 |
| 只需要把数组或集合里的每一项挨个读出来 | 集合遍历（`foreach`） | 算出数组里所有分数的总和、逐个打印玩家名字 |
| 不确定要重复几次，但**开始前**要先检查条件 | 前置条件循环（`while`） | 只要余额还够就继续扣款、只要没猜中就继续输入 |
| 不确定要重复几次，但**至少要先做一次**再看要不要继续 | 后置条件循环（`do...while`） | 先弹出菜单让用户选一次，输入无效再重新弹 |

## 计数循环/for Loop

**计数循环（for）**把循环控制集中在圆括号里的三个部分（用分号 `;` 隔开）：
`for (初始化; 判断条件; 迭代操作)`

它的执行顺序像跑圈一样非常规律：
1. **初始化（Initializer）**：只在最开始执行**一次**（如 `int index = 0`）。
2. **判断条件（Condition）**：每圈开始前检查（如 `index < 3`）。为 `true` 才进循环体，为 `false` 就结束整个循环。
3. **执行循环体（Loop Body）**：运行花括号 `{}` 里的代码。
4. **迭代操作（Iterator）**：一圈跑完后更新计数器（如 `index++`），然后回到第 2 步继续检查条件。

```csharp
using System;

class Program
{
    static void Main()
    {
        // 从 0 开始，每次加 1，只要小于 3 就继续
        for (int index = 0; index < 3; index++)
        {
            Console.WriteLine(index);
        }
    }
}
```

**代码说明**：
- 第 1 轮：`index = 0`，`0 < 3` 成立，输出 `0`，`index` 变为 `1`。
- 第 2 轮：`index = 1`，`1 < 3` 成立，输出 `1`，`index` 变为 `2`。
- 第 3 轮：`index = 2`，`2 < 3` 成立，输出 `2`，`index` 变为 `3`。
- 第 4 轮：`3 < 3` 不成立，循环结束。

**预期输出**：
```text
0
1
2
```

> 补充：`for` 括号里的三个部分语法上都可以省略（如 `for (;;)` 表示没有自动退出条件的无限循环），但省略条件时必须在循环体里用 `break` 或 `return` 结束，否则程序会永远停不下来。

## 遍历集合/foreach Loop

如果你只是想把数组（或其他可枚举对象，Enumerable Object）里的每一项**挨个拿出来看一遍**，不需要关心它是第几个，用**集合遍历（foreach）**是最省心、最不容易写错索引的写法。

语法：`foreach (元素类型 临时变量名 in 要遍历的数组或集合)`

```csharp
using System;

class Program
{
    static void Main()
    {
        int[] amounts = { 2, 4, 6 };
        int total = 0;

        // 每次自动从 amounts 取出下一项，放进临时变量 amount 中
        foreach (int amount in amounts)
        {
            total += amount;
        }

        Console.WriteLine(total);
    }
}
```

**代码说明**：
- 循环依次把 `2`、`4`、`6` 放进 `amount` 并累加到 `total`，最后输出 `12`。
- **边界情况**：
  - 如果数组长度为 `0`（空数组），循环体执行 **0 次**，不会报错。
  - 如果要遍历的对象是空引用（`null`），会在运行时抛出**空引用异常（NullReferenceException）**。
  - 如果你需要知道当前元素的索引编号，或者需要往数组对应位置写回新值（如 `amounts[i] = ...`），应改用 `for` 循环。

**预期输出**：
```text
12
```

## 条件循环/while and do...while

当你不知道具体要循环几次，只知道“只要满足某个条件就一直做下去”时，使用条件循环：

- **前置条件循环（`while`）**：**先检查条件，再决定干不干**。如果一开始条件就是 `false`，循环体一次也不会执行（0 次）。
- **后置条件循环（`do...while`）**：**先干一次，再检查条件要不要接着干**。无论初始条件真假，循环体**至少执行 1 次**。注意 `while (条件);` 末尾有一个分号 `;`。

```csharp
using System;

class Program
{
    static void Main()
    {
        // 1. while：先判断 remaining > 0，再执行
        int remaining = 2;
        while (remaining > 0)
        {
            Console.WriteLine(remaining);
            remaining--;  // 千万别忘了修改条件变量！
        }

        // 2. do...while：先执行一次输出 3，再检查 count < 3（此时 4 < 3 为假，结束）
        int count = 3;
        do
        {
            Console.WriteLine(count);
            count++;
        } while (count < 3);
    }
}
```

**代码说明**：
- 第 1 段：`remaining` 从 `2` 减到 `1`，再减到 `0` 时 `0 > 0` 为假，结束循环，依次输出 `2` 和 `1`。
- 第 2 段：尽管 `count` 一开始就是 `3`（已经不满足 `count < 3`），但 `do...while` 先执行了一次循环体，所以依然输出了 `3`，然后才在末尾检查条件并停止。

**预期输出**：
```text
2
1
3
```

## 跳过一轮与退出循环/break and continue

在循环过程中，有时我们需要临时改变节奏：
- **继续语句（`continue`）**：**跳过这一轮剩下的代码**，立刻进入下一轮循环（就像跳绳时跳过某一次，但游戏继续）。
- **退出循环（`break`）**：**立刻彻底结束当前最内层的整个循环**，直接跳到循环花括号后面的代码继续执行（就像提前喊停，不再跑剩下的圈）。

```csharp
using System;

class Program
{
    static void Main()
    {
        for (int index = 0; index < 5; index++)
        {
            if (index == 1)
            {
                continue;  // 跳过本轮的打印，直接进入 index = 2
            }

            if (index == 3)
            {
                break;     // 彻底结束整个 for 循环，3 和 4 都不会再处理
            }

            Console.WriteLine(index);
        }

        Console.WriteLine("Loop finished");
    }
}
```

**代码说明**：
- `index == 0`：正常打印 `0`。
- `index == 1`：命中 `continue`，跳过下面的 `Console.WriteLine`，所以没有打印 `1`。
- `index == 2`：正常打印 `2`。
- `index == 3`：命中 `break`，立刻离开整个 `for` 循环，执行循环外的 `"Loop finished"`。

**预期输出**：
```text
0
2
Loop finished
```

> 延伸：如果循环写在方法里，你想在找到目标后直接结束**整个方法**并把结果交出去，可以用**提前返回（Early Return）**，详见 [[CSharp/09 方法 - Methods#提前返回/Early Return|提前返回（Early Return）]]。

## 新手常见误区/Common Pitfalls

1. **在 `foreach` 遍历期间试图修改集合或给迭代变量重新赋值**：
   - 给循环变量赋值（如 `amount = 10;`）会直接**编译报错**，因为 `foreach` 的迭代变量是只读的。
   - 在遍历列表（`List<T>`）等可变集合时，一边 `foreach` 一边调用 `Add` 或 `Remove` 增删元素，会在运行时抛出 `InvalidOperationException` 崩溃。需要修改数组元素或按条件删除集合元素时，请改用 `for` 循环（删除时常从后往前遍历）。
2. **`while` 循环里忘了更新条件变量，写出死循环（Infinite Loop）**：
   比如 `while (remaining > 0)` 里忘了写 `remaining--;`，条件永远为 `true`，程序就会一直卡死在循环里停不下来。每次写 `while` 都要问自己：“循环体里有没有让条件一步步走向 `false`？”
3. **`for` 遍历数组时把 `<` 错写成 `<=`**：
   写 `for (int i = 0; i <= arr.Length; i++)` 会在最后一轮访问 `arr[arr.Length]`，触发 `IndexOutOfRangeException`。正确写法是 `i < arr.Length`。
4. **混淆 `break` 和 `continue`**：
   想“跳过当前这一项、继续看下一项”要用 `continue`；如果误写成 `break`，遇到第一个要跳过的项就会把后面所有项全部放弃。
5. **双层嵌套循环里以为 `break` 会退出所有循环**：
   `break` **只退出包含它的最内层那一个循环**，外层循环还会继续跑下一轮。

## 相关主题/Related Topics

- [[CSharp/06 数组 - Arrays|数组（Arrays）]]：了解与 `for`、`foreach` 配合最紧密的数组结构。
- [[CSharp/07 条件分支 - Conditional Statements|条件分支（Conditional Statements）]]：在循环内部配合 `if` 实现筛选、跳过与退出。
- [[CSharp/09 方法 - Methods#提前返回/Early Return|提前返回（Early Return）]]：比较循环中 `break` 与 `return` 的区别。

资料依据为 Microsoft Learn 的 C# 迭代语句（`for`、`foreach`、`while`、`do`）和跳转语句（`break`、`continue`）文档。
