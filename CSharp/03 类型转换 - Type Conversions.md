---
domain: CSharp
type: concept
status: done
tags: [CSharp, 编程基础]
---

# 类型转换/Type Conversions

在程序里，数据经常需要在不同类型之间“过手”：比如用户在控制台输入的永远是文字（`string`），但你要拿它来算总价（`int` 或 `decimal`）；又比如你算出了一个带小数的平均值（`double`），但界面上只想显示整数部分（`int`）。因为 C# 是严格检查类型的语言，不能把不同类型的值胡乱塞进同一个变量，所以就需要**类型转换（Type Conversion）**。

什么时候用？
- **已经是数字，只是要在不同数值类型之间转换**（如 `int` 转 `long`，或 `double` 转 `int`）：使用**隐式转换**或**显式转换**。
- **输入是文本（`string`），想从中读出数字或布尔值**（如 `"42"` 转成 `42`）：使用**文本解析（Parsing）**。

本文示例均为纯 C# 代码，可直接放进 C# 控制台应用（Console Application）的 `Program.cs` 中运行。

## 隐式与显式转换/Implicit and Explicit Conversions

用生活做类比：把一杯水倒进一个大水桶，肯定不会洒出来，可以放心自动倒；但把一桶水倒进一个小杯子，水可能会溢出来，所以必须由你亲手确认再倒。C# 的数值转换也是同样的道理：

### 隐式转换/Implicit Conversions

当目标类型**一定能完整装下**源类型的所有取值、不会丢数据时，编译器会自动完成转换，不需要写额外语法，这叫**隐式转换（Implicit Conversion）**。例如：
- `int` → `long`（小范围整数放进大范围整数）
- `int` → `double`（整数放进双精度小数）
- `float` → `double`（单精度小数放进双精度小数）

### 显式转换/Explicit Conversions

当目标类型范围更小，或者会**丢失小数部分/精度**时，编译器会拦住你，防止你不小心丢数据。如果你明确知道后果并坚持要转，就必须在值前面加上 `(目标类型)`，这叫**显式转换（Explicit Conversion）**（常称为强制转换，Cast）。

例如把 `double` 强制转成 `int`：`(int)4.9` 得到 `4`，`(int)-4.9` 得到 `-4`。注意：**浮点数强制转整数不是四舍五入，而是直接向零截断（去掉小数部分）**。如果需要四舍五入，应调用 `Math.Round(...)`。

### 最小可运行示例/Minimal Runnable Example

```csharp
using System;

class Program
{
    static void Main()
    {
        // 1. 隐式转换：int 自动转成 long 和 double，不会丢数据
        int smallNumber = 5;
        long whole = smallNumber;
        double precise = smallNumber;
        Console.WriteLine(whole);
        Console.WriteLine(precise);

        // 2. 显式转换：double 强制转成 int，小数部分会被直接截去
        double score = 4.9;
        int truncated = (int)score;
        Console.WriteLine(truncated);

        // 3. 负数同样是向零截断，而不是向下取整
        int negativeTruncated = (int)-4.9;
        Console.WriteLine(negativeTruncated);
    }
}
```

**代码说明**：
- `long whole = smallNumber;` 不需要写 `(long)`，因为 `long` 的范围完全包含 `int`。
- `int truncated = (int)score;` 显式去掉了 `4.9` 的 `.9`，得到 `4`。
- `(int)-4.9` 同样去掉小数部分，得到 `-4`。

**预期输出**：
```text
5
5
4
-4
```

> 边界提示：如果把一个超出 `int` 最大值（约 21 亿）的 `long` 强制转成 `int`，默认情况下不会报错，而是会发生**整数溢出（Overflow）**，算出一个完全出乎意料的错误数字。不确定范围是否越界时，应先做范围检查。

## 文本解析/Text Parsing

强制转换 `(int)` **不能**把字符串 `"42"` 变成数字 `42`（写 `(int)"42"` 会直接编译报错）。要把字符串里的文字内容读成目标类型的值，需要使用**文本解析（Parsing）**。

C# 的数值类型（如 `int`、`double`、`decimal`）都提供了 `TryParse` 方法，初学者应优先使用它。以 `int.TryParse` 为例：

