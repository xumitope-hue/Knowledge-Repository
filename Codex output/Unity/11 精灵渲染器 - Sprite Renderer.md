# 精灵渲染器/Sprite Renderer

## 物体存在，为什么看不到图/Check Sprite Visibility

选一个可见方块。点 Sprite Renderer 的 Color，把颜色选择器里标作 A 的透明度降到 0。保持选中状态，观察 Scene 和 Inspector。

图像透明时，物体、位置和 Sprite 引用仍在。恢复原来的 A，再只关 Renderer 的勾。两种操作都能让方块看不见，右侧留下的证据不同。

> [!tip]- 结果没对上时，先看这里
> 遇到看不见的物体，先看对象与组件是否启用，再看 Sprite 是否为 None、颜色是否透明。若 Scene 能看见而 Game 看不见，下一步核对相机范围和 Culling Mask。

精灵渲染器（Sprite Renderer）把指定的精灵（Sprite）画在场景中。精灵字段（Sprite）指定图片。渲染层（Sorting Layer）和层内顺序（Order in Layer）用于控制 2D 绘制顺序。已有游戏对象（GameObject）时，可以点击添加组件（Add Component），选择精灵渲染器（Sprite Renderer）并拖入一张精灵资源，确认场景视图（Scene）显示该图像。只需要反转精灵图像时，可用沿轴翻转（Flip X / Flip Y）。要移动对象或调整它在场景中的大小，用变换组件（Transform）设置位置和缩放。

## 核对绘制顺序/Checking Draw Order

几个对象发生遮挡时，可以在检查器（Inspector）对照各自的排序字段。关于不同渲染器之间谁先绘制，见 [[Codex output/Unity/12 二维绘制顺序 - Sorting in 2D|二维绘制顺序（Sorting in 2D）]]。

资料依据为 Unity 2021.3 的 Sprite Renderer 手册。
