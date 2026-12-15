# C# 知识目录/C# Topic Index

第一次写 C#，先试着让屏幕上的 `2` 变成 `5`。直接从 [[Codex output/CSharp/02 变量与赋值 - Variables and Assignment#声明、初始化和赋值/Declaration, Initialization, and Assignment|这段三行加法]] 开始也行。如果你已经能做到，往下找一件自己还解释不了的事。点进相应的小节，做完就可以回到手上的问题。

## 在哪里输入第一段代码/Run Your First Console Program

1. 在 Windows 打开 PowerShell，切换到自己放练习的文件夹。输入 `dotnet --version` 并按 Enter。看到例如 `10.0.404` 这样的 SDK 版本号再继续。若提示找不到命令，先确认电脑装有 .NET SDK，再重开终端。Unity 编辑器有自己的编译环境，这里的命令用于独立练习。
2. 输入 `dotnet new console -n FirstSteps`。看到创建成功后输入 `Set-Location .\FirstSteps`，接着输入 `dotnet run`。第一次看到 `Hello, World!` 就可以停一下。你已经知道从哪里启动、到哪里看结果了。下次回来只需进入含有 `FirstSteps.csproj` 的目录。
3. 在 VS Code 选 `File > Open Folder`，打开 `FirstSteps`。把想保留的旧内容另存到目录外。点 `Program.cs`，全选，用本目录某一篇里的**一整块**示例替换，按 Ctrl+S。一个练习放一个入口，第二个例子等第一个跑过再替换。第 22 篇还要在此目录放一份文本。
4. 回到刚才的终端，按 ↑ 找回 `dotnet run` 并按 Enter。如果仍显示旧结果，先看编辑器文件标签上有没有未保存的小圆点，再用 `Get-Location` 对照打开的文件夹。出现红字时，先找第一条带 `Program.cs(行,列)` 的错误，连同前一行一起看。

> [!tip]- 第一眼看到大括号多，可以先读哪一行？
> 先找到 `static void Main()`。程序从它的左大括号往下执行。`System.Console.WriteLine(count);` 把 `count` 现在的值写到终端，末尾的分号表示这一句结束。最外面一对大括号把这些方法放进 `Program` 类。练变量时让外框保持原样，先只动 `Main` 里的一行。

## 今天只验证一个想法/Choose One Experiment

