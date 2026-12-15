# 迭代器/Iterators

## 停在第一张纸条上，第二张写好了吗/What Happens After the First Yield

先在 `count++` 的正上方插入 `System.Console.WriteLine("继续");`。别急着运行。把“继续”、1、2 分别写在三张纸上，排一个你认为会出现的顺序。

用 `Program.cs` 试一遍。第一次运行可看[[Codex output/CSharp/00 知识目录 - CSharp Topic Index#在哪里输入第一段代码/Run Your First Console Program|先把第一个控制台程序跑起来]]。

迭代器（Iterator）随着读取的进行逐项提供值。方法可以返回可枚举对象（`IEnumerable<T>`）或枚举器（IEnumerator），调用方按需推进枚举。

## 暂停后继续/Yield Return

产出元素（yield return）交出当前值并暂停。枚举器请求下一项时，从上一次暂停处恢复，此前的局部变量仍可用。迭代器走到方法末尾或遇到结束语句（yield break）时，枚举结束。

```csharp
using System.Collections.Generic;

class Program
{
    static IEnumerable<int> CountTwo()
    {
        int count = 1;
        yield return count;
        count++;
        yield return count;
    }

    static void Main()
    {
        foreach (int value in CountTwo())
        {
            System.Console.WriteLine(value);
        }
    }
}
```

`foreach` 要第一项，`CountTwo` 才开始执行，把局部变量设成 1。遇见第一个 `yield return` 时把 1 交出去。循环里的打印先发生。下一次请求才接着打印“继续”、加一、交出 2。你改过的程序依次显示 1、继续、2。下面的两行结果对应去掉临时日志后的原程序。

输出依次为 `1` 和 `2`。在纯 C# 示例里，是集合遍历（foreach）推进枚举。直接使用枚举器时，可以由调用方反复调用 `MoveNext()` 并在成功后读取 `Current`。

Unity 如何用枚举器管理帧间等待，见 [[Codex output/Unity/23 协程 - Coroutines#启动协程/StartCoroutine|协程（Coroutines）]]。

资料依据为 Microsoft Learn 的 C# yield 语句与枚举器文档。

## 换一个条件试试/Change One Thing

在 `foreach` 里面的打印之后写 `break;`。保留临时日志，还会看到“继续”吗？

> [!example]- 先写下预测，再展开核对
> 只看到 1。调用方结束了循环，没有再请求下一项。这里没有计时器，暂停多久取决于什么时候再次请求。
