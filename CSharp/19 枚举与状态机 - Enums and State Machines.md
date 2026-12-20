---
domain: CSharp
type: concept
status: done
tags: [CSharp, 编程基础]
---

# 枚举与状态机/Enums and State Machines

## 同一个开始键，第一次为什么没有反应/Why the First Start Has No Effect

先在纸上画三个方框，写上 Idle（空闲）、Ready（就绪）、Busy（忙碌）。把硬币放在 Idle。每读到一个给 `state` 赋值的语句才挪动它，读到方法名时先去看条件。

用 `Program.cs` 试一遍。第一次运行可看[[CSharp/00 知识目录 - CSharp Topic Index|C# 知识目录（C# Topic Index）]]。

如果“已选中”“正在执行”“等待确认”分别用三个开关表示，就能拼出“执行到一半又在等确认”。当它们互斥时，可以让一个变量每次只保存一个阶段。先列出允许的名字，再把切换规则写在一起。

## 命名有限的状态/Enum Values

枚举（enum）声明一个值类型。成员之间用逗号分隔，用“类型名.成员名”取值。默认底层类型为 int，未显式指定时成员从 0 顺序编号。默认值是数字 0，适合把初始状态或 None 放在首位。不要把编号当执行顺序，状态不会自己增加。用强制转换仍可能得到没有名字的值，外部输入需要验证。

## 让输入受阶段约束/Guarded Transitions

在控制台项目的 Program.cs 中替换全部内容，保存后运行 `dotnet run`。

```csharp
using System;

enum Stage { Idle, Ready, Busy }

class Program
{
    static Stage state = Stage.Idle;

    static void Start()
    {
        if (state != Stage.Ready) return;
        state = Stage.Busy;
    }

    static void Main()
    {
        Start();
        Console.WriteLine(state);
        state = Stage.Ready;
        Start();
        Console.WriteLine(state);
    }
}
```

第一次调用 `Start()` 时，硬币还在 Idle。`!=` 读作“不等于”，条件为真，`return` 把你送回调用处的下一句，硬币没动。第二次调用之前，`Main` 先把硬币挪到 Ready。现在条件不成立，才会执行写入 Busy 的那句。

```mermaid
stateDiagram-v2
    [*] --> Idle
    Idle --> Idle : Start
    Idle --> Ready : Main sets Ready
    Ready --> Busy : Start
    Busy --> Busy : Start
```

第一次调用时没有准备好，守卫条件（Guard Condition）让方法提前返回，输出 Idle。第二次先进入 Ready，再调用同一个方法，输出 Busy。状态、触发输入、允许条件、下一状态及副作用合起来就是有限状态机（Finite State Machine）。把第二次调用前的赋值移到它后面，预测再运行。第二行将变成 Ready。

## 内外两层如何配合/Hierarchical States

外层负责现在轮到谁，内层负责当前操作者走到哪一步。离开外层时让内层进入 Inactive，禁止继续接收旧输入。进入下一轮时明确重置为初始状态。按钮是否可用可以由状态计算，实际方法也要再次检查条件。只把按钮藏起来，代码仍可能直接调用该方法。

常见误区是把“能否结束”和“我正在确认结束”混在一起。前者是计算得到的布尔值，后者是状态。分支少时用 enum 和短方法便于读完整张图。不同阶段逐渐拥有独立资源和长生命周期时再考虑把每个阶段拆成对象。

## 换一个条件试试/Change One Thing

在第二次打印以前再调用一次 `Start();`。这次会退回 Ready 吗？

> [!example]- 先写下预测，再展开核对
> 仍是 Busy。先找谁能写入 Ready，这个例子只有 Main 中一次赋值。若把状态名当成自动播放的顺序，就很容易预测错。
