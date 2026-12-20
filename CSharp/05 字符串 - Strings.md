---
domain: CSharp
type: concept
status: done
tags: [CSharp, 编程基础]
---

# 字符串/Strings

程序几乎离不开文字：玩家的昵称、物品说明、控制台提示语、用户输入的命令，全都是文本。在 C# 里，用来保存一串文字的类型就是**字符串（string）**，写法是用**双引号**把文字包起来，例如 `"Hello"`、`"Tile"`，甚至不包含任何字符的空字符串 `""`。

新手学习字符串时，最重要、也最容易踩坑的一个概念是：**字符串是不可变（Immutable）的引用类型**。用生活做类比：你可以把一个字符串想象成一张**塑封好的卡片**——上面印好了 `"Tile"`，你就再也不能直接擦掉或改写这张卡片上的字了。每次你做“拼接”“去空格”“转大写”等操作时，C# 实际上都是**重新印了一张新卡片返回给你**，原来的那张卡片依然原封不动。

本文所有示例均为纯 C# 代码，可直接放进 C# 控制台应用（Console Application）的 `Program.cs` 中运行。

## 读取与处理文本/Reading and Transforming Text

平时处理文本，最常做的是看长度、清理多余空格、查找里面有没有某个词、或者把两段文字拼在一起。下面介绍几个最基础也最常用的属性与方法：

| 成员 | 调用对象 | 参数 | 返回值 | 作用与边界说明 |
| --- | --- | --- | --- | --- |
| `Length`（属性） | 具体的 `string` 变量或字面量 | 无（它是属性，不加括号） | `int` | 返回字符个数（空字符串 `""` 返回 `0`；对 `null` 访问会抛 `NullReferenceException`）。 |
| `Trim()`（方法） | 具体的 `string` | 无（或可选传入要裁剪的字符） | 新 `string` | 去掉首尾的空白字符（空格、制表符、换行等），**不改原字符串**，也不会去掉文字中间的空格。 |
| `Contains(value)`（方法） | 具体的 `string` | `string value`（要找的子串） | `bool` | 判断是否包含指定文字。**默认区分大小写**；传入 `""` 返回 `true`；传入 `null` 会抛 `ArgumentNullException`。 |
| `+`（拼接运算符） | 两个 `string`（或 `string` 与其他值） | — | 新 `string` | 把两段文字按顺序接在一起，例如 `"Tile" + "map"` 得到 `"Tilemap"`，原字符串不变。 |

### 最小可运行示例/Minimal Runnable Example

```csharp
using System;

class Program
{
    static void Main()
    {
        // 1. 拼接不会改变原字符串
        string label = "Tile";
        string combined = label + "map";
        Console.WriteLine(label);      // 原字符串仍是 "Tile"
        Console.WriteLine(combined);   // 新字符串是 "Tilemap"

        // 2. 去除首尾空白并查看长度
        string rawInput = "  Map  ";
        string normalized = rawInput.Trim();
        Console.WriteLine(normalized);         // "Map"
        Console.WriteLine(rawInput.Length);    // 7（包含前后 4 个空格）
        Console.WriteLine(normalized.Length);  // 3

        // 3. 查找是否包含某个子串（区分大小写）
        Console.WriteLine(normalized.Contains("ap"));  // True
        Console.WriteLine(normalized.Contains("AP"));  // False
    }
}
```

