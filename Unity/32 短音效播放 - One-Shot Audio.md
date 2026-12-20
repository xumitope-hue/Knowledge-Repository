---
domain: Unity
type: concept
status: done
tags: [Unity, 游戏引擎]
---

# 短音效播放/One-Shot Audio

## 只放一次短音效，先把第二个声音排除/Play a Clip Once

准备一个很短的音频文件拖到 Project。给场景里的空物体加 `SoundCheck.cs`，把音频资源指定到脚本的 Clip，确认 Audio Source 的 Play On Awake 关闭、Spatial Blend 为 2D。

确认有且只有一个启用的 Audio Listener，检查 Game 的静音按钮，再按 Play。先听开头一次。保持运行几秒钟，确认它没有每帧重复。

> [!tip]- 结果没对上时，先看这里
> 没听见时先选中音频资源用 Inspector 试听。能试听再查脚本 Clip、音源静音和听者。若叠了两声，先查有几个脚本实例、是否还有其他地方自动播放。

打开菜单、走一步和取得物品都只需短暂声音。播放者是 AudioSource，音频数据是 AudioClip，收听位置由 AudioListener 决定。

## 连接音源与播放/AudioSource and PlayOneShot

Unity 2021.3 中把 wav 拖进 Project。选空对象 → Add Component → Audio Source，取消 Play On Awake，Spatial Blend 放在 2D 一端。检查主相机上有且只有一个启用的 Audio Listener。新建 SoundCheck.cs 挂到同一对象，拖入音效到 clip。

```csharp
using UnityEngine;

[RequireComponent(typeof(AudioSource))]
public class SoundCheck : MonoBehaviour
{
    public AudioClip clip;

    private void Start()
    {
        GetComponent<AudioSource>().PlayOneShot(clip, 0.5f);
    }
}
```

进入 Play 时听到一次声音。第二个参数按比例缩放音源音量，省略时为 1。多次触发可以重叠，放在每帧执行的 Update 里会连续叠声。把调用放在一次动作真正发生的地方。无声时依次检查 clip、AudioSource 的 Mute 和 Volume、Game 页的 Mute Audio、控制台及系统音量。自动测试能证明代码路径被执行，听感需要实际试听。
