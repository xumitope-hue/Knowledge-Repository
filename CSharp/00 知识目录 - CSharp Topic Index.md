---
domain: CSharp
type: index
status: done
tags: [CSharp, 编程基础]
---

# C# 知识目录/C# Topic Index

本目录面向零基础初学者，按“先打牢基础、再学控制流与封装、最后掌握集合与算法”的学习顺序排列。每个条目都是一篇可独立阅读、带纯 C# 可运行示例与新手避坑指南的自学教程；按序号从 `01` 往下学，不会遇到前置知识倒挂。

## 基础与常用数据/Fundamentals and Common Data

1. [[CSharp/01 数据类型 - Data Types|数据类型（Data Types）]]
2. [[CSharp/02 变量与赋值 - Variables and Assignment|变量与赋值（Variables and Assignment）]]
3. [[CSharp/03 类型转换 - Type Conversions|类型转换（Type Conversions）]]
4. [[CSharp/04 运算符 - Operators|运算符（Operators）]]
5. [[CSharp/05 字符串 - Strings|字符串（Strings）]]
6. [[CSharp/06 数组 - Arrays|数组（Arrays）]]

## 控制流与代码复用/Control Flow and Code Reuse

7. [[CSharp/07 条件分支 - Conditional Statements|条件分支（Conditional Statements）]]
8. [[CSharp/08 循环语句 - Loops|循环语句（Loops）]]
9. [[CSharp/09 方法 - Methods|方法（Methods）]]
10. [[CSharp/10 类与封装 - Classes and Encapsulation|类与封装（Classes and Encapsulation）]]
11. [[CSharp/11 命名空间 - Namespaces|命名空间（Namespaces）]]

## 泛型、集合与搜索/Generics, Collections, and Search

12. [[CSharp/12 泛型 - Generics|泛型（Generics）]]
13. [[CSharp/13 列表 - List|列表（List）]]
14. [[CSharp/14 队列 - Queue|队列（Queue）]]
15. [[CSharp/15 字典 - Dictionary|字典（Dictionary）]]
16. [[CSharp/16 迭代器 - Iterators|迭代器（Iterators）]]
17. [[CSharp/17 广度优先搜索 - Breadth-First Search|广度优先搜索（Breadth-First Search）]]

## 委托、事件与进阶特性/Delegates, Events, and Advanced Features

18. [[CSharp/18 委托与事件 - Delegates and Events|委托与事件（Delegates and Events）]]
19. [[CSharp/19 枚举与状态机 - Enums and State Machines|枚举与状态机（Enums and State Machines）]]
20. [[CSharp/20 哈希集合 - HashSet|哈希集合（HashSet）]]
21. [[CSharp/21 异常处理 - Exception Handling|异常处理（Exception Handling）]]
22. [[CSharp/22 逐行读取文本 - Reading Text Files|逐行读取文本（Reading Text Files）]]

## 按语法和方法定位/Lookup by Syntax and API

在阅读代码或实战课时遇到不认识的关键字、符号或方法，可以按这张表快速定位到对应讲解页面：

