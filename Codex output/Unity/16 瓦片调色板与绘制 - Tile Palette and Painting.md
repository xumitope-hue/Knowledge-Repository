# 瓦片调色板与绘制/Tile Palette and Painting

## 画笔落下去以前先读两个名字/Check the Palette and Target

窗口上方先看 Palette 选了哪套图，再看 Active Tilemap 指向场景中的哪层。把这两行念出来，例如“我从 Stone 这套图取砖，准备画到 Walls 这一层”。

选一块瓦片，确认没在编辑调色板本身。把鼠标移到 Scene 点一次，随即改用 Select 工具检查这一格。只有一格正确，就已经验证了画笔、目标和资源三件事。

> [!tip]- 结果没对上时，先看这里
> 如果点击只改变了调色板，退出调色板编辑再去 Scene。画错层先用 Ctrl+Z 撤回这一笔，选对目标后重新落笔。别急着连刷整面墙。

瓦片调色板（Tile Palette）用于选择瓦片资源和绘制工具。开始前准备一个要绘制的瓦片地图（Tilemap），再选用于绘制的调色板。

## 创建调色板并选择目标/Create a Palette and Select a Target

1. 通过窗口 → 2D → 瓦片调色板（Window → 2D → Tile Palette）打开面板。已有调色板时可以直接选用。也可以点新建调色板（Create New Palette），再将任意精灵（Sprite）从项目窗口（Project）拖入面板，并按提示保存生成的瓦片资源（Tile Asset）。
2. 在调色板里选择瓦片，把活动瓦片地图（Active Tilemap）设成要编辑的地图层。
3. 用画笔（Brush Tool）在场景视图（Scene）刷一格。用选择工具（Select Tool）点该格，在检查器（Inspector）中找到瓦片字段（Tile），即可核对格子引用的是哪份资源。

调色板资源（Palette Asset）可以在同一项目的不同场景重复选用。创建时可以按目标地图的格子布局（Cell Layout）选相应的调色板网格。

## 瓦片调色板绘制工具/Tile Palette Tools

| 操作 | 快捷键 | 用途 |
| --- | --- | --- |
| 选择（Select Tool） | `S` | 选择一格或多格，在检查器（Inspector）看它们的内容。 |
| 移动（Move Tool） | `M` | 把已选择的瓦片移到另一个格区。 |
| 绘制（Brush Tool） | `B` | 刷一个格，或拖动刷出连续多格。 |
| 矩形填充（Box Fill Tool） | `U` | 把选中的瓦片填到拖出的矩形格区。 |
| 取样（Pick Tool） | `I` | 把调色板或场景里的瓦片取成当前画笔。 |
| 擦除（Erase Tool） | `D` | 清空格子。 |
| 连通填充（Flood Fill Tool） | `G` | 从点击处开始，填充相连的同类瓦片或空格区域。 |

已选定活动瓦片地图（Active Tilemap）时，用矩形填充（Box Fill Tool）铺四格，再擦除（Erase Tool）一格。用选择工具（Select Tool）分别检查空格和保留的格子。用画笔（Brush Tool）在已有瓦片的格子上刷另一种瓦片，检查器（Inspector）中的瓦片字段（Tile）会指向新的资源。在画笔（Brush Tool）或矩形填充（Box Fill Tool）中，Windows 下按住 `Ctrl` 可临时取样（Pick Tool），按住 `Shift` 可临时擦除（Erase Tool）。

地图层的设置见 [[Codex output/Unity/14 瓦片地图 - Tilemap|瓦片地图（Tilemap）]]。在代码中改变格子内容时，见 [[Codex output/Unity/20 瓦片修改与刷新 - Tilemap Editing and Refresh|瓦片修改与刷新（Tilemap Editing and Refresh）]]。

资料依据为 Unity 2021.3 的 Tile Palette 与 Tilemap Painting 手册。
