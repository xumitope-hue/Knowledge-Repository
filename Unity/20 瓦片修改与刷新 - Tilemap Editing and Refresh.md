---
domain: Unity
type: concept
status: done
tags: [Unity, 游戏引擎]
---

# 瓦片修改与刷新/Tilemap Editing and Refresh

如果关卡在游戏开始后一成不变，用 [[Unity/16 瓦片调色板与绘制 - Tile Palette and Painting|瓦片调色板与绘制（Tile Palette and Painting）]] 手绘就够了。但在很多游戏里，地图本身会在游玩过程中发生变化：例如玩家挖掉一格泥土、建造一格道路、把领地染成阵营颜色、或者用程序随机生成整张地牢。

**瓦片修改与刷新（Tilemap Editing and Refresh）** 就是通过 C# 脚本在运行时（或编辑器工具中）动态放置、替换、清空、染色以及刷新瓦片的一组方法。

**什么时候用**：凡是需要在游戏运行过程中改变格子上的瓦片、高亮选中格子的颜色、动态生成关卡或销毁地形时，都使用本页介绍的 `Tilemap` 写入与刷新 API。

**前提与环境**：本页以 **Unity 2021.3** 为参考，依赖 **2D 瓦片地图编辑器（2D Tilemap Editor）**。脚本顶部需引入 `using UnityEngine.Tilemaps;`，并在检查器（Inspector）中绑定目标 `Tilemap` 和要写入的 `TileBase` 资源。

## 写入与刷新方法/Editing and Refresh Methods

以下是 `Tilemap` 上最常用的修改与刷新方法，按使用目的分类：

| 需求 | 方法 | 参数、行为与注意点 |
| --- | --- | --- |
| 改一格（Set One Tile） | `SetTile(Vector3Int pos, TileBase tile)` | 在指定格坐标放置或替换瓦片；传入 `null` 会**清空该格**。会自动刷新该格及其关联渲染/碰撞。 |
| 改多格（Set Multiple Tiles） | `SetTiles(Vector3Int[] posArray, TileBase[] tileArray)`、`SetTilesBlock(BoundsInt bounds, TileBase[] tileArray)` | 一次性写入大量格子，比在 `for` 循环里反复调 `SetTile` 性能高得多。前者要求两个数组长度一致；后者要求数组长度等于包围盒格数。 |
| 填充区域（Fill Area） | `BoxFill(Vector3Int pos, TileBase tile, int startX, int startY, int endX, int endY)`、`FloodFill(Vector3Int pos, TileBase tile)` | 类似调色板里的矩形填充和油漆桶连通填充。 |
| 整层替换或清空（Swap or Clear Tiles） | `SwapTile(TileBase changeTile, TileBase newTile)`、`ClearAllTiles()` | `SwapTile` 把整张图里所有等于 `changeTile` 的格子一键换成 `newTile`；`ClearAllTiles` 清空整层全部瓦片。 |
| 修改格区或范围（Change Bounds） | `InsertCells`、`DeleteCells`、`ResizeBounds`、`CompressBounds` | 插入/删除行列格区、按 `origin`/`size` 重设边界，或用 `CompressBounds()` 将 `cellBounds` 收紧到实际有瓦片的最小范围。 |
| 改单格表现（Change Tile Appearance or Collision） | `SetColor(Vector3Int pos, Color color)`、`SetTransformMatrix(Vector3Int pos, Matrix4x4 matrix)`、`SetColliderType(Vector3Int pos, Tile.ColliderType colliderType)` | 单独修改某一格的颜色、旋转/缩放矩阵或碰撞体类型。**注意**：改颜色和变换前必须先解除对应的锁定标记（`TileFlags`），详见下文。 |
| 改单格标记（Tile Flags） | `SetTileFlags(Vector3Int pos, TileFlags flags)`、`AddTileFlags`、`RemoveTileFlags` | 整体覆盖、添加或移除某格的标记（如 `TileFlags.LockColor`、`TileFlags.LockTransform`、`TileFlags.None`）。 |
| 刷新瓦片（Refresh Tiles） | `RefreshTile(Vector3Int pos)`、`RefreshAllTiles()` | 强制让单格或整层重新读取瓦片的精灵、颜色、动画或规则连接数据。 |
| 读取或修改动画状态（Tile Animation） | `GetAnimationFrameCount`、`GetAnimationFrame`、`GetAnimationTime`、`SetAnimationFrame`、`SetAnimationTime` | 针对动态帧动画瓦片，查询总帧数、当前帧与播放时间，或手动指定播放进度。 |

