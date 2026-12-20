---
domain: CSharp
type: concept
status: done
tags: [CSharp, 编程基础]
---

# 数据类型/Data Types

在写程序时，电脑需要帮我们记住各种各样的信息：玩家当前的生命值（整数）、商品的价格（小数）、某个开关是否打开（真或假）、用户的昵称（文字）。**数据类型（Data Type）** 就像是给数据准备的不同规格的“收纳盒”：它决定了电脑要留出多大的空间来存这份数据、里面能放哪类值、允许对它做什么运算（比如数字可以加减，文字可以拼接），以及把数据交给另一个变量时是“复制一份新的”还是“共用同一份”。

如果没有数据类型，电脑就无法分辨内存里一串 `0` 和 `1` 到底是数字 `65` 还是字母 `'A'`，更不知道 `1 + 1` 该算出 `2` 还是拼成 `"11"`。在 C# 里，每当你准备保存一份数据或定义一个变量时，都需要明确它的数据类型。

本文所有示例均为纯 C# 代码，可直接放进 C# 控制台应用（Console Application）的 `Program.cs` 中运行。如果你还不熟悉 `class Program` 和 `static void Main()`，暂时把它们当作“程序固定入口外壳”即可，详细写法会在 [[CSharp/09 方法 - Methods|方法（Methods）]] 和 [[CSharp/10 类与封装 - Classes and Encapsulation|类与封装（Classes and Encapsulation）]] 中展开。

## 常见内置类型/Built-in Types

C# 已经提前准备了一批最常用的内置类型（Built-in Type），初学者先掌握下面这几个就能应对绝大多数日常需求：

| 类别 | C# 关键字 | 对应 .NET 类型名 | 存什么数据 | 常见写法举例 | 说明与适用场景 |
| --- | --- | --- | --- | --- | --- |
| 整数 | `int` | `System.Int32` | 约 ±21 亿以内的整数 | `42`、`-7`、`0` | 最常用的整数类型，计数、得分、年龄等优先选它。 |
| 长整数 | `long` | `System.Int64` | 非常大的整数（约 ±922 亿亿） | `5000000000L` | 超出 `int` 范围时使用，字面量常加后缀 `L`。 |
| 单精度小数 | `float` | `System.Single` | 带小数点的数（约 6–9 位有效数字） | `3.14f`、`0.5f` | 占用空间较小，字面量**必须加后缀 `f`**。 |
| 双精度小数 | `double` | `System.Double` | 带小数点的数（约 15–17 位有效数字） | `3.14`、`-0.25` | C# 小数的默认类型，普通科学或几何计算优先选它。 |
| 高精度小数 | `decimal` | `System.Decimal` | 28–29 位有效数字的小数 | `19.99m` | 精度极高，适合金额、财务计算，字面量**必须加后缀 `m`**。 |
| 布尔值 | `bool` | `System.Boolean` | 只有两个值：`true`（真）或 `false`（假） | `true`、`false` | 表示开关、状态或条件判断的结果。 |
| 单个字符 | `char` | `System.Char` | 单个字符，用**单引号**包裹 | `'A'`、`'中'` | 只能放一个字符，不能放空或放多个字符。 |
| 字符串 | `string` | `System.String` | 一串文字，用**双引号**包裹 | `"Hello"`、`""` | 表示名字、提示语等文本，详见 [[CSharp/05 字符串 - Strings|字符串（Strings）]]。 |

常见关键字和 .NET 类型名可以互换使用。例如 `int` 就是 `System.Int32` 的简短别名，`bool` 对应 `System.Boolean`，`string` 对应 `System.String`。平时写代码推荐直接用简短的关键字。

除了上面的具体类型，C# 还有两个特殊类型，初学者先认识概念即可：

- **对象类型（object）**：是 C# 里几乎所有类型的“总祖先”，它可以保存任何其他类型的值。但把 `int` 这类值类型放进 `object` 时，电脑需要临时把它包装成一个对象放进堆内存，这个过程叫**装箱（Boxing）**，会带来额外开销，因此平时能用具体类型就不要滥用 `object`。
- **动态类型（dynamic）**：普通类型在写完代码、点击编译时（Compile Time）就会检查拼写和用法有没有错；而 `dynamic` 会把成员访问等检查推迟到程序真正运行时（Runtime）。如果把名字拼错了，编译时不会提醒，跑到那一行才会突然报错，初学者日常练习应尽量避免使用。

