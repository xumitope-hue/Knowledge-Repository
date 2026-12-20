---
domain: CSharp
type: concept
status: done
tags: [CSharp, 编程基础]
---

# 哈希集合/HashSet

## 三张报名表，来了几个人/Count Distinct Entries

三张报名表写着 2、2、5，号码相同算同一人。把号码逐个念进一份不重名的名单。等第二个 2 出现，先想好这次要不要在名单上再写一行。

用 `Program.cs` 试一遍。第一次运行可看[[CSharp/00 知识目录 - CSharp Topic Index|C# 知识目录（C# Topic Index）]]。

想知道一张名单里有没有某个值，又不需要记住加入顺序，就可以把它放进哈希集合（HashSet）。同一个值加入两次仍只占一项。需要第几个元素用 List，需要从键找出额外信息用 Dictionary。

## 加入、查询与移除/Add Contains and Remove

```csharp
using System;
using System.Collections.Generic;

class Program
{
    static void Main()
    {
        int[] source = { 2, 2, 5 };
        var allowed = new HashSet<int>(source);
        Console.WriteLine(allowed.Count);
        Console.WriteLine(allowed.Add(2));
        Console.WriteLine(allowed.Remove(5));
        Console.WriteLine(allowed.Contains(5));
        Console.WriteLine(source.Length);
    }
}
```

先画两栏。左栏是原始的三条记录，右栏是集合，只写 2 和 5。`Add(2)` 返回 False 表示这次没有新增。`Remove(5)` 在右栏划去 5，返回 True。再查 5 得到 False。看最后一行，读的却是左栏的 `source.Length`。

用控制台工程运行，依次得到 2、False、True、False、3。构造函数读取可遍历序列（IEnumerable），把不同值放入新集合。Add 的返回值说明是否新增，Remove 说明是否真的删到了，Contains 查询当前集合。删除集合里的值不会缩短原数组。

## 选用稳定的键/Stable Keys

集合靠哈希码缩小查找范围，再用相等比较确认。不要依赖遍历顺序，也不要在存入后修改参与比较的字段。位置变化时移除旧坐标、加入新坐标。需要按路线顺序移动时另外保存数组。静态地面和频繁变化的占位分开，能防止角色离开后永久堵路。

## 换一个条件试试/Change One Thing

把 `Remove(5)` 换成 `Remove(8)`。第三和第四行各是什么？

> [!example]- 先写下预测，再展开核对
> 第三行 False，没找到 8 可删。第四行 True，因为查询的 5 还在。若需要保留重复项或回答“第几个”，就另外考虑列表。
