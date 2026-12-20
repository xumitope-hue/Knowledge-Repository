---
domain: Unity
type: concept
status: done
tags: [Unity, 游戏引擎]
---

# 精灵渲染器/Sprite Renderer

在 2D 游戏里，空的游戏对象（GameObject）就像一个隐形人——哪怕你把它摆在摄像机正前方，画面里也什么都看不到。想让一张 2D 图片（角色、道具、树木、背景图）真正画在屏幕上，就必须给对象装上**精灵渲染器（Sprite Renderer）**组件。

你可以把精灵渲染器（Sprite Renderer）想象成一块“画框”：画框里装哪张画由**精灵（Sprite）**字段决定，画框要不要染个颜色、要不要左右镜像翻转、谁挡在谁前面，也都在这个组件里一键调好。

**何时需要它**：在 2D 场景中显示任何普通 2D 图片（非 UI 界面图片）时，都使用精灵渲染器（Sprite Renderer）。

**适用版本与前置条件**：本文基于 Unity 2021.3。使用 2D 模板创建项目时已内置精灵功能（如需高级精灵切片编辑器，可在包管理器 Package Manager 中确认已安装 `2D Sprite` 包）。在把自己的 `.png`/`.jpg` 图片拖给精灵渲染器之前，必须先把图片的导入类型设为精灵（Sprite）。

## 准备图片并显示到场景/Preparing a Sprite and Displaying It

### 第一步：确认图片导入类型为精灵/Step 1: Set Texture Type to Sprite

如果你是从电脑拖入的一张外部 `.png` 或 `.jpg` 图片：
1. 在项目窗口（Project）中点击这张图片文件。
2. 查看右侧检查器（Inspector）最上方的**纹理类型（Texture Type）**下拉框。
3. 确保它被设为 **`Sprite (2D and UI)`**（2D 模板项目通常默认如此；若是从 3D 模板建的项目，默认是 `Default`，必须手动改过来）。
4. 点击检查器右下角的 **Apply（应用）** 按钮保存设置。此时图片图标左侧会出现一个小三角，展开可以看到里面的精灵（Sprite）子资源。

### 第二步：挂载精灵渲染器/Step 2: Attach Sprite Renderer

1. 点击顶部菜单游戏对象 → 创建空对象（GameObject → Create Empty），改名为 `HeroSprite`。
   - （快捷方式：也可以直接选游戏对象 → 2D 对象 → 精灵 → 方形 `GameObject → 2D Object → Sprites → Square`，Unity 会一步建好带精灵渲染器的对象。）
2. 选中 `HeroSprite`，在检查器（Inspector）点击添加组件（Add Component），搜索并添加精灵渲染器（Sprite Renderer）。
3. 把项目窗口（Project）里的精灵图片拖入检查器的 **Sprite** 槽位（或点槽位右侧小圆圈选内置图形）。

**预期结果**：场景视图（Scene）和游戏视图（Game）中立刻出现该图片。

## 常用属性速查/Common Sprite Renderer Properties

| 属性 | 用途 |
| --- | --- |
| 精灵（Sprite） | 指定要显示的 2D 图片资源。 |
| 颜色（Color） | 给图片叠加染色（默认纯白表示保持原色）；最下方的 `A`（Alpha）通道控制透明度，`255` 为完全不透明，`0` 为完全透明。 |
| 沿轴翻转（Flip X / Flip Y） | 勾选 `X` 即可水平左右镜像翻转图片（例如角色朝左走时不用重画一张图），勾选 `Y` 垂直上下翻转。**不会**改变碰撞体或子对象坐标系。 |
| 渲染层（Sorting Layer）与层内顺序（Order in Layer） | 控制多个 2D 图片重叠时谁盖住谁。 |

> **提示**：要移动图片位置、旋转角度或放大缩小尺寸，请调整同一对象上的 [[Unity/04 变换组件 - Transform|变换组件（Transform）]]，而不是在精灵渲染器里找位置字段。

### 代码中修改精灵颜色与翻转/Modifying Sprite Renderer via Script

```csharp
using UnityEngine;

public class SimpleFacing : MonoBehaviour
{
    private SpriteRenderer spriteRenderer;

    private void Awake()
    {
        spriteRenderer = GetComponent<SpriteRenderer>();
    }

    private void Start()
    {
        // 让角色图片水平翻转并染成浅红色
        spriteRenderer.flipX = true;
        spriteRenderer.color = new Color(1f, 0.7f, 0.7f, 1f);
    }
}
```

## 核对绘制顺序/Checking Draw Order

当场景里出现背景、地板、角色、特效等多个精灵互相重叠时，如果角色被地板盖住了，可以在检查器（Inspector）里分别核对它们的渲染层（Sorting Layer）和层内顺序（Order in Layer）。完整的排序规则与配置步骤，见 [[Unity/12 二维绘制顺序 - Sorting in 2D|二维绘制顺序（Sorting in 2D）]]。

## 新手常见误区/Common Pitfalls

- **图片怎么拖都拖不进 `Sprite` 槽位**：十有八九是因为该图片的纹理类型（Texture Type）还是 `Default` 而不是 `Sprite (2D and UI)`。在项目窗口选中图片，改完类型记得点 **Apply**。
- **场景视图看得到图片，游戏视图（Game）里却是空的**：常见原因有三个——① 对象的 Z 坐标跑到了摄像机后面（默认 2D 主摄像机在 `Z = -10`，精灵应放在 `Z = 0`）；② 精灵位置超出了摄像机的视野框；③ `Color` 的透明度 `A` 被不小心拖成了 `0`。
- **为了左右转身去改 `Transform.localScale.x = -1` 导致子对象或 UI 跟着镜像**：如果只需要反转画面外观，优先勾选精灵渲染器的 `Flip X`（代码里改 `spriteRenderer.flipX`），干净且不影响物理与子物体方向。

资料依据为 Unity 2021.3 的 Sprite Renderer 与 Texture Importer 手册。
