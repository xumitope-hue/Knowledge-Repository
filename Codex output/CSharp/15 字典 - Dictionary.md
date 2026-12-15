# 字典/Dictionary

## 查不到成绩和考了零分/Missing Entry or Zero Score

在草稿上画两栏，姓名是用来找人的键，分数是要找的值。只写一行 Ada、3。现在问“Lin 在名单里吗”和“Ada 得了几分”，这两句需要的答案并不相同。

用 `Program.cs` 试一遍。第一次运行可看[[Codex output/CSharp/00 知识目录 - CSharp Topic Index#在哪里输入第一段代码/Run Your First Console Program|先把第一个控制台程序跑起来]]。

字典（`Dictionary<TKey, TValue>`）通过键（Key）查值（Value）。适合按名称、编号或其他唯一的标识查询数据。

## 添加与查找/Add, ContainsKey, and TryGetValue

添加（Add）为新键写入一条记录。同一个键只能有一条记录。`values[key] = value;` 可以添加新键，也可以更新原有键的值。直接读取 `values[key]` 需要该键已经存在，可以先用键检查（ContainsKey），也可以用尝试取值（TryGetValue）同时取得存在标志和结果。

```csharp
class Program
{
    static void Main()
    {
        var scores = new System.Collections.Generic.Dictionary<string, int>();
        scores.Add("Ada", 3);
        if (scores.TryGetValue("Ada", out int score))
        {
            System.Console.WriteLine(score);
        }
        System.Console.WriteLine(scores.ContainsKey("Lin"));
    }
}
```

`Dictionary<string, int>` 的两个类型按“用什么找、找出什么”读。`TryGetValue` 同时给出两样东西。括号外拿到能不能找到，`out int score` 拿到查出的分数。条件成立才走进大括号打印。最后一句只问是否有 Lin，所以用 `ContainsKey`。

依次输出 `3` 和 `False`。需要理解 `out` 的语法时，见 [[Codex output/CSharp/09 方法 - Methods#参数传递/Parameter Passing|参数传递（Parameter Passing）]]。

资料依据为 Microsoft Learn 的 `Dictionary<TKey, TValue>` 文档。

## 重新搜索前清空/Clearing Search Data

`Dictionary<TKey, TValue>.Clear()` 会移除所有键值对，调用后 Count 为 0。起点改变时，同时清空距离表和前驱表再重新搜索。只清距离表会留下旧前驱，重建路线时就可能在两个起点之间得到错误连接。

## 换一个条件试试/Change One Thing

把登记的 3 改成 0，运行。再保持登记不变，只把 `TryGetValue` 里的 Ada 改成 Lin。

> [!example]- 先写下预测，再展开核对
> 第一次有 0 和 False 两行。第二次第一行消失，只剩 False。若碰到“same key”，先看是否拿 `Add` 再登记了一遍已有姓名，更新旧分数可用索引赋值。
