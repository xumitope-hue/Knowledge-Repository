---
domain: CSharp
type: concept
status: done
tags: [CSharp, 编程基础]
---

# 方法/Methods

随着程序越写越长，你会发现同一段计算逻辑经常在好几个地方反复出现——比如每次结算都要算“原价加运费”、每次输入都要检查“数组里有没有 0”。如果把这些代码到处复制粘贴，不仅让 `Main` 长达几百行难以阅读，以后规则一改还得满世界找哪里漏改了。

**方法（Method）**就像一台贴好名字的“专用加工机”：你把一段完整的功能封装进去，起一个见名知意的名字；以后只要呼叫这个名字、塞进原料（参数），它就会帮你把活干完，并把成品（返回值）交回来。

- **什么时候用**：当一段代码需要被重复使用，或者逻辑太长需要拆分成几个职责清晰的小步骤时，就应该把它抽成方法。

本文所有示例均为纯 C# 代码，带有完整 `class Program` 和 `Main`，可直接放进 C# 控制台应用（Console Application）的 `Program.cs` 中运行。

## 方法声明/Method Declaration

**方法声明（Method Declaration）**就是定义这台“加工机”长什么样、收什么原料、吐什么成品。基本结构如下：

```csharp
[访问修饰符] [static] 返回类型 方法名(形参列表)
{
    // 方法体（Method Body）：要执行的具体代码
}
```

逐项拆解：
- **访问修饰符（Access Modifier）**：控制谁能调用这个方法（如 `public`、`private`，详见 [[CSharp/10 类与封装 - Classes and Encapsulation|类与封装（Classes and Encapsulation）]]），省略时在类内部默认是 `private`。
- **静态修饰符（`static`）**：加上 `static` 表示它属于类本身，可以直接在 `static void Main()` 里调用；不加 `static` 的是**实例方法（Instance Method）**，需要先创建对象再用 `对象名.方法名()` 调用。
- **返回类型（Return Type）**：声明方法干完活后交回什么类型的值（如 `int`、`bool`、`string`）。如果方法只做事不交回任何值（比如只负责打印一句话），返回类型写关键字 `void`。
- **方法名（Method Name）**：C# 习惯使用**大驼峰命名法（PascalCase）**，每个单词首字母大写，通常用动词开头，如 `Add`、`PrintScore`、`ContainsZero`。
- **形参列表（Parameter List）**：圆括号里列出需要接收的数据，写明“类型 名字”，多个参数用逗号隔开，如 `(int left, int right)`；不需要参数就留空 `()`。

## 调用方法并接收返回值/Method Calls and Return Values

定义好方法后，程序不会自动运行它，必须通过**调用方法（Method Call）**来启动它。注意区分一对容易混淆的术语：
- **形参（Parameter）**：写在方法**声明**里的“空槽位变量”，比如 `Add(int left, int right)` 里的 `left` 和 `right`。
- **实参（Argument）**：在**调用**时真正塞进去的值，比如 `Add(2, 3)` 里的 `2` 和 `3`。

方法如果有返回值，把调用表达式写在赋值 `=` 的右侧，就能用变量把**返回值（Return Value）**接住。

```csharp
using System;

class Program
{
    // 声明一个静态方法：接收两个 int 形参，返回它们的和（int）
    static int Add(int left, int right)
    {
        return left + right;
    }

    // 声明一个无返回值（void）的方法：只负责打印欢迎语
    static void Greet(string name)
    {
        Console.WriteLine($"Hello, {name}!");
    }

    static void Main()
    {
        // 调用 Add，传入实参 2 和 3，用 total 接收返回值 5
        int total = Add(2, 3);
        Console.WriteLine(total);

        // 调用无返回值的方法，不需要也不可以赋值给变量
        Greet("Alex");
    }
}
```

**代码说明**：
- `Add` 和 `Main` 在同一个类 `Program` 里，且都是静态方法（Static Method），所以直接写 `Add(2, 3)` 就能调用。
- 调用**其他类型**的静态方法时，要通过“类型名.方法名”访问，例如 `Console.WriteLine(...)`、`int.TryParse(...)`、`Array.Find(...)`。
- 调用**实例方法**时，要通过“具体对象.方法名”访问，例如 `text.Trim()`，点号左边的 `text` 就是调用该方法的对象。

**预期输出**：
```text
5
Hello, Alex!
```

## 提前返回/Early Return

**返回语句（`return`）**有两个作用：
1. 把后面的值交回给调用方（如果返回类型是 `void`，则直接写 `return;` 而不跟值）。
2. **立刻结束当前整个方法**，方法里 `return` 后面的所有代码都不再执行。

