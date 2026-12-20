---
domain: Unity
type: concept
status: done
tags: [Unity, 游戏引擎]
---

# 相机射线与平面拾取/Camera Rays and Plane Picking

当玩家把鼠标移到游戏画面上的某个点时，`Input.mousePosition` 给你的只是一个 **二维屏幕像素坐标**（比如左下角是 `(0, 0)`，屏幕中间可能是 `(960, 540)`）。但场景里的地图、角色和网格都在 **三维世界坐标系** 中（以米/单位计量）。

如果直接拿屏幕像素坐标去问瓦片地图“这是哪一格”，结果会完全错乱。

**相机射线与平面拾取（Camera Rays and Plane Picking）** 就是把“屏幕上的一个像素点”精准翻译成“游戏世界里某个固定平面上的一个 3D 点”的标准方法。你可以把它想象成：**从摄像机镜头出发，穿过你鼠标指着的屏幕像素，朝场景里射出一道笔直的激光（射线 `Ray`），看看这道激光打在地图所在的那个无限大平面（`Plane`）的哪一个点上。**

**为什么不用物理射线（`Physics.Raycast`）而用数学平面（`Plane.Raycast`）？**
因为数学平面不需要给整张地图挂任何碰撞体（Collider），即便鼠标指在地图之外的空白区域也能算出精确交点，而且兼容正交相机（2D 常用）和透视相机（2.5D/3D 斜俯视角常用），计算极快且零误差。

**什么时候用**：在 2D 瓦片地图或 3D 俯视角棋盘上，需要通过鼠标悬停、点击或拖拽来拾取地面坐标、定位对应格子，且不依赖物体碰撞体时，优先使用平面拾取。

**前提与环境**：本页以 **Unity 2021.3** 为参考，使用 `UnityEngine` 内置的 `Camera`、`Ray` 和 `Plane` 结构，无需额外安装包。场景中需要有一台配置好的 **摄像机（Camera）**，以及一个用来确定平面位置与朝向的对象（例如瓦片地图的 `Transform`）。

## 屏幕点投到地图平面/Screen Point to Grid Plane

整个数学拾取过程只需四步，每一步对应一个清晰的 Unity API：

1. **发射射线 — `Camera.ScreenPointToRay(Vector3 pos)`**：
   - **调用对象**：`Camera` 实例（如 `Camera.main` 或检查器拖入的相机）。
   - **参数**：屏幕坐标 `pos`（通常直接传 `Input.mousePosition`）。
   - **返回值**：一条世界空间射线（`Ray`），起点在摄像机近裁剪面对应像素处，方向指向画面深处。
2. **定义目标平面 — `new Plane(Vector3 inNormal, Vector3 inPoint)`**：
   - **参数**：平面的法线方向 `inNormal`（垂直于平面的向量）和平面上经过的任意一个世界点 `inPoint`。
   - **怎么选法线**：对于默认的 2D `XY` 平面地图（如矩形 `Tilemap`），地图平铺在 X/Y 轴上，垂直于地图的轴是 Z 轴，即地图对象的 `surface.forward`（`(0, 0, 1)`）；如果是 3D 地面（`XZ` 平面），法线则是 `surface.up`（`(0, 1, 0)`）。
3. **计算射线与平面是否相交 — `bool Plane.Raycast(Ray ray, out float enter)`**：
   - **调用对象**：上一步创建的 `Plane` 结构。
   - **参数**：世界射线 `ray`，以及输出参数（`out float enter`）用来带回交点沿射线的距离。
   - **返回值**：`true` 表示射线在**正前方**击中了平面；`false` 表示射线与平面完全平行，或交点在摄像机背后。
4. **算出交点的世界坐标 — `Ray.GetPoint(float distance)`**：
   - **调用对象**：射线 `ray`。
   - **参数**：上一步 `out` 出来的距离 `distance`。
   - **返回值**：交点的世界空间坐标（`Vector3`）。

把这四步封装成一个通用工具方法如下：

```csharp
bool TryPick(Camera camera, Vector3 screenPoint, Transform surface, out Vector3 point)
{
    Ray ray = camera.ScreenPointToRay(screenPoint);
    var plane = new Plane(surface.forward, surface.position);
    if (plane.Raycast(ray, out float distance))
    {
        point = ray.GetPoint(distance);
        return true;
    }

    point = default;
    return false;
}
```

