---
domain: CSharp
type: concept
status: done
tags: [CSharp, 编程基础]
---

# 委托与事件/Delegates and Events

假设你在写一个游戏里的角色类 `Player`。当角色受伤掉血时，需要同时做三件事：刷新血条 UI、播放受伤音效、统计成就进度。如果把这三个系统的引用全都塞进 `Player` 的 `TakeDamage` 方法里，代码就会变成一团乱麻：每新增一个“角色受伤时要反应的功能”（比如屏幕闪红、手柄震动），你就得回去修改 `Player.cs`；一旦某个模块被删掉，`Player` 也会跟着报错。

**委托（Delegate）** 和 **事件（Event）** 就是专门用来解开这种死绑定的机制。用生活来类比：它就像 **“广播电台与听众订阅”** ——角色（**发布者，Publisher**）受伤时，不需要知道谁在听，只管对着广播喊一声“我扣血了，当前还剩 70 血”；血条、音效、成就系统（**订阅者，Subscriber**）只要提前向这个频道“订阅”自己的处理方法，收到广播时就会自动各自响应。

- **什么时候用**：当一个对象的状态变化需要通知多个其他模块、但又不希望它直接依赖这些模块时；或者需要把“某段可替换的操作逻辑”当成参数传给另一个方法时。

本文所有示例均为纯 C# 代码，带有完整 `class Program` 和 `Main`，可直接放进 C# 控制台应用（Console Application）的 `Program.cs` 中运行。阅读前建议先熟悉 [[CSharp/09 方法 - Methods|方法（Methods）]]、[[CSharp/10 类与封装 - Classes and Encapsulation|类与封装（Classes and Encapsulation）]] 与 [[CSharp/12 泛型 - Generics|泛型（Generics）]]。

## 委托：把方法当成变量来存/Delegates: Storing Methods in Variables

平时我们用 `int` 存数字，用 `string` 存文本；**委托（Delegate）** 的本质则是**“存方法的变量类型”**——它规定了“能装进来什么参数、什么返回值的方法”。只要一个方法的参数列表和返回类型与委托签名一致，就可以放进委托变量里，稍后再统一调用。

### 声明、绑定与多播/Declaration, Binding, and Multicast

- 用 `delegate` 关键字定义一种新的委托类型。
- 一个委托变量可以同时串联多个方法，这叫做**多播委托（Multicast Delegate）**：
  - `+=`：把一个方法**加入**调用列表（订阅）。
  - `-=`：把一个方法从调用列表**移除**（退订）。
  - `委托变量?.Invoke(参数)`：安全调用。`?.` 是空条件运算符（Null-Conditional Operator）：当调用列表里至少有一个方法时才执行；如果一个方法都没有（为 `null`），则什么也不做，不会抛出空引用异常（`NullReferenceException`）。

```csharp
using System;

class Program
{
    // 定义一个委托类型：能装“接收 1 个 string 参数、无返回值”的方法
    delegate void NotifyHandler(string message);

    static void PrintToConsole(string msg)
    {
        Console.WriteLine($"[控制台] {msg}");
    }

    static void PrintWithStars(string msg)
    {
        Console.WriteLine($"*** {msg} ***");
    }

    static void Main()
    {
        // 1. 绑定单个方法（注意：这里写方法名，不加括号！）
        NotifyHandler handler = PrintToConsole;

        // 2. 用 += 追加第二个方法，形成多播委托
        handler += PrintWithStars;

        Console.WriteLine("第一次广播（2 个订阅者）：");
        handler?.Invoke("任务开始");

        // 3. 用 -= 移除第一个方法
        handler -= PrintToConsole;

        Console.WriteLine("第二次广播（剩余 1 个订阅者）：");
        handler?.Invoke("任务完成");
    }
}
```

**代码说明**：
- `handler = PrintToConsole;` 中 `PrintToConsole` 后面**没有括号**。加括号表示“立刻执行方法并拿结果”，不加括号才表示“把方法本身交给委托保存”。
- 多播委托按 `+=` 的登记顺序依次执行每个方法。

**预期输出**：
```text
第一次广播（2 个订阅者）：
[控制台] 任务开始
*** 任务开始 ***
第二次广播（剩余 1 个订阅者）：
*** 任务完成 ***
```

## 内置泛型委托：Action 与 Func/Built-in Generic Delegates: Action and Func

实际开发中，你**几乎不需要**每次都手写 `delegate void ...`。C# 在 `System` 命名空间里已经准备好了两套现成的泛型委托，能覆盖 99% 的场景：