在方法内部写循环查找数据时，一旦找到答案就可以立刻用 `return` 结束整个方法，这叫**提前返回（Early Return）**。对比一下循环里的 `break`：`break` 只跳出循环，还会继续跑循环后面的语句；而 `return` 会直接结束整个方法。

```csharp
using System;

class Program
{
    static bool ContainsZero(int[] numbers)
    {
        foreach (int number in numbers)
        {
            if (number == 0)
            {
                return true;  // 一找到 0 就立刻返回 true，结束整个方法
            }
        }

        return false;  // 全部查完都没找到 0，才返回 false
    }

    static void Main()
    {
        Console.WriteLine(ContainsZero(new[] { 3, 0, 5 }));
        Console.WriteLine(ContainsZero(new[] { 3, 5 }));
    }
}
```

**代码说明**：
- 第 1 次调用查到第 2 个元素 `0` 时，直接 `return true;`，连后面的 `5` 都不看了。
- 第 2 次调用跑完整个数组都没遇到 `0`，循环结束后执行最后的 `return false;`。

**预期输出**：
```text
True
False
```

## 参数传递/Parameter Passing

把变量作为实参传进方法时，C# 支持多种传递方式，决定了“方法内部修改形参，会不会影响到外面的原变量”：

| 传递方式 | 声明与调用写法 | 行为与前提 |
| --- | --- | --- |
| 按值传递（Pass by Value，默认） | 声明：`int value`<br>调用：`Use(count)` | 把实参的值**复印一份**给形参。方法里给形参重新赋值只改副本，不影响外面的 `count`。若传的是引用类型（如数组），复印的是引用地址，仍可通过它修改同一个数组里的元素。 |
| 按引用传递（`ref`） | 声明：`ref int value`<br>调用：`Use(ref count)` | 形参直接绑定外面的变量本身，方法里可读可改，改动直接生效。**前提**：调用前实参必须先赋过初值。 |
| 输出参数（`out`） | 声明：`out int result`<br>调用：`Use(out int count)` | 专门用来让方法“多带出一个结果”。调用前实参**可以没有初值**，但**方法在正常返回前必须给 `out` 参数赋值**。 |
| 只读引用参数（`in`） | 声明：`in int value`<br>调用：`Use(in count)` | 按引用传入但禁止方法修改该形参，常用于避免大型结构体复制开销。 |

