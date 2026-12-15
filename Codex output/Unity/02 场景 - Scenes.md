# 场景/Scenes

## 我保存下来的到底是哪一份/Check Which Scene You Saved

在一个新建的练习场景中放一个名叫 `One` 的空物体。按 Ctrl+S，取名 `RoomA`。再通过 `File > Save As` 另存一份 `RoomB`。先看 `Hierarchy` 顶部，确认当前场景名。

只在 RoomB 里把 One 改名成 `Two` 并保存。去 `Project` 依次双击 RoomA 和 RoomB。前者仍有 One，后者出现 Two。

> [!tip]- 结果没对上时，先看这里
> 若两边都只看到 Two，先看自己改的是场景中的物体名还是共享资源。另存场景会保留对同一资源的引用。改共享资源要另外留一份。

场景（Scene）是 Unity 保存一组游戏内容的单位。它记录游戏对象（GameObject）的层级、组件（Component）和配置，也可以引用项目里的资源（Asset）。主菜单（Main Menu）、关卡（Level）和结算画面（Results Screen）可以各用一个场景。

## 新建并保存场景/Create and Save a Scene

1. 用文件 → 新建场景（File → New Scene）打开场景模板列表。选适合项目的模板，再点创建（Create）。
2. 用文件 → 另存为（File → Save As）指定位置与文件名。之后可用文件 → 保存（File → Save）更新保存。
3. 在项目窗口（Project）中确认出现 `.unity` 场景文件。双击重新打开时，应能看到已经保存的布置。

场景模板（Scene Template）提供新场景的初始布置，可从项目里反复用它创建场景。在 Windows 上也可以用保存快捷键（Ctrl+S）保存当前场景。

## 场景文件与运行/Scene Assets and Play

保存后的场景是项目窗口（Project）中的场景资源（Scene Asset）。双击打开，层级窗口（Hierarchy）会列出它的对象。想测试摄像机画面时，再进入 [[Codex output/Unity/05 运行模式 - Play Mode|运行模式（Play Mode）]]。
