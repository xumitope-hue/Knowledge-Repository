---
domain: CSharp
type: concept
status: done
tags: [CSharp, 编程基础]
---

# 命名空间/Namespaces

当你的程序只有一两个文件时，所有类放在一起并不乱。但等项目变大，或者引入了别人写的代码库之后，很快就会遇到“撞名”的麻烦：你写了一个表示提示弹窗的 `Dialog` 类，第三方工具包里也有一个 `Dialog` 类；你写了一个 `Player` 类，存档模块里又想定义一个同名结构。如果所有类型都挤在同一个全局空间里，编译器根本分不清你到底想用哪一个。

**命名空间（Namespace）**就像电脑里的“文件夹”：你可以在 `工作` 文件夹和 `旅行` 文件夹里各自放一个名为 `清单.txt` 的文件而互不冲突。同样地，C# 用命名空间把功能相关的类型归类打包，并用点号 `.` 表示层级路径。例如你一直用的 `System.Console`，其中 `System` 是命名空间，`Console` 是里面的类名。

- **什么时候用**：只要你在写多文件项目、组织自己的功能模块，或者要使用 .NET 标准库与第三方库里的类型（如 `System.Console`、`System.Collections.Generic.List<T>`），就会用到命名空间。

本文所有示例均为纯 C# 代码，带有完整 `class Program` 和 `Main`，可直接放进 C# 控制台应用（Console Application）的 `Program.cs` 中运行。

## 完全限定与导入/Fully Qualified Names and Imports

想要使用某个命名空间里的类型，有两种常见写法：

1. **完全限定名（Fully Qualified Name）**：把“命名空间 + 点号 + 类型名”从头到尾写全，例如 `System.Console.WriteLine("Ready");`。优点是绝对不会重名混淆；缺点是反复写很啰嗦。
2. **导入指令（`using` Directive）**：在代码文件的最顶部写一句 `using System;`，意思是“本文件里没写前缀的类型，请编译器去 `System` 文件夹里找”。之后代码里直接写短名字 `Console.WriteLine("Ready");` 即可。

两种写法指向的是完全同一个类型，运行效果一模一样。

给自己的类划分命名空间时，用 `namespace 命名空间名 { ... }` 把类包起来即可（C# 10 起也支持不带大括号的文件范围命名空间写法 `namespace MyApp;`）。当两个不同的命名空间里恰好有**同名类**时，直接写短名字会让编译器报错（歧义引用），此时可以用**完全限定名**明确指明要哪一个。

下面的完整示例演示了如何定义两个包含同名类 `Logger` 的命名空间，并用 `using` 与完全限定名分别调用它们：

```csharp
using System;          // 导入 System，后面可直接写 Console
using MyApp.ConsoleUi; // 导入自定义命名空间 MyApp.ConsoleUi

namespace MyApp.ConsoleUi
{
    public class Logger
    {
        public static void Write(string message)
        {
            Console.WriteLine($"[UI] {message}");
        }
    }
}

namespace MyApp.Network
{
    public class Logger
    {
        public static void Write(string message)
        {
            Console.WriteLine($"[NET] {message}");
        }
    }
}

namespace MyApp
{
    class Program
    {
        static void Main()
        {
            // 文件顶部只 using 了 MyApp.ConsoleUi，因此短名称 Logger 指向 UI 版本
            Logger.Write("Ready");

            // 要调用另一个同名的 Logger，使用完全限定名精确指定
            MyApp.Network.Logger.Write("Connected");

            // System.Console 也可以随时使用完全限定名
            System.Console.WriteLine("Done");
        }
    }
}
```

**代码说明**：
- 上面用点号定义了嵌套层级命名空间 `MyApp.ConsoleUi` 和 `MyApp.Network`，它们都属于 `MyApp` 逻辑大组，但各自隔离，所以两个 `Logger` 可以和平共处。
- 如果同时在文件顶部写了 `using MyApp.ConsoleUi;` 和 `using MyApp.Network;`，再直接写 `Logger.Write(...)` 就会触发编译错误（不明确的引用）。解决办法有两个：要么像上面那样写完全限定名 `MyApp.Network.Logger`，要么用别名指令 `using NetLogger = MyApp.Network.Logger;` 给其中一个起个外号。

**预期输出**：
```text
[UI] Ready
[NET] Connected
Done
```

## 命名空间与程序集/Namespaces and Assemblies

初学者常常把**命名空间（Namespace）**和**程序集（Assembly）**混为一谈，其实它们管的是两件不同的事：

| 概念 | 类比 | 核心职责 |
| --- | --- | --- |
| **命名空间（Namespace）** | 书的目录分类（逻辑分组） | 管“名字怎么组织与防冲突”。多个文件甚至多个项目都可以往同一个命名空间里放类。 |
| **程序集（Assembly）** | 真正印出来的书（物理产物，如 `.dll` 或 `.exe` 文件） | 管“代码编译输出”和“访问权限边界”（例如 `internal` 成员只允许同一个程序集内访问）。 |

**关键结论**：
- `using 某命名空间;` **并不会**把外部代码库自动下载或导入进你的项目——它只是省去打前缀的快捷方式。前提是你所在的项目已经引用了包含该类型的程序集（`.NET` 基础类库默认已引用）。
- 同一命名空间下不同程序集里的类，仍然无法访问彼此的 `internal` 成员。访问范围的完整规则见 [[CSharp/10 类与封装 - Classes and Encapsulation#访问修饰符/Access Modifiers|访问修饰符（Access Modifiers）]]。

## 新手常见误区/Common Pitfalls

1. **忘了写 `using` 导致“找不到类型或命名空间名”**：例如直接写 `List<int>` 却没在文件顶部写 `using System.Collections.Generic;`，编译器就会报 `CS0246` 错误。看到这个报错，先检查是不是漏了对应的 `using`。
2. **以为 `using System;` 会把子命名空间也一并导入**：不会。`using` **不会递归导入子命名空间**。写了 `using System;` 之后，`System.Collections.Generic` 里的 `List<T>` 依然需要单独写一句 `using System.Collections.Generic;` 才能用短名称。
3. **同时 `using` 两个含同名类的命名空间后直接写短名**：两个文件夹里都有 `Logger` 且都被 `using` 了，编译器无法猜你要哪一个，会报“不明确的引用”错误。用完全限定名或 `using 别名 = 完全限定名;` 即可解决。
4. **把 `using` 写在了类里面或方法里面**：命名空间导入指令 `using` 必须放在文件最顶部（或 `namespace` 块的最开头），不能写在 `Main` 方法里面。（注意：方法体里的 `using (...) { ... }` 是另一种释放资源的语句，不是命名空间导入。）

资料依据为 Microsoft Learn 的 C# 命名空间、`using` 指令与程序集文档。
