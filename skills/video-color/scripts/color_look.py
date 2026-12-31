#!/usr/bin/env python3
"""Correct a clip, try looks on it, and save them as .cube files for any editor.

  python color_look.py list
  python color_look.py preview CLIP --look none [--at 5] [corrections]   before and after correcting
  python color_look.py preview CLIP [--at 5] [corrections] [--out looks.jpg]
  python color_look.py apply CLIP --look forest --strength 0.6 [corrections] --out graded.mp4
  python color_look.py cube --look forest --strength 0.6 [corrections] --out forest.cube

Corrections: --exposure (stops)  --warm (+ warmer, - cooler)  --green (+ green, - magenta)
             --contrast 1.0  --saturation 1.0
--camera-lut FILE.cube converts log footage first. --look also takes your own .cube file.
Phone HDR is converted to standard color automatically. The original is never changed. Needs FFmpeg.
The looks expect normal (Rec.709) footage, already corrected.
"""
import argparse
import colorsys
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

for stream in (sys.stdout, sys.stderr):
    if hasattr(stream, "reconfigure"):
        stream.reconfigure(encoding="utf-8", errors="replace")

SIZE = 33
# shadows and lights: color added there (red, green, blue). hues: {center: (width, turn in degrees, saturation)}
LOOKS = {
    "clean-day": dict(about="Bright, neutral and soft", gamma=1.16, contrast=.94, black=.01, sat=1.06),
    "warm-kitchen": dict(about="Wood and window light", contrast=1.1, sat=.98, shadows=(.025, .003, -.025), lights=(.055, .02, -.075),
                         hues={120: (55, -24, .55), 220: (50, -8, .6)}),
    "faded-travel": dict(about="Soft blacks, warm land, teal sky", contrast=.86, black=.075, white=.95, sat=.95,
                         shadows=(-.035, .012, .045), lights=(.05, .015, -.045), hues={215: (45, -22, .95), 120: (50, -22, .65)}),
    "forest": dict(about="Dark, cool green, one warm accent survives", gamma=.74, contrast=1.12, sat=.85, shadows=(-.055, .006, .045),
                   lights=(-.035, .015, .02), hues={110: (60, 30, .6), 215: (45, -14, .8), 25: (25, 0, 1.15)}),
    "night-road": dict(about="Very dark, amber light", gamma=.62, contrast=1.2, sat=.85, shadows=(-.025, .012, .008),
                       lights=(.08, .025, -.08), hues={120: (55, -22, .5), 220: (50, -14, .55)}),
    "rust-sky": dict(about="Red earth against a cyan sky", contrast=1.08, black=.03, white=.94, sat=1.08, shadows=(.035, .0, -.015),
                     lights=(.03, .0, -.03), hues={215: (50, -30, .95), 40: (32, -12, 1.2), 120: (50, -34, .6)}),
    "desert-diary": dict(about="Yellow-green like old film", contrast=.95, black=.045, white=.94, sat=.85, shadows=(-.045, .03, .015),
                         lights=(.03, .035, -.11), hues={215: (55, -32, .65), 120: (50, -26, .7)}),
    "studio-gray": dict(about="Muted room, red and yellow objects stand out", gamma=.88, contrast=1.02, black=.03, sat=.55,
                        shadows=(-.03, .006, .02), lights=(-.012, .003, .008), hues={0: (28, 0, 1.8), 50: (18, 0, 1.5)}),
    "case-file": dict(about="Dark and almost gray, red survives", gamma=.68, contrast=1.22, sat=.32, shadows=(-.015, .0, .03),
                      hues={0: (22, 0, 2.6)}),
    "black-and-white": dict(about="No color, firm contrast", contrast=1.15, sat=0),
}


def clamp(x):
    return max(0.0, min(1.0, x))


def smooth(x):
    x = clamp(x)
    return x * x * (3 - 2 * x)


def luma(c):
    return .2126 * c[0] + .7152 * c[1] + .0722 * c[2]


def contrasted(x, amount, pivot=.4):
    """An S curve through the pivot. It bends towards 0 and 1 instead of cutting them off."""
    x = clamp(x)
    if x < pivot:
        return pivot * (x / pivot) ** amount
    return 1 - (1 - pivot) * ((1 - x) / (1 - pivot)) ** amount


def saturate(c, amount):
    y = luma(c)
    return [y + (v - y) * amount for v in c]


def correct(c, a):
    gains = [2 ** (a.exposure + a.warm / 100 - a.green / 200), 2 ** (a.exposure + a.green / 200), 2 ** (a.exposure - a.warm / 100 - a.green / 200)]
    out = []
    for v, gain in zip(c, gains):
        light = clamp(v) ** 2.4 * gain
        if gain > 1 and light > .6:  # roll into white
            light = .6 + .4 * (1 - 2.718281828 ** (-(light - .6) / .4))
        out.append(contrasted(light ** (1 / 2.4), a.contrast, .435))  # middle gray, so brightness stays put
    return [clamp(v) for v in saturate(out, a.saturation)]


