# Emily's first villager in Blender

Written by Claude on November 26, 2026. You can read this yourself or give it to your Claude. The numbers are **starting targets from general game-art practice**. They have not been tested in this game or on any particular computer, and they don't promise it won't lag.

## The short answer

**Aim for about 10,000 triangles for one complete villager up close**, counting body, clothes, hair and anything worn. Anywhere from 8,000 to 15,000 is fine. Treat 15,000 as your ceiling for now.

- A game counts **triangles**, not Blender faces. A four-sided face (a "quad") is 2 triangles. So 10,000 triangles is roughly 5,000 quads.
- To see the count: in the 3D view, open the **Viewport Overlays** dropdown (the arrow beside the two overlapping circles, top right) and tick **Statistics**. Read the **Triangles** line. With nothing in Edit Mode, select your villager's parts to count them.
- The count can leave out what a modifier adds until it is applied, or differ with modifier settings. To be sure, export a copy or apply the modifiers on a copy and check that.
- Keep **Subdivision Surface** off or at 0 on the game version. Each level multiplies the faces by about 4.

## Why 200 villagers is manageable to plan for

Games swap in simpler versions as people get farther away. These are called **LODs** ("levels of detail").

| Version | Seen | Triangles |
|---|---|---|
| LOD0 | close up | about 10,000 |
| LOD1 | a few houses away | about 5,000 |
| LOD2 | across the square | about 2,000 |
| LOD3 | far away | about 500 to 800 |

All 200 at full detail would be about 2 million triangles. With LODs, usually only some are at full detail. **Make only LOD0 for now.** The others come after you like the villager.

Triangles are only part of the cost. These can matter as much or more with a crowd:

- **Materials:** aim for **1, at most 2**, per villager.
- **Separate pieces:** separate shirt, hair and so on are useful while you work and for variety. How they get combined in the game is a later technical step.
- **Textures:** one shared sheet of 2048 × 2048 pixels is a good start.
- **Moving the skeleton:** every animated person costs something, however simple the model is.
- **Hair and cloth:** use solid, chunky hair shapes. Avoid strand hair, many see-through layers and cloth simulation.
- **Shadows and scenery** also use up the budget.

The real answer comes from a test: put 200 copies in Unreal, animated and dressed, and measure it. Copies that all share one model are an easier test than 200 varied people.

## Where to spend triangles

A rough split of 10,000. It's a guide, so move it around.

| Part | Triangles |
|---|---|
| Head and face | 2,000 to 2,500 |
| Hair | 1,000 to 1,500 |
| Hands (both) | 1,500 |
| Torso, arms and legs with clothes | 3,500 to 4,000 |
| Feet or boots | 600 |
| Belt, pouch, apron and small things | 500 to 1,000 |

- Spend them on the **outline** (the shape you see against the background) and on places that **bend**.
- Paint small things such as stitches, buttons, wrinkles and wood grain into the texture. Don't model them.
- Delete body skin that is always hidden under clothes. Keep an untouched copy of the full body for other outfits.

## Fitting the game's test skeleton