### 最小可运行示例/Minimal Runnable Example

```csharp
using System;

class Program
{
    static void Main()
    {
        int score = 100;
        double temperature = 36.5;
        float speed = 4.5f;
        decimal price = 19.99m;
        bool isOnline = true;
        char grade = 'A';
        string playerName = "Alex";

        Console.WriteLine(score);
        Console.WriteLine(temperature);
        Console.WriteLine(speed);
        Console.WriteLine(price);
        Console.WriteLine(isOnline);
        Console.WriteLine(grade);
        Console.WriteLine(playerName);
    }
}
```

**代码说明**：
- 前 7 行分别用 7 种常见类型保存了不同种类的值，注意 `float` 末尾的 `f`、`decimal` 末尾的 `m`，以及 `char` 用单引号、`string` 用双引号。
- 后 7 行调用 `Console.WriteLine(...)` 把每个值逐行打印到控制台。

**预期输出**：
```text
100
36.5
4.5
19.99
True
A
Alex
```

## 值类型与引用类型/Value and Reference Types

在 C# 中，所有数据类型按“数据怎么存、赋值时怎么复制”分成两大阵营：**值类型（Value Type）**和**引用类型（Reference Type）**。用生活做类比：
- **值类型**就像把一份纸质文件**复印一份**给朋友：你在自己这份上涂改，朋友那份完全不受影响。
- **引用类型**就像把同一份在线文档的**共享链接**发给朋友：链接复制了一份，但两个链接指向同一份文档，朋友改了内容，你打开看到的也会变。

| 分类 | 常见代表 | 变量盒子里存的是什么 | 赋值给另一个变量时 |
| --- | --- | --- | --- |
| 值类型（Value Type） | `int`、`long`、`float`、`double`、`decimal`、`bool`、`char`、结构体（Struct） | 数据**值本身** | 复制一份完全独立的新值 |
| 引用类型（Reference Type） | 数组（Array）、字符串（string）、类（Class）的实例 | 指向真正对象的**引用（Reference，可理解为地址）**，或者表示“什么也没指向”的**空引用（null）** | 复制这份引用（地址），两个变量指向同一个对象 |

> 说明：这里提前用到了**数组（Array）**（可以把多个同类型数据排成一排保存的容器，详见 [[CSharp/06 数组 - Arrays|数组（Arrays）]]）和**类（Class）**（用于自己定义复杂数据结构的模板，详见 [[CSharp/10 类与封装 - Classes and Encapsulation|类与封装（Classes and Encapsulation）]]）。

下面的示例把值类型（`int`）和引用类型（`int[]` 整数数组）放在一起对比：

```csharp
using System;

class Program
{
    static void Main()
    {
        // 1. 值类型示例：复制的是值本身
        int original = 3;
        int copy = original;
        copy = 8;
        Console.WriteLine(original);

        // 2. 引用类型示例：复制的是指向同一个数组的地址
        int[] numbers = { 3 };
        int[] alias = numbers;
        alias[0] = 8;
        Console.WriteLine(numbers[0]);
    }
}
```

**逐段说明**：
1. `int copy = original;` 把数字 `3` 复印了一份放进 `copy`。接着 `copy = 8;` 只改了 `copy`，原来的 `original` 仍然是 `3`。
2. `int[] numbers = { 3 };` 创建了一个只装着数字 `3` 的数组；`int[] alias = numbers;` 并没有新建数组，而是让 `alias` 也指向同一个数组。接着 `alias[0] = 8;` 把这个数组第 1 个位置改成 `8`，因此通过 `numbers[0]` 读到的也变成了 `8`。

**预期输出**：
```text
3
8
```

> 补充：虽然 `string` 也是引用类型，但它是不可变的（不能原地修改里面的字符），表现上常给人“像值类型一样互不干扰”的感觉，原因见 [[CSharp/05 字符串 - Strings|字符串（Strings）]]。

