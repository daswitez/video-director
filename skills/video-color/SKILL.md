---
name: video-color
description: Corrects and grades video color. Fixes exposure, white balance and skin, matches shots from different cameras, converts log and phone HDR, and creates looks as LUT files for any editor. Use when someone mentions color grading, color correction, LUTs, log footage, scopes, skin tones, a cinematic or film look, or says footage looks flat, gray, yellow, green, dark or different from shot to shot.
license: MIT
---

# Color

`SKILL_FOLDER` below means the folder that holds this file. If `python` isn't found, try `python3`. The scripts need FFmpeg and nothing else.

Correct first, then grade. **Correction** makes shots true and even. **Grading** adds a feeling. When someone asks for "a cinematic look", the footage often needs the first more than the second, and sometimes it needed better light. Say so kindly.

## 1. See what's there

Ask what camera setting was used if the footage looks gray, because log can't be converted reliably by guessing. Then measure, with the best shot first:

```bash
python SKILL_FOLDER/scripts/color_check.py best.mp4 other.mp4 --start 10 --length 20
```

It prints brightness, saturation and casts in plain words, and saves `scopes.jpg` with a frame, waveform and vectorscope for each clip. Open it and look. If you can't view images, say so, and let the person judge.

`references/color/README.md` explains the order of work, scopes, skin, matching and camera formats.

## 2. Correct

Use one good shot per scene, the one where the subject is clearest, then match the rest to it. In order: convert, exposure, balance, contrast, saturation. At each step ask whether anything is needed, because often nothing is.

For a series with the same camera and room, choose the look first and correct while seeing it. For a single scene, correct first and add the look last. `references/color/README.md` compares both, and `references/color/lessons/` has two colorists' full methods.

```bash
python SKILL_FOLDER/scripts/color_look.py preview shot.mp4 --at 4 --exposure 0.3 --warm 8 --look none --out try.jpg
```

This saves the original and the corrected frame side by side.

- `--exposure` is in stops, so 1 doubles the light. `--warm` and `--green` take negative numbers for cooler and more magenta. Steps of 5 to 10 are visible.
- Log footage needs `--camera-lut FILE.cube` from the camera maker. Phone HDR is converted automatically.
- For two shots **of the same scene**, `color_check.py` suggests numbers that match the second to the first. For different scenes, ignore them and match by eye.
- Check skin before anything else.

## 3. Choose a look

Start from the feeling, not from a list of filters. If the person has a reference, name what it does: how dark, which color is in the shadows, which color is missing.

```bash
python SKILL_FOLDER/scripts/color_look.py preview shot.mp4 --at 4 --out looks.jpg
```

This shows the frame with all ten looks. Suggest two, with a reason from the story, and let the person choose. `references/color/looks.md` says what each one is for, where it goes wrong and how to build a new one. For ideas by topic, the `video-youtube` skill has `references/cinematic/README.md`.

One look for the whole video is usually right. A second one can mark a memory or another place.

## 4. Apply it

**In their editor**, which is better when the edit is still changing. Save the look and place it on an adjustment layer, or on the last node, above corrected clips:

```bash
python SKILL_FOLDER/scripts/color_look.py cube --look forest --strength 0.6 --out forest.cube
```

| Editor | Where it goes |
| --- | --- |
| DaVinci Resolve (the free version is enough) | Color page. One node each for balance, matching and look |
| Premiere | Color mode or Lumetri, on an adjustment layer |
| Final Cut | The Custom LUT effect |
| CapCut on a computer | Adjustment, then LUT |
| Remotion or HyperFrames | Grade the footage first, then animate over it, so brand colors in the graphics stay exact |

**As a new file**, when the cut is finished or there's no editor:

```bash
python SKILL_FOLDER/scripts/color_look.py apply cut.mp4 --exposure 0.2 --look forest --strength 0.6 --out graded.mp4
```

One setting applies to the whole file, so a video with several scenes needs each scene corrected before joining them. The result is a normal 8-bit H.264 file. For heavy work on 10-bit footage, stay in an editor.

## 5. Check

- Look at it beside the original, on a phone too.
- Watch the cuts between shots, not only the shots.
- Look for bands in skies, detail lost in hair and dark clothes, and white things that aren't white.
- Run `color_check.py` on the result. The numbers should agree with your eyes. If they don't, look again.
- Then remove a fifth of the strength and see if anyone would miss it.

## When to call a specialist

These are by other people. We read their descriptions and haven't tested them. Offer one if the job needs it:

| The job | Tool | From |
| --- | --- | --- |
| The assistant works inside DaVinci Resolve | `davinci-resolve-mcp`, a connection to the program | [samuelgursky/davinci-resolve-mcp](https://github.com/samuelgursky/davinci-resolve-mcp) (MIT) |
| Fitting a correction LUT by measurement, with a live preview | `color-grade` | [isaacrowntree/color-grade-ai](https://github.com/isaacrowntree/color-grade-ai) (MIT) |
| Colors and gradients inside motion graphics | `color-motion` | iart-ai/motion-design-skills |

To learn it properly, `references/color/learn.md` has free courses and videos, with what to watch in each.
