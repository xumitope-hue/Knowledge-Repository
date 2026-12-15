# 广度优先搜索/Breadth-First Search

## 两条路一样短，为什么先选了 B/Choose Between Two Shortest Paths

这个实验会用到 [[Codex output/CSharp/14 队列 - Queue#入队、出队和查看队首/Enqueue, Dequeue, and Peek|排在前面先处理的队列]]、[[Codex output/CSharp/15 字典 - Dictionary#添加与查找/Add, ContainsKey, and TryGetValue|用名字查记录的字典]] 和 [[Codex output/CSharp/13 列表 - List#添加、按索引读取和反转/Adding, Indexing, and Reversing|可以反过来读的列表]]。手边没有电脑，用两张纸也能做前半段。

用四个点画一个菱形，上面 A，左边 B，右边 C，下面 D。只能沿箭头走一步。目标是从 A 到 D。请把 E 单独画在纸外侧，待会儿用它验证“确实走不到”。

```mermaid
flowchart TD
    A --> B
    A --> C
    B --> D
    C --> D
    E["E · 孤立点"]
```

先拿两张纸，左边按先后排队，右边只在第一次见到一个字母时记它从哪里来。不要提前把整条路写进去。

用 `Program.cs` 试一遍。第一次运行可看[[Codex output/CSharp/00 知识目录 - CSharp Topic Index#在哪里输入第一段代码/Run Your First Console Program|先把第一个控制台程序跑起来]]。

广度优先搜索（Breadth-First Search，BFS）按距起点的边数逐层访问节点。每条边的代价相同，从起点首次找到目标时，可得到边数最少的一条路线。

## 用队列搜索并记录前驱/Searching and Recording Predecessors

1. 用 [[Codex output/CSharp/14 队列 - Queue|队列（Queue）]] 保存待处理节点，把起点入队。用 [[Codex output/CSharp/15 字典 - Dictionary|字典（Dictionary）]] 记录每个已发现节点来自哪个前驱（Predecessor）。
2. 每次取队首，依次检查它的邻居。首次发现时记录前驱并入队，因此每个节点只需入队一次。
3. 取到目标后沿前驱回到起点，用 [[Codex output/CSharp/13 列表 - List|列表（List）]] 收集节点并原地反转（Reverse）。队列耗尽而未取到目标时，可以报告没有路线。

返回的节点序列包括起点和终点。路线需要走几步，用节点数减一。若有多条同样短的路线，邻居的处理顺序决定先找到哪一条。边的代价不同时，按累计代价选择的算法可以回答最小总费用。

## 最小验证示例/Minimal Verification Example

图里 `A` 可以到 `B` 和 `C`，两者都能到 `D`，`E` 是孤立节点。示例把图中的每个节点都显式声明，按列表中的顺序处理邻居。

```csharp
using System;
using System.Collections.Generic;

class Program
{
    static List<string>? FindPath(Dictionary<string, string[]> graph, string start, string target)
    {
        var frontier = new Queue<string>();
        var previous = new Dictionary<string, string> { { start, start } };
        frontier.Enqueue(start);

        while (frontier.Count > 0)
        {
            string current = frontier.Dequeue();
            if (current == target)
            {
                var path = new List<string> { current };
                while (current != start)
                {
                    current = previous[current];
                    path.Add(current);
                }
                path.Reverse();
                return path;
            }

            foreach (string neighbor in graph[current])
            {
                if (previous.ContainsKey(neighbor))
                {
                    continue;
                }
                previous.Add(neighbor, current);
                frontier.Enqueue(neighbor);
            }
        }

        return null;
    }

    static void Main()
    {
        var graph = new Dictionary<string, string[]>
        {
            { "A", new[] { "B", "C" } },
            { "B", new[] { "D" } },
            { "C", new[] { "D" } },
            { "D", new string[0] },
            { "E", new string[0] }
        };
        var path = FindPath(graph, "A", "D");
        if (path != null) Console.WriteLine(string.Join(" -> ", path));
        Console.WriteLine(FindPath(graph, "A", "E") == null);
    }
}
```

先留意方法名前的 `List<string>?`。返回值可能是一条路线，也可能是 `null`。这个问号是 [[Codex output/CSharp/01 数据类型 - Data Types#没有指向任何对象时/Nullable References|可空引用类型标注（Nullable Reference Type Annotation）]]。在启用可空检查的控制台工程里，它提醒我们先确认有路线，再用 `string.Join` 把各点连成一行。找不到路时，第二次调用的 `== null` 就会成立。

把代码折起来，拿两张纸重新做一次。出队从左端拿，入队从右端放。

| 刚处理完 | 等待处理 | 本次新写下的来源 |
| --- | --- | --- |
| 放入起点 | A | A 来自 A，标记已经见过 |
| A | B、C | B 来自 A，C 来自 A |
| B | C、D | D 来自 B |
| C | D | D 已经登记，保留原记录 |
| D | 空 | 到目标，停止往外找 |

现在把手指放在 D。沿右栏查回 B，再查回 A。到 A 就停，别继续查 A 的来源。把 `D、B、A` 反过来就得到答案。纸上有三个字母，只走了两步。换成找 E，队列取尽仍没找到，方法返回 `null`，所以第二个比较打印 True。

输出 `A -> B -> D` 和 `True`。第一条路线有两步，第二次查询报告目标不可达。

## 换一个条件试试/Change One Thing

只把 A 的邻居顺序换成 `"C", "B"`，先猜路线和步数各会怎样变化。

> [!example]- 先写下预测，再展开核对
> 路线变为 A → C → D，仍是两步。若新记录总是盖掉旧记录，检查是否在入队那一刻就登记了来源，以及已登记的邻居有没有被跳过。
