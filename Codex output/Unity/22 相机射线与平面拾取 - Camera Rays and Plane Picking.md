# 相机射线与平面拾取/Camera Rays and Plane Picking

## 从屏幕中央试起，先找一个已知交点/Pick a Known Point

在练习场景的 Hierarchy 选 Main Camera。若没有相机，用 GameObject → Camera 创建。在 Inspector 把 Projection 设成 Orthographic。准备一个未旋转的正交相机，位置 `(0,0,-10)`，Viewport Rect 用完整画面。把空对象 Surface 放在原点，旋转归零。挂本页第一段 `PlanePickCheck`，View 指向相机，Surface 指向该空对象。

在启用内置输入的练习项目运行。点 Game 中心附近，先看日志的 z 应接近 0，x 和 y 也应接近 0。再向右点，比较 x 的变化。等这一步成立，再把世界交点换成格地址。

> [!tip]- 结果没对上时，先看这里
> 点击中心不对应原点时，先看相机位置和实际视口。若只出现 No hit，检查平面朝向及所在位置。第二个示例限定了另一组相机条件，两个脚本每次只挂一个。

平面拾取（Plane Picking）把鼠标所在的屏幕像素转成某个预先确定的世界平面上的点。需要配置好的摄像机（Camera）和一个能定义平面的位置与朝向。

## 屏幕点投到地图平面/Screen Point to Grid Plane

屏幕点转射线（ScreenPointToRay）返回从摄像机近裁剪面穿过屏幕点的世界空间射线（Ray）。平面（Plane）可由一个法线（Normal）和一个经过的世界位置定义。平面射线求交（Plane.Raycast）报告是否正向相交，并用输出参数（out）给出沿射线的参数。用射线取点（Ray.GetPoint）得到交点。射线与平面平行时不会找到交点。

把以下完整脚本保存为 `PlanePickCheck.cs`。Update 检测到点击时，把摄像机、屏幕点和定义表面的 Transform 一起传入 TryPick。表面局部前方轴在世界中的方向作为平面法线。

```csharp
using UnityEngine;

public class PlanePickCheck : MonoBehaviour
{
    public Camera view;
    public Transform surface;

    private void Update()
    {
        if (!Input.GetMouseButtonDown(0)) return;
        if (TryPick(view, Input.mousePosition, surface, out Vector3 point))
            Debug.Log(point);
        else
            Debug.Log("No hit");
    }

    private bool TryPick(Camera camera, Vector3 screenPoint, Transform surface, out Vector3 point)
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
}
```

要检查网格上的位置，可传入 `Input.mousePosition`，成功时把交点交给 [[Codex output/Unity/13 网格布局与坐标 - Grid Layout and Coordinates#世界坐标转格坐标/WorldToCell|世界坐标转格坐标（WorldToCell）]]。平面求交只确定世界位置。得到格地址后，可以用 [[Codex output/Unity/19 瓦片查询与遍历 - Tilemap Queries and Iteration#读取单格瓦片/GetTile|瓦片占用查询（HasTile）]] 判断那里有无瓦片。

资料依据为 Unity 2021.3 的 Camera.ScreenPointToRay、Plane.Raycast 与 Ray.GetPoint。

## 正交相机、视口与深度/Orthographic Camera and Viewport

在 Unity 2021.3 中选 Main Camera，将 Projection 设为 Orthographic，Transform 的 Rotation 归零，Position 的 Z 设为 -10。地图在 Z 为 0 的平面，ScreenToWorldPoint 的第三个输入是沿相机朝向的距离，所以填 10。返回的是世界坐标，再用 Grid 或 Tilemap 的 WorldToCell 得到格子。若相机倾斜，改用本页前面的射线求交法。

相机的 pixelRect 表示渲染区域的屏幕像素矩形。Rect.MinMaxRect 用左下角和右上角建立矩形，Contains 先排除区域外点击。orthographicSize 是可见世界高度的一半。若宽高比为 2，size 为 3，世界中可见高 6、宽 12。为了显示整块宽 W、高 H 的棋盘，取 H/2 和 W/(2×宽高比) 中较大者，再留边距。

```csharp
using UnityEngine;

public class PickCheck : MonoBehaviour
{
    public Camera view;

    private void Update()
    {
        Vector3 point = Input.mousePosition;
        if (!view.pixelRect.Contains(point) || !Input.GetMouseButtonDown(0)) return;
        point.z = -view.transform.position.z;
        Debug.Log(view.ScreenToWorldPoint(point));
    }
}
```

创建 PickCheck.cs 并挂到空对象，拖 Main Camera 给 view，Play 后点视口中央。结果应接近相机的 X、Y，Z 接近 0。用 WorldToScreenPoint 可以反向验证。若 UI 盖住视口，还要检查 UI 是否命中。
