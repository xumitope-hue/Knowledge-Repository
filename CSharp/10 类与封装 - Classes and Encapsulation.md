---
domain: CSharp
type: concept
status: done
tags: [CSharp, 编程基础]
---

# 类与封装/Classes and Encapsulation

当程序只需要处理一个数字或一条文本时，零散的变量就够用了。但如果要管理“十个玩家”——每个玩家都有自己的名字、血量和得分，还要能“受伤”“回血”“加分”——只用独立变量就会陷入混乱：`player1Name`、`player1Hp`、`player2Name`……不仅容易把玩家 1 的血量误算到玩家 2 头上，而且任何地方的代码都能随便把血量改成 `-999`，出了 Bug 根本查不清是谁改坏的。

**类（Class）** 就像一张“物品蓝图”或“产品说明书”：它把同一类事物 **自带的数据**（字段与属性）和**能做的动作**（方法）打包在一起。用这张蓝图造出来的每一个具体实体，叫做**对象（Object）** 或**实例（Instance）**。而**封装（Encapsulation）** 就像给电器的内部电路装上外壳，只留出安全按钮：把不该被外部乱改的数据藏在内部，只暴露受控的公开入口，从而防止数据被改坏。

- **什么时候用**：当你需要表示一个带有“数据 + 行为”的完整概念（如计数器、玩家、银行账户、背包），并且希望保护内部状态不被随意破坏时，就应该定义类并做好封装。

本文所有示例均为纯 C# 代码，带有完整 `class Program` 和 `Main`，可直接放进 C# 控制台应用（Console Application）的 `Program.cs` 中运行。

## 类、对象与成员/Classes, Objects, and Members

类（Class）内部包含的字段（Field）、属性（Property）、构造函数（Constructor）和方法（Method），统称为**类成员（Class Member）**。
- **类（Class）** 是蓝图，写好后本身并不占一份具体数据。
- **对象 / 实例（Object / Instance）** 是用 `new` 关键字照着蓝图造出来的真实个体。同一个类可以 `new` 出很多个彼此独立的实例，修改其中一个的数据不会影响另一个。

下面的例子定义一个简单的计数器类 `Counter`，它把计数数据藏在内部，只允许外部通过公开方法加一或读取：

```csharp
using System;

class Counter
{
    // 私有字段：保存当前计数值，外部代码无法直接修改
    private int count;

    // 公开方法：让外部安全地把计数加 1
    public void Increment()
    {
        count++;
    }

    // 公开方法：让外部读取当前计数值
    public int Read()
    {
        return count;
    }
}

class Program
{
    static void Main()
    {
        // 用 new 根据 Counter 蓝图创建两个互不干扰的实例
        Counter counterA = new Counter();
        Counter counterB = new Counter();

        counterA.Increment();
        counterA.Increment();
        counterB.Increment();

        Console.WriteLine($"counterA: {counterA.Read()}");
        Console.WriteLine($"counterB: {counterB.Read()}");
    }
}
```

**代码说明**：
- `Counter` 里的方法 `Increment()` 和 `Read()` 没有写 `static`，它们是**实例方法（Instance Method）**，必须先 `new` 出具体对象，再通过 `对象名.方法名()` 调用。
- `counterA` 和 `counterB` 各自拥有一份独立的 `count` 字段（`int` 类型字段未显式赋初值时，默认值为 `0`）。
- 外部如果试图在 `Main` 里直接写 `counterA.count = -100;`，编译器会直接报错拒绝，因为 `count` 被标记为 `private`。

**预期输出**：
```text
counterA: 2
counterB: 1
```

## 访问修饰符/Access Modifiers

**访问修饰符（Access Modifier）**写在类或类成员的最前面，用来规定“哪些地方的代码有资格看到或使用它”。

