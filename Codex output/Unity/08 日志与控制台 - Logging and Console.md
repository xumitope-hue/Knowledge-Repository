# 日志与控制台/Logging and Console

## 明明按了两次，为什么只有一条日志/Find Repeated Messages

用 [[Codex output/Unity/06 脚本生命周期 - MonoBehaviour Lifecycle#最小验证示例/Lifecycle Verification Example|生命周期示例]]，在 Console 先关掉 Collapse，清空搜索框。运行后把同一个组件关掉再打开，重复一次。

找到反复出现的 OnEnable。启用 Collapse 看显示如何合并以及条目旁的次数，再关掉查看发生顺序。双击一行属于自己脚本的记录，核对打开的文件和行号。

> [!tip]- 结果没对上时，先看这里
> 如果日志一条都没有，先确认上方普通消息图标已启用。看第一条红色编译错误。有错误时先改它再试，避免把编译未完成当成回调没有发生。

调试日志（Debug Log）记录程序运行中发生的事。控制台（Console）可用来查验回调是否被触发、读取值是否符合预期，以及错误发生在哪个脚本。

## 输出日志/Debug.Log

调用输出日志（Debug.Log）可在控制台（Console）查看值。把 `Debug.Log("Ready", this);` 写进已挂载脚本的 [[Codex output/Unity/06 脚本生命周期 - MonoBehaviour Lifecycle#首次启动回调/Start|首次启动回调（Start）]]。进入运行模式（Play Mode）后，检查是否出现 `Ready`。第二个参数把当前组件传作日志上下文（Context）。同类脚本有多个实例时，点击日志可在层级窗口（Hierarchy）找到发出日志的对象。

## 日志级别/Log Levels

| 用途 | 方法 |
| --- | --- |
| 记录常规状态与值 | 普通日志（Debug.Log） |
| 记录需要注意的异常状态 | 警告（Debug.LogWarning） |
| 标明必须排查的运行错误 | 错误（Debug.LogError） |

看控制台（Console）时可以按日志级别筛选，从对应的调用上下文（Context）区分不同实例产生的消息。

资料依据为 Unity 2021.3 的 Console 与 Debug 脚本 API。

## 在一行代码前停下来/Breakpoints in VS Code

你看见了数字 2，却不知道它是点了一次加了两遍，还是原来就有 1。日志能留下做完的结果。想看这一句开始以前手里的旧数，可以放一个断点（Breakpoint）。它告诉调试器，执行到指定语句时暂停，等你看完再走。

### 先把编辑器连到同一个项目/Attach to the Unity Editor

这里使用 Windows、Unity 2021.3、VS Code 和 Microsoft 的 Unity 扩展。先让 [[Codex output/Unity/06 脚本生命周期 - MonoBehaviour Lifecycle#最小验证示例/Lifecycle Verification Example|LifecycleProbe 例子]] 在 Play 中产生过日志，再停止。这样可以先排除脚本根本没运行的情况。

1. 在 VS Code 按 Ctrl+Shift+X，确认 Unity（Microsoft）、C# Dev Kit 和 C# 扩展已启用。Unity 的 `Window → Package Manager → In Project` 中确认 Visual Studio Editor 包为 2.0.20 或更高版本。核对名称，容易和 Visual Studio Code Editor 包混淆。
2. 在 Unity 的 `Edit → Preferences → External Tools` 确认 External Script Editor 指向 Visual Studio Code。若项目文件没被识别，可在该面板用 Regenerate project files。双击脚本，确认 VS Code 打开的是当前项目和同一份文件。
3. 单击 `Debug.Log("Start");` 左边行号旁的空白，出现红点。按 Ctrl+Shift+P，输入 `Attach Unity Debugger`，在列表里选当前工程的 Unity Editor。若编辑器提示切换调试模式，读清提示，等重新加载完成后确认仍连接。
4. 回到 Unity 按 Play。预期先经过 Awake、OnEnable，到 Start 这条日志**执行前**暂停。此时看 VS Code 的 Run and Debug，黄色箭头指出下一条要做的事，Call Stack 列出这次调用经过的位置，Variables 让你读当前数据。Unity 窗口这时可能暂时无法操作。

### 让程序再走一句/Step Over and Continue

按 F10 单步越过（Step Over），让当前语句执行。按 F5 继续（Continue），回到 Unity 查看新日志。想检查一个变化中的数，再用 [[Codex output/Unity/27 画布与按钮 - Canvas and Buttons#点击回调与输入隔离/Button Callbacks and Pointer Blocking|CountButton]]，断点放在 `count++;`。第一次按按钮停下时看 `count` 应为 0，F10 后应为 1。再按 F5，第二次点击前的旧值应该是 1。确认后点掉红点，结束调试连接，再停止 Play。

如果红点空心，先检查有没有附加到正确的编辑器、文件路径是否一致、是否已编译。同一实例的 Start 已经跑过时，在 Start 里补断点不会把时间倒回去，停止后再 Play。如果在循环里设断点，每次停下先看循环变量，按需要取消断点再继续。

资料依据为 Visual Studio Code 的 Unity 开发及调试说明、Microsoft Unity 扩展的本地使用说明和 Unity 2021.3 的脚本调试设置。