| 新出现的知识 | 主页面 | 判断依据 |
| --- | --- | --- |
| `var`、`=` 用于初始化和重新赋值 | [[CSharp/02 变量与赋值 - Variables and Assignment\|变量与赋值（Variables and Assignment）]] | 问的是变量如何存值。 |
| `==`、`!=`、`Object.ReferenceEquals` | [[CSharp/04 运算符 - Operators#相等比较/Equality Operators\|相等比较（Equality Operators）]] | 问的是比较的语义与结果。 |
| `if`、`switch` | [[CSharp/07 条件分支 - Conditional Statements\|条件分支（Conditional Statements）]] | 问的是程序选哪条路径。 |
| `for`、`foreach`、`while`、`do`、循环中的 `break` 与 `continue` | [[CSharp/08 循环语句 - Loops\|循环语句（Loops）]] | 问的是重复、跳过与退出的规则。 |
| `return`、`ref`、`out`、`in`、重载 | [[CSharp/09 方法 - Methods\|方法（Methods）]] | 问的是调用、参数传递或返回的语言规则。 |
| `int.TryParse`、数值强制转换 | [[CSharp/03 类型转换 - Type Conversions\|类型转换（Type Conversions）]] | 问的是怎样获得目标类型的值。 |
| `string.Trim`、`string.Contains`、`string.Length` | [[CSharp/05 字符串 - Strings\|字符串（Strings）]] | 问的是文本读取或处理。 |
| `Array.Find`、`Array.Length`、数组下标 | [[CSharp/06 数组 - Arrays\|数组（Arrays）]] | 问的是固定长度序列的访问或查找。 |
| `private`、`protected`、封装字段的属性（Property） | [[CSharp/10 类与封装 - Classes and Encapsulation\|类与封装（Classes and Encapsulation）]] | 问的是类型公开的成员和访问范围。 |
| `namespace`、导入指令（`using`） | [[CSharp/11 命名空间 - Namespaces\|命名空间（Namespaces）]] | 问的是如何命名、防重名或引用类型。 |
| `default`、`default(T)` | [[CSharp/01 数据类型 - Data Types#默认值/Default Values\|默认值（Default Values）]] | 确定某种类型的默认值。 |
| `&&`、`\|\|`、`!` 的求值 | [[CSharp/04 运算符 - Operators#布尔运算与短路/Logical Operators and Short-Circuiting\|布尔运算与短路（Logical Operators）]] | 组合条件并确定哪些表达式会执行。 |
| `?:` | [[CSharp/04 运算符 - Operators#条件运算符/Conditional Operator\|条件运算符（Conditional Operator）]] | 根据条件选一个表达式求值。 |
| `$"...{value}..."`、`\n` | [[CSharp/05 字符串 - Strings#字符串插值/String Interpolation\|字符串插值（String Interpolation）]] | 把值放进文本并处理换行。 |
| `private set` | [[CSharp/10 类与封装 - Classes and Encapsulation#字段与自动属性/Fields and Auto Properties\|字段与自动属性（Auto Properties）]] | 公开读取入口并控制写入权限。 |
| 构造函数（Constructor）、`this`、`readonly` 字段 | [[CSharp/10 类与封装 - Classes and Encapsulation#构造函数与当前实例/Constructors and This\|构造函数与当前实例（Constructors and This）]] | 为实例配置依赖和初始数据。 |
| 泛型类型参数（Type Parameter）`T`、泛型方法 | [[CSharp/12 泛型 - Generics\|泛型（Generics）]] | 理解类型参数、类型实参与类型安全复用。 |
| `List<T>.Add`、`Remove`、`Reverse`、`IReadOnlyList<T>` | [[CSharp/13 列表 - List\|列表（List）]] | 按索引保存、读取、增删或反转有序元素。 |
| `Queue<T>.Enqueue`、`Dequeue`、`Peek` | [[CSharp/14 队列 - Queue\|队列（Queue）]] | 按先进先出入队顺序处理待办项。 |
| `Dictionary<TKey, TValue>.Add`、`ContainsKey`、`TryGetValue` | [[CSharp/15 字典 - Dictionary\|字典（Dictionary）]] | 通过唯一键查询、添加和更新记录。 |
| `IEnumerator`、`IEnumerable<T>`、`yield return`、`yield break`、`MoveNext`、`Current` | [[CSharp/16 迭代器 - Iterators\|迭代器（Iterators）]] | 理解 C# 枚举器怎样延迟执行、暂停和继续。 |
| 最少步数、前驱回溯、等代价网格 | [[CSharp/17 广度优先搜索 - Breadth-First Search\|广度优先搜索（Breadth-First Search）]] | 按层搜索与还原最短路线。 |
| `delegate`、`Action`、`Func`、`event`、`EventHandler`、`?.Invoke`、Lambda（`=>`） | [[CSharp/18 委托与事件 - Delegates and Events\|委托与事件（Delegates and Events）]] | 把方法当参数传递、广播通知以及发布者/订阅者解耦。 |
| `enum`、互斥状态与有限状态机 | [[CSharp/19 枚举与状态机 - Enums and State Machines\|枚举与状态机（Enums and State Machines）]] | 用命名常量表达有限状态并约束状态切换。 |
| `HashSet<T>.Add`、`Contains`、`Remove` | [[CSharp/20 哈希集合 - HashSet\|哈希集合（HashSet）]] | 维护不重复的元素集合并做快速成员查询。 |
| `throw`、`try`、`catch`、内置异常类型 | [[CSharp/21 异常处理 - Exception Handling\|异常处理（Exception Handling）]] | 遇到无法继续执行的错误配置或非法状态时抛出并定位异常。 |
| `File.ReadAllLines`、`File.ReadLines` | [[CSharp/22 逐行读取文本 - Reading Text Files\|逐行读取文本（Reading Text Files）]] | 按行读取文本文件并将字符布局映射为二维坐标。 |

## 预留主题/Planned Topics

遇到下列内容时按相应主题建页，并放到依赖它的基础内容之后。

| 已确定的主题 | 新知识举例 | 放在 |
| --- | --- | --- |
| 序列查询（LINQ） | `Where`、`Select`、枚举和延迟执行（Deferred Execution） | 集合、委托和迭代器之后。 |
| 异步（Async and Await） | `Task`、`async` 和 `await` | 方法和异常处理之后。 |
| 不安全代码（Unsafe Code） | 指针（Pointer）、固定关键字（`fixed`）、编译选项和指针有效期 | 数据类型、引用与类之后。 |

## 杂谈/Miscellaneous

1. [[CSharp/杂谈 01 游戏脚本英文命名 - Game Script Naming|游戏脚本英文命名（Game Script Naming）]]
2. [[CSharp/杂谈 02 标准脚本代码结构 - Standard Script Structure|标准脚本代码结构（Standard Script Structure）]]

## 跨领域联动/Cross-Domain Bridges

- **在 Unity 引擎与棋盘实战中使用 C#**：[[Unity/00 知识目录 - Unity Topic Index|Unity 知识目录]] · [[Crime Expansion 实战/00 实战目录 - Crime Expansion Lessons Index|Crime Expansion 实战目录]]
- **面向对象的软件工程方法与画图建模**：[[SE/00 知识目录 - Software Engineering Topic Index|SE 软件工程目录]] · [[Drawio/00 知识目录 - Drawio Diagramming Topic Index|Draw.io 制图目录]]
- **返回全库总入口**：[[00 知识库总览 - Knowledge Library Home|知识库总览（Knowledge Library Home）]]
