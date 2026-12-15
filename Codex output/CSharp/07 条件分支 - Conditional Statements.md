# 条件分支/Conditional Statements

## 一次运行究竟会打印几行/Predict the Output Lines

你看到程序里有两个 `WriteLine`，很容易预期有两行输出。先只运行第一个完整例子。用笔盖住 `else` 那一段，看看 `status` 是 0 时，手指走完哪一对大括号就可以停下。

用 `Program.cs` 试一遍。各代码框单独运行，先用第一块。第一次运行可看[[Codex output/CSharp/00 知识目录 - CSharp Topic Index#在哪里输入第一段代码/Run Your First Console Program|先把第一个控制台程序跑起来]]。

条件分支（Conditional Statement）根据条件选择要执行的路径。

## 条件判断/if and else

条件语句（if）在布尔条件（Boolean Condition）为 `true` 时执行其代码块。可选的否则分支（else）处理条件为 `false` 的情况。条件里的运算符见 [[Codex output/CSharp/04 运算符 - Operators#相等比较/Equality Operators|相等比较（Equality Operators）]]。

```csharp
class Program
{
    static void Main()
    {
        int status = 0;
        if (status == 0)
        {
            System.Console.WriteLine("Ready");
        }
        else
        {
            System.Console.WriteLine("Busy");
        }
    }
}
```

`if` 后的圆括号里要能回答“真或假”。`status == 0` 为真就执行第一组大括号，然后越过整段 `else`。把初值改为 1 再执行，手指直接移到第二组。两个分支走完都回到整段之后。

输出 `Ready`。把 `status` 的初值改为 `1` 后，输出 `Busy`。写成 `if / else if / else` 时，按先后顺序测试条件，执行第一个成立的分支。

## 多分支选择/switch

同一个值需要匹配多个可区分的情况时，可以用选择语句（switch）。不同取值写进分支（case），其余情况可用默认分支（default）。

```csharp
class Program
{
    static void Main()
    {
        int retryCount = 0;
        switch (retryCount)
        {
            case 0:
                System.Console.WriteLine("First attempt");
                break;
            default:
                System.Console.WriteLine("Retry");
                break;
        }
    }
}
```

输出 `First attempt`。把 `retryCount` 改成 `1` 后会进入默认分支，输出 `Retry`。

资料依据为 Microsoft Learn 的 C# 选择语句文档。

## 换一个条件试试/Change One Thing

把第一个例子的初值换成 -1，会走哪边？第二个例子的 `retryCount` 也改成 -1 呢？

> [!example]- 先写下预测，再展开核对
> -1 也不等于 0，第一段输出 Busy。第二段找不到匹配的 `case`，落在 `default`，打印 Retry。若负数应当算错误，要在这条兜底规则之前专门处理。
