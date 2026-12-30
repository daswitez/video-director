#!/usr/bin/env python3
"""Draw a guide over a vertical frame or video to show what the app's buttons may cover.

Usage: python safe_zone.py FRAME_OR_VIDEO [--at SECONDS]

Writes NAME-safe-zone.png beside the file. The original isn't changed. Needs FFmpeg.
Margins are the widely reported Instagram Reels ad guidance: 14% top, 35% bottom, 6% each side.
"""
import argparse
import json
import shutil
import subprocess
import sys
from pathlib import Path

TOP, BOTTOM, SIDE = 0.14, 0.35, 0.06


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("file")
    ap.add_argument("--at", type=float, default=0, help="second of the video to check")
    a = ap.parse_args()
    if not (shutil.which("ffmpeg") and shutil.which("ffprobe")):
        sys.exit("FFmpeg isn't installed. Run /video-setup.")
    src = Path(a.file).resolve()
    if not src.is_file():
        sys.exit(f"File not found: {src}")

    probe = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height", "-of", "json", str(src)], capture_output=True, text=True)
    streams = json.loads(probe.stdout or "{}").get("streams")
    if not streams:
        sys.exit("This file has no picture.")
    if streams[0]["width"] >= streams[0]["height"]:
        print("Note: this isn't vertical, so the guide won't mean much.")

    shade = "color=red@0.35:t=fill"
    mid = f"y=ih*{TOP}:h=ih*{1 - TOP - BOTTOM}"
    boxes = ",".join([
        f"drawbox=x=0:y=0:w=iw:h=ih*{TOP}:{shade}",
        f"drawbox=x=0:y=ih*{1 - BOTTOM}:w=iw:h=ih*{BOTTOM}:{shade}",
        f"drawbox=x=0:{mid}:w=iw*{SIDE}:{shade}",
        f"drawbox=x=iw*{1 - SIDE}:{mid}:w=iw*{SIDE}:{shade}",
    ])
    out = src.with_name(f"{src.stem}-safe-zone.png")
    seek = ["-ss", str(a.at)] if a.at else []
    done = subprocess.run(["ffmpeg", "-y", "-v", "error", *seek, "-i", str(src), "-vf", f"format=rgb24,{boxes}", "-frames:v", "1", str(out)], capture_output=True, text=True, errors="replace")
    if done.returncode or not out.exists():
        sys.exit("FFmpeg couldn't read a frame there.\n" + done.stderr[-400:])
    print(f"Keep text out of the red areas, and the eyes and mouth if you can: {out}")


if __name__ == "__main__":
    main()
