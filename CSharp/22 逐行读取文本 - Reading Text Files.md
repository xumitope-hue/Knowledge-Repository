---
domain: CSharp
type: concept
status: done
tags: [CSharp, 编程基础]
---

# 逐行读取文本/Reading Text Files

## 文件的第一行，放在棋盘的上面还是下面/Where the First Row Goes

在纸上画两行三列。把 B 放在右上，P 放在左下。用手压住 P，规定这里是原点，向右 x 增加，向上 y 增加。现在从上往下读纸面，第一行的 y 是几？

需要把手写布局交给程序时，先约定每个字符的含义、行宽和原点。短文件可以由 System.IO.File.ReadAllLines 一次读取，返回字符串数组，行尾的换行符不留在字符串里。若只读文件的一部分或文件很大，考虑 File.ReadLines 逐行读取。

## 行列和原点/Rows Columns and Origin

在控制台工程目录创建 board.txt。第一行写 `..B`，第二行写 `P..`。从该目录运行下面的 Program.cs。

```csharp
using System;
using System.IO;

class Program
{
    static void Main()
    {
        string[] rows = File.ReadAllLines("board.txt");
        for (int i = 0; i < rows.Length; i++)
        {
            if (rows[i].Length != rows[0].Length)
                throw new FormatException($"行宽不一致，第 {i + 1} 行");
            for (int x = 0; x < rows[i].Length; x++)
                if (rows[i][x] != '.')
                    Console.WriteLine($"{rows[i][x]} ({x}, {rows.Length - 1 - i})");
        }
    }
}
```

外层循环读行，内层循环从左往右看字符。第一行的 `i` 是 0，`rows.Length - 1 - i` 就是 `2 - 1 - 0 = 1`。第一个要输出的字符在第三列，所以 B 的坐标是 `(2,1)`。第二行的 `i` 变成 1，算出的 y 是 0。`rows[1][0]` 就是 P。

遇到 `FileNotFoundException`，先在运行程序的那个终端输入 `Get-Location` 和 `Get-ChildItem -Name`。确认这里同时列出项目文件与 `board.txt`，留意文件名有没有多一个 `.txt`。

输出 B (2, 1) 和 P (0, 0)。`rows[i]` 先取字符串，第二层中括号取一个字符（char）。文件从上往下，棋盘从下往上，最高行号等于行数减一。单引号包一个字符，双引号包字符串。先把第二行删掉一个点再运行，定位抛出的 FormatException。相对路径依赖当前工作目录，先用 Directory.GetCurrentDirectory() 查起点。不要随手 Trim 布局行，空格也可能是地图数据。

## 换一个条件试试/Change One Thing

两行之间插入一整行 `...`，其他字符保持原样。B 和 P 谁会换位置？

> [!example]- 先写下预测，再展开核对
> B 升到 (2,2)，P 仍在 (0,0)。如果把空行留成零个字符，行宽检查会先报错。通过这个例子能看出空白一行和三个点表达的含义不同。