## 放置、清空和重新读取/Setting, Clearing, and Refreshing

### 放置与清空单格/Setting and Clearing a Single Cell

只要手里有 `Tilemap` 引用 `map`、整数格坐标 `cell` 和瓦片资源 `tile`：

- **放置或覆盖**：`map.SetTile(cell, tile);`（如果该格原本已有别的瓦片，会直接被新瓦片替换）。
- **清空格子**：`map.SetTile(cell, null);`（传入 `null` 即可移除该格瓦片）。

### 给单格染色（必须先解锁 LockColor）/Tinting a Cell (Unlocking LockColor)

默认情况下，标准瓦片在放置到格子时都会带上 `TileFlags.LockColor` 标记，防止颜色被意外篡改。如果你直接写 `map.SetColor(cell, Color.red);`，画面上**什么都不会变**！正确写法是先移除锁定标记，再设置颜色：

```csharp
map.RemoveTileFlags(cell, TileFlags.LockColor);
map.SetColor(cell, Color.red);
```

### 何时需要手动刷新（RefreshTile）/When to Call RefreshTile

调用 `SetTile` 时，Unity 会自动触发该格的刷新。但如果你修改了某个**共享瓦片资源**本身的属性，或者自定义了会根据邻居格子切换外观的规则瓦片，就需要主动调用 `map.RefreshTile(cell)`（刷新单格）或 `map.RefreshAllTiles()`（刷新整层），让地图重新读取最新渲染和动画数据。

### 完整可运行示例：按键放置、染色与清空瓦片/Runnable Example

下面写一个可直接挂载体验的脚本，按键盘 `1`、`2`、`3` 分别在 `(0, 0, 0)` 格放瓦片、染红、清空。

**挂载与测试步骤**：

1. 确保场景里有一个 `Grid` 及其子对象 `Tilemap`，且摄像机能看到坐标 `(0, 0, 0)` 附近。
2. 新建空对象 `TilemapEditorTester`，创建脚本 `TilemapEditExample.cs` 并挂上去。
3. 在检查器（Inspector）中，把场景里的 `Tilemap` 拖入 **Map** 槽位，把项目窗口里的任意一份瓦片资源（`.asset`）拖入 **Sample Tile** 槽位。
4. 点击 **播放（Play）**，确保鼠标点一下游戏视图（Game）获得焦点，然后依次按键盘数字键 `1`、`2`、`3`。

```csharp
using UnityEngine;
using UnityEngine.Tilemaps;

public class TilemapEditExample : MonoBehaviour
{
    [SerializeField] private Tilemap map;
    [SerializeField] private TileBase sampleTile;
    [SerializeField] private Vector3Int targetCell = Vector3Int.zero;

    private void Update()
    {
        if (map == null || sampleTile == null)
        {
            return;
        }

        // 按 1：放置瓦片
        if (Input.GetKeyDown(KeyCode.Alpha1))
        {
            map.SetTile(targetCell, sampleTile);
            Debug.Log($"已在 {targetCell} 放置瓦片：{sampleTile.name}", this);
        }

        // 按 2：解锁颜色标记并将该格染成红色
        if (Input.GetKeyDown(KeyCode.Alpha2))
        {
            if (map.HasTile(targetCell))
            {
                map.RemoveTileFlags(targetCell, TileFlags.LockColor);
                map.SetColor(targetCell, Color.red);
                Debug.Log($"已将 {targetCell} 染成红色。", this);
            }
            else
            {
                Debug.LogWarning($"{targetCell} 当前是空格，请先按 1 放置瓦片。", this);
            }
        }

        // 按 3：清空该格
        if (Input.GetKeyDown(KeyCode.Alpha3))
        {
            map.SetTile(targetCell, null);
            Debug.Log($"已清空 {targetCell}。", this);
        }
    }
}
```

