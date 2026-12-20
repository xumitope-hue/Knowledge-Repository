---
domain: CSharp
type: concept
status: done
tags: [CSharp, 编程基础]
---

# 异常处理/Exception Handling

## 出错之后，哪一行还会执行/Which Line Still Runs After an Error

把 `ReadCount(0)` 圈起来。外面包着打印语句，但打印必须先等里面算完。先沿着参数 0 走到 `throw`，猜猜终端会不会打印数字 0。

用 `Program.cs` 试一遍。第一次运行可看[[CSharp/00 知识目录 - CSharp Topic Index|C# 知识目录（C# Topic Index）]]。

文件缺失、巡逻线穿墙等配置错误会让下一步无法可靠地执行。异常（Exception）可以带着原因退回调用者。用户在有效界面中选择了耗费过高的动作很常见，通常返回一个原因或 false 即可。

## 抛出与定位/Throw and Locate

```csharp
using System;

class Program
{
    static int ReadCount(int count)
    {
        if (count < 1)
            throw new ArgumentOutOfRangeException(nameof(count), "数量至少为一");
        return count;
    }

    static void Main()
    {
        try
        {
            Console.WriteLine(ReadCount(0));
        }
        catch (ArgumentOutOfRangeException error)
        {
            Console.WriteLine(error.ParamName);
        }
        finally
        {
            Console.WriteLine("检查结束");
        }
    }
}
```

`0 < 1` 成立，方法抛出异常，未能把数字交回外面的打印。接着找到能处理它的 `catch`，从 `ParamName` 读出的是参数名 count。最后执行 `finally` 中的清理提示。在纸上把没执行的 `return count;` 划掉，重新看一次调用顺序。

运行后先看到 count，再看到“检查结束”。`nameof(count)` 取得参数名称字符串。throw 会中断正常返回，沿调用栈查找合适的 catch。这个 catch 只处理指定异常及其子类。把 0 改为 2，第一行变成 2，两次都执行 finally。它适用于归还临时资源。

## 选择异常类型/Choosing Exception Types

参数之间搭配错误可用 ArgumentException，数值越界可用 ArgumentOutOfRangeException，文本格式错误可用 FormatException，文件读写错误可能收到 System.IO.IOException。给出文件、行号或具体坐标。读取堆栈（Stack Trace）时，先找第一条属于自己源码的报错位置，再检查它的调用方。避免空 catch，未创建好的对象继续工作会造成后续误报。

## 换一个条件试试/Change One Thing

把 0 换成边界值 1。哪一行变了？

> [!example]- 先写下预测，再展开核对
> 首行从 count 变成 1，末行仍是“检查结束”。要是异常没被接住，先对照抛出和捕获的类型，再看出错语句是否处在 try 保护的调用路径上。
