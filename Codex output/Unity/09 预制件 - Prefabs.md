# 预制件/Prefabs

## 给同一份模板做两个实例/Make Two Instances

在练习场景放一个可见方块，改名 `Block`。把它从 Hierarchy 拖进 Project 的练习目录。再把生成的蓝色资源从 Project 拖回场景，移到右边，便于分辨。

只选右边的实例，把 Sprite Renderer 的 Color 换成蓝色。左边仍保持原样。在实例的 `Overrides` 里找这一项，确认它属于哪个组件。

> [!tip]- 结果没对上时，先看这里
> 若两边都变蓝，先核对你是否在 Prefab Mode 修改了模板。想撤销练习，只对右边那个实例的颜色属性执行 Revert。其他覆盖先留着。

## 预制件与实例/Prefabs and Instances

预制件（Prefab）是项目资源，可以保存对象的组件、属性和子对象。场景中基于该模板创建的对象叫预制件实例（Prefab Instance）。

在层级窗口（Hierarchy）准备一个游戏对象（GameObject），再把它拖到项目窗口（Project）的文件夹中，即可创建预制件资源。把这个资源拖回层级窗口（Hierarchy），会得到另一个场景实例。这样可以区分项目里可复用的模板和场景里正在使用的对象。改项目中的预制件资源（Prefab Asset）可以更新场景里依赖此模板的实例。实例自身对组件或属性做的改动可以作为实例覆盖（Instance Override）保存。

## 模板修改与运行时生成/Template Changes and Runtime Creation

想把一组对象和组件在多个场景重复使用时，在项目窗口（Project）维护预制件资源（Prefab Asset）。临时针对某个实例的改动在该实例的覆盖项（Overrides）中查看。代码需要生成对象时，见 [[Codex output/Unity/10 实例化与销毁 - Instantiation and Destruction|实例化与销毁（Instantiation and Destruction）]]。

资料依据为 Unity 2021.3 的预制件和实例覆盖手册。