**预期画面与日志**：

- 按 `1`：画面原点 `(0, 0, 0)` 处出现一块瓦片，控制台打印 `已在 (0, 0, 0) 放置瓦片...`。
- 按 `2`：该格瓦片立刻变红，控制台打印 `已将 (0, 0, 0) 染成红色`。
- 按 `3`：该格瓦片消失，控制台打印 `已清空 (0, 0, 0)`。

## 编辑器预览与变化通知/Editor Previews and Change Notifications

以下 API 主要面向编写**自定义编辑器画笔工具**的进阶需求（初学者了解即可，常规游戏运行时无需使用）：

| 属性 | 类型 | 读写权限 | 用途 |
| --- | --- | --- | --- |
| 编辑器预览原点与尺寸（`editorPreviewOrigin` / `editorPreviewSize`） | `Vector3Int` | 只读 | 在计算范围时把编辑器里的临时预览瓦片也计入其中。 |

- **预览查询与修改**：编辑器画笔可以用预览查询方法（`HasEditorPreviewTile`、`GetEditorPreviewTile`、`GetEditorPreviewSprite`、`GetEditorPreviewColor`、`GetEditorPreviewTransformMatrix`、`GetEditorPreviewTileFlags`）检查预览状态，并用预览写入方法（`SetEditorPreviewTile`、`SetEditorPreviewColor`、`SetEditorPreviewTransformMatrix`、`EditorPreviewFloodFill`、`EditorPreviewBoxFill`、`ClearAllEditorPreviewTiles`）显示或清空临时预览，而不会污染真实地图数据。
- **瓦片变化事件（`Tilemap.tilemapTileChanged`）**：该静态回调**仅在 Unity 编辑器中可用**，供编辑器扩展在格子内容变化后自动同步辅助数据，打包后的正式游戏中不会触发。

## 新手常见误区/Common Pitfalls

- **调用 `SetColor` 或 `SetTransformMatrix` 后画面毫无变化**：几乎 100% 是因为没解除锁定标记。标准瓦片默认启用了 `TileFlags.LockColor` 和 `TileFlags.LockTransform`，修改前必须先调用 `map.RemoveTileFlags(cell, TileFlags.LockColor)`（或 `map.SetTileFlags(cell, TileFlags.None)`）。
- **在 `for` 循环里连续几千次调用 `SetTile` 导致瞬间卡顿**：每次调用 `SetTile` 都会触发刷新与碰撞重建。程序化生成大地图时，应先在数组里填好全部瓦片，最后一次性调用 `SetTilesBlock` 或 `SetTiles`，性能会提升一个数量级。
- **忘记运行模式退出后改动会还原**：在运行模式（Play Mode）下通过脚本放置或清空的瓦片只存在于运行时内存中，点停止后地图会恢复到运行前的样子。如果想把程序生成的地图保存到场景里，需要写成编辑器脚本或在退出运行前将格子数据序列化存盘。
- **对空格调用 `SetColor`**：空格上没有瓦片，染色不会生效；等以后放上新瓦片时，新瓦片也会重置标记和颜色。应先确保 `SetTile` 放置了瓦片，再改标记和颜色。

资料依据为 Unity 2021.3 的 Tilemap 写入、刷新与编辑器回调 API。
