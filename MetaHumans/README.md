# Matching a character

A name such as **AverageFemale_Head01** identifies the whole pairing. There are four builds (Average, Heavyset, Short and Tall), two body categories and two head variants each. The Baker uses AverageFemale_Head01. The Guard uses AverageMale_Head01. TallFemale_head01 has a lowercase h in some export names.

- **Bodies/** contains skeletal FBX files and [Unreal source paths](Bodies/bodies.json). A body FBX alone lacks the face.
- **Studies/Outfits** at the repository root contains eight additional body-type exports. Studies/Wardrobe and Studies/Peasants contain clothing experiments. These are examples. Test fit and movement before reuse.
- Blender studies are artistic references. Keep face and body skeletons, bone names, weights and scale intact on a working copy. Check shoulders, neck, jaw, eyes, sleeves and hem in motion. Material appearance can differ in Unreal.
- Unreal DNA contains rig data used by Unreal. A DNA .uasset cannot be opened as a standalone .dna file in Blender. Keep the face and body matched to their original character. Avoid editing installed engine plugins.

## Ready to work

[Choose one of 16 Blender references](../Blender). For each one, **Faces/** contains the matching skeletal FBX and [source paths](Faces/faces.json). Unreal exported the high-detail faces for these references. For original character assets including DNA and additional detail levels, see [Unreal](../Unreal). The full character directory is included. The rest of the sample plugin and its maps are outside this handoff.
