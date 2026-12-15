# 委托与事件/Delegates and Events

## 留个电话号码和现在打过去/Register Now or Call Now

先把 `Print` 看作一个联系人。写下联系人名字，只是把它记在名单里。写上圆括号 `Print()` 才是现在就联系。用这种区别读下面的四行，每一行旁边记一个“当前名单长度”。

用 `Program.cs` 试一遍。第一次运行可看[[Codex output/CSharp/00 知识目录 - CSharp Topic Index#在哪里输入第一段代码/Run Your First Console Program|先把第一个控制台程序跑起来]]。

按钮已经知道自己何时被按下。为了让不同按钮做不同事，可以把“到时要调用的方法”交给它。委托（Delegate）规定这种方法需要哪些参数、返回什么。

## 传递方法和订阅/Method Groups and Subscriptions

```csharp
using System;

class Program
{
    static event Action? Confirmed;

    static void Print()
    {
        Console.WriteLine("收到一次");
    }

    static void Main()
    {
        Confirmed += Print;
        Confirmed?.Invoke();
        Confirmed -= Print;
        Confirmed?.Invoke();
    }
}
```

`Action?` 的[[Codex output/CSharp/01 数据类型 - Data Types#没有指向任何对象时/Nullable References|可空标注]]表示允许暂时没有订阅者。下面的 `?.Invoke()` 只有在当前确实有人接收时才发出通知。一个写在类型后，另一个用在调用处。

第一行 `+=` 登记一次，名单从 0 变 1。第二行发出一次通知，执行 `Print`。第三行 `-=` 划掉这次登记。最后的 `?.Invoke()` 发现没人接收，停在判空这一步。名单长度依次为 1、1、0、0。

运行只输出一次。Action 表示无参数、无返回值的方法。写 Print 把方法交出去，写 Print() 会立刻运行。event 限制外部代码只能订阅或取消订阅。`?.` 先判断左边是否为 null，有订阅者才调用 Invoke。重复订阅会重复执行，重开一局时别再次绑定同一个长期存在的按钮。

## 临时条件与匿名函数/Lambda Expressions

在 Main 开头加上 `Func<int, bool> free = cost => cost == 0;` 和 `Console.WriteLine(free(1));`，第一行会多出 False。Func 的最后一个类型参数是返回值类型。这里箭头左边的 cost 是输入，右边的比较是返回结果。List 的 RemoveAll 接收返回 bool 的筛选条件，返回移除数量。只想移除匹配项时可传 `item => item == 0`，避免在 foreach 中删除正在遍历的项。用同一个方法取消订阅比重新写一段外观相同的匿名函数可靠。

## 换一个条件试试/Change One Thing

把登记那一行连写两次，取消那一行保留一次。总共打印几次？

> [!example]- 先写下预测，再展开核对
> 一共三次。第一次通知两人次，取消一次后还留一个，第二次再打印一次。遇到一次操作触发多次，可以先数注册发生了几次。
