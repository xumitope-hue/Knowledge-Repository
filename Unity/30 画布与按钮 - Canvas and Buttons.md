---
domain: Unity
type: concept
status: done
tags: [Unity, 游戏引擎]
---

# 画布与按钮/Canvas and Buttons

## 从点一下到看到一个 1，中间谁在接力/Trace a Button Click

先按下面第一个小节做一个按钮，等颜色会响应按压，再创建 `CountButton.cs`。把它挂到一个启用的空对象上，将 Button 对象拖进脚本的 Button 字段。保持按钮 Inspector 底部的 On Click 列表为空。

运行时把鼠标放在按钮里面按下并在里面松开，Console 应新增 1。再点一次看到 2。脚本在 Start 建立连接，按下之前 count 的默认值仍是 0。

> [!tip]- 结果没对上时，先看这里
> 无颜色变化先查 Canvas 上的 Graphic Raycaster、场景中的 EventSystem 和遮挡图形。能变色但没日志，再看脚本引用和 Console。一点出现两个数，检查脚本是否挂了两次、同一动作是否接了两次。

只需要显示当前数值时，一个文字标签就足够。要让玩家点击后执行动作，还要有能接收点击的区域、负责分发事件的对象，以及被通知的方法。以下按 Unity 2021.3、Unity UI（uGUI 1.0）和传统输入管理器说明。

## 创建画布和按钮/Canvas and Button

1. 在临时场景打开层级面板（Hierarchy），右键 → UI → Legacy → Button。在部分安装中菜单直接显示 Button，选择带 Text 子物体的版本。看到画布（Canvas）、按钮（Button）、事件系统（EventSystem）。
2. 选 Canvas，在检查器（Inspector）把渲染模式（Render Mode）设为 Screen Space - Overlay。它覆盖相机输出，子物体才属于这张画布。确认有 Graphic Raycaster 负责查询命中的图形。
3. 按钮上的 Image 负责底色和命中范围，勾选 Raycast Target。子对象 Text 写“确认”，取消该文字的 Raycast Target。Play 后移入、按下、移开再释放，观察颜色和触发差异。按下后移出再释放通常不会触发点击。
4. 选 EventSystem。传统输入项目用 Standalone Input Module，Project Settings → Player → Other Settings → Active Input Handling 选择 Input Manager (Old) 或 Both。一个场景只保留一套工作的事件系统。若同时自行监听 Enter，可关闭 Send Navigation Events，防止它又提交焦点按钮。这样也会失去默认键盘导航。

## 锚点、轴心和缩放/Anchors Pivots and Scaling

矩形变换（RectTransform）用 anchorMin、anchorMax 表示在父矩形里从左下 (0,0) 到右上 (1,1) 的相对参考位置。pivot 决定自己的定位点。两个锚点相同，sizeDelta 表示尺寸，anchoredPosition 表示轴心相对锚点的偏移。两点分开时，sizeDelta 表示相对锚点跨度多出来的尺寸。offsetMin 和 offsetMax 分别调左下角与右上角。

试把一个 Image 的 Anchor Presets 调成四边拉伸，设置 Left 10、Right 20、Top 30、Bottom 40。宽度比父物体少 30，高度少 70。右上角偏移应为 (-20,-30)。把 Canvas Scaler 的 UI Scale Mode 设为 Scale With Screen Size，Reference Resolution 设为 1600×900，Screen Match Mode 设为 Expand。切换 Game 面板的 16:9 与 4:3，检查长边可用空间变化及文字有无裁切。

调用 rect.GetWorldCorners 时传入长度为 4 的 Vector3 数组，依次得到左下、左上、右上、右下。Overlay 画布可直接把左下和右上作为屏幕像素矩形，其他模式需先做相机换算。空的 RectTransform 没有 Image，不会自己挡住地图点击。

## 点击回调与输入隔离/Button Callbacks and Pointer Blocking

新建 CountButton.cs，写入下面的脚本。挂到空对象，把按钮拖给 button，进入 Play 点击两次，在控制台（Console）应依次看到 1、2。

```csharp
using UnityEngine;
using UnityEngine.UI;

public class CountButton : MonoBehaviour
{
    public Button button;
    private int count;

    private void Start()
    {
        button.onClick.AddListener(Count);
    }

    private void Count()
    {
        count++;
        Debug.Log(count);
    }
}
```

onClick 是按钮点击事件，AddListener 注册一个能在点击时运行的方法。若重复启用时要订阅，在 OnEnable 注册并在 OnDisable 调用 RemoveListener 移除同一个方法。不要又在 Inspector 的 On Click() 列表重复连接。interactable 设为 false 可让控件禁用，SetActive(false) 会让对象和子对象一起失活。游戏规则也要检查命令当前是否有效。

在读鼠标的 Update 中，可用 EventSystem.current.IsPointerOverGameObject() 查询鼠标是否位于事件系统管理的可命中对象上。只适用于场景已有 EventSystem 的情形。若只靠一层透明全屏 Image 拦截，可能导致整张地图都点不到。非交互装饰应关闭 raycastTarget，另用游戏区域矩形排除侧栏。

## 文字、配色和状态/Labels Colors and Control States

Text.text 改内容，fontSize 决定字号，alignment 决定对齐，fontStyle 设置字重。Font.CreateDynamicFontFromOSFont 接受系统字体名数组和字号，返回动态字体对象，实际字形取决于运行电脑安装的字体。自行创建的字体在持有者销毁时释放。场景中字体能显示英文不保证能显示中文，要在目标设备检查。GetComponentsInChildren<Text>(true) 可查到当前物体和未启用子物体上的文字。

Color32 的四个通道用 0～255，Color 常用 0～1。ColorUtility.TryParseHtmlString 把 #RRGGBB 等文本解析为 Color，并返回成功与否。Button.targetGraphic 是要变色的图形，colors 返回颜色块（ColorBlock）这个值类型。先取得副本，修改 highlightedColor、pressedColor、disabledColor 等字段后整体赋回。把血条轴心设在左侧，改变 localScale.x 就能让左端固定。整数先转 float 再做当前值除以最大值，否则半血也可能显示为空。
