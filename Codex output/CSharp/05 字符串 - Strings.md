# 字符串/Strings

## 为什么眼睛数到三个字母，程序却说有七个/Count the Invisible Spaces

请在纸上给 `Map` 两侧各留两个空格，用竖线框出范围，像这样 `|  Map  |`。竖线只是标记。把框里的位置从左到右数一遍，先猜 `label.Length` 有多大。

用 `Program.cs` 试一遍。第一次运行可看[[Codex output/CSharp/00 知识目录 - CSharp Topic Index#在哪里输入第一段代码/Run Your First Console Program|先把第一个控制台程序跑起来]]。

字符串（string）保存文本，是不可变（Immutable）的引用类型。`string label = "Tile";` 保存一段文本，读取长度属性（Length）得到 `4`。拼接（Concatenation）如 `label + "map"` 会得到 `"Tilemap"`，原字符串仍是 `"Tile"`。

## 读取与处理文本/Reading and Transforming Text

取文本长度用长度属性（Length）。去除首尾空白可调用修剪方法（Trim），需要查找部分文本时可用包含检查（Contains）。这些操作可得到结果值，后续通过变量保存需要使用的字符串。

```csharp
class Program
{
    static void Main()
    {
        string label = "  Map  ";
        string normalized = label.Trim();
        System.Console.WriteLine(normalized);
        System.Console.WriteLine(normalized.Length);
    }
}
```

`Trim()` 从两端去掉空白，返回处理后的字符串。`normalized` 接住它，原来的 `label` 还在。把 `System.Console.WriteLine($"|{label}| {label.Length}");` 加到最后，竖线会让空白的位置显出来。

依次输出 `Map` 和 `3`。若要比较两段完整文本，见 [[Codex output/CSharp/04 运算符 - Operators#相等比较/Equality Operators|相等比较（Equality Operators）]]。

## 字符串插值/String Interpolation

字符串插值（String Interpolation）以 `$` 开头，用花括号包住要转换成文本的表达式。`int count = 2;` 时，`$"Items: {count}"` 得到 `"Items: 2"`。需要分行时，在普通字符串中使用换行转义序列（Newline Escape Sequence）`\n`，例如 `$"Status: Ready\nItems: {count}"`。

资料依据为 Microsoft Learn 的 C# 内置引用类型、System.String 与字符串插值文档。

## 换一个条件试试/Change One Thing

把文字改成 `"  M ap  "`，猜清理后的长度。

> [!example]- 先写下预测，再展开核对
> 中间的空格会保留，得到 4。若屏幕上仍有两边空白，检查打印的是 `label` 还是 `normalized`。固定列宽的文本里，左右空白可能有含义，先约定再清理。
