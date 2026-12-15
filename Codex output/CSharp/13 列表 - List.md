# 列表/List

## 把刚才走过的路倒着读一遍/Read a List in Reverse

先在纸上写 `[2]`，在右边补一个 5。盖住程序最后两行，猜猜列表里有几个数，最左边又是哪一个。现在用手指从右往左读一次。

用 `Program.cs` 试一遍。第一次运行可看[[Codex output/CSharp/00 知识目录 - CSharp Topic Index#在哪里输入第一段代码/Run Your First Console Program|先把第一个控制台程序跑起来]]。

列表（`List<T>`）按索引保存可增减的同类型元素。索引（Index）从 `0` 开始，元素数量用 `Count` 取得。非空列表的最后一个索引是 `Count - 1`。

## 添加、按索引读取和反转/Adding, Indexing, and Reversing

添加元素（Add）把值放到末尾，原地反转（Reverse）改变同一列表里的元素次序。读取前先保证索引在 `0` 到 `Count - 1` 的范围内。空列表（Empty List）的数量是 `0`，空引用（null）表示没有列表对象。

```csharp
class Program
{
    static void Main()
    {
        var numbers = new System.Collections.Generic.List<int> { 2 };
        numbers.Add(5);
        System.Console.WriteLine(numbers.Count);
        numbers.Reverse();
        System.Console.WriteLine(numbers[0]);
    }
}
```

`Add(5)` 在尾端添一个数，`Count` 从 1 变 2。`Reverse()` 在同一个列表里调换顺序，`[2,5]` 变成 `[5,2]`。最后读 `[0]` 得到 5。数量和当前第一个值是两个不同的问题。

依次输出 `2` 和 `5`。如果方法需要逐个读取所有元素，可用 [[Codex output/CSharp/08 循环语句 - Loops#遍历集合/foreach Loop|集合遍历（foreach）]]。

## 只读列表接口/IReadOnlyList

只读列表接口（`IReadOnlyList<T>`）提供索引和数量。调用方把 `List<int>` 传给接收 `IReadOnlyList<int>` 的方法时，方法使用这份接口读取同一对象。持有原列表的代码仍可修改列表中的元素。

资料依据为 Microsoft Learn 的 `List<T>` 和 `IReadOnlyList<T>` 文档。

## 清空和固定路径快照/Clear and ToArray

在 Main 中建立 `var list = new System.Collections.Generic.List<int> { 2, 4 };`，再写 `int[] saved = list.ToArray();`、`list.Clear();`。现在 list.Count 是 0，saved.Length 仍是 2。ToArray 复制元素到新数组，Clear 移除列表中的全部项。元素是引用类型时，复制的是引用，不会深复制对象。想多次复用路径缓冲区时，每次写入前先清空。

## 换一个条件试试/Change One Thing

把 `numbers.Reverse();` 移到 `numbers.Add(5);` 前面。数量和首项各是多少？

> [!example]- 先写下预测，再展开核对
> 仍有 2 项，首项为 2。只放着一个数时，倒过来还是它自己。若希望保留原顺序，先用 `ToArray()` 留下当时的副本，再改列表。
