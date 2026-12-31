#!/usr/bin/env python3
"""Measure the color of one or more clips, and compare them with the first one.

Usage: python color_check.py REFERENCE [CLIP ...] [--start 0] [--length 30] [--out FOLDER]

Writes scopes.jpg (a frame, waveform and vectorscope for each clip) and color.json to a new folder.
Never changes the video. Needs FFmpeg.
The suggested numbers are a first guess: two clips with different subjects should measure differently.
"""
import argparse
import colorsys
import json
import math
import subprocess
import sys
from pathlib import Path

for stream in (sys.stdout, sys.stderr):
    if hasattr(stream, "reconfigure"):
        stream.reconfigure(encoding="utf-8", errors="replace")

WIDTH, HEIGHT, FRAMES = 128, 72, 10
HDR = {"arib-std-b67": "HLG", "smpte2084": "PQ"}


def run(command):
    try:
        done = subprocess.run(command, capture_output=True)
    except FileNotFoundError:
        sys.exit(f"{command[0]} isn't installed. The video-setup skill can help.")
    if done.returncode:
        sys.exit("FFmpeg failed:\n" + done.stderr.decode(errors="replace")[-800:])
    return done.stdout


def probe(path):
    data = json.loads(run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
                           "stream=width,height,pix_fmt,color_space,color_transfer:format=duration", "-of", "json", str(path)]))
    if not data.get("streams"):
        sys.exit(f"{path} has no picture")
    info = data["streams"][0]
    info["duration"] = float(data.get("format", {}).get("duration") or 0)
    return info


def to_rgb(info):
    """Files without a color label are read as Rec.709 when they're HD, which is what players do."""
    known = info.get("color_space") not in (None, "unknown", "reserved")
    return "" if known else f"scale=in_color_matrix={'bt709' if info['height'] >= 720 else 'bt601'},"


def percentile(values, share):
    return values[min(len(values) - 1, int(share * len(values)))]


def measure(path, start, length):
    info = probe(path)
    length = min(length, max(0.2, info["duration"] - start)) if info["duration"] else length
    raw = run(["ffmpeg", "-v", "error", "-ss", str(start), "-t", str(length), "-i", str(path), "-vf",
               f"fps={FRAMES / length:.6f},{to_rgb(info)}scale={WIDTH}:{HEIGHT}:flags=area,format=rgb24",
               "-frames:v", str(FRAMES), "-f", "rawvideo", "-"])
    if len(raw) < 3:
        sys.exit(f"No frames in {path} from {start} s")
    lumas, saturation, neutral, count, light = [], 0.0, [0.0, 0.0, 0.0], 0, [0.0, 0.0, 0.0]
    for i in range(0, len(raw) - 2, 3):
        r, g, b = raw[i] / 255, raw[i + 1] / 255, raw[i + 2] / 255
        y = 0.2126 * r + 0.7152 * g + 0.0722 * b
        s = colorsys.rgb_to_hsv(r, g, b)[1]
        lumas.append(y)
        saturation += s
        linear = (r ** 2.4, g ** 2.4, b ** 2.4)
        light = [a + c for a, c in zip(light, linear)]
        if 0.2 < y < 0.9 and s < 0.25:  # near-gray areas show the color of the light
            neutral = [n + c for n, c in zip(neutral, linear)]
            count += 1
    total = len(lumas)
    lumas.sort()
    out = {"file": str(path), "black": percentile(lumas, .05), "mid": percentile(lumas, .5), "white": percentile(lumas, .95),
           "saturation": saturation / total, "crushed": sum(y < .01 for y in lumas) / total,
           "clipped": sum(y > .99 for y in lumas) / total, "warm": None, "green": None, "light": [max(c / total, 1e-4) for c in light]}
    if count > total * 0.03:
        r, g, b = (n / count for n in neutral)
        out["warm"] = 50 * math.log2(r / b)
        out["green"] = 100 * math.log2(g / math.sqrt(r * b))
    out["ten_bit"] = "10" in info.get("pix_fmt", "") or "12" in info.get("pix_fmt", "")
    out["hdr"] = HDR.get(info.get("color_transfer"))
    out["middle"] = start + length / 2
    out["to_rgb"] = to_rgb(info)
    return out


