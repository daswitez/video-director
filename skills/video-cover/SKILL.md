---
name: video-cover
description: Designs and checks YouTube thumbnails and Instagram Reel covers, including the idea, the few words on it, the frame or photo to use and versions to test. Use when someone wants a thumbnail or cover, says a video gets few clicks, needs a tidy profile grid, or asks which cover is better.
license: MIT
---

# Covers

`SKILL_FOLDER` below means the folder that holds this file. If `python` isn't found, try `python3`.

A cover makes one promise that the video keeps. It's seen small, for about a second, beside many others. If the idea needs explaining, choose a simpler idea.

Look at `references/covers/README.md` for twelve patterns from real channels.

## YouTube and Instagram are different jobs

| | YouTube thumbnail | Reel cover |
| --- | --- | --- |
| Its job | Win the click, together with the title | Help someone choose on the profile |
| Text | Adds to the title, usually two to five words | Often is the title, because none sits beside it |
| Shape | 16:9 | 9:16, cropped to 3:4 on the profile grid |
| Keep clear | Bottom right corner, where the length appears | Top and bottom eighths, which the grid cuts |
| Most helpful when | People browse or search | Someone visits the profile |

In the feed, a Reel usually just starts playing. Its first second matters more there, so fix the opening before polishing the cover.

## Make one

1. **Find the promise.** Ask for the title, or write one with them. Finish this sentence: "Someone clicks because they want to ___."
2. **Think of three different ideas,** not three colors of one idea. For example: the result, the problem, and an object that stands for the topic. Say which you'd choose and why.
3. **Choose the picture.** A photo taken for the cover usually beats a frame, because the face is sharp and there's room for words. If there's only the video, this makes a sheet of 12 frames to choose from:
   ```bash
   python SKILL_FOLDER/scripts/cover_check.py VIDEO.mp4
   ```
4. **Write the words last.** Read them next to the title. If they say the same thing, change one. No words is a fair choice when the picture is clear.
5. **Build it** in the tool they already use: Figma, Canva, Photoshop, or Remotion with `references/code/cover.tsx`. To cut out a person, [rembg](https://github.com/danielgatis/rembg) is free and runs on their computer.
6. **Look at it small:**
   ```bash
   python SKILL_FOLDER/scripts/cover_check.py COVER.png
   ```
   It shows the cover at phone sizes, marks the length label on YouTube and shows the grid crop for Reels. Open the result and look. If you can't read it there, use fewer words before using bigger ones.

Use the person's brand for type and color. Repeating a layout with a new color or object saves time and makes a channel recognizable. Several creators in the reference do it.

## When to call a specialist

Choosing the idea and checking it at phone size are covered here. For these, a specialist usually goes further. Load it before building if it's installed, or offer it once if it isn't:

| The job | Skill | From |
| --- | --- | --- |
| Making and changing the finished image | `thumbnail` | blixvip/skills |
| Title and thumbnail strategy | `title-craft`, `thumbnail-design` | thecraighewitt/skills |
| Finding a stronger visual direction | `canvas-design`, `frontend-design` | anthropics/skills |

`references/skill-map.md` has more of them, and explains how to decide and how to hand over the work.

## Sizes

- **YouTube:** [3840 x 2160 is recommended](https://support.google.com/youtube/answer/72431), at least 640 wide, 16:9. Shorts use 9:16, recommended 2160 x 3840. The account must be verified.
- **Reels:** 1080 x 1920. The grid shows the middle [3:4](https://buffer.com/resources/instagram-image-size/), so 240 pixels disappear at the top and at the bottom.

These change, so check the page if an upload fails.

## Compare versions

YouTube can [test up to three titles or thumbnails](https://support.google.com/youtube/answer/16391400) on a long video, from a computer. The winner is the one with the most **watch time**, not the most clicks, so an exaggerated cover can lose. Shorts can't be tested this way. YouTube suggests versions that are clearly different, and starting with older videos. A test can take two weeks, and may end with no winner.

To learn which part helped, change only the thumbnail and keep the title.

## Keep it honest

- Show what's in the video. Numbers, earnings, messages and screenshots should be real, and theirs.
- A famous face or logo can suggest a connection that doesn't exist, and may need permission. An object or a plain drawing often says the same.
- Reshaping someone's face or body, or inventing a scene they weren't in, breaks trust. Cleaning the light and background is fine.
