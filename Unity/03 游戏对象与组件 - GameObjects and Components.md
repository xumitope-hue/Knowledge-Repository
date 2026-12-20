---
domain: Unity
type: concept
status: done
tags: [Unity, 游戏引擎]
---

# 游戏对象与组件/GameObjects and Components

如果把场景里的每一个角色、道具或障碍物想象成一台电脑主机，**游戏对象（GameObject）**就是空机箱，它本身什么都不会做，只负责占一个位置、起一个名字；而**组件（Component）**就是插进机箱里的显卡、声卡、硬盘——插上“显示图片”的组件，它就能在屏幕上显示出来；插上“脚本”组件，它就能听懂按键并移动。

Unity 采用“游戏对象 + 组件”的拼装方式，而不是为每一种物体写死一整套庞大代码。这样你只需要自由组合不同组件，就能拼出玩家、敌人、按钮、地板等千变万化的元素。

**何时需要它**：在场景中创建任何可见或不可见的功能物体（包括空控制器、角色、灯光、特效）时，都需要先有游戏对象（GameObject），再为它挂载对应组件（Component）。

**适用版本与前置条件**：本文基于 Unity 2021.3。所有游戏对象（GameObject）在创建时都会自动带有一个不可移除的变换组件（Transform），用来记录位置、旋转和缩放；在 2D 项目中，给它添加精灵渲染器（Sprite Renderer）并指定一张图片，就能在画面里显示出来。

## 添加组件/Add Component

最直观的方式是在编辑器界面中手动拼装一个对象：

1. 点击顶部菜单游戏对象 → 创建空对象（GameObject → Create Empty），层级窗口（Hierarchy）里会出现一个名为 `GameObject` 的新对象。
2. 选中它，按 `F2`（或在检查器顶部输入框）将其改名为 `Hero`。此时检查器（Inspector）里只有一个变换组件（Transform）。
3. 点击检查器（Inspector）底部的添加组件（Add Component）按钮，在搜索框输入 `Sprite Renderer` 并回车添加精灵渲染器（Sprite Renderer）。
4. 展开新出现的精灵渲染器（Sprite Renderer），点击精灵（Sprite）字段右侧的小圆圈，选择任意内置圆形或方形图标（例如 `Knob` 或 `UISprite`）。

**预期结果**：检查器（Inspector）的组件列表多出了精灵渲染器（Sprite Renderer），同时场景视图（Scene）和游戏视图（Game）里会出现对应的 2D 图像。你也可以用同样的方法，在同一个对象上继续挂载自己写的 C# 脚本组件（Script Component）。

## 在脚本中查找和添加组件/GetComponent and AddComponent

写脚本时，经常需要用代码控制同一个游戏对象（GameObject）上的其他组件（例如让脚本去改精灵渲染器的颜色）。这时需要用到组件查询与动态添加 API：

### 查找组件/Finding Components (GetComponent & TryGetComponent)

- **调用对象**：任意组件实例（脚本内直接写 `GetComponent<T>()` 表示在当前脚本所在的游戏对象上查找）或某个 `GameObject` 变量（如 `targetObj.GetComponent<T>()`）。
- **类型参数**：`<T>` 为要查找的组件类型（如 `SpriteRenderer`）。
- **返回值**：找到时返回该组件引用；找不到时返回 `null`（空引用）。
- **边界**：如果对象上挂了多个同类型组件，`GetComponent<T>()` 只返回检查器中排在最上面的第一个。使用前务必确认返回值不为 `null`，否则会触发空引用异常（NullReferenceException）。

更安全的写法是使用 `TryGetComponent<T>(out T component)`：
- **参数**：`out` 输出参数，用于接收找到的组件。
- **返回值**：`bool`（找到返回 `true`，找不到返回 `false`）。