def notes(m):
    found = []
    if m["hdr"]:
        found.append(f"HDR footage ({m['hdr']}). Convert it before judging any of these numbers.")
    elif m["white"] - m["black"] < .4:
        found.append("Very little contrast. It may be log, or simply fog or a dim scene. Check the camera setting.")
    if m["clipped"] > .02:
        found.append(f"{m['clipped']:.0%} is pure white. That detail may be gone.")
    if m["crushed"] > .15:
        found.append(f"{m['crushed']:.0%} is pure black. Fine for a night scene or black bars, otherwise look.")
    if m["warm"] is not None and abs(m["warm"]) > 15:
        found.append(f"Gray areas look {'warm' if m['warm'] > 0 else 'cool'}. Is that the real light, or a mistake?")
    if m["green"] is not None and abs(m["green"]) > 12:
        found.append(f"Gray areas lean {'green' if m['green'] > 0 else 'magenta'}. Look for leaves, walls or screens nearby before calling it a mistake.")
    if not m["ten_bit"]:
        found.append("8-bit. Small changes are safe, and strong ones can leave bands in skies and walls.")
    return found


def suggestion(ref, m):
    """The change of light that would give both clips the same average color. Right only for the same scene."""
    r, g, b = (math.log2(want / have) for want, have in zip(ref["light"], m["light"]))
    exposure, warm, green = (g + (r + b) / 2) / 2, 50 * (r - b), 100 * (g - (r + b) / 2)
    return f"--exposure={max(-2, min(2, exposure)):.2f} --warm={max(-60, min(60, warm)):.0f} --green={max(-40, min(40, green)):.0f}"


def sheet(results, target):
    command, chains, rows = ["ffmpeg", "-v", "error"], [], []
    for i, m in enumerate(results):
        command += ["-ss", str(m["middle"]), "-i", m["file"]]
        chains.append(f"[{i}:v]{m['to_rgb']}scale=456:256:force_original_aspect_ratio=decrease,pad=456:256:-1:-1,split=3[a{i}][b{i}][c{i}];"
                      f"[a{i}]format=yuv444p,setsar=1[p{i}];"
                      f"[b{i}]format=yuv444p,waveform=mode=column:intensity=0.1:graticule=green:flags=numbers+dots,scale=456:256,format=yuv444p,setsar=1[w{i}];"
                      f"[c{i}]format=yuv444p,vectorscope=mode=color3:intensity=0.05:graticule=green,scale=256:256,format=yuv444p,setsar=1[v{i}];"
                      f"[p{i}][w{i}][v{i}]hstack=inputs=3[r{i}]")
        rows.append(f"[r{i}]")
    end = f";{''.join(rows)}vstack=inputs={len(rows)}[o]" if len(rows) > 1 else ""
    run(command + ["-filter_complex", ";".join(chains) + end, "-map", "[o]" if end else "[r0]",
                   "-frames:v", "1", "-update", "1", str(target)])


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("clips", nargs="+", type=Path)
    parser.add_argument("--start", type=float, default=0)
    parser.add_argument("--length", type=float, default=30)
    parser.add_argument("--out", type=Path)
    args = parser.parse_args()
    for clip in args.clips:
        if not clip.is_file():
            sys.exit(f"Can't find {clip}")
    results = [measure(clip, args.start, args.length) for clip in args.clips]
    base = args.out or Path(f"color-{args.clips[0].stem}")
    folder, n = base, 2
    while folder.exists():
        folder, n = base.with_name(f"{base.name}-{n}"), n + 1
    folder.mkdir(parents=True)
    print("All in % of full brightness. 'warm' and 'green' are measured in near-gray areas, and 0 is neutral.\n")
    for i, m in enumerate(results):
        cast = "not enough gray to measure" if m["warm"] is None else f"warm {m['warm']:+.0f}  green {m['green']:+.0f}"
        print(f"{Path(m['file']).name}\n  black {m['black']:.0%}  middle {m['mid']:.0%}  white {m['white']:.0%}  saturation {m['saturation']:.0%}  {cast}")
        for note in notes(m):
            print("  -", note)
        if i and not (m["hdr"] or results[0]["hdr"]):
            m["to_match_first"] = suggestion(results[0], m)
            print("  If it shows the same place as the first clip, try:", m["to_match_first"])
    sheet(results, folder / "scopes.jpg")
    for m in results:
        m["notes"] = notes(m)
        del m["to_rgb"], m["middle"], m["light"]
    (folder / "color.json").write_text(json.dumps(results, indent=2), encoding="utf-8")
    print(f"\nLook at {folder / 'scopes.jpg'}. The eye decides, and the numbers check it.")


if __name__ == "__main__":
    main()
