# 游戏对象与组件/GameObjects and Components

## 让对象还在，先拿掉它的外观/Hide the Sprite on an Active Object

在练习场景中新建一个显示方块的对象，2D 工程可用 `GameObject > 2D Object > Sprites > Square`。选中它，只去掉 `Sprite Renderer` 标题左侧的勾。

方块消失了。现在读 `Hierarchy` 里的名字和右边的 `Transform`，它们还在。再勾上，外观恢复。刚才找到的是负责画图的那个组件。

> [!tip]- 结果没对上时，先看这里
> 如果物体名也变灰，看看是不是点了 Inspector 顶部物体名字旁的勾。先恢复它，再单独关渲染器。以后排查脚本找不到组件时，也先确认组件和脚本分别挂在哪个对象。

游戏对象（GameObject）组织场景中的内容。组件（Component）为对象提供数据和行为。每个对象都有变换组件（Transform），用于记录位置、旋转和缩放。给对象添加精灵渲染器（Sprite Renderer）并指定精灵（Sprite），即可让它显示 2D 图片。

## 添加组件/Add Component

用游戏对象 → 创建空对象（GameObject → Create Empty）创建一个对象。选中后，从检查器（Inspector）点添加组件（Add Component），搜索并添加精灵渲染器（Sprite Renderer）。组件列表会新增一项，同一个对象也可以挂载脚本组件（Script Component）。

## 在脚本中查找和添加组件/GetComponent and AddComponent

取同一游戏对象上的组件时，可在脚本中调用组件查询（GetComponent），例如 `SpriteRenderer renderer = GetComponent<SpriteRenderer>();`。找不到该类型的组件时，由返回的空引用（null）判断。只需在拥有组件时继续处理，可以使用尝试取组件（TryGetComponent）。

代码中要给某个对象增加组件，用该对象调用添加组件方法（GameObject.AddComponent）。例如 `gameObject.AddComponent<SpriteRenderer>();` 会给脚本所在的对象添加精灵渲染器（Sprite Renderer）。需要配置字段和值时，应在创建后完成必要设置。

## 自动添加所需组件/RequireComponent

在脚本类型上声明所需组件特性（RequireComponent），如 `[RequireComponent(typeof(SpriteRenderer))]`。向游戏对象（GameObject）添加该脚本时，Unity 补齐同一对象上的依赖，然后可以用组件查询（GetComponent）取得它。

已经挂着脚本的对象需要核对实际组件。后来给脚本增加特性时，引擎会在新的添加组件操作中检查依赖。材质、排序和字段仍在检查器（Inspector）按需求设置。

## 组件位置与脚本行为/Transforms and Script Behavior

层级关系与局部位置见 [[Codex output/Unity/04 变换组件 - Transform|变换组件（Transform）]]。脚本何时收到事件见 [[Codex output/Unity/06 脚本生命周期 - MonoBehaviour Lifecycle|脚本生命周期（MonoBehaviour Lifecycle）]]。

资料依据为 Unity 2021.3 的 GameObjects、Using Components 、Component 与 RequireComponent 脚本 API。
