---
domain: Unity
type: concept
status: done
tags: [Unity, 游戏引擎]
---

# 游戏测试与构建/Testing and Building Games

## 让测试故意失败一次，再修回来/Make a Test Fail and Pass

先在纸上算一遍。有两点，花一点，应该剩一点。下方 `TestCase(2, 1, 1)` 从左到右依次是起始点数、花费、期望剩余。按步骤把测试放到练习工程的测试程序集。

先让两例都通过。把第一条最后的 1 临时改成 2，单独再跑一次。先圈出 Expected，再看 But was。你改动的是预期，实际扣减仍得到 1。看完恢复为 1 再跑。

> [!tip]- 结果没对上时，先看这里
> 若 Test Runner 没显示测试名，先看 Console，再确认选择了正确的测试模式和测试程序集。示例只能证明这两笔减法，真正要保证业务方法正确，就要让断言读取那个方法产生的结果。

能播放一次只说明一条路径成功。交付前要知道边界是否正确、组件是否接通、重开是否恢复、脱离编辑器能否启动。把每种证据分开保存，可以避免用其中一种替代其他检查。

## 从业务规则到断言/From Rules to Assertions

把一句需求写成初始条件、一次操作、可观察结果。相同输入只改一个变量，尤其是 0、1、刚好用完和多出一点。规则测试可直接调用 C# 对象，场景测试还要观察按钮、坐标转换、渲染组件和协程。鼠标实际命中、声音及屏幕布局要另做人工检查。

Unity 2021.3 打开 Window → Package Manager，确认 Test Framework。打开 Window → General → Test Runner，在 PlayMode 下创建测试程序集目录或使用现有目录。选中测试 .asmdef，在 Inspector 引用被测运行时程序集。若已由 Test Assemblies 提供测试运行器，避免再手动重复引用同一程序集。

在测试目录创建 PointTests.cs 并保存。选 PlayMode → Run All。下面例子应通过，把预期值从 1 改为 2 再运行，先读 Expected 和 But was，再还原。

```csharp
using NUnit.Framework;

public class PointTests
{
    [TestCase(2, 1, 1)]
    [TestCase(1, 1, 0)]
    public void Spending(int start, int cost, int expected)
    {
        int left = start - cost;
        Assert.AreEqual(expected, left);
    }
}
```

Test 标记独立测试，TestCase 给同一方法传多组输入。Assert.IsTrue 和 IsFalse 检查布尔结果，Assert.Throws 检查预期异常。UnityTest 可返回 IEnumerator，通过 yield return null 等待帧。加载场景后要等初始化，再查找控制器。给等待加超时，否则状态机卡住时测试也会永远等。用 ExecuteEvents.Execute 发送 pointerClickHandler 能验证控件与处理方法的连接，仍须另查真实鼠标位置和命中顺序。

## 运行、记录与复测/Run Record and Retest

批处理常用 -batchmode、-projectPath、-runTests、-testPlatform PlayMode、-testResults 和 -logFile。路径含空格时给路径加引号。测试由运行器结束，避免提前传入 -quit。先读 XML 的 result、passed、failed，再找失败用例的 message 和 stack-trace。若没有 XML，先查编译错误和导入错误。批处理没有常规 Game 视图，可以让 Camera.Render 把画面写到 RenderTexture，读像素保存，并在 finally 还原相机和释放临时对象。离屏渲染要注明分辨率和画布模式。

## 构建和启动检查/Build and Smoke Test

File → Build Settings → Add Open Scenes，勾选需要打包的场景，把启动场景拖到列表第一位。对应的 EditorBuildSettings.scenes 是构建列表。选 PC, Mac & Linux Standalone → Windows → x86_64 → Build，选择单独输出目录。保留 exe、同名的 _Data 文件夹、UnityPlayer.dll 和对应运行库。仅复制 exe 无法启动完整游戏。

关闭编辑器依赖后启动成品，确认第一帧、输入、换轮和重新开始。构建通过说明生成成功。启动日志可发现缺资源和初始化异常，不能代替玩家实际点击验证。保留版本、步骤、结果、局限与修改后复测记录。