The project has a plain test figure with a skeleton (a "rig": the bones that move a body) and 141 rough motions. **Ask Spencer for `Simulation_Rig.blend`** (in the project's `rig\out` folder) and model around it. Use the `.blend` rather than the `.fbx`: the FBX holds no motions, and importing it into Blender changes how the skeleton's scale and bone lengths appear. It is a test rig, so it may change later.

**What it's good for:** modelling to size, attaching your villager and watching it move. **What it isn't ready for:** comfortable hand animation. It has no easy posing handles, and its motions have a keyframe on every frame, which makes them tedious to edit.

**First, when you open it:**
- Save your own copy under a new name and work only in that. Back it up.
- It opens playing a standing motion. To model, click the skeleton, open the **Armature data** tab (the little stick-figure icon in Properties), and under **Pose** choose **Rest Position**. The arms go out level.
- To watch motions later, switch back to **Pose Position**. Then, with the skeleton selected, open a **Dope Sheet** editor, switch it to **Action Editor**, pick a motion such as `Walk` from the list, and press Space. If nothing moves, check the action slot beside the name. Set the timeline's end frame to fit the motion.
- Hide the blocky figure when it gets in your way.

**When attaching your villager:**
- In Rest Position and Object Mode, click your mesh, Shift-click the skeleton, press **Ctrl+P**, and choose **With Automatic Weights**.
- Then, in Weight Paint mode, use **Weights > Limit Total** (4), followed by **Normalize All** with all bone groups included. Test the poses again afterward.
- Check **wrists, forearms, upper arms and thighs** carefully. The skeleton has extra "twist" bones there, and many of the motions rotate them.

**About the skeleton:**

- Height: **178 cm**. This is for one test adult. People should vary later, and that will need testing.
- Pose: build in the **same resting pose as the rig**, with the arms held out level.
- Facing: the character faces **Blender's -Y**, so you see the face in Front view (number pad 1).
- Units: the rig is set up in **centimetres**. Check the size against it before you model much.
- Don't move, rename or delete its bones. Fit your mesh to them.
- It has finger bones but **no face bones**. Facial expressions aren't set up yet.
- The plain blocky body on it is only a stand-in.

## Steps for a first villager

1. **Pick one person**, for example a baker. Write one line about their life.
2. **Draw a front and side view**, even roughly. Drag the pictures into Blender as references.
3. **Block it out** with simple shapes. Check the proportions and outline from far away.
4. **Model one half** using the **Mirror** modifier, which copies it to the other side.
5. **Add bend loops:** put about **3 edge loops** (rings of edges) around elbows, knees and finger joints. Give shoulders, hips and wrists clean, even loops too.
6. **Use mostly quads.** They are easier to edit and usually bend more predictably.
7. **Check the mesh:** no accidental doubled points, hidden faces inside, or inside-out faces. In Edit Mode, select all, then use **Merge by Distance** (press M) and **Recalculate Outside** (Shift+N). Check the result, since merging can join things you meant to keep apart.
8. **Apply scale and rotation** (Ctrl+A) on your mesh while it is in Object Mode, before rigging. Leave the supplied rig as it is.
9. **UV unwrap**, which means laying the surface flat so you can paint it.
10. **Add colour** with simple flat colours first.
11. **Rig it:** attach the mesh to the skeleton. Blender's **With Automatic Weights** is a first pass that usually needs fixing. For game use, plan on no more than 4 bones affecting any one point.
12. **Test poses:** arms down, arms up, sitting, deep knee bend and a fist. Fix whatever collapses or pokes through.

Don't expect all of this in one go. **Steps 1 to 3 are a good first session.** Rigging is often the hardest part for beginners, and it's fine to get help with it.

## If you sculpt

A sculpt can have millions of triangles. It can't go into a crowd like that. You would build a new low-detail mesh over it (**retopology**). For a first villager, modelling directly with simple shapes is easier. The **Decimate** modifier cuts the count quickly but leaves messy shapes that can bend badly, so don't rely on it for the close-up version.

## Trying the painterly look

This is one direction being explored, not a settled style.

- Let **painted colour** carry the detail: soft shading, worn edges, patches and stains.
- Keep **shapes clear and a little chunky** so a baker and a farmhand can be told apart at a distance.
- Check your villager **small on screen** and in **both bright and dim light**.
- Make parts you could **mix and match** later: heads, hair, tops, bottoms, boots, aprons and bags. A few good pieces with colour changes can make many different villagers.

## Good habits

- Save numbered copies often: `baker_01.blend`, `baker_02.blend`.
- Name your objects (`baker_shirt`, `baker_hair`), not `Cube.014`.
- Keep an editable copy before applying modifiers or joining pieces.
- If you use downloaded models or textures, note where they came from and what use their licence allows.
- Ask your Claude about **one step at a time**, tell it your Blender version, and send screenshots when something looks wrong.

## Bring back to Spencer

A front, side and three-quarter screenshot, a **wireframe** picture (showing the edges), the triangle count, and what you enjoyed or got stuck on.
