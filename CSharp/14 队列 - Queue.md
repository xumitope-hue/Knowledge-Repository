---
domain: CSharp
type: concept
status: done
tags: [CSharp, 编程基础]
---

# 队列/Queue

假设你在做一个任务调度系统或寻路程序：新来的待办事项不断排到后面，而你每次都要先处理**最早到来**的那一项。如果硬用 [[CSharp/13 列表 - List|列表（List）]] 来实现，每次取走最前面的元素 `RemoveAt(0)` 时，列表都要把后面剩下的所有元素整体往前挪一格，数据一多效率就会明显下降，而且列表允许随便插队、删中间，代码意图也不够清晰。

**队列（`Queue<T>`）**就像现实生活中**“排队买票”**：新来的人必须排到**队尾**，轮到买票的永远是**队首**那个人，绝不插队。这种“先排进来、先被处理”的规则叫做**先进先出（First-In, First-Out，简称 FIFO）**。

- **什么时候用**：当你需要严格按到达顺序依次处理待办任务、网络消息、事件队列，或者在搜索算法中按“由近到远”的层次扩展候选点时，就用 `Queue<T>`。

使用 `Queue<T>` 前，通常在文件顶部导入命名空间 `using System.Collections.Generic;`。本文所有示例均为纯 C# 代码，带有完整 `class Program` 和 `Main`，可直接放进 C# 控制台应用（Console Application）的 `Program.cs` 中运行。

## 入队、出队和查看队首/Enqueue, Dequeue, and Peek

`Queue<T>` 只开放“从队尾进、从队首出”的几个核心操作（调用对象均为 `Queue<T>` 实例）：

| 成员 | 参数 | 返回值 | 作用与边界 |
| --- | --- | --- | --- |
| `Count`（属性） | 无 | `int` | 返回当前队列里排队的元素个数。空队列的 `Count` 为 `0`。 |
| `Enqueue(T item)` | 要入队的元素 `item` | `void`（无） | 把元素加入**队尾**，`Count` 加 1。 |
| `Dequeue()` | 无 | `T`（队首元素） | **取出并移除**队首元素，`Count` 减 1。**边界**：若队列为空（`Count == 0`），立刻抛出 `InvalidOperationException`。 |
| `Peek()` | 无 | `T`（队首元素） | **只查看**当前队首元素，不移除，`Count` 不变。**边界**：若队列为空（`Count == 0`），立刻抛出 `InvalidOperationException`。 |
| `Clear()` | 无 | `void`（无） | 清空队列中所有元素，`Count` 变为 `0`。 |

完整可运行示例：

```csharp
using System;
using System.Collections.Generic;

class Program
{
    static void Main()
    {
        var pending = new Queue<int>();

        // 依次入队：此时队列为 [队首 -> 3, 7 <- 队尾]
        pending.Enqueue(3);
        pending.Enqueue(7);

        // 出队：取走并移除队首 3，队列剩下 [7]
        Console.WriteLine($"Dequeue: {pending.Dequeue()}");

        // 查看队首：只看一眼 7，不移除，队列仍是 [7]
        Console.WriteLine($"Peek: {pending.Peek()}");
        Console.WriteLine($"Count after Peek: {pending.Count}");

        // 再加入一个新任务 9，并用 while 循环按顺序处理完所有待办项
        pending.Enqueue(9);
        while (pending.Count > 0)
        {
            int nextTask = pending.Dequeue();
            Console.WriteLine($"Process: {nextTask}");
        }
    }
}
```

**代码说明**：
- `Dequeue()` 会改变队列长度，而 `Peek()` 不会。
- 实际开发中最经典的写法就是 `while (pending.Count > 0)` 搭配 `pending.Dequeue()`：只要队伍里还有人，就不断叫下一个，直到队伍完全清空。
- 用队列按距离层次处理候选点的典型实战用法，见 [[CSharp/17 广度优先搜索 - Breadth-First Search|广度优先搜索（Breadth-First Search）]]。

**预期输出**：
```text
Dequeue: 3
Peek: 7
Count after Peek: 1
Process: 7
Process: 9
```

## 新手常见误区/Common Pitfalls

1. **对空队列直接调用 `Dequeue()` 或 `Peek()`**：只要 `Count == 0`，调用这两个方法都会直接抛出 `InvalidOperationException` 导致程序崩溃。每次取值前务必先判断 `if (queue.Count > 0)` 或放在 `while (queue.Count > 0)` 循环中。
2. **试图用下标 `queue[0]` 访问队列元素**：`Queue<T>` **不支持索引器**，写 `pending[0]` 会直接编译报错。如果你想看最前面那一个，必须用 `Peek()`；如果你经常需要按位置随机读取中间元素，应该换用 [[CSharp/13 列表 - List|列表（List）]]。
3. **把 `Peek()` 和 `Dequeue()` 搞混导致死循环**：在 `while (pending.Count > 0)` 里不小心写了 `pending.Peek()` 而不是 `pending.Dequeue()`，因为 `Peek()` 不会移除元素，`Count` 永远大于 `0`，程序就会陷入无限死循环。
4. **在 `foreach` 遍历队列时执行 `Enqueue` 或 `Dequeue`**：与列表一样，`foreach` 遍历 `Queue<T>` 期间不能入队或出队，否则会抛出 `InvalidOperationException`。边处理边消费队列请用 `while (queue.Count > 0)` + `Dequeue()`。

资料依据为 Microsoft Learn 的 `Queue<T>` 文档。
