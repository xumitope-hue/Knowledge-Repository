---
domain: CSharp
type: concept
status: done
tags: [CSharp, 编程基础]
---

# 广度优先搜索/Breadth-First Search

假设你在一张地铁线路图或游戏方格地图里，想从起点 `A` 走到终点 `D`，而且每走一步的花费都一样（比如都是走 1 格或坐 1 站），你想找到**步数最少**的路线。如果随便挑一条路一直往深处闷头走，很可能绕了一大圈才碰到终点，并不能保证那是最短路线；更糟的是，如果地图里有环路（比如 `A -> B -> A`），不记走过的地方还会一直在圈里打转。

**广度优先搜索（Breadth-First Search，简称 BFS）**就像**“往平静的水面扔一颗石子，水波一圈一圈向外扩散”**：
- 第 0 圈：只有起点自己（距离 0 步）；
- 第 1 圈：把所有与起点直接相连的邻居全部探完（距离 1 步）；
- 第 2 圈：再把第 1 圈所有节点的未访问邻居全部探完（距离 2 步）……

因为总是严格“先找完所有 1 步能到的点，再找 2 步能到的点”，所以**每条边代价相同时，第一次碰到终点的那一刻，找到的一定是步数最少（最短）的路线**。

- **什么时候用**：当你有一张图或网格（每走一步的代价相同，即“无权图 / 等代价网格”），需要找从起点到终点的**最少步数路径**，或者判断两点之间**是否连通**时，首选 BFS。

本文所有示例均为纯 C# 代码，带有完整 `class Program` 和 `Main`，可直接放进 C# 控制台应用（Console Application）的 `Program.cs` 中运行。

## 用队列搜索并记录前驱/Searching and Recording Predecessors

BFS 恰好把前面学过的三个集合串起来配合干活：
1. **用 [[CSharp/14 队列 - Queue|队列（Queue）]]（`frontier`）保证“一圈一圈扩散”**：把起点先入队。因为队列先进先出，第 1 圈入队的邻居一定会排在第 2 圈前面被处理。
2. **用 [[CSharp/15 字典 - Dictionary|字典（Dictionary）]]（`previous`）同时干两件事**：
   - 记录每个已发现节点“是从哪个**前驱（Predecessor）**节点走过来的”（例如 `previous["B"] = "A"` 表示从 `A` 走到 `B`）；
   - 顺便充当“已访问名单”：只要某个节点已经在 `previous` 里出现过，就说明它早就被更近或同距离的波纹扫到过，直接跳过，避免重复入队和死循环。
3. **用 [[CSharp/13 列表 - List|列表（List）]]（`path`）还原完整路线**：一旦从队首取到终点 `target`，就顺着 `previous` 字典一路往回倒推直到起点 `start`，把经过的节点依次加入 `List`，最后调用 `Reverse()` 原地反转，就得到了“从起点到终点”的正向最短路线。如果队列空了还没取到终点，说明起点到终点**不可达**。

### 纸面手推一遍/Step-by-Step Walkthrough

在看代码之前，我们先拿一张 5 个节点的小图，在纸上一步步推演：
- `A` 连向 `B`、`C`
- `B` 连向 `D`
- `C` 连向 `D`
- `D` 没有出边，`E` 是孤立节点（和谁都不连）

目标是：**从 `A` 到 `D` 找最短路径**。

| 步骤 | 动作 | 当前取出节点 | 检查邻居与决策 | 操作后队列 `frontier`（队首 → 队尾） | 操作后前驱字典 `previous` |
| --- | --- | --- | --- | --- | --- |
| 初始化 | 起点入队并标记前驱 | — | — | `[A]` | `{ A: A }` |
| 第 1 步 | 出队 `A` | `A`（不是 `D`） | `B` 未访问 → 记录 `B<-A` 并入队；`C` 未访问 → 记录 `C<-A` 并入队 | `[B, C]` | `{ A: A, B: A, C: A }` |
| 第 2 步 | 出队 `B` | `B`（不是 `D`） | `D` 未访问 → 记录 `D<-B` 并入队 | `[C, D]` | `{ A: A, B: A, C: A, D: B }` |
| 第 3 步 | 出队 `C` | `C`（不是 `D`） | `D` **已在 `previous` 中** → 跳过（不覆盖、不重复入队） | `[D]` | `{ A: A, B: A, C: A, D: B }` |
| 第 4 步 | 出队 `D` | `D`（**命中目标！**） | 停止搜索，开始沿 `previous` 回溯 | `[]` | `{ A: A, B: A, C: A, D: B }` |

