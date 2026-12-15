# 循环语句/Loops

## 把第三次执行和第四次检查分开/Three Iterations and Four Checks

先只看第一个例子。画两栏，左边写“检查时的 index”，右边写“屏幕上多了什么”。把 0、1、2、3 都填入左栏。右栏会有一处空白。

用 `Program.cs` 试一遍。各代码框单独运行，先用第一块。第一次运行可看[[Codex output/CSharp/00 知识目录 - CSharp Topic Index#在哪里输入第一段代码/Run Your First Console Program|先把第一个控制台程序跑起来]]。

循环语句（Iteration Statement）让同一段代码按索引、元素或条件重复执行。可以先选循环依据，再决定何时跳过一轮或结束。

## 按需求选择循环/Choosing a Loop

| 需求 | 写法 |
| --- | --- |
| 有次数、索引或步长 | 计数循环（for） |
| 逐项读取一个可遍历的对象 | 集合遍历（foreach） |
| 根据条件决定是否开始或继续 | 前置条件循环（while） |
| 先执行一次，再决定是否继续 | 后置条件循环（do...while） |

## 计数循环/for Loop

计数循环（for）依次做初始化（Initializer）、判断条件（Condition）、执行循环体（Loop Body）和执行迭代操作（Iterator）。每轮执行完迭代操作，再回到条件判断。

```csharp
class Program
{
    static void Main()
    {
        for (int index = 0; index < 3; index++)
        {
            System.Console.WriteLine(index);
        }
    }
}
```

`for` 后有两处分号。第一段初始化只做一次。中段每轮开始前检查，第三段在本轮循环体完成后执行。于是 2 打印之后，`index++` 让它变成 3。此刻有一次检查，`3 < 3` 不成立，屏幕上没有 3。

第二个例子里，手指每挪一格，把 `total` 写成 0 → 2 → 6 → 12。把打印移到循环体的加法后，就能看到最后三个数。

输出依次是 `0`、`1`、`2`。三个部分可以省略，`for (;;)` 省略了退出条件，需要在循环体里用退出循环（break）、返回（return）等方式结束执行。

## 遍历集合/foreach Loop

集合遍历（foreach）按可枚举对象（Enumerable Object）提供的顺序，每次取出一项运行循环体（Loop Body）。处理数组（Array）里的每个值时，可以直接使用当前项，无需管理索引（Index）。

```csharp
class Program
{
    static void Main()
    {
        int[] amounts = { 2, 4, 6 };
        int total = 0;
        foreach (int amount in amounts)
        {
            total += amount;
        }
        System.Console.WriteLine(total);
    }
}
```

输出 `12`。可枚举对象没有元素时，循环体执行零次。需要元素的索引时，也可以选择计数循环（for）。遍历对象是空引用（null）时会触发空引用异常（NullReferenceException）。

## 条件循环/while and do...while

前置条件循环（while）每轮开始前检查条件，初始条件为假时执行零次。后置条件循环（do...while）先执行一次循环体（Loop Body），然后检查是否继续。

```csharp
class Program
{
    static void Main()
    {
        int remaining = 2;
        while (remaining > 0)
        {
            System.Console.WriteLine(remaining);
            remaining--;
        }

        int count = 3;
        do
        {
            System.Console.WriteLine(count);
            count++;
        } while (count < 3);
    }
}
```

依次输出 `2`、`1`、`3`。第二段在第一次检查条件前已经输出了 `3`。

## 跳过一轮与退出循环/break and continue

继续语句（continue）跳过这一轮剩余语句，进入下一轮的流程。直接在循环体中执行退出循环（break），会结束最内层的该循环，随后执行循环外的语句。

```csharp
class Program
{
    static void Main()
    {
        for (int index = 0; index < 5; index++)
        {
            if (index == 1)
            {
                continue;
            }

            if (index == 3)
            {
                break;
            }

            System.Console.WriteLine(index);
        }
    }
}
```

依次输出 `0` 和 `2`。若需要在查找结果出现时结束并返回整个方法，见 [[Codex output/CSharp/09 方法 - Methods#提前返回/Early Return|提前返回（Early Return）]]。

资料依据为 Microsoft Learn 的 C# 迭代语句和跳转语句文档。

## 换一个条件试试/Change One Thing

只改第三个例子里的 `remaining = 0`，后面 `count` 仍是 3。会留几行输出？

> [!example]- 先写下预测，再展开核对
> 只留下 3。`while` 在进门前检查，`do` 先做一次才检查。若一直在输出同一个数字，用 Ctrl+C 结束终端里的运行，再找改变条件的那一句有没有被跳过去。
