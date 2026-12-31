#!/usr/bin/env python3
"""Copy shared files from library/ into each skill, so every skill works when it's installed alone.

Usage: python tools/build.py           copy
       python tools/build.py --check   only report problems, for use before publishing

Edit the files in library/, never the copies in skills/*/references or skills/*/scripts.
"""
import re
import shutil
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OTHERS = {"video-shotcraft", "video-use"}  # skills by other people that share our prefix
LIBRARY, SKILLS = ROOT / "library", ROOT / "skills"
CODE = "references/code/"
NEEDS = {
    "video-brand": ["references/skill-map.md"],
    "video-3d": ["references/skill-map.md", "references/3d", CODE + "product-turn.tsx"],
    "video-captions": ["references/skill-map.md", CODE + "vertical-captions.tsx", "scripts/captions.py", "scripts/transcribe.py"],
    "video-clips": ["references/skill-map.md", "references/short-form", "references/creators/steven-bartlett.md", CODE + "vertical-builder.tsx", "scripts/rough_cut.py", "scripts/transcribe.py"],
    "video-color": ["references/color", "scripts/color_check.py", "scripts/color_look.py"],
    "video-cover": ["references/skill-map.md", "references/covers", CODE + "cover.tsx", "scripts/cover_check.py"],
    "video-diagnosis": ["references/skill-map.md", "references/tools.md", "scripts/check_setup.py"],
    "video-director": ["references/skill-map.md", "references/tools.md"],
    "video-edit": ["references/editing", "scripts/pacing.py", "scripts/rough_cut.py", "scripts/transcribe.py"],
    "video-export": ["references/skill-map.md", "scripts/export_video.py"],
    "video-graphics": ["references/skill-map.md", "references/graphics", "references/motion", CODE + "vertical-builder.tsx", CODE + "word-sync.tsx"],
    "video-plan": ["references/skill-map.md", "references/edit-plans", "references/motion", CODE + "word-sync.tsx"],
    "video-review": ["references/skill-map.md", "scripts/pacing.py"],
    "video-script": ["references/openings"],
    "video-setup": ["references/tools.md", "references/full-workflow.md", "scripts/check_setup.py", "scripts/transcribe.py"],
    "video-shorts": ["references/skill-map.md", "references/short-form", CODE + "vertical-builder.tsx", CODE + "vertical-captions.tsx", "scripts/safe_zone.py"],
    "video-sound": ["references/skill-map.md", "references/sound"],
    "video-story": ["references/story"],
    "video-study": ["references/skill-map.md", "references/cinematic", "references/creators", "scripts/pacing.py"],
    "video-youtube": ["references/skill-map.md", "references/cinematic", "references/styles", "references/openings", "references/creators"],
}


def fill(skill, target):
    for item in NEEDS.get(skill, []):
        src, dst = LIBRARY / item, target / item
        dst.parent.mkdir(parents=True, exist_ok=True)
        if src.is_dir():
            shutil.copytree(src, dst, ignore=shutil.ignore_patterns("__pycache__"))
        else:
            shutil.copyfile(src, dst)


def contents(folder):
    return {p.relative_to(folder).as_posix(): p.read_bytes().replace(b"\r\n", b"\n")
            for sub in ("references", "scripts") for p in (folder / sub).rglob("*")
            if p.is_file() and "__pycache__" not in p.parts}


def problems():
    names = {p.name for p in SKILLS.iterdir() if p.is_dir()}
    found = [f"tools/build.py lists {n}, which doesn't exist" for n in NEEDS if n not in names]
    for name in sorted(names):
        folder = SKILLS / name
        with tempfile.TemporaryDirectory() as tmp:
            fill(name, Path(tmp))
            if contents(Path(tmp)) != contents(folder):
                found.append(f"{name}: copies differ from library/. Run python tools/build.py")
        text = (folder / "SKILL.md").read_text(encoding="utf-8")
        head = re.match(r"---\n(.*?)\n---\n", text, re.S)
        fields = dict(line.split(": ", 1) for line in head.group(1).splitlines()) if head else {}
        if fields.get("name") != name:
            found.append(f"{name}: the name in SKILL.md must match the folder")
        if not 0 < len(fields.get("description", "")) <= 1024:
            found.append(f"{name}: the description must have 1 to 1024 characters")
        for doc in folder.rglob("*.md"):
            body = doc.read_text(encoding="utf-8")
            where = doc.relative_to(ROOT).as_posix()
            for path in re.findall(r"(?:references|scripts)/[\w./-]*\w/?", body):
                other = re.search(r"`(video-[\w-]+)` skill[^\n]*?" + re.escape(path), body)
                base = SKILLS / other.group(1) if other and other.group(1) in names else folder
                if not (base / path).exists():
                    found.append(f"{where}: {path} isn't in {base.name}")
            for path in re.findall(r"`(\.\./[\w./-]+)`", body):
                if not (doc.parent / path).exists():
                    found.append(f"{where}: {path} is missing")
            for other in re.findall(r"[/`](video-[\w-]+)`", body):
                if other not in names | OTHERS:
                    found.append(f"{where}: there's no skill called {other}")
    return found


def main():
    if "--check" not in sys.argv:
        for folder in SKILLS.iterdir():
            for sub in ("references", "scripts"):
                shutil.rmtree(folder / sub, ignore_errors=True)
            fill(folder.name, folder)
    found = problems()
    print("\n".join(found) if found else "Every skill is complete.")
    sys.exit(bool(found))


if __name__ == "__main__":
    main()
