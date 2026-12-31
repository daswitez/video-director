#!/usr/bin/env python3
"""Join chosen parts of several videos into one rough cut, to watch before polishing.

Usage: python rough_cut.py LIST.csv [--out rough-cut.mp4] [--size 1280x720] [--fps 30]
                           [--fill] [--music FILE] [--music-db -20]

LIST.csv needs the columns file, start, end. The columns note and x are optional.
--fill crops each shot to fill the frame, such as horizontal footage in a vertical video. Then x says where
the important thing is, from 0 at the left to 1 at the right. Without it, the middle is kept.
Times can be seconds (12.5) or 1:02.5. Paths are relative to the list.
Never changes the originals or replaces a file. Needs FFmpeg.
"""
import argparse
import csv
import json
import math
import subprocess
import sys
import tempfile
from pathlib import Path

for stream in (sys.stdout, sys.stderr):
    if hasattr(stream, "reconfigure"):
        stream.reconfigure(encoding="utf-8", errors="replace")

FADE = .008  # seconds of fade on each sound cut, which prevents clicks


def run(command):
    try:
        done = subprocess.run(command, capture_output=True, text=True, encoding="utf-8", errors="replace")
    except FileNotFoundError:
        sys.exit("FFmpeg isn't installed. The video-setup skill can help.")
    if done.returncode:
        sys.exit("FFmpeg failed:\n" + done.stderr[-800:])
    return done.stdout


def seconds(text):
    total = 0.0
    for part in str(text).strip().split(":"):
        total = total * 60 + float(part)
    if not math.isfinite(total) or total < 0:
        raise ValueError
    return total


def probe(path):
    data = json.loads(run(["ffprobe", "-v", "error", "-show_entries", "stream=codec_type:format=duration",
                           "-of", "json", str(path)]))
    kinds = [s.get("codec_type") for s in data.get("streams", [])]
    return "video" in kinds, "audio" in kinds, float(data.get("format", {}).get("duration") or 0)


def read_list(path):
    with open(path, newline="", encoding="utf-8-sig") as handle:
        rows = [r for r in csv.DictReader(handle) if any((v or "").strip() for v in r.values() if isinstance(v, str))]
    if not rows or not {"file", "start", "end"} <= set(rows[0]):
        sys.exit("The list needs a header with file,start,end and at least one row.")
    parts, known = [], {}
    for number, row in enumerate(rows, 2):
        source = (path.parent / (row["file"] or "").strip()).resolve()
        if not source.is_file():
            sys.exit(f"Line {number}: can't find {row['file']}")
        try:
            start, end = seconds(row["start"]), seconds(row["end"])
        except (TypeError, ValueError):
            sys.exit(f"Line {number}: start and end must be times, such as 12.5 or 1:02.5")
        if source not in known:
            known[source] = probe(source)
        picture, sound, length = known[source]
        if not picture:
            sys.exit(f"Line {number}: {row['file']} has no picture")
        if length and end > length + .05:
            sys.exit(f"Line {number}: {row['file']} ends at {length:.2f} s")
        if end - start < .05:
            sys.exit(f"Line {number}: end must be after start")
        try:
            focus = float((row.get("x") or "").strip() or .5)
            if not 0 <= focus <= 1:
                raise ValueError
        except ValueError:
            sys.exit(f"Line {number}: x goes from 0 to 1")
        parts.append((source, start, end, sound, (row.get("note") or "").strip(), focus))
    return parts


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("list", type=Path)
    ap.add_argument("--out", type=Path, default=None)
    ap.add_argument("--size", default="1280x720", help="1280x720, or 720x1280 for vertical")
    ap.add_argument("--fps", type=float, default=30)
    ap.add_argument("--fill", action="store_true", help="crop to fill the frame instead of adding borders")
    ap.add_argument("--music", type=Path)
    ap.add_argument("--music-db", type=float, default=-20)
    a = ap.parse_args()
    out = a.out or a.list.with_name("rough-cut.mp4")
    if out.exists():
        sys.exit(f"{out} already exists. Choose another name with --out.")
    try:
        width, height = (int(n) for n in a.size.lower().split("x"))
    except ValueError:
        sys.exit("--size looks like 1280x720")
    if min(width, height) < 16 or width % 2 or height % 2 or not 1 <= a.fps <= 120:
        sys.exit("Use even numbers for --size, and --fps between 1 and 120.")
    if a.music and not a.music.is_file():
        sys.exit(f"Can't find {a.music}")
    parts = read_list(a.list)

    with tempfile.TemporaryDirectory() as folder:
        pieces, clock = [], 0.0
        print("Rough cut:")
        for i, (source, start, end, sound, note, focus) in enumerate(parts):
            frames = max(1, round((end - start) * a.fps))
            length = frames / a.fps
            silent = ["-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo"]
            fit = (f"scale={width}:{height}:force_original_aspect_ratio=increase:force_divisible_by=2,"
                   f"crop={width}:{height}:x='clip(iw*{focus}-ow/2,0,iw-ow)'" if a.fill else
                   f"scale={width}:{height}:force_original_aspect_ratio=decrease:force_divisible_by=2,pad={width}:{height}:-1:-1")
            piece = Path(folder) / f"{i:04d}.mkv"
            run(["ffmpeg", "-v", "error", "-ss", f"{start}", "-i", str(source), *([] if sound else silent),
                 "-map", "0:v:0", "-map", "0:a:0" if sound else "1:a:0",
                 "-vf", f"{fit},setsar=1,fps={a.fps},tpad=stop=-1:stop_mode=clone,format=yuv420p",
                 "-af", f"aresample=48000,aformat=channel_layouts=stereo,apad,afade=t=in:d={FADE},"
                        f"afade=t=out:st={max(0, length - FADE):.4f}:d={FADE}",
                 "-frames:v", str(frames), "-t", f"{length:.6f}", "-c:v", "libx264", "-preset", "veryfast",
                 "-crf", "20", "-c:a", "pcm_s16le", str(piece)])
            pieces.append(piece)
            print(f"  {int(clock // 60)}:{clock % 60:05.2f}  {length:5.2f} s  {source.name} {note}".rstrip())
            clock += length
        joined = Path(folder) / "list.txt"
        joined.write_text("".join(f"file '{p.name}'\n" for p in pieces), encoding="utf-8")
        command = ["ffmpeg", "-v", "error", "-n", "-f", "concat", "-safe", "0", "-i", str(joined)]
        if a.music:
            command += ["-stream_loop", "-1", "-i", str(a.music), "-filter_complex",
                        f"[1:a:0]aresample=48000,volume={a.music_db}dB[m];"
                        "[0:a][m]amix=inputs=2:duration=first:normalize=0,alimiter=limit=.89:level=0[a]",
                        "-map", "0:v", "-map", "[a]"]
        run(command + ["-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-t", f"{clock:.6f}",
                       "-movflags", "+faststart", str(out)])
    print(f"Saved {out}, {int(clock // 60)}:{clock % 60:05.2f}, {len(parts)} parts. "
          "It's a draft for judging the order and rhythm. Build the final from the originals.")


if __name__ == "__main__":
    main()