- **调用对象**：类型名 `int`（这是一个静态方法，直接通过类型名调用）。
- **参数**：
  1. `string s`：要解析的文本，例如 `"42"` 或 `"abc"`（传入 `null` 也不会崩溃，而是返回 `false`）。
  2. `out int result`：一个**输出参数（out）**。你暂时可以把它理解为“专门用来接住解析结果的第二个出口”（详细规则见 [[CSharp/09 方法 - Methods#参数传递/Parameter Passing|参数传递（Parameter Passing）]]）。
- **返回值**：`bool`（布尔值）。解析成功返回 `true`，并且 `result` 里放着解析出的整数；解析失败返回 `false`，且 `result` 会被设为默认值 `0`。
- **边界情况**：如果字符串是 `null`、空字符串 `""`、包含非数字字母（如 `"12a"`）、带小数点（如 `"3.5"`）或超出 `int` 取值范围，`int.TryParse` 都不会让程序崩溃，而是安全地返回 `false`。

### 最小可运行示例/Minimal Runnable Example

```csharp
using System;

class Program
{
    static void Main()
    {
        // 情况 1：合法的整数文本
        bool parsed1 = int.TryParse("42", out int number1);
        Console.WriteLine(parsed1);
        Console.WriteLine(number1);

        // 情况 2：非法文本（包含字母），不会崩溃
        bool parsed2 = int.TryParse("42abc", out int number2);
        Console.WriteLine(parsed2);
        Console.WriteLine(number2);
    }
}
```

**代码说明**：
- 第 1 次调用输入 `"42"`，解析成功，`parsed1` 为 `true`，`number1` 为 `42`。
- 第 2 次调用输入 `"42abc"`，解析失败，`parsed2` 为 `false`，`number2` 为 `int` 的默认值 `0`。
- 在实际程序里读取用户输入时，应先用条件判断检查 `parsed` 是否为 `true`，再决定要不要使用 `number`（条件判断写法见 [[CSharp/07 条件分支 - Conditional Statements#条件判断/if and else|条件判断（if、else）]]）。

**预期输出**：
```text
True
42
False
0
```

> 对比 `int.Parse`：C# 也有直接返回结果的 `int.Parse("42")`，但它一旦遇到非法文本（如 `"abc"`）就会直接抛出异常导致程序崩溃。除非你百分之百确定输入一定合法，否则优先用 `TryParse`。同理，解析小数可以用 `double.TryParse` 或 `decimal.TryParse`。

## 新手常见误区/Common Pitfalls

1. **误以为 `(int)4.9` 会四舍五入成 `5`**：
   强制转换只会直接切掉小数部分，`(int)4.9` 结果是 `4`。需要四舍五入请用 `Math.Round(4.9)`（返回 `double`，再按需转 `int`）。
2. **试图用 `(int)"42"` 把字符串强转成整数**：
   字符串和整数不是同一种数值体系，强制转换无法通过编译，必须用 `int.TryParse`（或 `int.Parse`）。
3. **调用 `int.TryParse` 后不检查返回的 `bool` 就直接用结果**：
   当输入非法（例如用户输错成 `"hello"`）时，`out` 参数的值会变成 `0`。如果你不检查返回值是否为 `true`，程序就会把非法输入悄悄当成 `0` 来算，埋下隐蔽 Bug。
4. **把 `double` 直接赋给 `float` 或 `int` 而不显式转换**：
   例如 `double d = 3.5; int n = d;` 会编译报错，因为可能丢失小数部分，编译器不会自动帮你截断，必须显式写 `int n = (int)d;`。
5. **用 `int.TryParse` 去解析带小数点的文本**：
   `int.TryParse("3.14", out int n)` 会返回 `false`，因为 `3.14` 不是整数格式。带小数点的文本要先用 `double.TryParse` 或 `decimal.TryParse` 解析。

## 相关主题/Related Topics

- [[CSharp/01 数据类型 - Data Types|数据类型（Data Types）]]：回顾常见数值类型、取值范围与默认值。
- [[CSharp/05 字符串 - Strings|字符串（Strings）]]：学习如何把数字等值反向格式化成字符串（如字符串插值）。
- [[CSharp/07 条件分支 - Conditional Statements|条件分支（Conditional Statements）]]：配合 `TryParse` 的布尔结果决定下一步做什么。
- [[CSharp/09 方法 - Methods#参数传递/Parameter Passing|参数传递（Parameter Passing）]]：深入理解 `out` 输出参数的语法与规则。

资料依据为 Microsoft Learn 的 C# 类型转换、数值解析（TryParse）和方法参数文档。
