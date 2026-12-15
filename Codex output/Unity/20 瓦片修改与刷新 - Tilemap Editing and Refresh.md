# 瓦片修改与刷新/Tilemap Editing and Refresh

## 让同一格先空、再有、再空/Write and Clear One Cell

新建一张空的练习用 Tilemap，将下方 `TileWriteCheck.cs` 挂到一个空对象。把 Hierarchy 里的地图子对象拖给 Map，再从 Project 拖一份 Tile 资源到 Sample。先用 Console 观察，不急着看画面。

在首次运行前猜三个布尔值。第一行读取原样，第二行读取写入后，第三行读取清除后。三条语句在同一个 Start 中连续执行，屏幕可能一次也来不及显示中间的瓦片。

> [!tip]- 结果没对上时，先看这里
> 若第一行已经为 True，换一张空地图，避免清掉原有内容。如果第二行还是 False，停下检查 Sample。想看见中间的样子，在练习脚本里暂时注释掉清空和最后一次打印，再运行。

要通过脚本放置、替换或清除瓦片，使用瓦片地图（Tilemap）的写入方法。要在编辑器中手绘地图，见 [[Codex output/Unity/16 瓦片调色板与绘制 - Tile Palette and Painting|瓦片调色板与绘制（Tile Palette and Painting）]]。

## 写入与刷新方法/Editing and Refresh Methods

| 需求 | 方法 | 注意点 |
| --- | --- | --- |
| 改一格（Set One Tile） | `SetTile` | 给格坐标和瓦片，放置或替换该格。传 `null` 会清空该格。 |
| 改多格（Set Multiple Tiles） | `SetTiles`、`SetTilesBlock` | 给出各格坐标及对应瓦片，或给出包围盒及瓦片数组。 |
| 填充区域（Fill Area） | `BoxFill`、`FloodFill` | 填规则格区，或从给定格开始连通填充。 |
| 整层替换或清空（Swap or Clear Tiles） | `SwapTile`、`ClearAllTiles` | 替换整张图里的指定资源，或清空全部瓦片。 |
| 修改格区或范围（Change Bounds） | `InsertCells`、`DeleteCells`、`ResizeBounds`、`CompressBounds` | 插入或移除格区，按原点和尺寸调整范围，或收紧到已铺瓦片。 |
| 改单格表现（Change Tile Appearance or Collision） | `SetColor`、`SetTransformMatrix`、`SetColliderType` | 改颜色、变换或碰撞类型。颜色和变换受对应锁定标记约束。 |
| 改单格标记（Tile Flags） | `SetTileFlags`、`AddTileFlags`、`RemoveTileFlags` | 整体更换、添加或移除单格标记。 |
| 刷新瓦片（Refresh Tiles） | `RefreshTile`、`RefreshAllTiles` | 让单格或整层重新读取渲染、动画等数据。 |
| 读取或修改动画状态（Tile Animation） | `GetAnimationFrameCount`、`GetAnimationFrame`、`GetAnimationTime`、`SetAnimationFrame`、`SetAnimationTime` | 查询帧数、当前帧和播放时间，或指定动画瓦片的当前状态。 |

```csharp
using UnityEngine;
using UnityEngine.Tilemaps;

public class TileWriteCheck : MonoBehaviour
{
    public Tilemap map;
    public TileBase sample;

    private void Start()
    {
        Vector3Int cell = Vector3Int.zero;
        Debug.Log(map.HasTile(cell));
        map.SetTile(cell, sample);
        Debug.Log(map.HasTile(cell));
        map.SetTile(cell, null);
        Debug.Log(map.HasTile(cell));
    }
}
```

先把坐标固定在原点，令三次查询都问同一格。第一次为 False。把 Sample 写进去以后读到 True。最后把同一格的引用清空，读到 False。`null` 表示这一格没有瓦片引用。

## 放置、清空和重新读取/Setting, Clearing, and Refreshing

已有地图组件 `tilemap`、格坐标 `cell` 和瓦片资源 `tile` 时，`tilemap.SetTile(cell, tile);` 可写入该格，`tilemap.SetTile(cell, null);` 可清空。需要让已有瓦片重新取得渲染或动画数据时，调用刷新瓦片（RefreshTile）或刷新全图（RefreshAllTiles）。

## 编辑器预览与变化通知/Editor Previews and Change Notifications

| 属性 | 类型 | 用途 |
| --- | --- | --- |
| 编辑器预览原点与尺寸（editorPreviewOrigin / editorPreviewSize） | `Vector3Int`，只读 | 计算范围时计入编辑器预览的瓦片。 |

编辑器画笔可用预览查询（HasEditorPreviewTile、GetEditorPreviewTile、GetEditorPreviewSprite、GetEditorPreviewColor、GetEditorPreviewTransformMatrix、GetEditorPreviewTileFlags）检查预览。用预览修改方法（SetEditorPreviewTile、SetEditorPreviewColor、SetEditorPreviewTransformMatrix、EditorPreviewFloodFill、EditorPreviewBoxFill、ClearAllEditorPreviewTiles）更新预览。瓦片变化回调（tilemapTileChanged）仅在编辑器中可用。编辑器工具可用这个回调在格子内容变化后刷新自身的数据。

资料依据为 Unity 2021.3 的 Tilemap 写入、刷新与编辑器回调 API。

## 清空提示层和收紧边界/ClearAllTiles and CompressBounds

在临时场景给 Grid 增加单独的高亮 Tilemap，先画两格，移除较远一格。对该高亮层调用 CompressBounds()，再读 cellBounds 检查外框是否收紧到现存瓦片。外框中仍可能有空洞，仍要逐格 HasTile。ClearAllTiles() 移除当前层的所有瓦片。把高亮和地面分开，清理高亮时就不会抹掉地面。首次试验请在场景副本或 Play 模式中完成。
