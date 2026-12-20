---
domain: CSharp
type: concept
status: done
tags: [CSharp, 编程基础]
---

# 运算符/Operators

有了变量保存数据之后，程序还需要对这些数据做加工和判断：比如把两件商品的价格加起来、判断玩家分数有没有达到及格线、同时检查“已登录”且“余额足够”。**运算符（Operator）**就是用来完成计算、比较、组合条件或给变量赋值的符号（比如 `+`、`==`、`&&`）。

如果不懂运算符的规则，很容易写出看似合理却算出错误结果的代码（例如以为 `5 / 2` 等于 `2.5`，或者把判断相等写成单等号 `=`）。运算得到的结果经常会存进变量，或者作为 [[CSharp/07 条件分支 - Conditional Statements|条件分支（Conditional Statements）]] 的判断依据。

本文所有示例均为纯 C# 代码，可直接放进 C# 控制台应用（Console Application）的 `Program.cs` 中运行。

## 常见运算符/Common Operators

下面是最常用的五大类运算符：

| 用途 | 常见写法 | 例子与说明 |
| --- | --- | --- |
| 赋值（Assignment） | `=`、复合赋值 `+=`、`-=`、`*=`、`/=` | `x = 5` 把 5 存进 `x`；`x += 3` 等价于 `x = x + 3`。 |
| 算术（Arithmetic） | `+`、`-`、`*`、`/`、`%`（取余） | `7 % 3` 求 7 除以 3 的余数，结果为 `1`；`++`、`--` 分别加 1、减 1。 |
| 大小比较（Comparison） | `<`、`<=`、`>`、`>=` | 返回 `bool`（`true` 或 `false`），例如 `5 > 3` 为 `true`。 |
| 相等与不等（Equality and Inequality） | `==`、`!=` | 判断两边是否相等（`==`）或不相等（`!=`），返回 `bool`。 |
| 布尔逻辑（Boolean Logic） | `&&`（与）、`\|\|`（或）、`!`（非） | 把多个 `bool` 条件组合成一个最终的 `bool` 结果。 |

### 算术与复合赋值示例/Arithmetic Example

```csharp
using System;

class Program
{
    static void Main()
    {
        int a = 5;
        int b = 2;

        Console.WriteLine(a + b);    // 7
        Console.WriteLine(a - b);    // 3
        Console.WriteLine(a * b);    // 10
        Console.WriteLine(a / b);    // 2（两个整数相除，直接舍去小数部分！）
        Console.WriteLine(a % b);    // 1（5 除以 2 余 1）
        Console.WriteLine(5.0 / 2);  // 2.5（只要有一边是小数，结果就是小数）

        int total = 10;
        total += 5;                  // 等价于 total = total + 5
        Console.WriteLine(total);    // 15
    }
}
```

**代码说明**：
- `a / b` 中两边都是 `int`，C# 会执行**整数除法（Integer Division）**，直接丢弃小数部分得到 `2`，而不是 `2.5`。
- 把其中一边写成小数（如 `5.0 / 2` 或 `(double)a / b`），就会执行浮点数除法，得到 `2.5`。
- `%` 是取余运算符，常用来判断奇偶（`n % 2 == 0` 表示偶数）或循环计数。

**预期输出**：
```text
7
3
10
2
1
2.5
15
```

## 相等比较/Equality Operators

**相等运算符（Equality Operator，`==`）**用来判断左右两边是否相等，返回 `bool`；**不等运算符（`!=`）**判断两边是否不相等，同样返回 `bool`。

