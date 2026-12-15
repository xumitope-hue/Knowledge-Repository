# 方法/Methods

## 把调用那一行暂时按住/Pause at the Call Site

先找到 `Main`，在 `Add(2, 3)` 下面画横线。读到这里，`total` 的值还没算出来，先别往下一行走。把手指移到上面的 `Add` 声明。

用 `Program.cs` 试一遍。各代码框单独运行，先用第一块。第一次运行可看[[Codex output/CSharp/00 知识目录 - CSharp Topic Index#在哪里输入第一段代码/Run Your First Console Program|先把第一个控制台程序跑起来]]。

方法（Method）让调用方用名称执行一组行为并按约定接收结果。带有 `class Program` 和 `Main` 的示例可以在控制台应用（Console Application）中分别运行。

## 方法声明/Method Declaration

方法（Method）给一段可执行逻辑命名。方法声明（Method Declaration）写出返回类型（Return Type）、方法名（Method Name）、形参列表（Parameter List）和方法体（Method Body）。还可以写访问修饰符（Access Modifier）和静态修饰符（static）。用 `void` 表示无返回值。

## 调用方法并接收返回值/Method Calls and Return Values

调用方法（Method Call）时，圆括号中的值是实参（Argument），声明中接收值的变量是形参（Parameter）。把调用表达式放在赋值（Assignment）的右侧，即可保存方法返回的值。对于实例方法（Instance Method），`objectName.MethodName(argument)` 的点号左边是调用该方法的对象。

```csharp
class Program
{
    static int Add(int left, int right)
    {
        return left + right;
    }

    static void Main()
    {
        int total = Add(2, 3);
        System.Console.WriteLine(total);
    }
}
```

1. 两个位置依次对上，`left` 暂时是 2，`right` 暂时是 3。
2. `return left + right;` 算出 5，结束这次 `Add`。回到刚才画线的地方，想象那段调用被一个 `5` 替换，现在才能填入 `total`。
3. 下一行才会在屏幕上写字。若删去打印，方法依然算出了 5，只是没有送去显示。

输出 `5`。`2`、`3` 是实参，`left`、`right` 是形参，`5` 是返回值（Return Value）。调用其他类型的静态方法（Static Method）时，通过类型名访问。调用实例方法（Instance Method）时，通过具体对象访问。这个示例的 `Add` 和入口方法（Main）在同一个类型里，可以直接写方法名。

## 提前返回/Early Return

返回语句（return）结束当前方法。写 `return value;` 时先把指定的值交回调用方。无返回值的方法可写 `return;`。方法里有循环时，退出循环（break）会接着执行循环后的语句，提前返回（Early Return）则直接结束整个方法。

```csharp
class Program
{
    static bool ContainsZero(int[] numbers)
    {
        foreach (int number in numbers)
        {
            if (number == 0)
            {
                return true;
            }
        }

        return false;
    }

    static void Main()
    {
        System.Console.WriteLine(ContainsZero(new[] { 3, 0, 5 }));
        System.Console.WriteLine(ContainsZero(new[] { 3, 5 }));
    }
}
```

依次输出 `True` 和 `False`。第一次调用找到零就结束，第二次检查完整个数组后才返回。

## 参数传递/Parameter Passing

| 方式 | 声明和调用 | 行为 |
| --- | --- | --- |
| 按值传递（Pass by Value） | `int value`、`Use(count)` | 默认复制实参的值。重新给形参赋值只改副本。若复制的是引用，仍能通过它修改同一个对象。 |
| 按引用传递（ref） | `ref int value`、`Use(ref count)` | 参数可读写调用方的变量，实参必须先有值。 |
| 输出参数（out） | `out int result`、`Use(out count)` | 实参可以尚未赋值，方法在正常返回前必须给参数赋值。 |

在 `int.TryParse("42", out int number)` 中，`out int number` 是输出参数（out）的调用写法。解析结果与成功条件见 [[Codex output/CSharp/03 类型转换 - Type Conversions#文本解析/Text Parsing|文本解析（Text Parsing）]]。另有只读引用参数（in），方法通过该参数读取调用方提供的值，编译器限制对该形参重新赋值。

## 递归/Recursion

递归（Recursion）是方法调用自身。先写终止条件（Base Case），再写使问题向终点收敛的递归步骤（Recursive Step）。例如从 `1` 加到 `n`，可以在 `n <= 0` 时返回 `0`，其余情况返回 `n + SumTo(n - 1)`。`SumTo(3)` 会逐层得到 `3 + 2 + 1 + 0`。

## 可选参数与命名实参/Optional Parameters and Named Arguments

可选参数（Optional Parameter）可在声明中给默认值。`int AddFee(int price, int fee = 0)` 允许写 `AddFee(20)`，由默认值提供费用。命名实参（Named Argument）在调用时标注形参名，如 `AddFee(price: 20, fee: 5)`。

## 表达式主体方法/Expression-bodied Methods

当实现可以写成一个表达式时，可用表达式主体（Expression Body）缩写。`static int Double(int value) => value * 2;` 等价于块主体里的 `return value * 2;`。

## 方法重载/Method Overloading

方法重载（Method Overloading）让同名方法接收不同的参数。比如同时声明 `Add(int left, int right)` 与 `Add(double left, double right)`，编译器根据传入实参选择重载。区分重载要看参数等签名信息，改变返回类型本身无法组成有效重载。

资料依据为 Microsoft Learn 的 C# 方法和方法参数文档。

## 忽略输出参数/Discarding Outputs

方法有时既返回执行结果，又通过 out 提供附加数据。在 Main 中写 `bool ok = int.TryParse("12", out _);` 后打印 ok 会看到 True。下划线在此用作弃元（Discard），表示不用保留解析出的整数。需要使用该值时改成 `out int value`，再打印 value。不要把未使用的输出误解为“不调用方法”。

## 换一个条件试试/Change One Thing

把 `return left + right;` 暂时改成 `return left - right;`，运行后再交换实参位置。

> [!example]- 先写下预测，再展开核对
> 依次得到 -1 和 1。原来的加法即使把顺序想反也得到 5，换成减法可以验证你对位置的理解。试过以后还原加号。
