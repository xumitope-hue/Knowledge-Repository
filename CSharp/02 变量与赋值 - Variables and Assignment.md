---
domain: CSharp
type: concept
status: done
tags: [CSharp, 编程基础]
---

# 变量与赋值/Variables and Assignment

写程序时，数据很少是一成不变的：玩家的分数会增加、倒计时会减少、用户的名字会在运行时输入。如果我们每次都把数字写死在代码里，程序就没法记住中间结果，也没法随情况变化。**变量（Variable）**就像一个贴了名字标签的储物盒：我们先给盒子选好大小（数据类型）并贴上标签（变量名），之后就能随时通过名字取出里面的值，或者把新值放进去替换旧值。

把一个值放进变量盒子的动作，就叫**赋值（Assignment）**。几乎所有 C# 程序都会从声明变量和赋值开始。

本文示例均为纯 C# 代码，可直接放进 C# 控制台应用（Console Application）的 `Program.cs` 中运行。

## 声明、初始化和赋值/Declaration, Initialization, and Assignment

使用一个变量通常经历三个动作：

1. **声明（Declaration）**：告诉编译器“我要一个什么类型、叫什么名字的盒子”，例如 `int count;`。
2. **初始化（Initialization）**：在声明的同时（或第一次使用前）给它放进第一个值，例如 `int count = 2;`。C# 要求局部变量（Local Variable，即写在方法内部的变量）在**读取之前必须先赋值**，否则编译无法通过。
3. **赋值（Assignment）**：用**赋值运算符（Assignment Operator，`=`）**把新值存进已经声明过的变量里，覆盖掉原来的值。

要特别记住：**在编程里，`=` 不是数学上的“等于”，而是“把右边算出的结果，装进左边的变量里”**。执行 `count = count + 3;` 时，电脑严格按两步走：
1. 先计算等号右侧 `count + 3`（假设此时 `count` 是 `2`，算出 `5`）；
2. 再把结果 `5` 存回等号左侧的 `count` 中，覆盖掉原来的 `2`。

### 最小可运行示例/Minimal Runnable Example

```csharp
using System;

class Program
{
    static void Main()
    {
        // 声明并初始化变量
        int count = 2;
        Console.WriteLine(count);

        // 重新赋值：先算右边 (2 + 3 = 5)，再存回左边的 count
        count = count + 3;
        Console.WriteLine(count);

        // 也可以先声明，稍后再赋值（只要在读取前赋值即可）
        int bonus;
        bonus = 10;
        count = count + bonus;
        Console.WriteLine(count);
    }
}
```

**代码说明**：
- 第 1 次打印时，`count` 里装的是初始值 `2`。
- `count = count + 3;` 执行后，`count` 更新为 `5`。
- `bonus` 先声明再赋值为 `10`，最后 `count` 更新为 `5 + 10 = 15`。

**预期输出**：
```text
2
5
15
```

> 延伸：赋值时究竟是“复制一份新值”还是“复制指向同一对象的引用”，取决于变量的数据类型，详见 [[CSharp/01 数据类型 - Data Types#值类型与引用类型/Value and Reference Types|值类型与引用类型（Value and Reference Types）]]。

## 隐式类型局部变量/Implicitly Typed Local Variables

在方法内部声明变量时，如果右侧的初始值已经一眼就能看出类型，C# 允许用关键字 `var` 代替具体的类型名，这叫**隐式类型局部变量（Implicitly Typed Local Variable）**。编译器会在编译时根据右侧初值自动推断出它的真实类型。

```csharp
using System;

class Program
{
    static void Main()
    {
        var count = 2;          // 编译器推断为 int
        var price = 9.5;        // 编译器推断为 double
        var title = "Notebook"; // 编译器推断为 string

        count = 10;             // 合法：10 仍然是 int
        Console.WriteLine(count);
        Console.WriteLine(price);
        Console.WriteLine(title);
    }
}
```

**预期输出**：
```text
10
9.5
Notebook
```

初学者最容易误解 `var`，请记住它的 3 条硬规则：
1. **`var` 仍然是强类型，不是“万能类型”**：`var count = 2;` 一旦推断出 `count` 是 `int`，后面就不能再写 `count = "hello";`，否则会编译报错。
2. **使用 `var` 时必须在同一行初始化**：只写 `var count;` 会报错，因为编译器没东西可推断；写 `var x = null;` 也会报错，因为 `null` 无法确定具体是哪种引用类型。
3. **以代码可读性为先**：当右侧类型很明显时（例如 `var count = 2;`），用 `var` 可以减少重复；如果右侧让人一眼看不出具体类型，直接写出明确类型（如 `int`、`string`）往往更好读。

## 常量与命名习惯/Constants and Naming Conventions

### 常量/Constants

如果一个值在程序运行期间**永远不应该被修改**（例如每周天数 `7`、圆周率近似值 `3.14159`），可以在类型前加上 `const` 关键字声明为**常量（Constant）**。常量必须在声明时就赋值，之后任何试图修改它的代码都会直接编译报错，帮你提前防住手误。

```csharp
const int DaysPerWeek = 7;
// DaysPerWeek = 8; // 编译错误：常量不能被重新赋值
```

### 命名规则与习惯/Naming Rules and Conventions

- **语法硬规则**：变量名可以包含字母、数字和下划线 `_`，但**不能以数字开头**（如 `1stScore` 非法），也**不能直接用 C# 关键字**（如 `int`、`class`），且 C# **严格区分大小写**（`score` 和 `Score` 是两个不同的变量）。
- **社区推荐习惯**：局部变量和参数通常使用**小驼峰命名法（camelCase）**，即首字母小写、后续每个单词首字母大写，如 `playerScore`、`maxRetryCount`。尽量起有意义的名字，避免到处写 `a`、`b`、`x1`。

## 新手常见误区/Common Pitfalls

1. **在同一作用域内重复声明同名变量**：
   先写了 `int count = 2;`，下面又写 `int count = 5;` 会编译报错。修改已有变量的值时**不要再写类型名**，直接写 `count = 5;`。
2. **读取尚未赋值的局部变量**：
   ```csharp
   int count;
   Console.WriteLine(count); // 编译错误：使用了未赋值的局部变量
   ```
   C# 不会给局部变量自动填 `0`，使用前必须先赋值（或显式初始化为 `default`）。
3. **把赋值方向写反**：
   `2 = count;` 是非法的。赋值运算符 `=` 的**左边必须是可写入的变量**，右边才是要放进去的值或表达式。
4. **把 `=` 当成“判断是否相等”**：
   `=` 是赋值，判断两个值是否相等要用两个等号 `==`，详见 [[CSharp/04 运算符 - Operators#相等比较/Equality Operators|相等比较（Equality Operators）]]。
5. **误以为 `var` 可以随时改变变量类型**：
   `var` 只是让编译器帮你省去手写类型名，推断完成后类型就彻底固定了，不能先存数字再改存字符串。

## 相关主题/Related Topics

- [[CSharp/01 数据类型 - Data Types|数据类型（Data Types）]]：了解不同类型能存什么值以及赋值时的复制行为。
- [[CSharp/03 类型转换 - Type Conversions|类型转换（Type Conversions）]]：了解把一种类型的值赋给另一种类型变量时的规则。
- [[CSharp/04 运算符 - Operators|运算符（Operators）]]：学习用算术、比较和复合赋值运算符操作变量。

资料依据为 Microsoft Learn 的 C# 变量、隐式类型局部变量与常量文档。
