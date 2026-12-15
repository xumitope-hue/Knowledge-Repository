# 数组/Arrays

## 第二个格子究竟写几/Index the Second Element

把一排抽屉画成三格，里面依次填 2、4、6。手指先放在最左边，走零步就摸到第一格，走一步才到第二格。在三个抽屉下面分别标 0、1、2。

用 `Program.cs` 试一遍。第一次运行可看[[Codex output/CSharp/00 知识目录 - CSharp Topic Index#在哪里输入第一段代码/Run Your First Console Program|先把第一个控制台程序跑起来]]。

数组（Array）保存固定长度的同类型元素。普通一维数组的索引（Index）从零开始，最后一个有效索引为长度属性（Length）减一。

## 创建与访问/Creation and Access

```csharp
class Program
{
    static void Main()
    {
        int[] quantities = { 2, 4, 6 };
        quantities[1] = 8;
        System.Console.WriteLine(quantities.Length);
        System.Console.WriteLine(quantities[1]);
    }
}
```

运行到 `quantities[1] = 8;` 时，划掉中间的 4 写成 8。现在仍有三个抽屉。`Length` 回答“一共有几个”，`[1]` 回答“从头走一步的那个里面是什么”。

输出 `3` 和 `8`。`quantities[1]` 指第二个元素。访问等于长度的索引会触发索引越界异常（IndexOutOfRangeException）。

## 引用与遍历/References and Iteration

数组（Array）是引用类型（Reference Type）。把数组变量赋给另一个变量会复制引用。通过任一变量修改该数组的数据，两个变量都能读到新值。关于逐项读取，见 [[Codex output/CSharp/08 循环语句 - Loops#遍历集合/foreach Loop|遍历集合（foreach）]]。

资料依据为 Microsoft Learn 的 C# 数组文档。

## 换一个条件试试/Change One Thing

保留写入行，把最后一行的 `[1]` 改成 `[quantities.Length - 1]`，会读到几？

> [!example]- 先写下预测，再展开核对
> 读到 6。长度 3 减一得到最后一个索引 2。若报 `IndexOutOfRangeException`，在出错前把长度和索引分别打印出来，先检查 `0 <= 索引 < 长度` 这两个条件。空数组没有最后一项。
