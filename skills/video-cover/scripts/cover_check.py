#!/usr/bin/env python3
"""Check a thumbnail or Reel cover at the sizes people see, or find frames in a video for one.

Usage: python cover_check.py COVER.png    writes COVER-cover-check.png
       python cover_check.py VIDEO.mp4    writes VIDEO-cover-frames.png, a sheet of 12 frames

A horizontal image is checked as a YouTube thumbnail and a vertical one as a Reel cover.
The original isn't changed. Needs FFmpeg.
"""
import argparse
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

IMAGES = {".png", ".jpg", ".jpeg", ".webp", ".bmp"}


def run(cmd):
    return subprocess.run(cmd, capture_output=True, text=True, errors="replace")


def ffmpeg(args, out):
    done = run(["ffmpeg", "-y", "-v", "error", *args, str(out)])
    if done.returncode or not Path(out).exists():
        sys.exit("FFmpeg couldn't make the picture.\n" + done.stderr[-400:])


def check_image(src, w, h):
    out = src.with_name(f"{src.stem}-cover-check.png")
    ratio = w / h
    if w > h:
        if abs(ratio - 16 / 9) > 0.02:
            print(f"Shape: {w} x {h} isn't 16:9, so YouTube will add bars or crop it.")
        if w < 1280:
            print(f"Size: {w} wide is small. YouTube recommends 3840 x 2160.")
        # Large, phone feed, suggested videos, very small. The dark box is where the length appears.
        sizes = (640, 360, 168, 120)
        parts = [f"[0:v]format=rgb24,split={len(sizes)}" + "".join(f"[a{i}]" for i in range(len(sizes)))]
        for i, s in enumerate(sizes):
            parts.append(f"[a{i}]scale={s}:-2:flags=area,setsar=1,drawbox=x=iw*0.86:y=ih*0.86:w=iw*0.12:h=ih*0.11:color=black@0.8:t=fill,pad=iw+24:384:12:12:color=0x808080[b{i}]")
        parts.append("".join(f"[b{i}]" for i in range(len(sizes))) + f"hstack=inputs={len(sizes)}[o]")
        print("Left to right: large, phone feed, suggested videos, very small.")
        print("The dark box is roughly where YouTube shows the length. Keep words and faces out of it.")
    else:
        if h <= w * 4 / 3:
            sys.exit("This image is too short for a Reel cover. Use 1080 x 1920.")
        if abs(ratio - 9 / 16) > 0.01:
            print(f"Shape: {w} x {h} isn't 9:16, so Instagram will crop it or add bars.")
        if w < 1080:
            print(f"Size: {w} wide is small. Use 1080 x 1920.")
        crop = "crop=iw:min(ih\\,iw*4/3)"
        shade = "color=red@0.4:t=fill"
        parts = [
            "[0:v]format=rgb24,split=3[a][b][c]",
            f"[a]scale=360:-2:flags=area,setsar=1,drawbox=x=0:y=0:w=iw:h=(ih-iw*4/3)/2:{shade},drawbox=x=0:y=ih-(ih-iw*4/3)/2:w=iw:h=(ih-iw*4/3)/2:{shade},pad=iw+24:664:12:12:color=0x808080[x]",
            f"[b]{crop},scale=360:-2:flags=area,setsar=1,pad=iw+24:664:12:12:color=0x808080[y]",
            f"[c]{crop},scale=124:-2:flags=area,setsar=1,pad=iw+24:664:12:12:color=0x808080[z]",
            "[x][y][z]hstack=inputs=3[o]",
        ]
        print("Left to right: the whole cover with the cut areas in red, the profile grid, the grid at phone size.")
    ffmpeg(["-i", str(src), "-filter_complex", ";".join(parts), "-map", "[o]", "-frames:v", "1"], out)
    print(f"Open it and look: {out}")


def check_video(src, length, vertical):
    out = src.with_name(f"{src.stem}-cover-frames.png")
    width = 200 if vertical else 320
    times = [length * (i + 0.5) / 12 for i in range(12)]
    with tempfile.TemporaryDirectory() as tmp:
        for i, t in enumerate(times):
            # Out of the next few frames, FFmpeg keeps the most typical one, which avoids most odd ones.
            ffmpeg(["-ss", f"{t:.2f}", "-i", str(src), "-vf", f"thumbnail=12,scale={width}:-2,setsar=1", "-frames:v", "1"], Path(tmp) / f"{i:02d}.png")
        cols = "6x2" if vertical else "4x3"
        ffmpeg(["-i", str(Path(tmp) / "%02d.png"), "-vf", f"tile={cols}:padding=6:color=0x808080", "-frames:v", "1"], out)
    print("Frames, left to right and top to bottom, near these seconds:")
    print("  " + ", ".join(f"{t:.1f}" for t in times))
    print(f"Sheet: {out}")
    print("To save one at full size: ffmpeg -ss SECONDS -i VIDEO -frames:v 1 frame.png")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("file")
    a = ap.parse_args()
    if not (shutil.which("ffmpeg") and shutil.which("ffprobe")):
        sys.exit("FFmpeg isn't installed. Run /video-setup.")
    src = Path(a.file).resolve()
    if not src.is_file():
        sys.exit(f"File not found: {src}")
    probe = run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height:stream_side_data=rotation:format=duration", "-of", "json", str(src)])
    data = json.loads(probe.stdout or "{}")
    if not data.get("streams"):
        sys.exit("This file has no picture.")
    s = data["streams"][0]
    w, h = s["width"], s["height"]
    if src.suffix.lower() in IMAGES:
        check_image(src, w, h)
        return
    turn = next((d["rotation"] for d in s.get("side_data_list", []) if "rotation" in d), 0)
    if abs(int(turn)) % 180 == 90:
        w, h = h, w
    length = float(data.get("format", {}).get("duration") or 0)
    if length < 1:
        sys.exit("This video is too short to choose from.")
    check_video(src, length, h > w)


if __name__ == "__main__":
    main()
