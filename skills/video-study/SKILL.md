---
name: video-study
description: Breaks down how a video is edited and turns it into a reusable style recipe. Use when someone shares a video, Reel or link and says "like this", asks how a creator edits, wants to compare their video with another, or wants to add an example to their reference library.
license: MIT
---

# Study a video

`SKILL_FOLDER` below means the folder that holds this file. If `python` isn't found, try `python3`.

Turn "I like this" into decisions someone can use. The goal is to understand the choices, not to make a copy.

## Get a look at it

- **A file on their computer:** run `python SKILL_FOLDER/scripts/pacing.py VIDEO --length 60`, then look at the sheet it makes. For a Short, use `--length 0` to cover all of it.
- **A link:** watch it in a browser if you have one. Otherwise ask for a screen recording of the part they like. Don't download from a platform whose terms forbid it.
- **A creator's name:** read `references/creators/` first. For cinematic work by topic, read `references/cinematic/README.md`.

If you can't see the video, say so. Don't describe a creator's style from memory as if you'd watched it.

## What to write down

1. **The first three seconds.** What's seen, said and written, frame by frame.
2. **The layout.** Where the person is, where graphics go, what stays fixed.
3. **What changes, and why.** Each change of picture and the word it lands on.
4. **The system.** Repeated colors, type, movement and light. For color, note how dark the middle is, what color the shadows have, and which color is missing. The `video-color` skill can measure a file.
5. **Rest.** Where nothing happens.
6. **What does the real work.** Often it's the script, the light or the person, and not an effect. Say so.

Separate what you saw from what you think. A popular video isn't proof that its editing caused the views.

## Turn it into a recipe

```markdown
## [Name], [link and time]
**Layout:** ...
**Opening:** ...
**Rules it follows:** three to five
**Hard part:** what takes skill, time or equipment
**Our version:** what changes for this person's brand, footage and budget
```

Save it in the person's project, in `references/`. Then offer to test it on ten seconds of their own footage.

## When to call a specialist

Notes and a recipe need only this skill. For these, a specialist usually goes further. Load it before building if it's installed, or offer it once if it isn't:

| The job | Skill | From |
| --- | --- | --- |
| Rebuilding a reference frame by frame, to learn how it's made | `reverse-any-video` | heygen-com/hyperframes |
| Making an episode in a known style | `style-sampling` | heygen-com/hyperframes |

Both can copy closely. Use them to learn the structure, then change the look, words and footage.

`references/skill-map.md` has more of them, and explains how to decide and how to hand over the work.