- [ ] 第一次看代码，先用 [[Codex output/CSharp/02 变量与赋值 - Variables and Assignment#声明、初始化和赋值/Declaration, Initialization, and Assignment|变量]] 算一笔加法，再用 [[Codex output/CSharp/01 数据类型 - Data Types#值类型与引用类型/Value and Reference Types|复制一个值]] 解释为什么另一个数没跟着变。
- [ ] 能算出结果，接着用 [[Codex output/CSharp/04 运算符 - Operators#布尔运算与短路/Logical Operators and Short-Circuiting|短路]] 保护一次数组读取。试试 [[Codex output/CSharp/07 条件分支 - Conditional Statements#条件判断/if and else|条件]] 恰好等于边界时会去哪边。
- [ ] 想读懂一个方法，拿 [[Codex output/CSharp/09 方法 - Methods#调用方法并接收返回值/Method Calls and Return Values|两个实参]] 走进方法体，找到带回来的数。再把 [[Codex output/CSharp/10 类与封装 - Classes and Encapsulation#构造函数与当前实例/Constructors and This|两个对象]] 分开记账。
- [ ] 想弄懂路线为什么会拐弯，用 [[Codex output/CSharp/14 队列 - Queue#入队、出队和查看队首/Enqueue, Dequeue, and Peek|队列]] 记下轮到谁，再用 [[Codex output/CSharp/15 字典 - Dictionary#添加与查找/Add, ContainsKey, and TryGetValue|字典]] 记从哪儿来。最后画出 [[Codex output/CSharp/17 广度优先搜索 - Breadth-First Search#最小验证示例/Minimal Verification Example|四个点的两条等长路线]]。
- [ ] 想弄懂按钮第二次为什么没生效，分开看 [[Codex output/CSharp/18 枚举与状态机 - Enums and State Machines#让输入受阶段约束/Guarded Transitions|当前状态能接受的动作]] 和 [[Codex output/CSharp/21 委托与事件 - Delegates and Events#传递方法和订阅/Method Groups and Subscriptions|谁还在监听]]。

勾选表示你做过一次实验。能不能独立完成，留给下一次合上笔记、改一个条件再试时判断。下面保留完整索引，随用随查。

## 基础与常用数据/Fundamentals and Common Data

- [ ] 01　[[Codex output/CSharp/01 数据类型 - Data Types|数据类型（Data Types）]]　先复制一个数字，再复制一个数组。指出哪一次会影响原来的内容。
- [ ] 02　[[Codex output/CSharp/02 变量与赋值 - Variables and Assignment|变量与赋值（Variables and Assignment）]]　在旧数和新数之间放两次打印，读出写回发生的那一刻。
- [ ] 03　[[Codex output/CSharp/03 类型转换 - Type Conversions|类型转换（Type Conversions）]]　用 0 和一段读不成数字的文本，区分“读成了零”和“没有读成”。
- [ ] 04　[[Codex output/CSharp/04 运算符 - Operators|运算符（Operators）]]　在恰好够用的边界比一次，再让无效下标停在条件外。
- [ ] 05　[[Codex output/CSharp/05 字符串 - Strings|字符串（Strings）]]　给文字两边加竖线，数出藏在前后的空格。
- [ ] 06　[[Codex output/CSharp/06 数组 - Arrays|数组（Arrays）]]　只改中间一项，确认长度没跟着变。

## 控制流与代码复用/Control Flow and Code Reuse

- [ ] 07　[[Codex output/CSharp/07 条件分支 - Conditional Statements|条件分支（Conditional Statements）]]　把 0 换成 -1，预测两个分支各会显示什么。
- [ ] 08　[[Codex output/CSharp/08 循环语句 - Loops|循环语句（Loops）]]　把每次检查的数都写下来，找到最后一次没打印的检查。
- [ ] 09　[[Codex output/CSharp/09 方法 - Methods|方法（Methods）]]　从调用处进去，把返回结果带回原来那一行。
- [ ] 10　[[Codex output/CSharp/10 类与封装 - Classes and Encapsulation|类与封装（Classes and Encapsulation）]]　让两个名字先指向两份计数器，再共用一份。
- [ ] 11　[[Codex output/CSharp/11 命名空间 - Namespaces|命名空间（Namespaces）]]　只改一行别名，让两行输出指向同一个地方。

## 泛型、集合与搜索/Generics, Collections, and Search

- [ ] 12　[[Codex output/CSharp/12 泛型 - Generics|泛型（Generics）]]　看懂尖括号和圆括号各管什么，修好一次参数类型不匹配。
- [ ] 13　[[Codex output/CSharp/13 列表 - List|列表（List）]]　把反转移到添加之前，预言第一项。
- [ ] 14　[[Codex output/CSharp/14 队列 - Queue|队列（Queue）]]　用第三行数量证明刚刚是查看，还是取走。
- [ ] 15　[[Codex output/CSharp/15 字典 - Dictionary|字典（Dictionary）]]　用缺席和零分验证查找的两个结果。
- [ ] 16　[[Codex output/CSharp/16 迭代器 - Iterators|迭代器（Iterators）]]　把循环提前结束，看暂停后的那句还会不会执行。
- [ ] 17　[[Codex output/CSharp/17 广度优先搜索 - Breadth-First Search|广度优先搜索（Breadth-First Search）]]　只交换两个邻居的顺序，判断路和步数分别会怎样。

## 项目开发实践/Project Development

- [ ] 18　[[Codex output/CSharp/18 枚举与状态机 - Enums and State Machines|枚举与状态机（Enums and State Machines）]]　让同一条开始指令遇到两个不同阶段。
- [ ] 19　[[Codex output/CSharp/19 哈希集合 - HashSet|哈希集合（HashSet）]]　删掉一个不存在的号码，核对剩下的名单。
- [ ] 20　[[Codex output/CSharp/20 异常处理 - Exception Handling|异常处理（Exception Handling）]]　把 0 换成 1，找到两次都执行的那段代码。
- [ ] 21　[[Codex output/CSharp/21 委托与事件 - Delegates and Events|委托与事件（Delegates and Events）]]　连续登记两次只取消一次，数清实际收到几次通知。
- [ ] 22　[[Codex output/CSharp/22 逐行读取文本 - Reading Text Files|逐行读取文本（Reading Text Files）]]　在中间插一整行，算出哪个字母的坐标仍不变。

## 按语法和方法定位/Lookup by Syntax and API

| 新出现的知识 | 主页面 | 判断依据 |
| --- | --- | --- |
| `var`、`=` 用于初始化和重新赋值 | [[Codex output/CSharp/02 变量与赋值 - Variables and Assignment\|变量与赋值（Variables and Assignment）]] | 问的是变量如何存值。 |
| `==`、`!=`、`Object.ReferenceEquals` | [[Codex output/CSharp/04 运算符 - Operators#相等比较/Equality Operators\|相等比较（Equality Operators）]] | 问的是比较的语义与结果。 |
| `if`、`switch` | [[Codex output/CSharp/07 条件分支 - Conditional Statements\|条件分支（Conditional Statements）]] | 问的是程序选哪条路径。 |
| `for`、`foreach`、`while`、`do`、循环中的 `break` 与 `continue` | [[Codex output/CSharp/08 循环语句 - Loops\|循环语句（Loops）]] | 问的是重复、跳过与退出的规则。 |
| `return`、`ref`、`out`、`in`、重载 | [[Codex output/CSharp/09 方法 - Methods\|方法（Methods）]] | 问的是调用、参数传递或返回的语言规则。 |
| `int.TryParse`、数值强制转换 | [[Codex output/CSharp/03 类型转换 - Type Conversions\|类型转换（Type Conversions）]] | 问的是怎样获得目标类型的值。 |
| `string.Trim`、`string.Contains`、`string.Length` | [[Codex output/CSharp/05 字符串 - Strings\|字符串（Strings）]] | 问的是文本读取或处理。 |
| `Array.Find`、`Array.Length`、数组下标 | [[Codex output/CSharp/06 数组 - Arrays\|数组（Arrays）]] | 问的是固定长度序列的访问或查找。 |
| `private`、`protected`、封装字段的属性（Property） | [[Codex output/CSharp/10 类与封装 - Classes and Encapsulation\|类与封装（Classes and Encapsulation）]] | 问的是类型公开的成员和访问范围。 |
| `namespace`、导入指令（using） | [[Codex output/CSharp/11 命名空间 - Namespaces\|命名空间（Namespaces）]] | 问的是如何命名或引用类型。 |
| `default`、`default(T)` | [[Codex output/CSharp/01 数据类型 - Data Types#默认值/Default Values\|默认值（Default Values）]] | 确定某种类型的默认值。 |
| `&&`、`\|\|`、`!` 的求值 | [[Codex output/CSharp/04 运算符 - Operators#布尔运算与短路/Logical Operators and Short-Circuiting\|布尔运算与短路（Logical Operators）]] | 组合条件并确定哪些表达式会执行。 |
| `?:` | [[Codex output/CSharp/04 运算符 - Operators#条件运算符/Conditional Operator\|条件运算符（Conditional Operator）]] | 根据条件选一个表达式求值。 |
| `$"...{value}..."`、`\n` | [[Codex output/CSharp/05 字符串 - Strings#字符串插值/String Interpolation\|字符串插值（String Interpolation）]] | 把值放进文本并处理换行。 |
| `private set` | [[Codex output/CSharp/10 类与封装 - Classes and Encapsulation#字段与自动属性/Fields and Auto Properties\|字段与自动属性（Auto Properties）]] | 公开读取入口并控制写入权限。 |
| 构造函数（Constructor）、`this`、`readonly` 字段 | [[Codex output/CSharp/10 类与封装 - Classes and Encapsulation#构造函数与当前实例/Constructors and This\|构造函数与当前实例（Constructors and This）]] | 为实例配置依赖和初始数据。 |
| 泛型类型参数（Type Parameter）`T` | [[Codex output/CSharp/12 泛型 - Generics\|泛型（Generics）]] | 理解类型参数和类型实参。 |
| `List<T>.Add`、`Reverse`、`IReadOnlyList<T>` | [[Codex output/CSharp/13 列表 - List\|列表（List）]] | 按索引保存、读取或调整有序元素。 |
| `Queue<T>.Enqueue`、`Dequeue`、`Peek` | [[Codex output/CSharp/14 队列 - Queue\|队列（Queue）]] | 按入队顺序处理待办项。 |
| `Dictionary<TKey, TValue>.Add`、`ContainsKey`、`TryGetValue` | [[Codex output/CSharp/15 字典 - Dictionary\|字典（Dictionary）]] | 通过唯一键查询和更新记录。 |
| `IEnumerator`、`IEnumerable<T>`、`yield return` | [[Codex output/CSharp/16 迭代器 - Iterators\|迭代器（Iterators）]] | 理解 C# 枚举器怎样暂停和继续。 |
| 最少步数、前驱回溯、等代价网格 | [[Codex output/CSharp/17 广度优先搜索 - Breadth-First Search\|广度优先搜索（Breadth-First Search）]] | 按层搜索与还原最短路线。 |
| enum、阶段切换、状态机 | [[Codex output/CSharp/18 枚举与状态机 - Enums and State Machines#命名有限的状态/Enum Values\|命名有限的状态]] | 枚举与状态机。 |
| HashSet、Contains、Remove | [[Codex output/CSharp/19 哈希集合 - HashSet#加入、查询与移除/Add Contains and Remove\|加入、查询与移除]] | 哈希集合。 |
| throw、nameof、try、catch、finally | [[Codex output/CSharp/20 异常处理 - Exception Handling#抛出与定位/Throw and Locate\|抛出与定位]] | 异常处理。 |
| Action、event、Func、Lambda | [[Codex output/CSharp/21 委托与事件 - Delegates and Events#传递方法和订阅/Method Groups and Subscriptions\|传递方法和订阅]] | 委托与事件。 |
| File.ReadAllLines、行列映射 | [[Codex output/CSharp/22 逐行读取文本 - Reading Text Files#行列和原点/Rows Columns and Origin\|行列和原点]] | 逐行读取文本。 |
| //、分号、Main、WriteLine | [[Codex output/CSharp/02 变量与赋值 - Variables and Assignment#从第一对大括号读到屏幕/Read a Console Program\|读懂程序的外框]] | 程序入口和输出。 |
| 可空引用、null、?. | [[Codex output/CSharp/01 数据类型 - Data Types#没有指向任何对象时/Nullable References\|检查引用是否为空]] | 区分空引用与空内容。 |

## 预留主题/Planned Topics

遇到下列内容时按相应主题建页，并放到依赖它的基础内容之后。

| 已确定的主题 | 新知识举例 | 放在 |
| --- | --- | --- |
| 序列查询（LINQ） | `Where`、`Select`、枚举和延迟执行（Deferred Execution） | 集合、委托和迭代器之后。 |
| 异步（Async and Await） | `Task`、`async` 和 `await` | 方法和异常处理之后。 |
| 不安全代码（Unsafe Code） | 指针（Pointer）、固定关键字（fixed）、编译选项和指针有效期 | 数据类型、引用与类之后。 |

## 杂谈/Miscellaneous

1. [[Codex output/CSharp/杂谈 01 游戏脚本英文命名 - Game Script Naming|游戏脚本英文命名（Game Script Naming）]]
