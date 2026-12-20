---
domain: CSharp
type: concept
status: done
tags: [CSharp, 编程基础]
---

# 条件分支/Conditional Statements

如果不做任何判断，程序就只能从第一行一路执行到最后一行，像一条没有岔路的单行道。但现实中的程序必须“看情况办事”：密码对了就登录成功，错了就提示重输；生命值归零就游戏结束，否则继续战斗；根据用户选的菜单编号执行不同功能。

**条件分支（Conditional Statement）**就是程序里的“岔路口指示牌”：它先检查一个条件，再决定走哪一条执行路径。
- 当你需要根据**范围、复合条件或真假判断**做决定时（比如 `score >= 60 && hasSubmitted`），用 `if / else`。
- 当你需要把**同一个值**拿去和几个**固定、明确的离散选项**一一比对时（比如状态码 `0`、`1`、`2` 或菜单指令 `"start"`、`"quit"`），用 `switch` 会更清晰。

本文所有示例均为纯 C# 代码，可直接放进 C# 控制台应用（Console Application）的 `Program.cs` 中运行。

## 条件判断/if and else

**条件语句（if）**圆括号里必须放一个能算出 `bool`（`true` 或 `false`）的**布尔条件（Boolean Condition）**。条件里的比较与逻辑写法见 [[CSharp/04 运算符 - Operators#相等比较/Equality Operators|相等比较（Equality Operators）]] 和 [[CSharp/04 运算符 - Operators#布尔运算与短路/Logical Operators and Short-Circuiting|布尔运算与短路（Logical Operators and Short-Circuiting）]]。

常见有三种组合形式：
1. **单分支 `if`**：条件为 `true` 就执行花括号里的代码，为 `false` 就直接跳过。
2. **二选一 `if / else`**：条件为 `true` 走 `if`，为 `false` 走**否则分支（else）**。
3. **多级阶梯 `if / else if / else`**：从上到下依次检查，**只要遇到第一个成立的条件就执行对应分支，并立刻跳过后面所有 `else if` 和 `else`**；如果全都不成立，才执行最后的 `else`。

### 最小可运行示例/Minimal Runnable Example

```csharp
using System;

class Program
{
    static void Main()
    {
        // 1. 基础 if / else
        int status = 0;
        if (status == 0)
        {
            Console.WriteLine("Ready");
        }
        else
        {
            Console.WriteLine("Busy");
        }

        // 2. 多级阶梯 if / else if / else
        int score = 78;
        if (score >= 90)
        {
            Console.WriteLine("Grade: A");
        }
        else if (score >= 60)
        {
            Console.WriteLine("Grade: Pass");
        }
        else
        {
            Console.WriteLine("Grade: Retry");
        }
    }
}
```

**代码说明**：
- 第 1 段：`status` 是 `0`，满足 `status == 0`，所以打印 `Ready`。如果你把 `status` 改成 `1`，就会走 `else` 打印 `Busy`。
- 第 2 段：`score` 是 `78`，先判断 `score >= 90`（不成立），再判断 `score >= 60`（成立），打印 `Grade: Pass` 后直接结束整组判断，不再看后面的 `else`。

**预期输出**：
```text
Ready
Grade: Pass
```

## 多分支选择/switch

当你要拿**同一个变量或表达式的值**去匹配多个固定情况时，连写五六个 `else if (code == ...)` 会显得很啰嗦。这时可以用**选择语句（switch）**：
- 每个具体选项写成一个**分支（case）**，后面跟冒号 `:`。
- 每个包含代码的 `case` 末尾必须用 `break;`（或 `return;` 等跳转语句）结束，明确告诉程序“这个分支做完了，跳出 `switch`”。
- **默认分支（default）**用来兜底：当上面的 `case` 全都没匹配上时执行它（类似于最后的 `else`）。

### 最小可运行示例/Minimal Runnable Example

```csharp
using System;

class Program
{
    static void Main()
    {
        int retryCount = 0;

        switch (retryCount)
        {
            case 0:
                Console.WriteLine("First attempt");
                break;
            case 1:
            case 2:
                // 多个空 case 可以共用同一段处理逻辑
                Console.WriteLine("Retry");
                break;
            default:
                Console.WriteLine("Too many retries");
                break;
        }
    }
}
```

**代码说明**：
- `retryCount` 是 `0`，命中 `case 0:`，打印 `First attempt`，遇到 `break;` 离开整个 `switch`。
- `case 1:` 下面没有写任何语句，直接连着 `case 2:`，表示 `1` 和 `2` 都会打印 `Retry`（这是 C# 允许的写法）。
- 把 `retryCount` 改成 `3`（或任何其他值），就会落入 `default:`，打印 `Too many retries`。

**预期输出**：
```text
First attempt
```

## 新手常见误区/Common Pitfalls

1. **`switch` 的 `case` 分支漏写 `break;`**：
   C# 不允许有代码的 `case` 自动“穿透”到下一个 `case`。如果写了 `Console.WriteLine(...)` 却忘了写 `break;`，编译器会直接报错。
2. **在 `if (条件)` 后面多写了一个分号 `;`**：
   ```csharp
   if (score >= 60);   // 错！这个分号代表“条件成立时什么也不做”
   {
       Console.WriteLine("Pass"); // 这行永远都会执行！
   }
   ```
   `if (...)` 后面直接跟花括号 `{`，**绝对不要加分号**。
3. **`else if` 的条件顺序写反，导致后面的分支永远进不去**：
   例如先写 `if (score >= 60)` 再写 `else if (score >= 90)`：当 `score` 为 `95` 时，第一个条件已经成立，程序永远不会走到 `>= 90` 的分支。写阶梯判断时应把**范围更窄、条件更严格的写在前面**。
4. **省略花括号 `{}` 导致误以为多行都属于 `if`**：
   虽然单行语句语法上可以省去 `{}`，但一旦后续加了第二行代码，第二行其实已经跑到了 `if` 外面，极易产生隐蔽 Bug。初学者养成**始终给 `if` / `else` 写全花括号 `{}`** 的习惯。
5. **在 `if` 条件里试图直接放整数（如 `if (count)`）**：
   和 C/C++ 或 JavaScript 不同，C# 要求 `if` 圆括号里必须是严格的 `bool` 类型，不能写 `if (count)`，必须明确写成 `if (count != 0)`。

## 相关主题/Related Topics

- [[CSharp/04 运算符 - Operators#相等比较/Equality Operators|相等比较（Equality Operators）]]与 [[CSharp/04 运算符 - Operators#条件运算符/Conditional Operator|条件运算符（Conditional Operator）]]：掌握条件表达式的写法与简单二选一简写。
- [[CSharp/08 循环语句 - Loops|循环语句（Loops）]]：把条件判断和重复执行结合起来。

资料依据为 Microsoft Learn 的 C# 选择语句（`if` 与 `switch`）文档。