**回溯还原路线**：
1. 从终点 `D` 出发：`path = [D]`
2. 查 `previous["D"]` 得到 `B`：`path = [D, B]`
3. 查 `previous["B"]` 得到 `A`（已是起点 `start`，停止）：`path = [D, B, A]`
4. 调用 `path.Reverse()` 翻转：`path = [A, B, D]`

**结果说明**：
- 返回的节点序列 `[A, B, D]` 同时包含起点和终点；实际走了几步等于 `path.Count - 1`（这里是 `3 - 1 = 2` 步）。
- 本图其实有两条同样短的路线（`A -> B -> D` 和 `A -> C -> D`）。因为 `A` 的邻居列表里 `B` 排在 `C` 前面，所以先找到了 `A -> B -> D`。
- 如果把终点换成孤立节点 `E`，队列处理完 `A, B, C, D` 后会变成空队列，循环结束，方法返回 `null` 表示“没有路线”。
- **适用边界**：BFS 假设每条边代价相同。如果地图里走平地花 1 点体力、走沼泽花 5 点体力（边的代价不同），则需要改用按累计代价优先的算法（如 Dijkstra 或 A*）。

## 最小验证示例/Minimal Verification Example

下面把刚才纸面手推的整套过程翻译成完整可运行的纯 C# 代码。图里的每个节点都显式声明在 `graph` 字典中，按数组顺序依次检查邻居：

```csharp
using System;
using System.Collections.Generic;

class Program
{
    // 返回从 start 到 target 的最短节点序列；如果不可达，返回 null
    static List<string> FindPath(Dictionary<string, string[]> graph, string start, string target)
    {
        // 边界保护：如果起点或终点不在图中，直接返回 null
        if (!graph.ContainsKey(start) || !graph.ContainsKey(target))
        {
            return null;
        }

        var frontier = new Queue<string>();
        // 把起点的前驱记为自己，表示起点已被发现
        var previous = new Dictionary<string, string> { { start, start } };
        frontier.Enqueue(start);

        while (frontier.Count > 0)
        {
            string current = frontier.Dequeue();

            // 命中目标：沿 previous 字典往回拼出路径，再翻转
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

            // 扩展当前节点的所有邻居
            foreach (string neighbor in graph[current])
            {
                // 已经发现过的节点直接跳过，保证每个节点最多入队一次
                if (previous.ContainsKey(neighbor))
                {
                    continue;
                }

                previous.Add(neighbor, current);
                frontier.Enqueue(neighbor);
            }
        }

        // 队列清空仍未遇到目标，说明不可达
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

        List<string> pathToD = FindPath(graph, "A", "D");
        Console.WriteLine(string.Join(" -> ", pathToD));
        Console.WriteLine($"Steps: {pathToD.Count - 1}");

        List<string> pathToE = FindPath(graph, "A", "E");
        Console.WriteLine($"E unreachable: {pathToE == null}");
    }
}
```

**代码说明**：
- `previous.Add(neighbor, current);` 和 `frontier.Enqueue(neighbor);` 总是成对出现在**入队那一刻**，这保证像 `D` 这样同时连着 `B` 和 `C` 的节点不会被重复塞进队列。
- `string.Join(" -> ", pathToD)` 把列表里的字符串用 `" -> "` 拼成易读的一行文本。

**预期输出**：
```text
A -> B -> D
Steps: 2
E unreachable: True
```

## 新手常见误区/Common Pitfalls

1. **等到“出队时”才标记已访问，导致同一个节点被反复入队**：如果在 `Dequeue()` 后才把节点放进 `previous`，那么 `B` 和 `C` 在出队时都会发现 `D` 还没标记，于是把 `D` 塞进队列两次；在方格地图里这会导致队列体积指数级暴涨。务必在**入队（`Enqueue`）的那一刻**就立刻写入 `previous`。
2. **忘记把起点先放进 `previous`**：如果起点没放进 `previous`，在有双向边的图里（如 `A <-> B`），搜索到 `B` 时又会把 `A` 当成新邻居加回去，并在回溯时陷入死循环。
3. **回溯完忘了调用 `path.Reverse()`**：沿 `previous` 从终点一路倒推出来的列表是 `[终点, ..., 起点]`（倒序的），不反转直接拿去给角色寻路，角色会倒着走。
4. **把 `FindPath` 返回 `null` 当成空列表直接去读 `Count`**：目标不可达时本例返回 `null`，调用方必须先判断 `if (path != null)` 再读取 `path.Count` 或传给 `string.Join`，否则会抛出 `NullReferenceException`。
5. **在边权不同的图里直接套用 BFS 求最小费用**：BFS 只能保证**经过的边数最少**，不能保证**总权重（例如时间、体力消耗）最小**。

资料依据为广度优先搜索的标准图论算法定义与 Microsoft Learn 的 `Queue<T>`、`Dictionary<TKey, TValue>`、`List<T>` 文档。
