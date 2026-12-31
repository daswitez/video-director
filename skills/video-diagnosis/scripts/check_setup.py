#!/usr/bin/env python3
"""Show which video tools are installed here. Reads only: installs and changes nothing.

Usage: python check_setup.py [project folder]
"""
import importlib.util
import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

for stream in (sys.stdout, sys.stderr):
    if hasattr(stream, "reconfigure"):
        stream.reconfigure(encoding="utf-8", errors="replace")  # Windows consoles default to cp1252


def version(command, *args):
    path = shutil.which(command)
    if not path:
        return None
    try:
        done = subprocess.run([path, *args], capture_output=True, text=True, errors="replace", timeout=20)
        text = (done.stdout or done.stderr).strip()
        return text.splitlines()[0][:80] if text else "found"
    except (OSError, subprocess.SubprocessError):
        return "found, but it didn't answer"


def packages(root):
    """package.json files near the project, without entering node_modules."""
    found = {}
    for base, dirs, files in os.walk(root):
        depth = len(Path(base).relative_to(root).parts)
        dirs[:] = [] if depth >= 3 else [d for d in dirs if d not in ("node_modules", ".git", "dist", "out")]
        if "package.json" in files:
            try:
                data = json.loads((Path(base) / "package.json").read_text(encoding="utf-8"))
                found[base] = {**data.get("dependencies", {}), **data.get("devDependencies", {})}
            except (OSError, ValueError, AttributeError, TypeError):
                continue
    return found


def skills(root):
    names = set()
    home = Path.home()
    for folder in (root / ".claude/skills", root / ".agents/skills", home / ".claude/skills", home / ".agents/skills"):
        try:
            names.update(p.parent.name for p in folder.glob("*/SKILL.md"))
        except OSError:
            continue
    return sorted(names)


def main():
    root = Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()
    if not root.is_dir():
        sys.exit(f"Not a folder: {root}")

    print("TOOLS")
    node = version("node", "--version")
    rows = [
        ("Node.js", node),
        ("FFmpeg", version("ffmpeg", "-version")),
        ("ffprobe", version("ffprobe", "-version")),
        ("Python", sys.version.split()[0]),
        ("Whisper (whisper.cpp)", version("whisper-cli", "--help") and "found"),
        ("Whisper (Python)", version("whisper", "--help") and "found"),
        ("faster-whisper", importlib.util.find_spec("faster_whisper") and "found"),
        ("WhisperX", shutil.which("whisperx") and "found"),
        ("Blender", version("blender", "--version")),
        ("NVIDIA GPU", version("nvidia-smi", "--query-gpu=name", "--format=csv,noheader")),
    ]
    for name, value in rows:
        print(f"  {'yes' if value else 'no ':3}  {name:24}{value or ''}")
    match = re.match(r"v?(\d+)\.(\d+)", node or "")
    if match and (int(match[1]), int(match[2])) < (22, 20):
        print("       HyperFrames and the skills installer need a newer Node. Install 22.20 or later.")

    print("\nPROJECT", root)
    shown = False
    for folder, deps in packages(root).items():
        used = [f"{n} {v}" for n, v in deps.items() if n in ("remotion", "@remotion/three", "three", "hyperframes", "gsap", "@remotion/install-whisper-cpp")]
        if used:
            shown = True
            print(f"  {os.path.relpath(folder, root)}: {', '.join(used)}")
    if not shown:
        print("  No Remotion or HyperFrames project found.")

    names = skills(root)
    print(f"\nSKILLS ({len(names)})")
    print("  " + (", ".join(names) if names else "none found"))
    print("\nA 'no' isn't a problem unless the job needs it. Apps installed outside PATH may not show.")
    print("Links are in references/tools.md, in the video-setup skill.")


if __name__ == "__main__":
    main()
