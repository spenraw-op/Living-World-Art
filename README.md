# Living World · Emily’s art studio

[Start a piece](#start-a-piece) · [Current session](SESSION.md) · [Game goals](Project/PROJECT_BRIEF.md) · [For your AI](AGENTS.md) · [16 Blender models](Blender/README.md) · [Unreal source](Unreal/README.md)

| Baker | Guard |
| --- | --- |
| ![Baker](Studies/Baker/Previews/Portrait.png) | ![Guard](Studies/Guard/Previews/Portrait.png) |
| [Open the Baker folder](Studies/Baker) | [Open the Guard folder](Studies/Guard) |

## What are we making?

Spencer wants a world where people live their own lives even when the player is somewhere else. A resident who goes home early might miss news at the inn, then make a different choice tomorrow. The player lives under the same rules. The simulation runs in Rust. Unreal is where the player should eventually be able to walk among those people and join a conversation.

For art, try asking what a player can read from across the street, then what they notice up close. Can they tell who has been working? When someone stops talking, can they see whether she looks worried or amused? A patched apron, a different posture and a clear view of the eyebrows can each tell part of that story. These are prompts for exploration. No final look has been selected here.

## Start a piece

1. Accept the private GitHub invitation. In GitHub Desktop choose **File → Clone repository**, select **spenraw-op/Living-World-Art**, and clone. Let large files finish downloading. If prompted, initialize Git LFS, which stores the larger art files. A full copy needs several GB.
2. In Blender 5.3 open **Studies/Baker/D - Baker.blend** or **Studies/Guard/D - Guard.blend**. Press Space to preview the study. For a plain reference see [the character guide](MetaHumans/README.md).
3. Choose **File → Save As** immediately and save under [Emily](Emily). Keep the original as a reference. Try changing one thing, such as the apron, and check the whole figure and the face in motion.
4. Save, reopen the copy, then check GitHub Desktop’s changed files. Select only your work and notes, write a short summary, commit and **Push origin**. Fetch and pull before your next session. If two people changed one Blender file, keep both copies and resolve together.
5. When you want feedback, add a preview and notes to [Ready-for-Unreal](Ready-for-Unreal). Uploading here leaves the game untouched.

## Give your AI the background

Open this folder in an assistant with access to the private repository, or paste this request into your connected assistant.

> Read AGENTS.md, SESSION.md and the project handoff. Tell me what we’re making and what I last worked on. Help me take one step in Blender. When we finish, record my choices, file path and next step in the session notes.

[Emily’s art brief](Project/EMILY_ART_RUNDOWN.md) and [stories](Project/WORLD_STORIES.md) are good starting points. [Latest game handoff in this copy](Project/PROJECT_HANDOFF.md) and [vision](Project/proposals/2026-12-10_claude_living_world_vision_handoff.md) cover the wider direction. Older guides are historical, including their suggested triangle counts. Some links in those copies point to material kept in the private game repository.

**For Spencer.** From this art checkout, run `python Tools/refresh.py "../Living World"` to preview changed documents. Add `--apply` to refresh the eight selected files, review the Project diff, then commit and push. This is a manual snapshot. Emily’s AI can maintain the studio notes when granted write access. No game access or automatic publishing is configured.

**Private project use.** Keep these assets within the Living World team. See the [Fab license](https://www.fab.com/eula) and [Epic sample documentation](https://dev.epicgames.com/documentation/metahuman/getting-started-with-metahuman-crowds-in-unreal-engine?application_version=5.8). Keep source assets out of public uploads and AI training.

