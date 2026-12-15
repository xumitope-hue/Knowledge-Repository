# 夜班仓库学习清单/Night Shift Learning Checklist

今天先带青色小人走一格。你的第一份实验记录只有三个数字。人还没动时有几点行动力？选好目的地时呢？按下“移动”、人站稳后呢？

## 第一次坐下来，只做这一次移动/Your First Move

1. 从 Unity Hub 打开 [NS_DEMO-AGENTS](<D:/projects/game mods/probably mods/M1-CrimeExpansion-Workbench/lab/NightScenes/NS_DEMO-AGENTS>)。在底部 `Project` 依次打开 `Assets → Scenes`，双击 **NightShift**。点正上方的三角形 `Play`。如果面板和名字都很陌生，先到 [[Codex output/Unity/01 编辑器界面 - Editor Interface#编辑器面板/Editor Windows|编辑器面板]] 找这两个位置。
2. 看右栏绿色的 **行动力 AP**，把分子抄到第一格。忽略红色的生命值。你今天只记绿色那一项。
3. 左键点青色人物。等脚边出现青色地格，向画面**右上**挪一小格，让顶栏显示 `X 03　Y 02`。左键点这个格子。先把手从鼠标上拿开，看一眼 AP，把它抄到第二格。
4. 读右侧“执行此行动将消耗 …”这行，再点下面黄色的 **移动**。等人物停住，抄第三个数。这一步做完就可以停止 Play。

| 刚进场 | 选好格，还没按移动 | 人已经站稳 |
| --- | --- | --- |
| ＿＿ | ＿＿ | ＿＿ |

> [!example]- 有了三个数字再展开
> 我按每格花 1 点来算，得到 **2 → 2 → 1**。中间那个 2 最值得留心。你已经看到“将消耗 1 AP”，手里的两点却都还在。再开一局，这次选好格子后点“放弃”，试试看你能不能用第二个 2 解释结果。

> [!question]- 我点了，和这里写的不一样
> **没有青色范围**　确认在 Game 视图，按一次 F 放大，再点角色脚下。  
> **显示将消耗 2 AP**　看顶栏是否选成了 (3,3)。点“放弃”就能重新选地格。  
> **光标挪走，坐标没有跟着走**　有菜单时，显示的是已选目标。放弃该目标就可查看其他坐标。  
> **看见“确认结束”**　先按“取消”，再选一次玩家。这个确认是在交出整个回合。

## 接下来按兴趣选一小段/Pick a Question

每一行都能单独停下来。想亲手做一遍，先走前两行。想查一行具体代码，直接从下面跳过去。点进长课后，在 Obsidian 的阅读视图可以把暂时用不上的大标题折起来。

- [ ] **我想动手改场景。** [[Codex output/Crime Expansion 实战/01 创建一张棋盘地图 - Create a Board Map#先给同一个格子加一堵墙/One Wall Experiment|在副本中只添一堵墙]]。完成标志是能让 (3,2) 消失，再把它恢复。
- [ ] **我想知道绕路为什么有时不多花点。** [[Codex output/Crime Expansion 实战/01 创建一张棋盘地图 - Create a Board Map#两次点同一块地/Trace Two Routes|对比两个终点]]。画出 (3,3) 的两种走法，算出 (4,2) 绕行要几步。
- [ ] **我第一次读 C#。** [[Codex output/Crime Expansion 实战/01 创建一张棋盘地图 - Create a Board Map#4. 棋盘给谁读/MapData|只看地图如何回答一个问题]]。能指出哪行给名单留位置，哪行才真的建立名单，先到此为止。
- [ ] **我想看路线怎么算。** [[Codex output/Crime Expansion 实战/01 创建一张棋盘地图 - Create a Board Map#从玩家所在格向外搜索/Search|把三格放进队伍]]。合上笔记，沿前一格找到起点。若卡住，先做 [[Codex output/CSharp/14 队列 - Queue#入队、出队和查看队首/Enqueue, Dequeue, and Peek|两张纸的队列练习]]。
- [ ] **我想分清选中、确认、移动。** [[Codex output/Crime Expansion 实战/01 创建一张棋盘地图 - Create a Board Map#同一次左键在不同阶段有不同含义/Click|从第二次左键读起]]，再看 [[Codex output/Crime Expansion 实战/01 创建一张棋盘地图 - Create a Board Map#提交动作并只扣一次/Commit|哪一行扣点]]。拿开头的三格记录找证据。
- [ ] **我想看保安什么时候扣血。** [[Codex output/Crime Expansion 实战/01 创建一张棋盘地图 - Create a Board Map#9. 手算同一条巡逻路线/Trace the Same Patrol|把玩家挪一格做对比]]。区分“走到旁边”和“还够下一次行动”。
- [ ] **我想亲手改一行，看测试能不能发现。** [[Codex output/Crime Expansion 实战/02 从拖拽路线到回合移动 - Drag a Route and Take a Turn#多写一个等号会怎样/Break and Restore One Rule|只用一次刚好花完的移动]]。记下失败点，改回去再看绿色。
- [ ] **我想把代码和画面对上。** [[Codex output/Crime Expansion 实战/02 从拖拽路线到回合移动 - Drag a Route and Take a Turn#两次都选同一个目标/Two Attempts|用同一个终点先放弃再确认]]。沿 [[Codex output/Crime Expansion 实战/02 从拖拽路线到回合移动 - Drag a Route and Take a Turn#7. 把一条移动请求追到格心/Trace Movement to the Cell Center|一次真实输入]] 找到所有交接的位置。
- [ ] **我想自己搭这张地图和右栏。** [[Codex output/Crime Expansion 实战/02 从拖拽路线到回合移动 - Drag a Route and Take a Turn#2. 搭好成品结构/Prepare the Components|先找到组件和引用]]，再读 [[Codex output/Crime Expansion 实战/02 从拖拽路线到回合移动 - Drag a Route and Take a Turn#8. 为什么把批量搭建留在编辑器/Build Once in the Editor|从手摆到生成工具]]。先在独立练习副本操作。
- [ ] **我想完整玩一遍。** [[Codex output/Crime Expansion 实战/02 从拖拽路线到回合移动 - Drag a Route and Take a Turn#12. 实测路线和边界/Verified Walkthrough and Boundaries|第 12 轮开箱，第 13 轮继续走]]。先按原路线复现，再试自己的路线。
- [ ] **我想知道改完怎样证明没弄坏别的地方。** [[Codex output/Crime Expansion 实战/02 从拖拽路线到回合移动 - Drag a Route and Take a Turn#13. 把验收交给可复现的测试/Run the Regression Tests|先读一个测试]]，再到 [[Codex output/Crime Expansion 实战/02 从拖拽路线到回合移动 - Drag a Route and Take a Turn#14. 构建和学习复盘/Build and Reflect|构建和复盘]]。分清你亲自看到的结果和已有验收记录。

## 把一次操作放回整局/From One Move to a Full Run

```mermaid
flowchart TD
    Load["Play → Restart → Load"] --> Valid{"地图与巡逻配置有效？"}
    Valid -->|否| Log["读 Console 首条相关错误，修正后重试"]
    Log --> Load
    Valid -->|是| Begin["BeginRound · 发放点数"]
    Begin --> Pick["Choose · 等待选人"]
    Pick -->|点玩家| Aim["Selected · 等待选目标"]
    Aim -->|右键| Pick
    Aim -->|无对应动作| Aim
    Aim -->|有动作| Menu["Menu · 只显示费用"]
    Menu -->|放弃| Aim
    Menu -->|仍不允许| Menu
    Menu -->|确认且复核通过| Spend["Commit 扣点 → Advance 推进或完成开箱"]
    Spend --> Aim
    Pick --> Ask["请求结束"]
    Aim --> Ask
    Ask -->|取消，轮数不变| Pick
    Ask -->|确认| Guards["Patrol → StepGuard 逐次处理"]
    Guards -->|存活且全员结束| Begin
    Guards -->|生命归零| Retry["Defeat → 重新开始"]
    Retry --> Load
```

沿开头那一步读图，手指停在 Menu 时抬头看第二个数字。按“移动”以后才跨过 Commit。想再走一格就留在 Selected，想让保安行动才去请求结束。取消确认会回到 Choose，不经过发点的 BeginRound。完整的取消路径看 [[Codex output/Crime Expansion 实战/02 从拖拽路线到回合移动 - Drag a Route and Take a Turn#1. 先走一遍输入/Follow One Click|玩家状态图]]。

## 留给下一次打开笔记的自己/Leave a Note for Next Time

- 我在学的名字（中文和 English）＿＿
- 我把它解释给朋友听，会说＿＿
- 我在哪个场景、面板或文件看到它＿＿
- 我只改了＿＿，预计＿＿，实际＿＿，第一次不一样的地方在＿＿
- 关掉笔记重做，哪一步还需要提示＿＿
- 本次由自己选择　□ 刚认识　□ 跟做过　□ 能独立复现和解释

找语法去 [[Codex output/CSharp/00 知识目录 - CSharp Topic Index#今天只验证一个想法/Choose One Experiment|C# 知识目录]]，找面板去 [[Codex output/Unity/00 知识目录 - Unity Topic Index#按眼前的问题找路/Start with a Symptom|Unity 知识目录]]。两篇长课分别是 [[Codex output/Crime Expansion 实战/01 创建一张棋盘地图 - Create a Board Map|地图和规则]]、[[Codex output/Crime Expansion 实战/02 从拖拽路线到回合移动 - Drag a Route and Take a Turn|运行时和交付]]。课程里标明的验收记录来自已完成的项目检查，你自己的实验请单独记在上面。
