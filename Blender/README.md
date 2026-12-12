# Choose a fitting model

These are Blender 5.3 files for sculpting clothes and planning silhouettes. Open one, then use **File → Save As** in Emily/ before working. Each has the original exported face and body on separate skeletons. These are untextured fitting references. For a dressed character with a motion preview, start with the [Baker](../Studies/Baker) or [Guard](../Studies/Guard).

| Build | Female 01 | Female 02 | Male 01 | Male 02 |
| --- | --- | --- | --- | --- |
| Average | [Blend](AverageFemale_Head01.blend) | [Blend](AverageFemale_Head02.blend) | [Blend](AverageMale_Head01.blend) | [Blend](AverageMale_Head02.blend) |
| Heavyset | [Blend](HeavysetFemale_Head01.blend) | [Blend](HeavysetFemale_Head02.blend) | [Blend](HeavysetMale_Head01.blend) | [Blend](HeavysetMale_Head02.blend) |
| Short | [Blend](ShortFemale_Head01.blend) | [Blend](ShortFemale_Head02.blend) | [Blend](ShortMale_Head01.blend) | [Blend](ShortMale_Head02.blend) |
| Tall | [Blend](TallFemale_head01.blend) | [Blend](TallFemale_head02.blend) | [Blend](TallMale_Head01.blend) | [Blend](TallMale_Head02.blend) |

The skeleton objects start hidden. In the 3D viewport turn on overlays with Shift+Alt+Z, then press Alt+H to show hidden objects. Keep the rest pose on a reference copy. Use separate meshes for new clothes. Before sending a piece for testing, include which model you used and a front, side and bending view if available.

**What was checked** — Each file reopened with two meshes and two skeletons. The two neck joints and head joint matched within 0.001 mm in the rest pose. See [measurements in metres](checks.json). This checks placement only. The files do not reproduce Unreal’s live facial controls, materials or cloth physics. Test animation and deformation separately.

[FBX sources](../MetaHumans) · [Unreal originals](../Unreal) · [Start a handoff](../Ready-for-Unreal)
