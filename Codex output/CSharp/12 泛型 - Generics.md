# 泛型/Generics

## 尖括号和圆括号各填什么/Type Arguments and Constructor Arguments

看 `new Container<int>(7)`，先读尖括号里的 `int`，再读圆括号里的 `7`。前者回答“允许放哪类值”，后者回答“这一次实际交进去什么”。

用 `Program.cs` 试一遍。第一次运行可看[[Codex output/CSharp/00 知识目录 - CSharp Topic Index#在哪里输入第一段代码/Run Your First Console Program|先把第一个控制台程序跑起来]]。

泛型（Generics）让同一份类型或方法的实现用于不同的数据类型。声明时用类型参数（Type Parameter）`T` 表示尚未确定的类型，使用时再给出类型实参（Type Argument），例如 `Container<int>` 的 `int`。

## 泛型类型与类型实参/Generic Types and Type Arguments

以下完整示例可以在控制台应用（Console Application）中运行。

```csharp
class Container<T>
{
    public T Value { get; }

    public Container(T value)
    {
        Value = value;
    }
}

class Program
{
    static void Main()
    {
        var number = new Container<int>(7);
        var text = new Container<string>("Ready");
        System.Console.WriteLine(number.Value);
        System.Console.WriteLine(text.Value);
    }
}
```

第一遍在纸上把定义里的每个 `T` 暂时读成 `int`，构造函数收到整数，`Value` 读出整数。第二遍把它们一起读成 `string`。只写一套代码就能分别约束两种数据。

输出 `7` 和 `Ready`。两个实例照同一份类定义工作，各自的值仍由编译器按选定的类型检查。泛型方法（Generic Method）把类型参数写在方法名后，如 `T First<T>(T[] values)`。这个签名表示方法接收一组 `T` 并返回一个 `T`。

集合常用泛型限定元素或键值类型。例如 [[Codex output/CSharp/13 列表 - List|列表（List）]] 的 `List<int>` 按顺序保存整数，[[Codex output/CSharp/15 字典 - Dictionary|字典（Dictionary）]] 的 `Dictionary<string, int>` 用字符串键查整数值。

资料依据为 Microsoft Learn 的 C# 泛型与泛型集合文档。

## 换一个条件试试/Change One Thing

保留 `<int>`，把 7 换成 `"7"`，能先跑起来再转换吗？

> [!example]- 先写下预测，再展开核对
> 编译时就会指出不能把 string 交给 int 参数。若本来要存文本，改类型实参。若要拿去加减，先做文本解析。修正后再运行，确认两行输出都恢复了。