拿到交点 `point` 之后，如果想进一步知道它落在瓦片地图的哪一格，只需把它交给 [[Unity/13 网格布局与坐标 - Grid Layout and Coordinates#世界坐标转格坐标/WorldToCell|世界坐标转格坐标（WorldToCell）]]；得到格坐标后，再用 [[Unity/19 瓦片查询与遍历 - Tilemap Queries and Iteration#读取单格瓦片/GetTile|瓦片占用查询（HasTile）]] 判断那一格有没有瓦片。

### 完整可运行示例：点击鼠标拾取地图格坐标/Runnable Example

下面给出一个完整的脚本，点击鼠标左键时把鼠标位置投射到 `Tilemap` 平面，移动一个标记物体到点击点，并在控制台输出世界坐标与格坐标。

**挂载与测试步骤**：

1. 确保场景里有一台主摄像机（检查器顶部的 **标签（Tag）** 为 `MainCamera`）和一张 2D 瓦片地图（`Tilemap`）。
2. 新建一个 2D 精灵（例如小圆点或小方块），命名为 `CursorMarker`，用来显示点击落点。
3. 新建空对象 `PlanePicker`，创建脚本 `PlanePickExample.cs`，粘贴下方代码并挂到 `PlanePicker` 上。
4. 在检查器（Inspector）中，把主摄像机拖入 **Pick Camera**（不拖也会自动回退用 `Camera.main`），把瓦片地图拖入 **Target Map**，把 `CursorMarker` 拖入 **Marker**。
5. 点击 **播放（Play）**，在游戏视图（Game）的不同位置点鼠标左键，观察圆点跳到点击处以及控制台日志。

```csharp
using UnityEngine;
using UnityEngine.Tilemaps;

public class PlanePickExample : MonoBehaviour
{
    [SerializeField] private Camera pickCamera;
    [SerializeField] private Tilemap targetMap;
    [SerializeField] private Transform marker;

    private void Awake()
    {
        if (pickCamera == null)
        {
            pickCamera = Camera.main;
        }
    }

    private void Update()
    {
        if (!Input.GetMouseButtonDown(0))
        {
            return;
        }

        if (pickCamera == null || targetMap == null)
        {
            Debug.LogWarning("请确认摄像机和 Tilemap 引用已配置。", this);
            return;
        }

        if (TryPick(pickCamera, Input.mousePosition, targetMap.transform, out Vector3 hitPoint))
        {
            Vector3Int cell = targetMap.WorldToCell(hitPoint);
            bool hasTile = targetMap.HasTile(cell);

            if (marker != null)
            {
                marker.position = targetMap.GetCellCenterWorld(cell);
            }

            Debug.Log($"世界交点：{hitPoint} | 格坐标：{cell} | 是否有瓦片：{hasTile}", this);
        }
        else
        {
            Debug.Log("射线未击中目标平面（可能与平面平行或在相机背后）。", this);
        }
    }

    private bool TryPick(Camera cam, Vector3 screenPoint, Transform surface, out Vector3 point)
    {
        Ray ray = cam.ScreenPointToRay(screenPoint);
        var plane = new Plane(surface.forward, surface.position);
        if (plane.Raycast(ray, out float distance))
        {
            point = ray.GetPoint(distance);
            return true;
        }

        point = default;
        return false;
    }
}
```

**预期画面与日志**：

- 每次在游戏视图中左键点击，`CursorMarker` 会精准吸附到鼠标所指那一格的中心位置。
- 控制台打印类似：`世界交点：(1.32, -0.45, 0.00) | 格坐标：(1, -1, 0) | 是否有瓦片：True`。

## 新手常见误区/Common Pitfalls

- **`Camera.main` 返回 `null` 导致空引用异常**：`Camera.main` 并不是“场景里的第一台摄像机”，它只查找**已激活且标签（Tag）严格设为 `MainCamera`** 的摄像机。如果删掉默认相机后新建了一台相机却忘了改标签，`Camera.main` 就是 `null`。推荐通过 `[SerializeField] private Camera pickCamera;` 显式绑定，或在 `Awake` 里做判空提示。
- **2D 项目里误用了 `surface.up` 当平面法线**：默认 2D 瓦片地图躺在 `XY` 平面上，垂直于它的是 Z 轴（`surface.forward`）。如果错写成 `surface.up`（Y 轴），你定义出的其实是一堵竖着的 `XZ` 平面墙，鼠标点下去会发现射线几乎平行于平面或者交点 Y 坐标永远是 `0`。
- **拿 `Camera.ScreenToWorldPoint(Input.mousePosition)` 却忘了改 Z 值**：新手常用 `ScreenToWorldPoint` 代替平面拾取，但 `Input.mousePosition.z` 默认是 `0`，在透视相机下传 `z = 0` 算出来的永远是相机自身的位置！而使用 `ScreenPointToRay` + `Plane.Raycast` 无论正交相机还是透视相机都能一步算出准确交点，不需要手动凑 Z 深度。
- **射线命中了但物体被地图盖住看不见**：`Plane.Raycast` 算出来的 `hitPoint.z` 与地图完全相同。在 2D 中，记得把标记物体的层内顺序（Order in Layer）设得比地图高，详见 [[Unity/12 二维绘制顺序 - Sorting in 2D|二维绘制顺序（Sorting in 2D）]]。

资料依据为 Unity 2021.3 的 Camera.ScreenPointToRay、Plane.Raycast 与 Ray.GetPoint。