| 内置委托 | 返回值 | 参数写法 | 常见例子 |
| --- | --- | --- | --- |
| `Action` | 无返回值（`void`） | 无参数 | `Action onDied;`（对应 `void HandleDied()`） |
| `Action<T1, ...>` | 无返回值（`void`） | 尖括号里全是参数类型（最多 16 个） | `Action<int, int> onHpChanged;`（对应 `void UpdateHp(int current, int max)`） |
| `Func<TResult>` | 有返回值 | 无参数，唯一类型是返回值 | `Func<int> getScore;`（对应 `int GetScore()`） |
| `Func<T1, ..., TResult>` | 有返回值 | **最后一个类型是返回值**，前面的都是参数 | `Func<int, int, int> calc;`（接收两个 `int`，返回 `int`） |

一句话速记：**没有返回值用 `Action`，有返回值用 `Func`（`Func` 最后一个尖括号参数永远是返回类型）。**

### 结合 Lambda 表达式传临时逻辑/Inline Callbacks with Lambda Expressions

如果只需要临时写一小段一两行的简短逻辑，不想专门起一个方法名，可以用 **Lambda 表达式（Lambda Expression）**，写法为 `(参数) => 表达式或代码块`：

```csharp
using System;

class Program
{
    static void RunTask(Action onFinished)
    {
        Console.WriteLine("正在加载资源...");
        onFinished?.Invoke();
    }

    static void Main()
    {
        // Action：无返回值
        Action<string> greet = name => Console.WriteLine($"你好，{name}！");
        greet("初学者");

        // Func<int, int, int>：接收两个 int，返回一个 int
        Func<int, int, int> add = (a, b) => a + b;
        Console.WriteLine($"3 + 5 = {add(3, 5)}");

        // 把 Lambda 当回调传给另一个方法
        RunTask(() => Console.WriteLine("回调收到：资源已加载完毕！"));
    }
}
```

**预期输出**：
```text
你好，初学者！
3 + 5 = 8
正在加载资源...
回调收到：资源已加载完毕！
```

## 事件：给委托加上封装保护/Events: Encapsulated Delegates

既然 `Action` 已经能用 `+=` 广播了，为什么 C# 还要多出一个 `event` 关键字？

试想如果我们在 `Player` 类里直接公开一个普通委托字段：`public Action<int> OnDamaged;`。这会带来两个严重的安全漏洞：
1. **外部代码可以误用 `=` 覆盖**：某个新脚本不小心写了 `player.OnDamaged = MyHandler;`（漏写了一个 `+`），之前血条、音效注册的订阅会**瞬间全部被清空**。
2. **外部代码可以假冒触发**：任何外部脚本都可以直接调用 `player.OnDamaged?.Invoke(999);`，强行伪造“角色受伤”的广播。

在委托声明前加上 **`event`** 关键字（`public event Action<int> OnDamaged;`）后，编译器会立刻加上两道强力保护锁：
- **在声明该事件的类外部**：只允许用 `+=` 订阅和 `-=` 退订，**禁止使用 `=` 直接赋值，也禁止直接调用 `Invoke()`**。
- **在声明该事件的类内部**：才拥有触发广播（`OnDamaged?.Invoke(...)`）的权限。

### 完整可运行示例：发布者与订阅者/Runnable Publisher-Subscriber Example

下面的完整程序演示了 `Player`（发布者）在扣血时广播事件，`HealthBar` 与 `AudioSystem`（两个订阅者）互不认识却能各自响应，并在退订后不再收到通知：

```csharp
using System;

class Player
{
    public int Health { get; private set; }

    // 使用 event + Action<int, int>：对外广播（本次扣血量, 当前剩余血量）
    public event Action<int, int> OnDamaged;

    public Player(int initialHealth)
    {
        Health = initialHealth;
    }

    public void TakeDamage(int amount)
    {
        if (amount <= 0)
        {
            return;
        }

        Health = Math.Max(0, Health - amount);

        // 只有 Player 内部可以触发事件；用 ?.Invoke 防止无人订阅时报错
        OnDamaged?.Invoke(amount, Health);
    }
}

class HealthBar
{
    public void HandlePlayerDamaged(int damage, int currentHealth)
    {
        Console.WriteLine($"[血条 UI] 扣除 {damage} 点生命，刷新血条为：{currentHealth}");
    }
}

class AudioSystem
{
    public void PlayHurtSound(int damage, int currentHealth)
    {
        Console.WriteLine($"[音效系统] 播放受伤音效（伤害值：{damage}）");
    }
}

class Program
{
    static void Main()
    {
        Player player = new Player(100);
        HealthBar healthBar = new HealthBar();
        AudioSystem audio = new AudioSystem();

        // 1. 订阅事件
        player.OnDamaged += healthBar.HandlePlayerDamaged;
        player.OnDamaged += audio.PlayHurtSound;

        Console.WriteLine("--- 第 1 次受击 ---");
        player.TakeDamage(30);

        // 2. 音效系统退订后，再次受击只剩血条收到通知
        player.OnDamaged -= audio.PlayHurtSound;

        Console.WriteLine("--- 第 2 次受击（音效已退订） ---");
        player.TakeDamage(25);
    }
}
```