| 修饰符 | 成员的访问范围 | 初学者常见用途 |
| --- | --- | --- |
| 公共（`public`） | 任何能访问该类型的代码都可以访问 | 对外提供的安全操作入口（公开方法、公开属性） |
| 私有（`private`） | 仅限声明该成员的类内部访问 | 隐藏内部状态字段和仅限内部使用的辅助方法 |
| 受保护（`protected`） | 声明该成员的类，以及继承它的派生类（Derived Class） | 留给子类复用或扩展的成员 |
| 内部（`internal`） | 同一程序集（Assembly，可先理解为同一个编译项目）内均可访问 | 项目内部共享、不打算暴露给外部项目的类型或成员 |
| 受保护内部（`protected internal`） | 同一程序集内，或其他程序集中的派生类 | 跨项目继承时放宽访问范围 |
| 私有受保护（`private protected`） | 声明该成员的类，以及同一程序集中的派生类 | 仅允许本项目内的子类访问 |

**两条容易忘的默认规则**：
1. 在命名空间（Namespace，详见 [[CSharp/11 命名空间 - Namespaces|命名空间（Namespaces）]]）中直接声明一个类时，如果省略修饰符（例如直接写 `class Counter`），默认访问级别是**内部（`internal`）**。
2. 在类的花括号里面声明字段、属性或方法时，如果省略修饰符（例如直接写 `int count;`），默认访问级别是**私有（`private`）**。为了代码清晰易读，初学者建议显式写出 `private` 或 `public`。

封装的典型做法是：**字段设为 `private`，再通过 `public` 方法对输入做合法性校验后才修改字段**。例如下面让“扣血”操作保证血量绝不会变成负数：

```csharp
using System;

class Health
{
    private int current = 100;

    public int GetCurrent()
    {
        return current;
    }

    public void TakeDamage(int amount)
    {
        // 校验边界：忽略 0 或负数的无效伤害
        if (amount <= 0)
        {
            return;
        }

        current -= amount;
        if (current < 0)
        {
            current = 0; // 血量最低扣到 0，不会出现负数
        }
    }
}

class Program
{
    static void Main()
    {
        Health hero = new Health();
        hero.TakeDamage(-50); // 无效输入，被拦截
        hero.TakeDamage(120); // 超过 100，被限制为 0
        Console.WriteLine(hero.GetCurrent());
    }
}
```

**预期输出**：
```text
0
```

## 字段与自动属性/Fields and Auto Properties

如果每个数据都要手动写一个 `private` 字段再配一个 `GetXxx()` 方法，代码会显得很啰嗦。C# 提供了**属性（Property）** 机制：从外部看它像字段一样直接用点号读写（`counter.Count`），但底层通过**读取器（`get`）** 和**设置器（`set`）** 两个访问器来控制读写权限与校验逻辑。

最常用的简洁写法是**自动属性（Auto-Implemented Property）**：

```csharp
public int Count { get; private set; }
```

- 编译器会自动在后台替你生成一个隐藏的私有字段来存数据，你不需要自己再声明字段。
- `get;` 前面没写修饰符，沿用属性的 `public`，代表**外部代码可以读取 `Count`**。
- `private set;` 代表**只有当前类内部的方法能修改 `Count`**，外部代码如果写 `counter.Count = 99;` 会直接编译报错。
- 如果连类内部也不打算在构造完成后再改它，可以直接省略 `set`，写成只读自动属性：`public string Name { get; }`（只能在声明时或构造函数里赋值）。

```csharp
using System;

class ScoreBoard
{
    // 外部可读，但只有 ScoreBoard 内部能修改
    public int Score { get; private set; }

    public void AddPoints(int points)
    {
        if (points > 0)
        {
            Score += points;
        }
    }
}

class Program
{
    static void Main()
    {
        ScoreBoard board = new ScoreBoard();
        board.AddPoints(10);
        board.AddPoints(5);
        Console.WriteLine(board.Score);
        // board.Score = 999; // 编译错误：Score 的 set 访问器不可访问
    }
}
```

**预期输出**：
```text
15
```

