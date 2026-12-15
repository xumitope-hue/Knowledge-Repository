# 类型转换/Type Conversions

## 输入框里的 42 能直接加一吗/Can We Add One to Text

你在键盘上按了 4 和 2。对输入框来说，这是两个字符。要算出 43，需要先让程序判断它们能不能组成一个整数。今天只盯两条输出，第一条回答“认出来了吗”，第二条才是拿到的数。

用 `Program.cs` 试一遍。第一次运行可看[[Codex output/CSharp/00 知识目录 - CSharp Topic Index#在哪里输入第一段代码/Run Your First Console Program|先把第一个控制台程序跑起来]]。

类型转换（Type Conversion）用于在不同数据类型之间传递或重用值。已经是数值的输入可以走数值转换，文本输入可先解析。

## 隐式与显式转换/Implicit and Explicit Conversions

赋值给另一种类型时，编译器可以自动做隐式转换（Implicit Conversion），如 `long whole = 5;`。某些转换要显式指定目标类型，即显式转换（Explicit Conversion），如 `int truncated = (int)4.9;` 会得到 `4`。浮点数转换为整数会向零截去小数部分。较窄的整型转换到能容纳全部取值的整型时，可以隐式转换。

## 文本解析/Text Parsing

文本解析（Parsing）会根据字符内容尝试得到目标类型的值。用整数解析（int.TryParse）读入字符串时，返回值表示成功与否，输出参数（out）接收解析结果。[[Codex output/CSharp/09 方法 - Methods#参数传递/Parameter Passing|参数传递（Parameter Passing）]]解释它的调用语法。

```csharp
class Program
{
    static void Main()
    {
        bool parsed = int.TryParse("42", out int number);
        System.Console.WriteLine(parsed);
        System.Console.WriteLine(number);
    }
}
```

`int.TryParse` 的圆括号里先给待检查的文本，再写 `out int number`，让方法把得到的整数放到 `number` 里。外面的 `bool parsed` 单独接住成功标记。可以先把它们念成“是否读成”和“读成多少”。

输出依次为 `True` 和 `42`。读取用户输入时先检查成功标志，再使用解析结果。

资料依据为 Microsoft Learn 的 C# 类型转换和方法参数文档。

## 换一个条件试试/Change One Thing

分别把 `"42"` 换成 `"0"`、`"4猫"`。两次第二行都是什么？

> [!example]- 先写下预测，再展开核对
> 两次都是 0。第一组的首行是 True，第二组是 False。只根据数字是否为 0 来判断，会把合法的零也拒绝。试着在打印数字前加 `if (parsed)`，只让解析成功的数出现。
