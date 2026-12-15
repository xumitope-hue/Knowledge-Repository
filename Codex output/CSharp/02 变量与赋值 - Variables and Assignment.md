# 变量与赋值/Variables and Assignment

## 为什么等号两边都有 count/Why Count Appears on Both Sides

柜台里原来有两张票，又送来三张。你会先读旧数、做加法，再擦掉旧数写上新数。`count = count + 3;` 记录的就是这三个动作。

第一次练习时，先在下面的完整程序里找到这一行，在它最前面加上 `//`。这叫注释，编译器会略过这一行余下的内容。保存、运行，先看到一个 `2`。现在去掉这两个斜杠，再运行。

用 `Program.cs` 试一遍。第一次运行可看[[Codex output/CSharp/00 知识目录 - CSharp Topic Index#在哪里输入第一段代码/Run Your First Console Program|先把第一个控制台程序跑起来]]。

## 声明、初始化和赋值/Declaration, Initialization, and Assignment

变量（Variable）是通过名称读写值的位置。`int count = 2;` 声明一个整数（int）变量并给初值，之后可以用赋值运算符（Assignment Operator，`=`）更新它。

```csharp
class Program
{
    static void Main()
    {
        int count = 2;
        count = count + 3;
        System.Console.WriteLine(count);
    }
}
```

把光标放到 `int count = 2;`。`int` 约定存整数，`count` 是以后找它的名字，`2` 是第一次放进去的值。下一行已经有名字可用，所以不用再写一次 `int`。

| 你执行的动作 | 此刻读到的 count | 纸上暂算的数 |
| --- | --- | --- |
| 读等号右边的 count | 2 | 2 |
| 把 3 加进去 | 2 | 5 |
| 写回左边的 count | 5 | 可以擦掉了 |

最后一行把当时的值送到终端。把打印那句复制到加法前后各放一次，就能同时看到两个时刻。

输出 `5`。执行赋值时先求右侧的值，再把结果存到左侧的变量。

## 从第一对大括号读到屏幕/Read a Console Program

先用手指在上面的程序上走一遍，暂时不用记英文全名。

- `class Program` 给这一组代码一个名字。它后面的第一只 `{` 要和文件最后一只 `}` 配对。等你需要自己设计一个计数器，再看 [[Codex output/CSharp/10 类与封装 - Classes and Encapsulation#类、对象与成员/Classes, Objects, and Members|类和对象]]。
- `Main` 是这里写出来的入口（Entry Point）。`static` 让启动时可以直接调用这个方法，`void` 表示这个方法结束时不用交回一个值，空圆括号表示这里没有接收参数。程序从里面这对花括号开始做事。新模板有时只出现一行打印，编译器会为顶级语句（Top-level Statements）生成入口。练习时整块替换，避免同时留下旧入口。
- `System.Console.WriteLine(count);` 先找到 System 里的 Console，再调用它的 WriteLine。圆括号里放想显示的内容。写 `count` 输出 5，写 `"count"` 会按字面打印那五个字母。换着试一次。
- 分号结束这里的一条语句。`//` 从出现的位置一直注释到本行末尾。试过注释加法以后，顺手按一次 Ctrl+Z 看撤销是否只改回这行。重新保存再运行。

想读懂一个调用怎样把数字带回原处，下一步用 [[Codex output/CSharp/09 方法 - Methods#调用方法并接收返回值/Method Calls and Return Values|方法的输入和输出]]。

## 隐式类型局部变量/Implicitly Typed Local Variables

写 `var count = 2;` 时，编译器根据初值推断出整数类型（int）。后续赋值按照该类型检查。要了解赋值时复制的是值还是引用，见 [[Codex output/CSharp/01 数据类型 - Data Types#值类型与引用类型/Value and Reference Types|值类型与引用类型（Value and Reference Types）]]。

## 换一个条件试试/Change One Thing

如果把加法原样再写一次，最后只打印一次，会显示 5 还是 8？

> [!example]- 先写下预测，再展开核对
> 第二次读到的旧值已经是 5，所以结果是 8。若看到两行 5，检查你复制的是加法还是打印。遇到“already defined”先找同一对花括号里是否把 `int count` 声明了两次。