请务必区分 `==` 和 `=`：
- `status == 0` 是在**提问**：“`status` 的值等于 0 吗？”结果是 `true` 或 `false`，常放进 [[CSharp/07 条件分支 - Conditional Statements#条件判断/if and else|条件判断（if、else）]] 里。
- `status = 0` 是在**命令**：“把 `0` 存进 `status` 里。”

不同类型用 `==` 时的比较规则不同：
- **值类型（如 `int`、`double`、`bool`）**：直接比较两边的数值是否相等。
- **字符串（`string`）**：虽然是引用类型，但 C# 特意让它的 `==` **按文字内容逐字比较**（区分大小写）。
- **普通引用类型（如数组、自定义类）**：默认比较的是**两个变量是不是指向内存里的同一个对象**，而不是内容一不一样（除非这个类自己重写了相等规则）。

如果你明确想不管内容、只问“两个引用变量是不是指向同一个对象”，可以调用 `Object.ReferenceEquals`：
- **调用对象**：类型名 `Object`（静态方法）。
- **参数**：`object objA`、`object objB`（要比较的两个对象）。
- **返回值**：`bool`。指向同一个对象（或者两者都是 `null`）返回 `true`，否则返回 `false`。
- **边界**：对值类型（如两个 `int`）调用 `Object.ReferenceEquals` 时，两边会各自装箱成不同的临时对象，因此总会返回 `false`，不要拿它去比较值类型。

```csharp
using System;

class Program
{
    static void Main()
    {
        int status = 0;
        Console.WriteLine(status == 0);   // True
        Console.WriteLine(status != 0);   // False

        // 字符串按内容比较
        string s1 = "Hi";
        string s2 = "H" + "i";
        Console.WriteLine(s1 == s2);      // True

        // 数组默认按“是否是同一个数组对象”比较
        int[] arr1 = { 1, 2 };
        int[] arr2 = { 1, 2 };
        int[] arr3 = arr1;
        Console.WriteLine(arr1 == arr2);                        // False（内容相同，但是两个不同的数组）
        Console.WriteLine(arr1 == arr3);                        // True（指向同一个数组）
        Console.WriteLine(Object.ReferenceEquals(arr1, arr3));  // True
    }
}
```

**预期输出**：
```text
True
False
True
False
True
True
```

## 布尔运算与短路/Logical Operators and Short-Circuiting

当我们需要把多个判断条件合在一起时，使用布尔逻辑运算符：
- **逻辑非（`!`）**：把 `true` 变 `false`，把 `false` 变 `true`（“取反”）。
- **逻辑与（`&&`）**：左右**两边都为 `true`** 时结果才是 `true`（“并且”）。
- **逻辑或（`||`）**：左右**只要有一边为 `true`** 结果就是 `true`（“或者”）。

`&&` 和 `||` 有一个非常实用的特性叫**短路求值（Short-Circuit Evaluation）**：只要看了左边就已经能确定最终结果，右边就**根本不会执行**。
- 对于 `&&`：如果左边已经是 `false`，整个表达式肯定为 `false`，直接跳过右边。
- 对于 `||`：如果左边已经是 `true`，整个表达式肯定为 `true`，直接跳过右边。

生活中可以这样理解：老师说“作业写完**并且**签了字才能看电视”，如果发现作业没写完，就不用再翻开检查有没有签字了。

这个特性最常见的用途就是**先判空再访问成员**，避免程序崩溃：

```csharp
using System;

class Program
{
    static void Main()
    {
        bool isWeekend = false;
        bool isHoliday = true;
        Console.WriteLine(!isWeekend);              // True
        Console.WriteLine(isWeekend && isHoliday);  // False
        Console.WriteLine(isWeekend || isHoliday);  // True

        // 短路求值保护：value 是 null，左边 value != null 为 False，
        // 右边的 value.Length > 0 根本不会执行，因此不会报错崩溃！
        string value = null;
        bool hasText = value != null && value.Length > 0;
        Console.WriteLine(hasText);                 // False
    }
}
```

**预期输出**：
```text
True
False
True
False
```

## 条件运算符/Conditional Operator

**条件运算符（Conditional Operator，`?:`）**（常叫三元运算符）是 `if / else` 的精简版，专门用于“根据一个布尔条件，在两个值之间二选一”。

语法：`条件 ? 条件为真时的值 : 条件为假时的值`

```csharp
using System;

class Program
{
    static void Main()
    {
        int score = 58;
        string label = score >= 60 ? "Pass" : "Retry";
        Console.WriteLine(label);

        score = 85;
        label = score >= 60 ? "Pass" : "Retry";
        Console.WriteLine(label);
    }
}
```

**代码说明**：
- 第 1 次 `score >= 60` 为 `false`，选中冒号右边的 `"Retry"`。
- 第 2 次 `score >= 60` 为 `true`，选中问号右边的 `"Pass"`。

**预期输出**：
```text
Retry
Pass
```

**使用边界**：条件运算符只适合“选一个简单结果赋值”的场景，而且问号和冒号两侧的表达式必须能得到兼容的类型。如果每个分支要执行多行语句，或者条件嵌套很深，请改用 [[CSharp/07 条件分支 - Conditional Statements#条件判断/if and else|条件判断（if、else）]]，不要把多个 `?:` 套在一起写成天书。

## 新手常见误区/Common Pitfalls

1. **把整数除法当成小数除法（`5 / 2 == 2`）**：
   只要除号两边都是整数（如 `int`），结果就一定是整数，小数部分直接被砍掉。想得到 `2.5`，至少要把一边转成小数，例如 `5.0 / 2` 或 `(double)a / b`。
2. **把赋值 `=` 错写成相等判断 `==`，或反过来**：
   判断 `x` 是否等于 `10` 要写 `x == 10`；把 `10` 放进 `x` 要写 `x = 10`。在 `if (x = 10)` 里 C# 会帮你报错拦截（因为 `10` 不是 `bool`），但如果是 `bool` 变量（如 `if (isDone = true)`），编译器只会警告而不会拦住，结果变成“把 `isDone` 改成 `true` 且条件永远成立”，要格外留心。
3. **写数学连等或连不等式（如 `0 < x < 10`）**：
   C# 不支持 `0 < x < 10` 这种写法，必须拆成两个条件再用 `&&` 连起来：`x > 0 && x < 10`。
4. **不清楚运算符优先级，导致计算顺序跑偏**：
   例如 `*`、`/` 优先于 `+`、`-`，`&&` 优先于 `||`。当表达式里混着多种运算符时，**拿不准就加圆括号 `()`**，既能确保顺序正确，又让代码更好读。
5. **把短路判空的左右顺序写反**：
   写 `value.Length > 0 && value != null` 会先执行左边，如果 `value` 是 `null` 当场就会崩溃。判空条件 `value != null` **必须写在 `&&` 的左边**。

## 相关主题/Related Topics

- [[CSharp/02 变量与赋值 - Variables and Assignment|变量与赋值（Variables and Assignment）]]：回顾赋值运算符 `=` 的执行方向。
- [[CSharp/03 类型转换 - Type Conversions|类型转换（Type Conversions）]]：了解除法前把整数显式转成 `double` 的方法。
- [[CSharp/07 条件分支 - Conditional Statements|条件分支（Conditional Statements）]]：把比较和逻辑运算的结果用来控制程序走向。

资料依据为 Microsoft Learn 的 C# 算术、比较、布尔逻辑、相等和条件运算符文档。
