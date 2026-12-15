# 数据类型/Data Types

## 抄下一个数，还是共用一份名单/Copy a Value or Share a List

把 `3` 写在纸条 A 上，照着它在纸条 B 上也写 `3`。现在只把 B 涂成 `8`。手指按住 A，你会念出几？

换个动作。桌上只有一张写着 `3` 的表，给两个人各一张写着“请看这张表”的小纸条。一个人把表改成 `8`，另一个人再看表，会念出几？先把两次答案分两行写下，再运行下面的程序。

用 `Program.cs` 试一遍。第一次运行可看[[Codex output/CSharp/00 知识目录 - CSharp Topic Index#在哪里输入第一段代码/Run Your First Console Program|先把第一个控制台程序跑起来]]。

数据类型（Data Type）决定变量能保存哪类值、支持哪些操作，以及赋值如何复制数据。

## 值类型与引用类型/Value and Reference Types

| 类型 | 变量保存什么 | 赋值给另一个变量时 |
| --- | --- | --- |
| 值类型（Value Type），如整数（int）和布尔值（bool） | 值本身 | 复制这个值 |
| 引用类型（Reference Type），如数组（Array）和类（Class）的实例 | 指向对象的引用（Reference），或空引用（null） | 复制引用，两个变量可以指向同一个对象 |

```csharp
class Program
{
    static void Main()
    {
        int original = 3;
        int copy = original;
        copy = 8;
        System.Console.WriteLine(original);

        int[] numbers = { 3 };
        int[] alias = numbers;
        alias[0] = 8;
        System.Console.WriteLine(numbers[0]);
    }
}
```

下面提到的数组（Array）就是一排编号从 0 开始的格子，`[0]` 取第一个。以后再看 [[Codex output/CSharp/06 数组 - Arrays#创建与访问/Creation and Access|数组读写]]。第一段先读 `original`，在 `copy` 里存进同样的数。后面只写 `copy`，所以读 `original` 仍得到 `3`。

第二段的 `int[]` 表示一排整数，这里只有一个。`alias = numbers` 复制了指向同一数组的引用。`alias[0]` 中的 `[0]` 让我们顺着引用去改第一个元素。最后一行也去那一排读，自然读到 `8`。

两行依次输出 `3` 和 `8`。修改整数副本只改这个副本。通过数组引用修改元素时，另一个引用也能读到同一数组的新值。

## 常见内置类型/Built-in Types

对象类型（object）可以保存对其他对象的引用。将整数（int）等值类型的值赋给 `object` 时会进行装箱（Boxing）。动态类型（dynamic）把成员访问等操作的绑定推迟到运行时（Runtime），成员名写错可能在执行时才报错。

常见关键字可以和 .NET 类型名互换使用。例如整数（int）对应 `System.Int32`，布尔值（bool）对应 `System.Boolean`，字符串（string）对应 `System.String`。

## 默认值/Default Values

默认值表达式（default）会按上下文所需的类型给出默认值。`int count = default;` 得到 `0`，布尔值类型（bool）的默认值为 `false`，引用类型的默认值为 `null`。结构体（Struct）的默认值由各字段的默认值组成。

也可以显式写出类型，例如 `default(int)`。方法用输出参数（out）报告结果时，即使失败也要赋值。如果失败分支写 `value = default;` 并返回 `false`，调用方根据成功标志决定是否使用这个值。有关输出参数的规则，见 [[Codex output/CSharp/09 方法 - Methods#参数传递/Parameter Passing|参数传递（Parameter Passing）]]。

## 没有指向任何对象时/Nullable References

假如一张地址条上什么都没写，就无从沿着它找到房子。引用的值为 `null` 也有这个含义。它和“找到了一排空抽屉”不同。一个长度为零的数组仍然是对象，可以读到长度 0。空引用没有可供你读长度的数组。

等你读到寻路时，可能找不到路线。在启用可空引用检查的 C# 工程里，`string? name = null;` 中紧跟类型的问号表示这个名字允许暂时没有指向字符串。使用前问一次 `name != null`，或者用 `name?.Length`。后者有对象时才读长度，没有就得到空结果。这里的 `?.` 叫空条件运算符（Null-conditional Operator）。若要用一个数替补空结果，可写 `name?.Length ?? 0`，`??` 是空合并运算符（Null-coalescing Operator）。

遇到 `CS8603`，读一遍方法说自己要返回什么，再去找可能返回 null 的那条路径。若业务确实允许查不到，就在返回类型上表达这种可能，再请调用者检查。见 [[Codex output/CSharp/17 广度优先搜索 - Breadth-First Search#最小验证示例/Minimal Verification Example|找不到目标时的处理]]。遇到 `CS8618`，检查引用是否在使用前已经得到值，或者它是否确实允许暂时留空。见 [[Codex output/CSharp/21 委托与事件 - Delegates and Events#传递方法和订阅/Method Groups and Subscriptions|还没有接收人的事件]]。

资料依据为 Microsoft Learn 的可空引用类型与空条件运算符说明。

## 相关主题/Related Topics

- [[Codex output/CSharp/02 变量与赋值 - Variables and Assignment|变量与赋值（Variables and Assignment）]]讲如何定义变量。
- [[Codex output/CSharp/05 字符串 - Strings|字符串（Strings）]]与 [[Codex output/CSharp/06 数组 - Arrays|数组（Arrays）]]展开常见引用类型的用法。
- [[Codex output/CSharp/03 类型转换 - Type Conversions|类型转换（Type Conversions）]]讲不同类型的值如何转换。

资料依据为 Microsoft Learn 的 C# 内置类型与默认值文档。

## 换一个条件试试/Change One Thing

把 `alias[0] = 8;` 换成 `alias = new int[] { 8 };`。第二行还会打印 8 吗？

> [!example]- 先写下预测，再展开核对
> 打印 3。现在创建了另一排整数，改的是 `alias` 指向哪里。旧数组仍可从 `numbers` 找到。画两条箭头，看看究竟是箭头动了，还是箭头末端的值动了。
