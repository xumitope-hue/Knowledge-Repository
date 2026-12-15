# 运算符/Operators

## 恰好够用也能通过吗/An Exact Match at the Boundary

你只需要先认识一个记法。`prices` 是一排价格，`prices[0]` 读第一个，`Length` 表示有几个。第一次见这种写法，先看 [[Codex output/CSharp/06 数组 - Arrays#创建与访问/Creation and Access|三个带编号的抽屉]]。

桌上有两张券，一次需要两张。先在纸上分别写出 `2 > 2` 和 `2 >= 2` 的判断结果。程序差一个等号，就可能让正好付得起的人被拒绝。

用 `Program.cs` 试一遍。第一次运行可看[[Codex output/CSharp/00 知识目录 - CSharp Topic Index#在哪里输入第一段代码/Run Your First Console Program|先把第一个控制台程序跑起来]]。

运算符（Operator）用于计算、比较、组合条件或写入变量。表达式的求值结果常作为条件分支（Conditional Statement）的输入。

## 常见运算符/Common Operators

| 用途 | 常见写法 |
| --- | --- |
| 赋值（Assignment） | `=` |
| 算术（Arithmetic） | `+`、`-`、`*`、`/`、`%` |
| 大小比较（Comparison） | `<`、`<=`、`>`、`>=` |
| 相等与不等（Equality and Inequality） | `==`、`!=` |
| 布尔逻辑（Boolean Logic） | `&&`、`\|\|`、`!` |

## 相等比较/Equality Operators

相等运算符（Equality Operator，`==`）会返回布尔结果。`status == 0` 判断值是否相等，`status = 0` 执行赋值。比较结果可用于 [[Codex output/CSharp/07 条件分支 - Conditional Statements#条件判断/if and else|条件判断（if、else）]]。

相等规则取决于参与比较的类型。字符串（string）按内容比较。普通类的默认相等规则依据两个引用是否指向同一个对象，类型可以定义自己的相等规则。要直接比较引用指向，可调用引用相等检查（Object.ReferenceEquals）。

## 布尔运算与短路/Logical Operators and Short-Circuiting

逻辑非（!）反转布尔值。逻辑与（&&）在左侧为假时直接确定结果，逻辑或（||）在左侧为真时直接确定结果。这称为短路求值（Short-Circuit Evaluation）。例如 `value != null && value.Length > 0` 会先判空，只有左侧为真才访问长度。

```csharp
class Program
{
    static void Main()
    {
        int tickets = 2;
        int[] prices = { 2 };
        int index = 1;
        System.Console.WriteLine(tickets >= 2);
        System.Console.WriteLine(index < prices.Length && tickets >= prices[index]);
    }
}
```

`>=` 表示大于或等于，比较会得到真或假。第二行判断先问索引是否在数组末端之前，索引在这里固定为非负数。长度是 1，索引 1 已经超出范围。左边为假时，`&&` 就能确定整句为假，右边的数组读取没有发生。

若索引还可能为负数，把 `index >= 0 &&` 加到最前面。判断有效范围要同时看两端。

## 条件运算符/Conditional Operator

条件运算符（?:）根据布尔条件从两个表达式选一个求值。`condition ? first : second` 在条件为真时求 `first`，为假时求 `second`。例如 `string label = score >= 60 ? "Pass" : "Retry";` 在分数为 `58` 时得到 `"Retry"`。选择一个简单结果时可以用条件运算符，执行多步操作时可查条件分支（Conditional Statements）。

资料依据为 Microsoft Learn 的 C# 布尔逻辑、相等和条件运算符文档。

## 余数与循环索引/Modulo and Wrapping

计数走到数组末尾后要回到第一项，可以用余数运算符 `%`。在 Main 中依次计算 `(0 + 1) % 3`、`(1 + 1) % 3`、`(2 + 1) % 3`，结果是 1、2、0。分母必须大于 0 才能用在这个循环索引方案里。C# 里负数的余数可能为负，向前倒退时要先处理边界。

`Math.Sign` 对负数、零、正数分别返回 -1、0、1。坐标 6 要走到 2，`Math.Sign(2 - 6)` 得到 -1，每次加它会经过 5、4、3、2。只适用于已确认两端共用一行或一列的直线巡逻段，重复点会得到零步长。

## 换一个条件试试/Change One Thing

只将 `index` 换成 0，保留两张券，再运行。

> [!example]- 先写下预测，再展开核对
> 原先依次为 True、False。现在第二项也为 True，取到的 2 恰好付得起。再把 `>=` 改成 `>` 试试，比较边界时记得单独试一次相等。
