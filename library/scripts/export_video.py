#!/usr/bin/env python3
"""Make a delivery file with even loudness, then check it.

Usage: python export_video.py MASTER --for vertical|youtube [--quality 18] [--out FILE]

Writes a new MP4 beside the master. Never overwrites, crops or stretches. Needs FFmpeg.
"""
import argparse
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

TARGET = "I=-14:TP=-1:LRA=11"


def run(command):
    done = subprocess.run(command, capture_output=True, text=True, errors="replace")
    if done.returncode:
        sys.exit("FFmpeg failed:\n" + done.stderr[-800:])
    return done


def probe(path):
    data = json.loads(run(["ffprobe", "-v", "error", "-show_format", "-show_streams", "-of", "json", str(path)]).stdout)
    video = next((s for s in data["streams"] if s["codec_type"] == "video"), None)
    if not video:
        sys.exit("This file has no video.")
    width, height = video["width"], video["height"]
    turn = next((d["rotation"] for d in video.get("side_data_list", []) if "rotation" in d), 0)
    if abs(int(turn)) % 180 == 90:  # phones store vertical video sideways with a flag
        width, height = height, width
    return width, height, float(data["format"]["duration"]), any(s["codec_type"] == "audio" for s in data["streams"])


def loudness(path):
    log = run(["ffmpeg", "-hide_banner", "-i", str(path), "-vn", "-af", f"loudnorm={TARGET}:print_format=json", "-f", "null", "-"]).stderr
    return json.loads(re.findall(r"\{[^{}]+\}", log)[-1])


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("master")
    ap.add_argument("--for", dest="kind", choices=["vertical", "youtube"], required=True)
    ap.add_argument("--quality", type=int, default=18, help="lower is better and larger, 16 to 23 is sensible")
    ap.add_argument("--out")
    a = ap.parse_args()
    if not (shutil.which("ffmpeg") and shutil.which("ffprobe")):
        sys.exit("FFmpeg isn't installed. Run /video-setup.")
    src = Path(a.master).resolve()
    if not src.is_file():
        sys.exit(f"File not found: {src}")

    width, height, length, sound = probe(src)
    wanted = 9 / 16 if a.kind == "vertical" else 16 / 9
    if abs(width / height - wanted) > 0.02:
        sys.exit(f"This video is {width}x{height}, which isn't the shape for {a.kind}. It needs a new layout first, so nothing was exported.")
    out = Path(a.out).resolve() if a.out else src.with_name(f"{src.stem}_{a.kind}.mp4")
    if out.exists():
        sys.exit(f"{out.name} already exists. Choose another name with --out.")

    size = "scale=1080:1920:flags=lanczos," if a.kind == "vertical" else ""
    command = ["ffmpeg", "-n", "-v", "error", "-i", str(src), "-map", "0:v:0", "-map", "0:a:0?", "-vf", f"{size}setsar=1,format=yuv420p",
               "-c:v", "libx264", "-preset", "slow", "-crf", str(a.quality), "-movflags", "+faststart"]
    silent = False
    if sound:
        m = loudness(src)
        silent = m["input_i"] in ("-inf", "inf")
        if not silent:
            command += ["-af", f"loudnorm={TARGET}:linear=true:measured_I={m['input_i']}:measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}"
                               f":measured_thresh={m['input_thresh']}:offset={m['target_offset']}"]
        command += ["-c:a", "aac", "-b:a", "256k", "-ar", "48000"]
    run([*command, str(out)])

    w, h, after, has_sound = probe(out)
    print(f"Saved: {out}")
    print(f"  {w}x{h}, {after:.1f} s, {out.stat().st_size / 1e6:.1f} MB")
    problems = []
    if abs(after - length) > 0.2:
        problems.append(f"length changed from {length:.1f} s to {after:.1f} s")
    if not sound:
        problems.append("there's no sound track")
    elif silent:
        problems.append("the sound track is silent")
    elif not has_sound:
        problems.append("sound was lost")
    else:
        m = loudness(out)
        print(f"  loudness {m['input_i']} LUFS, peak {m['input_tp']} dBTP")
        if abs(float(m["input_i"]) + 14) > 1.5:
            problems.append("loudness is far from -14 LUFS")
    print("  Check: " + ("; ".join(problems) if problems else "size, length and sound are fine. Now watch and listen to it."))


if __name__ == "__main__":
    main()