例如前面学过的 `int.TryParse("42", out int number)`，就是典型的 `out` 输出参数用法：返回值 `bool` 告诉我们成没成功，`out int number` 顺便把解析出的整数带出来（详见 [[CSharp/03 类型转换 - Type Conversions#文本解析/Text Parsing|文本解析（Text Parsing）]]）。

```csharp
using System;

class Program
{
    static void AddOneByValue(int value)
    {
        value += 1;  // 只改了副本
    }

    static void AddOneByRef(ref int value)
    {
        value += 1;  // 直接修改调用方的变量
    }

    static bool TryDivide(int dividend, int divisor, out int quotient)
    {
        if (divisor == 0)
        {
            quotient = default;  // 即使失败，返回前也必须给 out 参数赋值
            return false;
        }

        quotient = dividend / divisor;
        return true;
    }

    static void Main()
    {
        int count = 10;
        AddOneByValue(count);
        Console.WriteLine(count);  // 仍是 10

        AddOneByRef(ref count);
        Console.WriteLine(count);  // 变成 11

        bool ok = TryDivide(20, 4, out int result);
        Console.WriteLine($"{ok}, {result}");  // True, 5
    }
}
```

**预期输出**：
```text
10
11
True, 5
```

## 递归/Recursion

**递归（Recursion）**是指一个方法在内部**调用它自己**，把一个大问题拆成规模更小的同类子问题。

写递归必须牢记两条铁律，缺一不可：
1. **终止条件（Base Case）**：最简单、不用再拆就能直接得出答案的情况（负责让递归停下来）。
2. **递归步骤（Recursive Step）**：调用自身，并且每次传入的参数都要**朝着终止条件靠近**。

例如计算从 `1` 加到 `n`：`SumTo(3)` = `3 + SumTo(2)` = `3 + 2 + SumTo(1)` = `3 + 2 + 1 + SumTo(0)` = `3 + 2 + 1 + 0` = `6`。

```csharp
using System;

class Program
{
    static int SumTo(int n)
    {
        if (n <= 0)
        {
            return 0;  // 终止条件：n <= 0 时停止继续调用自己
        }

        return n + SumTo(n - 1);  // 递归步骤：每次把 n 减 1，向 0 收敛
    }

    static void Main()
    {
        Console.WriteLine(SumTo(3));  // 6
    }
}
```

**预期输出**：
```text
6
```

## 可选参数与命名实参/Optional Parameters and Named Arguments

- **可选参数（Optional Parameter）**：在声明形参时直接用 `=` 给它一个默认值。调用时如果不想传这个参数，可以直接省略，方法会自动使用默认值。**规则**：可选参数必须全部放在必需参数的**后面**。
- **命名实参（Named Argument）**：调用时显式写出 `形参名: 实参值`，可以让人一眼看懂每个数字代表什么，也能按任意顺序传参。

```csharp
using System;

class Program
{
    static int AddFee(int price, int fee = 0)
    {
        return price + fee;
    }

    static void Main()
    {
        Console.WriteLine(AddFee(20));                 // 省略 fee，使用默认值 0 -> 20
        Console.WriteLine(AddFee(20, 5));              // 传入 fee 为 5 -> 25
        Console.WriteLine(AddFee(fee: 5, price: 20));  // 使用命名实参，顺序可调 -> 25
    }
}
```

**预期输出**：
```text
20
25
25
```

## 表达式主体方法/Expression-bodied Methods

如果一个方法的代码非常简短，**只有一行表达式**，可以用箭头符号 `=>` 写成**表达式主体（Expression Body）**，省去花括号和 `return` 关键字。它和普通块主体写法完全等价，只是更紧凑。

```csharp
using System;

class Program
{
    // 等价于 static int Double(int value) { return value * 2; }
    static int Double(int value) => value * 2;

    static void Main()
    {
        Console.WriteLine(Double(7));  // 14
    }
}
```

**预期输出**：
```text
14
```

## 方法重载/Method Overloading

**方法重载（Method Overloading）**允许在同一个类里定义多个**名字完全相同、但参数列表不同**（参数个数不同、参数类型不同，或参数顺序不同）的方法。调用时，编译器会根据你传入的实参类型和个数，自动挑出最匹配的那一个版本。

```csharp
using System;

class Program
{
    static int Add(int left, int right) => left + right;
    static double Add(double left, double right) => left + right;

    static void Main()
    {
        Console.WriteLine(Add(2, 3));      // 自动调用 int 版本 -> 5
        Console.WriteLine(Add(2.5, 3.1));  // 自动调用 double 版本 -> 5.6
    }
}
```

**预期输出**：
```text
5
5.6
```

> 关键边界：**仅仅改变返回类型无法构成有效重载**。例如同时声明 `int Calc(int x)` 和 `double Calc(int x)` 会直接编译报错，因为调用 `Calc(5)` 时编译器根本分不清你要哪一个。

## 新手常见误区/Common Pitfalls

1. **有返回值的方法漏写了某些分支的 `return`**：
   只要返回类型不是 `void`，方法里**每一条可能的执行路径**都必须有 `return`（例如 `if` 里写了 `return`，但 `else` 里忘了写），否则编译器会报错“并非所有代码路径都返回值”。
2. **调用 `ref` 或 `out` 方法时忘了在调用处也写关键字**：
   不仅方法声明里要写 `ref` / `out`，调用时也必须写 `AddOneByRef(ref count)`、`TryDivide(20, 4, out int result)`，少写一边都会编译报错。
3. **写递归时忘了终止条件，或参数没有向终止条件收敛**：
   例如写成 `SumTo(n)` 里调用 `SumTo(n)` 而不是 `SumTo(n - 1)`，方法会无限嵌套调用自己，迅速耗尽调用栈内存，触发**栈溢出异常（StackOverflowException）**导致程序直接崩溃。
4. **只改返回类型就以为完成了方法重载**：
   重载看的是方法名和**参数列表**（参数个数、类型、顺序），不看返回类型。
5. **在 `static void Main()` 中直接调用没有 `static` 修饰的方法**：
   静态方法内部不能直接调用同一类里的非静态（实例）方法。初学者在 `Program` 类里练习写辅助方法时，记得在返回类型前面加上 `static`，或者先用 `new` 创建类的实例后再调用（详见 [[CSharp/10 类与封装 - Classes and Encapsulation|类与封装（Classes and Encapsulation）]]）。

## 相关主题/Related Topics

- [[CSharp/03 类型转换 - Type Conversions#文本解析/Text Parsing|文本解析（Text Parsing）]]：结合 `int.TryParse` 巩固 `out` 参数的实际用法。
- [[CSharp/08 循环语句 - Loops#跳过一轮与退出循环/break and continue|跳过一轮与退出循环（break and continue）]]：对比循环内 `break` 与方法内 `return` 的不同作用范围。
- [[CSharp/10 类与封装 - Classes and Encapsulation|类与封装（Classes and Encapsulation）]]：进一步理解实例方法、静态方法与访问修饰符。

资料依据为 Microsoft Learn 的 C# 方法、方法参数、可选参数、表达式主体成员与方法重载文档。
