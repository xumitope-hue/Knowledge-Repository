# 队列/Queue

## 喊到号码以后，这个人还在队里吗/Peek or Remove

拿两张纸写 3、7，按这个顺序排队。有人问“下一位是谁”，你只是报了号码。再有人说“请下一位进来”，这次你真的要抽走一张。下面两次读取用的正是这两个动作。

用 `Program.cs` 试一遍。第一次运行可看[[Codex output/CSharp/00 知识目录 - CSharp Topic Index#在哪里输入第一段代码/Run Your First Console Program|先把第一个控制台程序跑起来]]。

队列（`Queue<T>`）按先进先出（FIFO）的次序提供元素。适合按到达顺序处理待办项、事件或搜索中的候选点。

## 入队、出队和查看队首/Enqueue, Dequeue, and Peek

入队（Enqueue）从队尾加入元素，出队（Dequeue）返回并移除队首，查看队首（Peek）只读取当前队首。读取前检查数量（Count）大于 `0`，空队列调用取值方法会抛出异常（InvalidOperationException）。

```csharp
class Program
{
    static void Main()
    {
        var pending = new System.Collections.Generic.Queue<int>();
        pending.Enqueue(3);
        pending.Enqueue(7);
        System.Console.WriteLine(pending.Dequeue());
        System.Console.WriteLine(pending.Peek());
    }
}
```

读程序时把队首放左边。两次 `Enqueue` 做完是 `[3,7]`。`Dequeue()` 把 3 交给打印并移走，手里只剩 `[7]`。随后 `Peek()` 交给打印一个 7，纸条还在。

在最后一行下面补 `System.Console.WriteLine(pending.Count);`，看到 1，才能证明刚才的 7 还留着。

依次输出 `3` 和 `7`。处理连续的待办项时，可以在 `while (pending.Count > 0)` 中重复取队首。

用队列按距离层次处理候选点的用法见 [[Codex output/CSharp/17 广度优先搜索 - Breadth-First Search|广度优先搜索（Breadth-First Search）]]。

资料依据为 Microsoft Learn 的 `Queue<T>` 文档。

## 换一个条件试试/Change One Thing

把最后的 `Peek()` 换成 `Dequeue()`，保留你加的数量输出。前两行能让你看出区别吗？

> [!example]- 先写下预测，再展开核对
> 前两行仍是 3 和 7，第三行变成 0。空队再取会抛出异常。排查重复处理同一项时，特别留意循环里是否只看了队首。
