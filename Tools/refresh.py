"""Spencer's side only. Preview by default. Never stages, commits or uploads."""
import argparse, hashlib, subprocess
from pathlib import Path
p=argparse.ArgumentParser()
p.add_argument("game",type=Path)
p.add_argument("--apply",action="store_true")
args=p.parse_args()
root=Path(__file__).resolve().parents[1]
game=args.game.resolve()
names=['PROJECT_HANDOFF.md','PROJECT_BRIEF.md','WORLD_STORIES.md','PROJECT_UNDERSTANDING.md',
       'EMILY_ART_RUNDOWN.md','EMILY_VILLAGER_GUIDE.md','EMILY_CLAUDE_STARTER.md',
       'proposals/2026-12-10_claude_living_world_vision_handoff.md']
def git(folder,*params):
    return subprocess.check_output(['git','-C',str(folder),*params],text=True).strip()
if game==root or not (game/'PROJECT_BRIEF.md').is_file(): raise SystemExit('Choose the game checkout.')
dest=root/'Project'
data={}
for name in names:
    path=game/name
    if not path.resolve().is_relative_to(game) or path.is_symlink(): raise SystemExit(name)
    data[name]=path.read_text(encoding='utf-8-sig')
def digest(s): return hashlib.sha256(s.encode()).hexdigest()
manifest=dest/'snapshot.txt'
old={line[66:]:line[:64] for line in manifest.read_text().splitlines()[1:]} if manifest.exists() else {}
changed=[]
for name,s in data.items():
    target=dest/name
    if not target.resolve().is_relative_to(dest.resolve()) or target.is_symlink(): raise SystemExit(name)
    if target.exists():
        current=digest(target.read_text(encoding='utf-8'))
        if current==digest(s): continue
        if old.get(name)!=current: raise SystemExit('Local snapshot edit, review first: '+name)
    changed.append(name)
print('Changed documents:',changed)
if args.apply and changed:
    head=git(game,'rev-parse','HEAD')
    for name in changed:
        target=dest/name
        target.parent.mkdir(exist_ok=True,parents=True)
        target.write_text(data[name],encoding='utf-8',newline='\n')
    manifest.write_text('Working files at game HEAD '+head+' (may include local edits). SHA256 of LF text.\n'+
                        ''.join(digest(s)+'  '+n+'\n' for n,s in data.items()),encoding='utf-8')
    print('Review Project/ for private material and changes before sharing.')
