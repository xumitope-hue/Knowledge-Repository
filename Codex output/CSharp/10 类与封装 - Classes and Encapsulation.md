# 类与封装/Classes and Encapsulation

## 两次 new 和两个名字差在哪里/Two Objects or Two Names

两个售票窗口各记自己的次数。先把第一个例子里的 `Counter` 看作记数器的设计，`counter` 看作刚放在左边窗口的那一个。代码区分大小写，先指着它们分别读一遍。

用 `Program.cs` 试一遍。各代码框单独运行，先用第一块。第一次运行可看[[Codex output/CSharp/00 知识目录 - CSharp Topic Index#在哪里输入第一段代码/Run Your First Console Program|先把第一个控制台程序跑起来]]。

类（Class）用字段（Field）保存数据，用方法（Method）提供行为，这些都可以是类成员（Class Member）。封装（Encapsulation）可以用访问修饰符控制类的内部状态向谁开放。

## 类、对象与成员/Classes, Objects, and Members

类（Class）描述字段（Field）与方法（Method）。用新建对象（new）从类得到实例（Instance），通过实例调用公开方法来读取或修改状态。

```csharp
class Counter
{
    private int count;

    public void Increment()
    {
        count++;
    }

    public int Read()
    {
        return count;
    }
}

class Program
{
    static void Main()
    {
        Counter counter = new Counter();
        counter.Increment();
        System.Console.WriteLine(counter.Read());
    }
}
```

从 `Main` 读。`new Counter()` 创建一个实例，它的整数字段 `count` 从 0 开始。点号左边是你要找的实例，`Increment()` 让它自己的数加一，`Read()` 把数带回来。`private` 限制外部直接改字段，公开方法可以决定什么动作合法。

在创建 `counter` 的下一行写 `Counter other = new Counter();`，最后再打印 `other.Read()`。现在纸上画两个方框，各有一个 count，只有第一框收到加一。

输出 `1`。计数值由私有字段（private Field）保存，公开的方法定义别人怎样读写该状态。

## 访问修饰符/Access Modifiers

| 修饰符 | 成员的访问范围 |
| --- | --- |
| 公共（public） | 可访问该类型的调用方 |
| 私有（private） | 声明该成员的类型内部 |
| 受保护（protected） | 声明该成员的类及其派生类 |
| 内部（internal） | 当前程序集（Assembly） |
| 受保护内部（protected internal） | 当前程序集，或其他程序集中的派生类 |
| 私有受保护（private protected） | 声明该成员的类及同一程序集中的派生类 |

例如，用私有字段（private Field）保存状态，再通过公开方法（public Method）校验后修改它。在命名空间（Namespace）中直接声明类时，省略访问修饰符通常得到程序集内（internal）的访问范围。普通类成员省略修饰符时默认为私有（private）。

## 字段与自动属性/Fields and Auto Properties

字段（Field）保存类的数据，属性（Property）通过读取器（get）与设置器（set）提供访问入口。`public int Count { get; private set; }` 是自动属性（Auto-Implemented Property）。编译器生成储存用的字段。调用方可以读取 `Count`，由声明这里的类通过私有设置器更新。

## 构造函数与当前实例/Constructors and This

构造函数（Constructor）与类同名，声明时省略返回类型。调用 `new NamedCounter("Books")` 会创建对象并把文本交给构造函数。声明形参和字段同名时，例如 `this.name = name;`，等号左边通过当前实例（this）指向字段，右边是传入的形参。

只读字段（readonly）可以在声明时或声明它的类的对应构造函数中赋值。只读字段保存引用时，规则约束字段的重新赋值。其他代码仍可通过引用调用该对象公开的修改操作。

资料依据为 Microsoft Learn 的 C# 自动属性、构造函数、readonly 与访问修饰符文档。

## 常量、只读字段和计算属性/Constants Readonly Fields and Computed Properties

固定的编译期数值用 const。readonly 字段可在声明或所属类的构造函数里赋值，若保存的是列表，锁定的是引用，列表内容仍可变化。只有 get 的自动属性也能在构造函数中赋初值。private set 允许所属类型内部更新，外部只能读。sealed 阻止其他类从这个类继承，static class 只容纳静态成员，不需要创建实例。

```csharp
using System;

sealed class Counter
{
    public const int Limit = 2;
    public int Used { get; private set; }
    public int Left => Limit - Used;
    public void Spend()
    {
        if (Left > 0) Used++;
    }
}

class Program
{
    static void Main()
    {
        var c = new Counter();
        c.Spend();
        Console.WriteLine(c.Left);
    }
}
```

Left 是表达式主体属性（Expression-bodied Property）。每次读取重新算，先扣一次后输出 1。再调用两次 Spend，Left 会停在 0，不需要额外保存一个随时可能过期的剩余量。

## 换一个条件试试/Change One Thing

把第二次创建换成 `Counter other = counter;`。第二条输出会从几变到几？

> [!example]- 先写下预测，再展开核对
> 从 0 变到 1。现在两个名字通向同一个实例。若仍得到 0，检查第二行有没有保留 `new`。接着读下面的 `Left` 时，把“一个对象有一份自己的数据”这件事带过去。
