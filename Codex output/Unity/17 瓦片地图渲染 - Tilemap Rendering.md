# 瓦片地图渲染/Tilemap Rendering

## 先把整层藏起来，数据还在吗/Read a Hidden Layer

给练习用 Tilemap 刷一块瓦片，给另一个空对象挂 [[Codex output/Unity/19 瓦片查询与遍历 - Tilemap Queries and Iteration#最小读取示例/Minimal Read Example|单格读取脚本]]，Map 指向这层。确认它在对应格心，先运行一次记下日志里的格坐标和资源名。

停止后只取消 Tilemap Renderer 的勾。第二次运行，图像消失，格坐标和名字应该保持不变。沿 Inspector 向上看一行，Tilemap 仍负责保存刚才读出的内容。

> [!tip]- 结果没对上时，先看这里
> 如果连资源名都变了，先确认两次指向的是同一个 Tilemap、同一格。关掉整个父对象时可能也关掉了下面负责发日志的组件。

瓦片地图渲染器（Tilemap Renderer）负责绘制地图格子中的瓦片。渲染模式、地图层内排序、分块边界和遮罩行为都在这个组件上配置。

## 渲染器字段/Renderer Properties

| 渲染器字段 | 用途 |
| --- | --- |
| 排序方向（Sort Order） | 同一地图层中各瓦片的绘制方向。 |
| 渲染模式（Mode） | 分块（Chunk）成批绘制。逐瓦片（Individual）按单块瓦片排序，可与其他渲染器交错绘制。 |
| 渲染层与层内顺序（Sorting Layer / Order in Layer） | 在同一渲染层（Sorting Layer），较大的层内顺序（Order in Layer）通常绘制在较小的上方。 |
| 分块裁剪边界（Detect Chunk Culling Bounds / Chunk Culling Bounds） | 对超出分块范围的大精灵（Sprite），自动估算或手动设置扩展后的可见性检测边界。 |
| 遮罩交互（Mask Interaction） | 设置与精灵遮罩（Sprite Mask）的交互，如只在遮罩内显示。 |

## 与其他精灵交错绘制/Sorting with Other Sprites

精灵被地图盖住时先查共同的 [[Codex output/Unity/12 二维绘制顺序 - Sorting in 2D|二维绘制顺序（Sorting in 2D）]]。需要角色与单格瓦片交错绘制时，选择逐瓦片模式（Individual），再按地图布局检查排序轴（Sorting Axis）。分块模式（Chunk）适合把同一层的瓦片一起绘制。

资料依据为 Unity 2021.3 的 Tilemap Renderer 手册。
