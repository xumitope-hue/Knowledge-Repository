# 命名空间/Namespaces

## 两个同名的类型怎样叫对人/Resolve Identical Type Names

把 `North` 和 `South` 想成两个分馆，各有一份 `Label`。如果只写“取 Label”，你还不知道该去哪儿。先在完整代码里圈出两个 `Label` 前面的名字。

用 `Program.cs` 试一遍。第一次运行可看[[Codex output/CSharp/00 知识目录 - CSharp Topic Index#在哪里输入第一段代码/Run Your First Console Program|先把第一个控制台程序跑起来]]。

命名空间（Namespace）为相关类型组织名字，并区分名称相同的类型。例如 `System.Console` 中的 `System` 是命名空间，`Console` 是类型。

## 完全限定与导入/Fully Qualified Names and Imports

可以直接写完全限定名（Fully Qualified Name）`System.Console.WriteLine("Ready");`。也可以在源文件开头加导入指令（using）`using System;`，随后在方法中写 `Console.WriteLine("Ready");`。两种写法都能定位同一个类型。

给自己的相关类型定义命名空间时，可使用 `namespace MyLibrary { ... }`。遇到同名类型时，可以用各自的完整名称准确选择。

```csharp
using Chosen = North.Label;

namespace North
{
    class Label { public const string Name = "North"; }
}

namespace South
{
    class Label { public const string Name = "South"; }
}

class Program
{
    static void Main()
    {
        System.Console.WriteLine(Chosen.Name);
        System.Console.WriteLine(South.Label.Name);
    }
}
```

最上面的 `using Chosen = North.Label;` 让 `Chosen` 在这个文件里指向北馆的类型。`South.Label.Name` 一层一层写全了南馆的名字。打印时两种写法都能用。这里用常量让你专心看名字，暂时不用创建对象。

依次输出 `North` 和 `South`。

## 命名空间与程序集/Namespaces and Assemblies

命名空间（Namespace）处理命名和查找。程序集（Assembly）是编译输出和访问范围的单位。导入指令（using）使已引用的类型可用简短名称，程序集内可见性的规则见 [[Codex output/CSharp/10 类与封装 - Classes and Encapsulation#访问修饰符/Access Modifiers|访问修饰符（Access Modifiers）]]。

## 用别名区分同名类型/Using Aliases

在文件顶部写 `using TextData = System.String;` 后，可以在 Main 里写 `TextData word = "OK";` 并打印 word。别名只在相应范围内给已有类型换一个简短的叫法，不会创建新类型。两个库恰好都有名为 Button 的类时，可以只为需要的那个完整类型指定别名。

## 换一个条件试试/Change One Thing

只把第一行 `North` 换成 `South`，两个输出会怎样？

> [!example]- 先写下预测，再展开核对
> 现在两行都是 South。若只写 `Label` 并同时导入两个分馆，会遇到同名歧义。先写全名字确认选对了，再决定是否需要别名。