def styled(c, look):
    c = [contrasted(clamp(v) ** (1 / look.get("gamma", 1)), look.get("contrast", 1)) for v in c]
    h, s, _ = colorsys.rgb_to_hsv(*c)
    h *= 360
    amount, turn = 1.0, 0.0
    for center, (width, degrees, sat) in look.get("hues", {}).items():
        near = smooth(1 - abs((h - center + 180) % 360 - 180) / width) * smooth(s / .25)
        amount += (sat - 1) * near
        turn += degrees * near
    if turn:
        y = luma(c)
        c = list(colorsys.hsv_to_rgb(((h + turn) % 360) / 360, *colorsys.rgb_to_hsv(*c)[1:]))
        c = [v + y - luma(c) for v in c]
    c = saturate(c, amount * look.get("sat", 1))
    y = clamp(luma(c))
    # Skin sits around 10 to 40 degrees. It takes half of the tint, so people stay believable.
    skin = smooth(1 - abs((h - 25 + 180) % 360 - 180) / 28) * smooth(s / .2)
    tint = 1 - .5 * skin
    dark, light = smooth(1 - y / .55) * smooth(y / .08), smooth((y - .35) / .5) * smooth((1 - y) / .08)
    none = (0, 0, 0)
    c = [v + tint * (dark * lo + light * hi) for v, lo, hi in zip(c, look.get("shadows", none), look.get("lights", none))]
    black, white = look.get("black", 0), look.get("white", 1)
    return [clamp(black + clamp(v) * (white - black)) for v in c]


def read_cube(path):
    size, rows = 0, []
    for line in path.read_text(encoding="utf-8", errors="replace").splitlines():
        parts = line.split()
        if parts[:1] == ["LUT_3D_SIZE"]:
            size = int(parts[1])
        elif parts[:1] == ["DOMAIN_MAX"] and [float(p) for p in parts[1:]] != [1, 1, 1]:
            sys.exit(f"{path} uses a range this script doesn't read. Apply it in your editor.")
        elif len(parts) == 3 and parts[0][0] in "-.0123456789":
            rows.append([float(p) for p in parts])
    if not size or len(rows) != size ** 3:
        sys.exit(f"{path} isn't a 3D .cube file")

    def look_up(c):
        at = [clamp(v) * (size - 1) for v in c]
        low = [min(int(v), size - 2) for v in at]
        part = [a - b for a, b in zip(at, low)]
        out = [0.0, 0.0, 0.0]
        for corner in range(8):
            bits = [corner >> k & 1 for k in range(3)]
            weight = 1.0
            for bit, p in zip(bits, part):
                weight *= p if bit else 1 - p
            if weight:
                r, g, b = (n + bit for n, bit in zip(low, bits))
                out = [o + weight * v for o, v in zip(out, rows[r + size * (g + size * b)])]
        return out
    return look_up


def maker(args, name):
    if name in (None, "none"):
        look = None
    elif name in LOOKS:
        def look(c): return styled(c, LOOKS[name])
    elif Path(name).is_file():
        look = read_cube(Path(name))
    else:
        sys.exit(f"No look called {name}. Try: {', '.join(LOOKS)}, or a .cube file")

    def result(c):
        c = correct(c, args)
        return [clamp(v + (n - v) * args.strength) for v, n in zip(c, look(c))] if look else c
    return result


def write_cube(path, function, title):
    lines = [f'TITLE "{title}"', f"LUT_3D_SIZE {SIZE}"]
    steps = [i / (SIZE - 1) for i in range(SIZE)]
    lines += ["%.6f %.6f %.6f" % tuple(function([r, g, b])) for b in steps for g in steps for r in steps]
    path.write_text("\n".join(lines) + "\n", encoding="ascii", errors="replace")


def run(command, cwd=None):
    try:
        done = subprocess.run(command, capture_output=True, text=True, errors="replace", cwd=cwd)
    except FileNotFoundError:
        sys.exit(f"{command[0]} isn't installed. The video-setup skill can help.")
    if done.returncode:
        sys.exit("FFmpeg failed:\n" + done.stderr[-1000:])
    return done.stdout