## 构造函数与当前实例/Constructors and This

有时一个对象刚被 `new` 出来，就**必须**自带初始数据——比如“带名字的计数器”不能没有名字。这时就需要**构造函数（Constructor）**。

**构造函数的语法规则**：
- 方法名必须与类名**完全一致**。
- **没有返回类型**（连 `void` 都不能写）。
- 每次执行 `new 类名(实参)` 时，系统会自动调用对应的构造函数来初始化新对象。
- 如果你一个构造函数都没写，编译器会自动送你一个无参数的默认构造函数（如 `new Counter()`）；但**一旦你自己写了带参数的构造函数，编译器就不再自动赠送无参构造函数**。

**当前实例关键字（`this`）**：
当构造函数的形参名和类的字段名重名时（例如都叫 `name`），在方法体内直接写 `name` 默认指的是形参。在左边加上 `this.name`，就明确告诉编译器：“左边是当前这个对象的字段，右边是传进来的形参。”

**只读字段（`readonly`）**：
给字段加上 `readonly` 修饰符后，该字段**只能在声明时或当前类的构造函数里赋值**，一旦对象构造完成，之后任何方法都不能再给这个字段重新赋值。
- **重要边界**：如果 `readonly` 修饰的是引用类型（如数组或另一个类对象），`readonly` 锁住的是“这个字段不能改指向别的对象”，但**对象内部公开允许修改的数据依然可以被修改**（例如 `readonly int[] items` 不能写成 `items = new int[3]`，但仍然可以改 `items[0] = 99`）。

```csharp
using System;

class NamedCounter
{
    private readonly string name;
    private readonly int[] history = new int[2];

    public int Count { get; private set; }

    // 构造函数：创建对象时强制要求传入名字
    public NamedCounter(string name)
    {
        this.name = name; // this.name 指字段，右侧 name 指形参
    }

    public void Increment()
    {
        Count++;
        if (Count <= history.Length)
        {
            // readonly 数组不能重新 new 替换引用，但可以修改其元素内容
            history[Count - 1] = Count;
        }
    }

    public string Summary()
    {
        return $"{name}: {Count} (first={history[0]})";
    }
}

class Program
{
    static void Main()
    {
        NamedCounter books = new NamedCounter("Books");
        books.Increment();
        books.Increment();
        Console.WriteLine(books.Summary());
    }
}
```

**预期输出**：
```text
Books: 2 (first=1)
```

## 新手常见误区/Common Pitfalls

1. **把所有字段都写成 `public`**：为了省事把 `public int hp;` 直接暴露出去，结果程序里任何地方都能把 `hp` 改成负数或非法值，违背了封装的初衷。推荐默认把字段写成 `private`，需要对外读取时用 `public int Hp { get; private set; }`。
2. **给构造函数误加了 `void`**：写成 `public void NamedCounter(string name)` 会把它变成一个普通方法而不是构造函数，导致 `new NamedCounter("Books")` 编译失败。构造函数绝不能写返回类型。
3. **写了带参构造函数后，还以为能直接 `new 类名()`**：只要自定义了任何构造函数，编译器就不会再生成默认无参构造函数。如果既想支持无参创建，又想支持带参创建，需要把无参构造函数也显式写出来（构成构造函数重载）。
4. **同名参数忘记写 `this.`**：在构造函数里写 `name = name;`，结果只是把形参赋给了形参自己，类的字段压根没被赋值，一直是 `null`。遇到同名时务必写成 `this.name = name;`，或者给私有字段加下划线前缀（如 `_name = name;`）。
5. **误以为 `readonly` 能让对象内部完全不可变**：`readonly` 只禁止给字段本身重新赋值（换一个新引用）；如果字段引用的是数组或可变集合，别人拿到引用后依然能修改里面的元素。

资料依据为 Microsoft Learn 的 C# 类、自动属性、构造函数、`this` 关键字、`readonly` 关键字与访问修饰符文档。
