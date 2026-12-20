---
domain: CSharp
type: concept
status: done
tags: [CSharp, 编程基础]
---

# 泛型/Generics

假设你想写一个“盒子”类，用来装一个数据并能随时取出来。如果没有泛型，你需要装整数时就得写一个 `IntBox`，装文字时再复制粘贴一份改名叫 `StringBox`，装小数时再写一个 `DoubleBox`……代码逻辑明明一模一样，只差里面装的类型不同，却要重复写十几份，以后只要改一点功能就得全改一遍。

如果为了偷懒，全用万能基类 `object` 来装（写一个 `ObjectBox`），又会带来两个新麻烦：一是把 `string` 误塞进原本该装 `int` 的盒子里，编译时不会报错，直到程序跑起来才崩溃；二是每次取出来都要手动强制类型转换，既麻烦又影响性能。

**泛型（Generics）**就像一套**“可替换材质的通用模具”**：造模具的时候先不写死用铁还是用塑料，而是留一个占位标签 `T`；等真正要生产零件时，再把 `T` 填成具体类型（比如 `int` 或 `string`）。这样既只需要写**一份代码**，又能让编译器在写代码时就帮你做严格的类型检查。

- **什么时候用**：当你发现某个类、结构或方法的处理逻辑与具体数据类型无关，只是“容器里装的东西”或“输入输出的数据类型”会变时，就用泛型。C# 里几乎所有常用集合（如列表、队列、字典）都是基于泛型实现的。

本文所有示例均为纯 C# 代码，带有完整 `class Program` 和 `Main`，可直接放进 C# 控制台应用（Console Application）的 `Program.cs` 中运行。

## 泛型类型与类型实参/Generic Types and Type Arguments

先分清一对和“形参/实参”非常像的术语：
- **类型参数（Type Parameter）**：定义泛型类或方法时写在尖括号 `< >` 里的“类型占位符”，习惯用大写字母 `T`（代表 Type）表示；如果有多个类型占位符，可以用逗号隔开，如 `<TKey, TValue>`。
- **类型实参（Type Argument）**：实际使用这个泛型类或方法时，填进尖括号里的**具体类型**，例如 `Container<int>` 里的 `int`，或 `Container<string>` 里的 `string`。

下面的完整示例定义了一个泛型类 `Container<T>`，并分别用 `int` 和 `string` 构造出两个强类型实例：

```csharp
using System;

// 声明泛型类：T 是类型参数（尚未确定的占位类型）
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
        // 使用时传入类型实参 int：此时 Container<int> 里的 T 全部视为 int
        var number = new Container<int>(7);

        // 使用时传入类型实参 string：此时 Container<string> 里的 T 全部视为 string
        var text = new Container<string>("Ready");

        Console.WriteLine(number.Value + 3); // 编译器知道 Value 是 int，可直接做加法
        Console.WriteLine(text.Value);       // 编译器知道 Value 是 string
        // var wrong = new Container<int>("Ready"); // 编译错误：不能把 string 放进 int 容器
    }
}
```

**代码说明**：
- `Container<int>` 和 `Container<string>` 共享同一份类定义，但编译器会把它们当成两种严格区分的类型检查，彻底杜绝“装错类型”的隐患。
- 从 `number.Value` 读出来的值直接就是 `int`，不需要任何强制类型转换。

**预期输出**：
```text
10
Ready
```

### 泛型方法/Generic Methods

除了类可以是泛型的，单个方法也可以是泛型的，叫做**泛型方法（Generic Method）**。写法是把 `<T>` 紧跟在方法名后面，例如 `T First<T>(T[] values)`，表示“接收一个 `T` 类型数组，返回它的第一个 `T` 类型元素”。

```csharp
using System;

class Program
{
    // 泛型方法：返回任意类型数组的第一个元素
    static T First<T>(T[] values)
    {
        return values[0];
    }

    static void Main()
    {
        // 显式指定类型实参 <int>
        int firstNumber = First<int>(new[] { 10, 20, 30 });

        // 多数情况下编译器能从实参自动推断出 T 是 string，可省略 <string>
        string firstWord = First(new[] { "Apple", "Banana" });

        Console.WriteLine(firstNumber);
        Console.WriteLine(firstWord);
    }
}
```

**预期输出**：
```text
10
Apple
```

### 泛型在集合中的应用/Generics in Collections

后续几篇要学的常用集合都用到了泛型来限定元素或键值类型：
- [[CSharp/13 列表 - List|列表（List）]] 的 `List<int>` 表示“只能按顺序存放 `int` 的动态列表”。
- [[CSharp/14 队列 - Queue|队列（Queue）]] 的 `Queue<string>` 表示“只能按先进先出存放 `string` 的队列”。
- [[CSharp/15 字典 - Dictionary|字典（Dictionary）]] 的 `Dictionary<string, int>` 有两个类型参数，表示“用 `string` 当键去查 `int` 值”。

## 新手常见误区/Common Pitfalls

1. **忘记给泛型类填类型实参**：写 `Container box = new Container(7);` 会编译失败。使用泛型**类**时必须在尖括号里写明具体类型，如 `Container<int>`。（只有调用泛型**方法**且编译器能从参数推断类型时，才可以省略尖括号。）
2. **以为 `T` 必须是字母 `T`**：`T` 只是行业习惯，并不是关键字。只要是合法标识符都可以，例如字典里的 `TKey`、`TValue`，或者 `TItem`。当类型参数不止一个时，用带含义的 `T` 开头名字可读性更好。
3. **在泛型方法里直接对 `T` 做 `+`、`>` 等运算**：因为 `T` 可能是任意类型（比如 `string` 或自定义类），编译器并不知道 `T` 能不能做加减或比大小，直接写 `a + b` 会报错。需要用到特定能力时，要用泛型约束（`where T : ...`）或传入比较逻辑。
4. **把 `Container<int>` 和 `Container<string>` 当成同一种类型互相赋值**：即使它们来自同一个泛型蓝图，填进不同类型实参后就是完全不同的类型，不能互相赋值。

资料依据为 Microsoft Learn 的 C# 泛型、泛型类、泛型方法与泛型集合文档。