**代码说明**：
- `rawInput.Trim()` 返回了一个去掉首尾空格的新字符串，我们用变量 `normalized` 把它接住了；原本的 `rawInput` 长度依然是 `7`。
- `normalized.Contains("AP")` 返回 `False`，因为默认查找严格区分大小写。
- 如果要判断两段**完整文本**是否一模一样，可以直接用 `==`，详见 [[CSharp/04 运算符 - Operators#相等比较/Equality Operators|相等比较（Equality Operators）]]。

**预期输出**：
```text
Tile
Tilemap
Map
7
3
True
False
```

## 字符串插值/String Interpolation

实际写程序时，我们经常要把变量的值塞进一句话里，比如显示 `"玩家 Alex 当前得分：100"`。如果全用 `+` 号拼接，写成 `"玩家 " + name + " 当前得分：" + score`，引号和加号一多就非常容易漏空格、看花眼。

C# 提供了更清爽的写法——**字符串插值（String Interpolation）**：只要在双引号前面加上 `$` 符号，就可以直接在字符串里面用花括号 `{}` 包住变量或表达式，C# 会自动把它们转成文字并填进去。

如果需要在同一段文字里换行，可以在字符串中写入**换行转义序列（Newline Escape Sequence）** `\n`（反斜杠加 `n`）。

### 最小可运行示例/Minimal Runnable Example

```csharp
using System;

class Program
{
    static void Main()
    {
        string playerName = "Alex";
        int count = 2;
        int unitPrice = 15;

        // 在 {} 里可以放变量，也可以直接放简单表达式
        string summary = $"Player: {playerName}, Items: {count}, Total: {count * unitPrice}";
        Console.WriteLine(summary);

        // 使用 \n 在一段字符串中换行
        string status = $"Status: Ready\nItems: {count}";
        Console.WriteLine(status);
    }
}
```

**代码说明**：
- `$` 必须紧贴着左边的双引号 `"`，中间不能有空格。
- `{count * unitPrice}` 先算出 `30`，再自动转成 `"30"` 拼进字符串。
- `\n` 不会原样打印出反斜杠和字母 `n`，而是让后面的 `Items: 2` 另起一行输出。

**预期输出**：
```text
Player: Alex, Items: 2, Total: 30
Status: Ready
Items: 2
```

## 新手常见误区/Common Pitfalls

1. **调用 `Trim()` 等方法后忘记用变量接住返回值**：
   ```csharp
   string text = "  Map  ";
   text.Trim();               // 错！新字符串被扔掉了，text 还是 "  Map  "
   text = text.Trim();        // 对！把返回的新字符串存回 text
   ```
   这是字符串“不可变性”带来的头号新手坑。`Trim`、`ToUpper`、`ToLower`、`Replace` 等所有文本处理方法都不会修改原字符串，必须接收返回值。
2. **忘记写插值符号 `$`**：
   写 `"Items: {count}"` 忘了开头的 `$`，控制台就会原样打印 `Items: {count}`，而不会替换成变量的值。
3. **混淆 `null`、`""`（空字符串）和 `"   "`（空白字符串）**：
   - `null` 表示根本没有字符串对象，访问 `.Length` 会崩溃。
   - `""` 是一个真实存在、长度为 `0` 的空字符串，访问 `.Length` 安全返回 `0`。
   - `"   "` 里面装着空格，长度大于 `0`。
   检查用户输入有没有填有效内容时，推荐使用 `string.IsNullOrWhiteSpace(input)`，它能一次检查上述三种情况。
4. **把文件路径里的反斜杠 `\` 当成普通字符**：
   在普通字符串里，`\` 会触发转义（如 `\n` 是换行），直接写 `"C:\new\file.txt"` 会把 `\n` 误认为换行。路径建议在引号前加 `@` 使用逐字字符串（如 `@"C:\new\file.txt"`）或把反斜杠双写为 `\\`。
5. **在 `Length` 后面误加括号**：
   `Length` 是属性不是方法，应写 `text.Length`，不要写成 `text.Length()`。

## 相关主题/Related Topics

- [[CSharp/01 数据类型 - Data Types|数据类型（Data Types）]]：了解引用类型与 `null` 的概念。
- [[CSharp/03 类型转换 - Type Conversions#文本解析/Text Parsing|文本解析（Text Parsing）]]：学习如何把字符串里的数字安全地解析为 `int` 或 `double`。
- [[CSharp/04 运算符 - Operators#相等比较/Equality Operators|相等比较（Equality Operators）]]：了解字符串用 `==` 按内容比较的规则。

资料依据为 Microsoft Learn 的 C# 内置引用类型、`System.String` 与字符串插值文档。