def before(args, folder):
    """Bring the footage to full-range Rec.709 color."""
    info = json.loads(run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
                           "stream=height,color_space,color_transfer", "-of", "json", str(args.clip)]))["streams"]
    if not info:
        sys.exit(f"{args.clip} has no picture")
    info = info[0]
    if info.get("color_transfer") in ("arib-std-b67", "smpte2084"):
        if args.camera_lut:
            sys.exit("This clip is HDR, not log. Leave out --camera-lut.")
        if " zscale " not in run(["ffmpeg", "-hide_banner", "-filters"]):
            sys.exit("This is HDR, and this FFmpeg has no zscale filter. Install a full build, or convert it in your editor.")
        print("HDR footage. Converting it to standard color first.")
        return ("zscale=t=linear:npl=203,format=gbrpf32le,zscale=p=bt709,tonemap=mobius:desat=0,"
                "zscale=t=bt709:m=gbr:r=pc,format=gbrp16le")
    known = info.get("color_space") not in (None, "unknown", "reserved")
    chain = "" if known else f"scale=in_color_matrix={'bt709' if info['height'] >= 720 else 'bt601'},"
    chain += "format=gbrp16le"
    if args.camera_lut:
        shutil.copyfile(args.camera_lut, folder / "camera.cube")
        chain += ",lut3d=camera.cube:interp=tetrahedral"
    return chain


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("action", choices=["list", "preview", "apply", "cube"])
    parser.add_argument("clip", nargs="?", type=Path)
    parser.add_argument("--look")
    parser.add_argument("--strength", type=float, default=1)
    parser.add_argument("--camera-lut", type=Path)
    parser.add_argument("--exposure", type=float, default=0)
    parser.add_argument("--warm", type=float, default=0)
    parser.add_argument("--green", type=float, default=0)
    parser.add_argument("--contrast", type=float, default=1)
    parser.add_argument("--saturation", type=float, default=1)
    parser.add_argument("--at", type=float, default=0, help="second to preview")
    parser.add_argument("--crf", default="16", help="quality of the graded file, lower is better")
    parser.add_argument("--out", type=Path)
    args = parser.parse_args()

    if args.action == "list":
        for name, look in LOOKS.items():
            print(f"{name:16} {look['about']}")
        return
    if not 0 <= args.strength <= 1:
        sys.exit("--strength goes from 0 to 1")
    if args.camera_lut and not args.camera_lut.is_file():
        sys.exit(f"Can't find {args.camera_lut}")
    if args.action != "cube" and not (args.clip and args.clip.is_file()):
        sys.exit(f"Can't find the clip {args.clip or ''}")
    default = {"preview": "looks.jpg", "cube": "look.cube", "apply": f"{args.clip.stem}-graded.mp4" if args.clip else ""}[args.action]
    out = (args.out or Path(default)).resolve()
    if out.exists():
        sys.exit(f"{out} already exists. Choose another name with --out.")
    out.parent.mkdir(parents=True, exist_ok=True)

    if args.action == "cube":
        write_cube(out, maker(args, args.look), args.look or "correction")
        print(f"Saved {out}. In your editor, put it after the correction and after any camera conversion.")
        return

    args.clip = args.clip.resolve()
    with tempfile.TemporaryDirectory() as tmp:
        folder = Path(tmp)
        start = before(args, folder)
        if args.action == "preview":
            names = ["original", "none"] if args.look == "none" else ["none", args.look] if args.look else ["none", *LOOKS]
            parts = [f"[0:v]{start},scale=480:-2,split={len(names)}" + "".join(f"[s{i}]" for i in range(len(names)))]
            for i, name in enumerate(names):
                write_cube(folder / f"{i}.cube", (lambda c: c) if name == "original" else maker(args, name), str(i))
                parts.append(f"[s{i}]lut3d={i}.cube:interp=tetrahedral,format=rgb24[t{i}]")
            across = 2 if len(names) == 2 else 3
            grid = "|".join("+".join(["0"] + [f"w{k}" for k in range(i % across)]) + "_" + "+".join(["0"] + ["h0"] * (i // across)) for i in range(len(names)))
            parts.append("".join(f"[t{i}]" for i in range(len(names))) + f"xstack=inputs={len(names)}:layout={grid}:fill=black[o]")
            run(["ffmpeg", "-v", "error", "-ss", str(args.at), "-i", str(args.clip), "-filter_complex", ";".join(parts),
                 "-map", "[o]", "-frames:v", "1", "-update", "1", "-q:v", "2", str(out)], cwd=folder)
            print(f"Saved {out}. Left to right, top to bottom:")
            print(", ".join("corrected, no look" if n == "none" else str(n) for n in names))
            return
        write_cube(folder / "grade.cube", maker(args, args.look), "grade")
        chain = f"{start},lut3d=grade.cube:interp=tetrahedral,scale=out_color_matrix=bt709:out_range=tv,format=yuv420p"
        run(["ffmpeg", "-v", "error", "-i", str(args.clip), "-map", "0:v:0", "-map", "0:a?", "-vf", chain, "-c:v", "libx264",
             "-crf", args.crf, "-preset", "medium", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709",
             "-color_range", "tv", "-c:a", "copy" if out.suffix.lower() in (".mp4", ".mov", ".mkv") else "aac",
             "-movflags", "+faststart", str(out)], cwd=folder)
        print(f"Saved {out}. Watch it beside the original, and check skin first.")


if __name__ == "__main__":
    main()
