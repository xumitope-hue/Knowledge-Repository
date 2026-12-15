# 变换组件/Transform

## 我写了 1，为什么它离原点有 4 格远/Trace a Child Position

创建空对象 Parent，把它的 Position 设为 `(3,0,0)`，旋转归零、缩放全为 1。在 Parent 上右键创建空子对象 Child，把子对象的 Position 设为 `(1,0,0)`。

父对象从世界原点向右偏了 3，子对象再从父对象向右偏 1。算出的世界 X 是 4。把 Parent 的 X 改成 5，Child 的 Inspector 仍显示 1，世界 X 变为 6。

> [!tip]- 结果没对上时，先看这里
> 看不清两个原点时，在 `Scene` 切 2D 并选移动工具 W，轮流选中两者看手柄。若数值不符合，先核对父对象的旋转、缩放以及是否还有更上层的父对象。这次加法用了无旋转、单位缩放的前提。

变换组件（Transform）记录对象的位置、旋转和缩放。每个游戏对象（GameObject）都有该组件。在层级窗口（Hierarchy）建立父子关系后，子对象的位置可以分别用局部空间和世界空间描述。

## 局部坐标与世界坐标/Local and World Space

| 属性 | 表示什么 |
| --- | --- |
| 世界位置（position） | 对象在世界坐标系中的位置。 |
| 局部位置（localPosition） | 对象相对父对象的位置。 |
| 世界旋转与局部旋转（rotation / localRotation） | 相对世界轴或相对父对象的旋转。 |
| 局部缩放（localScale） | 以父对象为参照的缩放。 |

例如，父对象只在 X 轴上位于 `3`，旋转和缩放保持默认值。子对象的局部 X 是 `2` 时，子对象的世界 X 是 `5`。在场景中移动父对象，可以核对子对象世界位置的变化。

## 更换父对象/SetParent

更换父对象（SetParent）接收新的父变换组件（Transform）。第二个参数为 `true` 时以原来的世界变换为准更新局部值。为 `false` 时保留局部值，世界位置随新父对象变化。省略第二个参数时使用 `true`。

资料依据为 Unity 2021.3 的 Transform、localPosition 与 SetParent 脚本 API。
