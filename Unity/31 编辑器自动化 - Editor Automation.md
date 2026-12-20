---
domain: Unity
type: concept
status: done
tags: [Unity, 游戏引擎]
---

# 编辑器自动化/Editor Automation

## 先做一个只读名字的菜单/Create a Read-Only Menu Command

先在练习场景按 Ctrl+S，记下保存名。按下面的目录建 `SampleMenu.cs`，写完等编译结束。保持在编辑状态，打开顶栏的 `Tools > Practice > Read Scene`。

看 Console，读到的应是当前活动场景名。再打开另一张已经保存的场景运行一次。现在可以确认菜单读的是哪张场景，再考虑让它往场景里放物体。

> [!tip]- 结果没对上时，先看这里
> 菜单没出现时先看第一条编译错误，再核对文件目录、方法是否标为 static、MenuItem 中的路径。若显示空名称，检查场景是否从未保存。

一组场景操作需要反复执行，最容易出错的是忘记绑定引用或保存。可以把相同动作写进编辑器工具，让默认值和验证条件可以重复使用。以下适用于 Unity 2021.3。只在编辑器运行的脚本放 Editor 目录，有程序集定义时，还要在单独的程序集定义里只包含 Editor。

## 菜单入口和场景保存/Menu Items and Scene Saving

在练习工程的 Assets/Editor 下创建 SampleMenu.cs。等待编译后点击 Tools → Practice → Read Scene，Console 显示当前活动场景的名字。

```csharp
using UnityEditor;
using UnityEngine;
using UnityEngine.SceneManagement;

public static class SampleMenu
{
    [MenuItem("Tools/Practice/Read Scene")]
    public static void ReadScene()
    {
        Debug.Log(SceneManager.GetActiveScene().name);
    }
}
```

MenuItem 给静态方法注册菜单入口。编辑器批处理可通过 -executeMethod 加完整类型名和方法名调用静态方法，命令行要指定工程和日志。Application.isBatchMode 区分无人值守和交互式启动。交互式替换已有场景之前用 EditorUtility.DisplayDialog 说明覆盖范围，检查返回值。EditorSceneManager.SaveCurrentModifiedScenesIfUserWantsTo() 返回 false 时应终止新建。

EditorSceneManager.NewScene(NewSceneSetup.EmptyScene, NewSceneMode.Single) 新建空场景并替换当前打开的场景。先准备资源，创建 GameObject、添加组件，最后把引用赋给序列化字段。EditorSceneManager.SaveScene 接收场景和 Assets 下的 .unity 路径，检查 bool 结果。AssetDatabase.SaveAssets 负责写资产改动，两次保存的对象不同。常见错误是只保存了 Tile 资源而未保存场景引用。

## 导入精灵和创建瓦片/Importing Sprites and Creating Tiles

在 Project 选一张 PNG，Inspector 设 Texture Type 为 Sprite (2D and UI)，Sprite Mode 为 Single。Pixels Per Unit 为 128 时，128 像素对应 1 个世界单位。透明边缘勾 Alpha Is Transparency，点 Apply。若地图出现边缘污染，检查压缩、过滤和 Mip Maps。选择一张 Tile，确认 Sprite 槽位及 Collider Type。

自动化时 AssetImporter.GetAtPath 按项目内路径取导入器，确认是 TextureImporter 后才改变 spritePixelsPerUnit、textureType、spriteImportMode、filterMode、textureCompression 和 mipmapEnabled。SaveAndReimport 应用配置并重新导入，然后用 AssetDatabase.LoadAssetAtPath<Sprite> 加载。路径不对或类型不符可能得到 null。

Tile 继承 ScriptableObject。先尝试读取现有 Tile，缺少时才调用 ScriptableObject.CreateInstance<Tile>()、AssetDatabase.CreateAsset。写入 sprite 和 colliderType，调用 EditorUtility.SetDirty 后保存。复用原资产能保留引用，避免每次重建都覆盖别人的资源。磁盘上的 .meta 保存资源标识，移动文件时一起保留。

## 程序集边界/Assembly Definitions

程序集定义（Assembly Definition，.asmdef）决定目录下哪些脚本一起编译、能够引用哪些程序集。右键 Project → Create → Assembly Definition，选中后在 Inspector 设置 Assembly Definition References。子目录里更近的定义会接管自己的脚本。编辑器工具单向引用运行时代码，运行时代码不引用 UnityEditor。设置 Include Platforms 只含 Editor 后点 Apply。

包名、程序集名和命名空间可能不同。安装的 Unity UI 包名为 com.unity.ugui，2021.3 的包内程序集是 UnityEngine.UI。遇到 CS0246，先确认类已存在、拼写正确，再查命名空间和程序集引用。改完看 Console 第一条错误是否消失。