## 默认值/Default Values

当你暂时还没有具体数值，但想给某种类型一个“干净的初始占位值”时，可以使用**默认值表达式（default）**。它会根据目标类型自动给出该类型的默认值：

| 类型 | 默认值 |
| --- | --- |
| 所有数值类型（`int`、`double`、`float`、`decimal` 等） | `0` |
| 布尔类型（`bool`） | `false` |
| 字符类型（`char`） | `'\0'`（编码为 0 的空字符） |
| 所有引用类型（`string`、数组、类实例等） | `null`（空引用，表示未指向任何对象） |
| 结构体（Struct） | 结构体内部每个字段各自的默认值组合 |

`default` 有两种常见写法：
- 简写 `default`：当左侧已经写明类型时，编译器能推断出要哪种默认值，例如 `int count = default;`。
- 显式写法 `default(类型)`：直接写出类型名，例如 `default(int)`、`default(bool)`。

```csharp
using System;

class Program
{
    static void Main()
    {
        int count = default;
        bool isReady = default(bool);
        string text = default;

        Console.WriteLine(count);
        Console.WriteLine(isReady);
        Console.WriteLine(text == null);
    }
}
```

**预期输出**：
```text
0
False
True
```

一个常见用途是在方法使用**输出参数（out）**时（输出参数是指方法除了返回值外，额外通过参数把结果“带出来”的机制，详见 [[CSharp/09 方法 - Methods#参数传递/Parameter Passing|参数传递（Parameter Passing）]]）：C# 规定即便操作失败，方法返回前也必须给 `out` 参数赋一个值。此时失败分支常写 `value = default;` 并返回 `false`，调用方先看返回的成功标志，再决定要不要使用这个值。

## 新手常见误区/Common Pitfalls

1. **给 `float` 赋值忘记加后缀 `f`**：
   写 `float speed = 3.5;` 会直接编译报错。因为 C# 默认把带小数点的字面量 `3.5` 当作精度更高的 `double`，不能自动塞进 `float`。正确写法是 `float speed = 3.5f;`。同理，`decimal` 字面量要加 `m`（如 `19.99m`）。
2. **混淆单引号 `' '` 和双引号 `" "`**：
   单引号只能包**单个字符**（`char`），例如 `'A'`；写 `'AB'` 或 `''` 都会报错。双引号用于**字符串**（`string`），可以空着 `""`，也可以放任意多个字符 `"A"`、`"Hello"`。
3. **把数字字符串和真正数字混为一谈**：
   `"42"` 是 `string`（两个文字字符 `'4'` 和 `'2'`），不能直接和 `int` 类型的 `42` 做数学加法。需要转换时，请查看 [[CSharp/03 类型转换 - Type Conversions#文本解析/Text Parsing|文本解析（Text Parsing）]]。
4. **对 `null` 的引用类型变量访问成员**：
   引用类型默认值为 `null`（空引用），表示“手里没有对象”。如果直接对 `null` 调用属性或方法（例如 `string s = null; Console.WriteLine(s.Length);`），程序会在运行时崩溃并抛出**空引用异常（NullReferenceException）**。使用前应确保已经赋值或先判断是否为 `null`。
5. **用 `float` 或 `double` 精确计算金额**：
   二进制浮点数无法精确表示某些十进制小数（例如 `0.1 + 0.2` 在 `double` 中可能是 `0.30000000000000004`）。涉及金钱、账单等要求十进制精确计算的场景，应使用 `decimal`。

## 相关主题/Related Topics

- [[CSharp/02 变量与赋值 - Variables and Assignment|变量与赋值（Variables and Assignment）]]：学习如何给数据起名字、存值和更新值。
- [[CSharp/03 类型转换 - Type Conversions|类型转换（Type Conversions）]]：学习不同类型之间如何安全转换，以及如何把文字转成数字。
- [[CSharp/05 字符串 - Strings|字符串（Strings）]]与 [[CSharp/06 数组 - Arrays|数组（Arrays）]]：深入学习两种最常用的引用类型。

资料依据为 Microsoft Learn 的 C# 内置类型、值类型、引用类型与默认值表达式文档。
