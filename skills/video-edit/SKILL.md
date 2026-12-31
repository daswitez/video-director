---
name: video-edit
description: Turns raw footage into a rough cut by choosing takes, putting them in story order, and shaping rhythm and flow before any effects. Use when someone has clips, a talking recording or hours of footage and doesn't know where to begin, or asks for a rough cut, an assembly, selects, better pacing, smoother cuts, or an edit without graphics.
license: MIT
---

# Edit

`SKILL_FOLDER` below means the folder that holds this file. If `python` isn't found, try `python3`.

This is where a video becomes watchable. Color, captions and graphics come later, because each one makes it harder to change the order.

## Know what it's about

Look for `story.md` or `edit-plan.md` in the project. If neither exists, ask what the viewer should understand or feel at the end. If the material has no clear story, use `video-story` first.

## See the material

1. List the files with their length, size and frame rate. Never change or move the originals.
2. Get the words with their times: `python SKILL_FOLDER/scripts/transcribe.py interview.mp4`. It needs `faster-whisper`, which `video-setup` can install.
3. Look at frames from each clip. A few are enough for a still shot, and more when something happens.
4. Say what you couldn't judge. From frames and text you can't hear the tone or feel the pace, so ask the person about the takes that matter most.

## Choose, then assemble

Mark clips as **must**, **good** or **beautiful**, as `references/editing/README.md` explains. Then write a list in story order:

```csv
file,start,end,note
interview.mp4,0:12.4,0:19.8,says the problem
street.mp4,3.0,5.5,alone
interview.mp4,1:02.1,1:09.0,the change
```

For speech, start a little before the first word and end after the last sound of the sentence, not in the middle of a breath.

Join it into a draft:

```
python SKILL_FOLDER/scripts/rough_cut.py cuts.csv --out rough-cut-1.mp4
```

It accepts mixed sizes and frame rates, clips without sound, `--music FILE` and `--size 1080x1920 --fill` to turn horizontal footage into vertical. With `--fill`, an extra column `x` says where the important thing is, from 0 at the left to 1 at the right. The list is the edit, so changing the order means moving a line. If they finish in another editor, the list also works as a cut sheet.

## Watch, then remove

Ask the person to watch it once without stopping, and to tell you where they looked away. Then, in this order: remove, reorder, shorten.

Suggest what to remove with a reason, and let them decide about people and personal moments.

## Shape it

- **Rhythm:** give each part an energy from 1 to 5. Equal numbers in a row need a change.
- **Joins:** improve only the cuts that are noticed. The reference has eight ways, and most cuts are plain ones.
- **One surprise,** where the story turns.

`references/editing/lessons/tim-runia.md` shows a thirty-second opening with seven changes of energy.

## Check

Run `python SKILL_FOLDER/scripts/pacing.py rough-cut-1.mp4` for a sheet of frames and an estimate of the cuts. Look for long equal stretches and for shots that repeat. Then make version 2 with a new name, so they can compare.

## What comes next

When the order is settled: `video-color` for the shots that stayed, `video-sound`, then `video-plan` and `video-graphics` if it needs them, and `video-captions` last. Transcribe the finished cut again for captions, because the times are new. For a simple video, make the last draft with `--size 1920x1080` or `1080x1920`, and it can go straight to those steps. Say which cuts you made, what you left out, and what a person should still listen to.