```csharp
using UnityEngine;

public class ColorChanger : MonoBehaviour
{
    private void Start()
    {
        // 方式 A：直接获取，需要自己判空
        SpriteRenderer sr = GetComponent<SpriteRenderer>();
        if (sr != null)
        {
            sr.color = Color.cyan;
        }

        // 方式 B：推荐，判断与获取一步完成
        if (TryGetComponent<SpriteRenderer>(out SpriteRenderer renderer))
        {
            renderer.color = Color.cyan;
        }
    }
}
```

### 运行时动态添加组件/Adding Components at Runtime (AddComponent)

- **调用对象**：目标 `GameObject` 实例（在脚本中用小写 `gameObject` 代表当前脚本所挂载的那个游戏对象）。
- **类型参数**：`<T>` 为要添加的组件类型。
- **返回值**：刚创建并挂载好的新组件实例引用。
- **边界**：每次调用都会新增一个组件实例，不会自动去重；刚添加的组件字段均为默认值（例如新加的 `SpriteRenderer` 的 `sprite` 为空），需要你在代码里继续赋值。

```csharp
SpriteRenderer newRenderer = gameObject.AddComponent<SpriteRenderer>();
newRenderer.color = Color.yellow;
```

## 自动添加所需组件/RequireComponent

如果你的脚本**必须**依赖某个组件才能正常工作（比如没有 `SpriteRenderer` 就会报错），可以在类定义上方加上所需组件特性（RequireComponent）：

```csharp
using UnityEngine;

[RequireComponent(typeof(SpriteRenderer))]
public class AutoSpriteBanner : MonoBehaviour
{
    private void Start()
    {
        SpriteRenderer sr = GetComponent<SpriteRenderer>();
        sr.color = Color.green;
    }
}
```

- **效果**：当你把 `AutoSpriteBanner` 挂载到一个没有 `SpriteRenderer` 的空对象上时，Unity 会**自动补上**一个 `SpriteRenderer`；而且只要 `AutoSpriteBanner` 还挂在对象上，编辑器会阻止你误删它所依赖的 `SpriteRenderer`。
- **边界**：如果某对象之前**已经**挂好了脚本，你后来才去代码里补写 `[RequireComponent(...)]`，Unity **不会**自动给已有对象补齐组件，需要你手动检查或在新的挂载操作中生效。添加出的组件仍保持默认属性，图片、排序和材质还需在检查器（Inspector）按需配置。

## 组件位置与脚本行为/Transforms and Script Behavior

- 想控制对象的坐标、父子层级与缩放，见 [[Unity/04 变换组件 - Transform|变换组件（Transform）]]。
- 想了解脚本组件挂到对象后何时自动执行代码，见 [[Unity/06 脚本生命周期 - MonoBehaviour Lifecycle|脚本生命周期（MonoBehaviour Lifecycle）]]。

## 新手常见误区/Common Pitfalls

- **把游戏对象（GameObject）当成组件（Component）来操作**：`GameObject` 只是容器，图片、颜色、碰撞体都在各自的组件里。改颜色不能写 `gameObject.color`，必须先取到 `SpriteRenderer` 组件再改它的 `color`。
- **脚本文件名和类名不一致，导致无法挂载**：在 Unity 中，挂载到游戏对象的脚本类名必须与 `.cs` 文件名**完全一致**（包括大小写）。例如类名是 `ColorChanger`，文件名必须是 `ColorChanger.cs`，否则点击添加组件（Add Component）时会提示找不到脚本类。
- **调用 `GetComponent<T>()` 不判空**：如果对象上忘记挂对应组件，`GetComponent<T>()` 会返回 `null`，紧接着访问属性就会在控制台（Console）报红（`NullReferenceException`）。养成用 `TryGetComponent` 或 `if (comp != null)` 的习惯。
- **以为加上 `[RequireComponent]` 会自动修补旧对象**：该特性只在“把脚本添加到游戏对象”的那一刻触发自动补齐；已经挂好脚本的旧对象需要自行在检查器核对。

资料依据为 Unity 2021.3 的 GameObjects、Using Components、Component 与 RequireComponent 脚本 API。