**代码说明**：
- `Player` 完全不知道 `HealthBar` 和 `AudioSystem` 的存在，未来再加十个系统监听 `OnDamaged`，`Player` 的代码一行也不用改。
- 如果在 `Main` 里尝试写 `player.OnDamaged = null;` 或 `player.OnDamaged.Invoke(10, 90);`，编译器会直接报错拦截。

**预期输出**：
```text
--- 第 1 次受击 ---
[血条 UI] 扣除 30 点生命，刷新血条为：70
[音效系统] 播放受伤音效（伤害值：30）
--- 第 2 次受击（音效已退订） ---
[血条 UI] 扣除 25 点生命，刷新血条为：45
```

### 标准 .NET 事件模式：EventHandler/Standard .NET EventHandler Pattern

除了游戏开发里最简洁常用的 `event Action<...>`，你在阅读 .NET 类库文档或 C# 教科书时，还会频繁见到官方标准的 **`EventHandler`** 与 **`EventHandler<TEventArgs>`**：

- `EventHandler` 等价于 `delegate void EventHandler(object sender, EventArgs e)`，用于不带额外数据的事件。
- `EventHandler<TEventArgs>` 等价于 `delegate void EventHandler<TEventArgs>(object sender, TEventArgs e)`，其中第一个参数 `sender` 表示“是谁触发了事件”（通常是 `this`），第二个参数 `e` 是继承自 `EventArgs` 的事件数据对象。
- 当你需要把多个相关数据打包传递、或编写对外发布的通用 C# 类库时，适合采用 `EventHandler<TEventArgs>`；日常游戏脚本里只传 0~3 个简单值时，直接用 `event Action` / `event Action<T>` 更直观轻便。

## 新手常见误区/Common Pitfalls

- **触发事件时不判空，无人订阅直接崩溃**：当一个事件还没有任何订阅者时，它的值是 `null`。直接写 `OnDamaged(10, 90);` 会立刻抛出 `NullReferenceException`。**务必养成习惯始终写 `OnDamaged?.Invoke(10, 90);`**。
- **只订阅（`+=`）不退订（`-=`），导致内存泄漏或重复触发**：发布者内部维护着对所有订阅者对象的引用。只要发布者还活着，忘记退订的订阅者就无法被垃圾回收（GC）释放，还会继续收到幽灵回调。**记住铁律：有 `+=` 就必须有对应的 `-=`**（在 Unity 里通常是 `OnEnable` 订阅、`OnDisable` 退订）。
- **用匿名 Lambda 订阅后，试图用“长得一样的 Lambda”退订**：下面这段退订是**完全无效**的，因为两个 `() => ...` 在编译后是两个不同的方法实例：
  ```csharp
  // 错误示范：退订不会生效！
  player.OnDamaged += (dmg, hp) => Console.WriteLine(hp);
  player.OnDamaged -= (dmg, hp) => Console.WriteLine(hp);
  ```
  **正确做法**：需要退订的回调一定要写成具名方法，或者先存进一个委托变量（如 `Action<int, int> callback = ...;`），订阅和退订都用同一个变量。
- **把公开事件错写成普通委托字段**：漏掉 `event` 关键字写成 `public Action OnDied;` 后，外部脚本可以误用 `=` 清空其他人的订阅，也能越权调用 `Invoke()`。对外暴露广播入口时请始终加上 `event`。
- **多播 `Func` 以为会拿到所有订阅者的返回值**：如果给一个 `Func<int>` 用 `+=` 挂了 3 个方法，调用 `func.Invoke()` 时 3 个方法都会依次执行，但最终**只会返回最后一个方法的返回值**，前面两个的返回值会被直接丢弃。因此广播型事件通常使用无返回值的 `Action`。

资料依据为 Microsoft Learn 的 C# 委托、内置泛型委托与事件语言规范及 .NET API 文档。
