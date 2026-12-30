#!/usr/bin/env python3
"""Estimate the pacing of a video and make a sheet of frames to look at.

Usage: python pacing.py VIDEO [--start 0] [--length 180] [--threshold 0.3] [--out FOLDER]

Writes sheet.jpg and pacing.json to a new folder. Never changes the video. Needs FFmpeg.
Cuts are estimates: slow dissolves are missed, and flashes or fast movement can count as cuts.
"""
import argparse
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

for stream in (sys.stdout, sys.stderr):
    if hasattr(stream, "reconfigure"):
        stream.reconfigure(encoding="utf-8", errors="replace")

COLUMNS, ROWS = 5, 6  # 30 frames stay readable in one image
MIN_GAP = 0.2         # seconds; closer detections are usually one cut or a flash


def run(command):
    done = subprocess.run(command, capture_output=True, text=True, errors="replace")
    if done.returncode:
        sys.exit("FFmpeg failed:\n" + done.stderr[-800:])
    return done


def clock(seconds):
    return f"{int(seconds // 60)}:{int(seconds % 60):02d}"


def new_folder(path):
    candidate, n = path, 2
    while candidate.exists():
        candidate, n = path.with_name(f"{path.name}-{n}"), n + 1
    candidate.mkdir(parents=True)
    return candidate


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("video")
    ap.add_argument("--start", type=float, default=0)
    ap.add_argument("--length", type=float, default=180, help="seconds to analyze, 0 for all")
    ap.add_argument("--threshold", type=float, default=0.3, help="lower finds more cuts")
    ap.add_argument("--out")
    a = ap.parse_args()

    for tool in ("ffmpeg", "ffprobe"):
        if not shutil.which(tool):
            sys.exit(f"{tool} isn't installed. Run /video-setup.")
    video = Path(a.video).resolve()
    if not video.is_file():
        sys.exit(f"File not found: {video}")

    info = json.loads(run(["ffprobe", "-v", "error", "-show_format", "-show_streams", "-of", "json", str(video)]).stdout)
    picture = next((s for s in info["streams"] if s["codec_type"] == "video"), None)
    if not picture:
        sys.exit("This file has no video.")
    sound = any(s["codec_type"] == "audio" for s in info["streams"])
    total = float(info["format"].get("duration") or 0)
    if a.start < 0 or a.start >= total:
        sys.exit(f"--start must be between 0 and {total:.1f}")
    length = min(a.length or total, total - a.start)
    out = new_folder(Path(a.out).resolve() if a.out else video.with_name(video.stem + "-review"))
    window = ["-ss", str(a.start), "-t", str(length), "-i", str(video)]

    log = run(["ffmpeg", "-hide_banner", *window, "-an", "-vf",
               f"scale=320:-2,select='gt(scene,{a.threshold})',showinfo", "-f", "null", "-"]).stderr
    cuts = []
    for t in (float(x) for x in re.findall(r"pts_time:([\d.]+)", log)):
        if not cuts or t - cuts[-1] >= MIN_GAP:
            cuts.append(t)

    step = length / (COLUMNS * ROWS)
    run(["ffmpeg", "-v", "error", *window, "-an", "-vf",
         f"fps={1 / step:.6f},scale=320:-2,tile={COLUMNS}x{ROWS}:padding=6:color=white", "-frames:v", "1", "-q:v", "3", str(out / "sheet.jpg")])

    quiet = []
    if sound:
        log = run(["ffmpeg", "-hide_banner", *window, "-vn", "-af", "silencedetect=noise=-35dB:d=0.6", "-f", "null", "-"]).stderr
        quiet = [float(x) for x in re.findall(r"silence_duration: ([\d.]+)", log)]

    edges = [0, *cuts, length]
    shots = [b - x for x, b in zip(edges, edges[1:])]
    minutes = []
    for i in range(int(length // 60) + (1 if length % 60 > 1 else 0)):
        span = min(60, length - i * 60)
        n = sum(i * 60 <= t < i * 60 + span for t in cuts)
        minutes.append({"from": clock(a.start + i * 60), "seconds": round(span), "cuts": n})
    result = {
        "video": video.name, "size": f"{picture['width']}x{picture['height']}", "fps": picture.get("avg_frame_rate"),
        "duration": round(total, 2), "analyzed_from": a.start, "analyzed_seconds": round(length, 2), "has_audio": sound,
        "cuts": len(cuts), "cut_times": [round(a.start + t, 2) for t in cuts],
        "longest_shot": round(max(shots), 2), "average_shot": round(length / len(shots), 2), "by_minute": minutes,
        "pauses_over_0.6s": len(quiet), "pause_seconds": round(sum(quiet), 2),
    }
    (out / "pacing.json").write_text(json.dumps(result, indent=2), encoding="utf-8")

    print(f"{video.name}: {result['size']}, {clock(total)} long, {'with' if sound else 'NO'} audio")
    print(f"Analyzed {clock(a.start)} to {clock(a.start + length)}: about {len(cuts)} cuts, "
          f"average shot {result['average_shot']} s, longest {result['longest_shot']} s")
    for m in minutes:
        print(f"  from {m['from']}: {m['cuts']} cuts in {m['seconds']} s")
    if sound:
        print(f"Pauses over 0.6 s: {len(quiet)}, {sum(quiet):.1f} s in total")
    print(f"Sheet: one frame every {step:.1f} s, left to right -> {out / 'sheet.jpg'}")


if __name__ == "__main__":
    main()
