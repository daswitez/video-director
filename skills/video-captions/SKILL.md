---
name: video-captions
description: Adds captions and subtitles that are accurate, readable and in the right style, with word timing. Use when someone wants subtitles, animated or word-by-word captions, an SRT file, translated subtitles, or says captions are out of sync, too big or hard to read.
license: MIT
---

# Captions

`SKILL_FOLDER` below means the folder that holds this file. If `python` isn't found, try `python3`.

Caption the finished cut. If the edit changes later, its times change too.

## Choose the kind

| Kind | Best for |
| --- | --- |
| **Subtitle file** (`.srt`) | YouTube and long video. People can turn it off, search it and translate it |
| **Phrases on screen** | Most short video. Two to four words at a time |
| **One word at a time** | Fast, energetic clips. Tiring after about 30 seconds |
| **Key words only** | Designed videos, where the screen already has a lot |
| **None** | Montages, or shots where the face should have all the attention |

Large animated captions aren't a rule. In the short videos we studied, one creator uses tiny white words, another uses heavy capitals, and a third keeps captions in a small white pill.

## Get the words right

1. Transcribe the final cut with word timing:
   ```bash
   python SKILL_FOLDER/scripts/transcribe.py cut.mp4 --model small
   ```
   Say the language with `--language es` if you know it. The starter project in `video-setup` uses `npm run words` instead.
2. Correct names, brands, numbers and slang in `cut.words.json`, without changing the times. A wrong name is the mistake people notice most.
3. Keep the words in one file and generate everything from it.
4. Match what was said. Removing "um" is fine. Changing the meaning isn't.

## Break lines by meaning

"The first task / does the work" reads well. "The first / task does the" doesn't. Keep names, numbers with their units, and short phrases together.

## Make them readable

- One or two lines, in the same place throughout.
- In vertical video, near the chest or middle. The bottom third belongs to the app.
- At 1080 x 1920, about 60 to 90 px for phrases. Smaller can work with a quiet picture.
- Check contrast on the brightest frame. Use a soft shadow, a plate or a darker picture.
- Appear on the word, or up to two frames early. Late feels broken.
- Never over the mouth, and never over another text.

## Emphasis

Highlight only a word that changes the meaning, such as the number, the contrast or the answer. With two speakers, a color for each is clearer than names. Leave laughter and silence without captions. Explain an unusual term in small text under it.

## Make them

**A subtitle file,** for YouTube and long video:

```bash
python SKILL_FOLDER/scripts/captions.py srt cut.words.json
```

**Text on the video,** without any other program. Look at one image first, then make the whole video:

```bash
python SKILL_FOLDER/scripts/captions.py burn cut.mp4 cut.words.json --at 5 --key "first,task" --out test.jpg
python SKILL_FOLDER/scripts/captions.py burn cut.mp4 cut.words.json --key "first,task" --out cut-captions.mp4
```

`--font`, `--color`, `--key-color`, `--size`, `--height`, `--words` and `--plate` change the look. Use the person's brand. The font must be installed on the computer, or another one replaces it.

**In Remotion,** for captions that move or share the screen with graphics, `references/code/vertical-captions.tsx` groups words into phrases and highlights chosen ones.

## When to call a specialist

Subtitle files and plain phrases don't need one. For these, a specialist usually goes further. Load it before building if it's installed, or offer it once if it isn't:

| The job | Skill | From |
| --- | --- | --- |
| Captions in a Remotion project | `remotion-captions` | remotion-dev/skills |
| Karaoke, or the active word highlighted | `caption-animation` | iart-ai/tiktok-video-skills |
| Words as large animated type | `kinetic-typography` | iart-ai/kinetic-typography-skills |

`references/skill-map.md` has more of them, and explains how to decide and how to hand over the work.

## Check

Read all the captions once without sound. Then compare the start, middle and end against the voice. If timing drifts, the frame rate or a cut is the usual cause, so fix that instead of moving captions one by one.
