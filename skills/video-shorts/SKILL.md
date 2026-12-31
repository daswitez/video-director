---
name: video-shorts
description: Plans and edits vertical short-form video for Instagram Reels, TikTok and YouTube Shorts, with several looks inspired by creators such as Devin Jatho, Iman Gadzhi, Simon Squibb, Dan Martell and Codie Sanchez. Use for any Reel, TikTok, Short or vertical video, for viral-style or talking-head edits, or to make several versions to test.
license: MIT
---

# Short-form video

`SKILL_FOLDER` below means the folder that holds this file. If `python` isn't found, try `python3`.

A short video holds one idea. The viewer didn't choose it, so the first second has to make sense to a stranger, often without sound.

## 1. Choose a look

Read `references/short-form/README.md`. It has sixteen looks with real examples, timings and costs. Choose by what the idea needs:

| The idea is | Look |
| --- | --- |
| A framework, ranking or before and after | **Builder:** speaker below, a graphic that grows above |
| A feature, app or tutorial | **Interface story:** a simplified screen, one thing lit at a time |
| Honest or emotional | **Quiet portrait:** close, dark, almost no graphics |
| Funny or human | **Caught moment:** two angles and simple captions |
| A strong answer from a talk or podcast | **Talk clip:** one shot, big captions |
| Three to five tips | **Friendly list:** numbers and small notes above the head |
| An argument with many images | **Dense mix:** cuts between speaker, scenes and type |
| A mood or a place | **Montage:** footage and music, few or no words |
| A lesson told over images | **Spoken montage:** the voice leads and the footage gives it meaning |
| Growth over time | **Then and now:** real old footage, then the present |
| Someone else's story | **Street encounter:** a real conversation and one emotional label |
| A list or opinion that needs movement | **Busy hands:** a simple activity while the list fills |
| Personal, and hard to say aloud | **Paper cards:** handwritten sheets and one song |
| An objection and its answer | **Two voices:** one type style and shot size for each |
| A guest telling a true story | **Illustrated interview:** each important thing appears briefly |
| Something you found out | **Evidence table:** maps, paper and a clear diagram |

Recommend one and say why. "Make it like Devin Jatho" usually means Builder or Interface story. "Like Iman Gadzhi" can mean several looks. His recent clips are mostly Caught moment and Spoken montage, and they depend on footage more than effects. "Like Simon Squibb" is Street encounter. "Like Dan Martell" can be Busy hands, Paper cards or a plain two-camera conversation. Describe the difference in one line and suggest the best fit for what they've filmed.

## 2. Plan the first three seconds

| Time | Question to answer |
| --- | --- |
| First frame | What would someone see if it froze here? Avoid a blank, a logo or a closed mouth |
| By 1 second | What's this about, with the sound off? |
| By 3 seconds | Why stay? A gap, a surprise, or something unfinished |

Use a short title of about two to five words. It should add to what's said, not repeat it. For the words, use `video-script`. If it informs but doesn't hold anyone, use `video-story` first.

## 3. Plan the rest

- **One graphic that develops** beats ten that appear and leave. It gives people something to see finished.
- **Change what matters every few seconds:** an item, a framing, a place. A change should bring new information.
- **Bring back the first image** at the end, completed or changed.
- **End on the last useful word.** No long goodbye.

Write it as a small table with `video-plan`. A 30-second video usually needs 6 to 12 rows.

## 4. Frame it

- **1080 x 1920, 30 fps**, unless the footage is 24 or 25.
- **Keep text out of the app's buttons.** As a careful guide for all platforms, leave the top 14%, bottom 35% and 6% on each side free of text. These are widely reported Instagram ad margins, and normal posts often have more room. A speaker can sit lower, as in the Builder look, as long as the eyes and mouth stay clear.
- Check a frame with `python SKILL_FOLDER/scripts/safe_zone.py FRAME.png`.
- For horizontal footage, follow the face by hand or cut between framings. A slow automatic pan looks like a security camera.

## 5. Build

**Looks made of footage, cuts and captions** need no animation program. `video-edit` joins and crops the shots, and `video-captions` writes the words on them. Quiet portrait, Caught moment, Talk clip, Montage and Spoken montage can be made this way.

**Looks with animated graphics,** such as Builder and Interface story, need an engine. `video-director` has the map. Two working examples to learn from are `vertical-builder.tsx` and `vertical-captions.tsx`, in `references/code/`. Then use `video-captions` and `video-sound`.

## When to call a specialist

The looks and examples here cover most Reels. For these, a specialist usually goes further. Load it before building if it's installed, or offer it once if it isn't:

| The job | Skill | From |
| --- | --- | --- |
| Hooks, loops and pace in more depth | `short-form-video` | iart-ai/tiktok-video-skills |
| Animated captions | `caption-animation` | iart-ai/tiktok-video-skills |
| Deciding which lines get a visual | `motion-plan` | blixvip/skills |
| Cutting raw footage | `video-use` | browser-use/video-use |
| Graphics that need real craft | See `video-graphics`, which has its own list |  |

`references/skill-map.md` has more of them, and explains how to decide and how to hand over the work.

## 6. Make versions to test

Offer this once the first version works. Change **one thing** in each, or the results teach nothing:

1. A different opening line and title
2. A different first frame, with the same words
3. A shorter version that starts at the second sentence

Name them clearly, such as `reel-01_a-question.mp4` and `reel-01_b-result.mp4`, and note the difference in a small table so `video-learn` can compare them. Instagram's trial reels show a video to people who don't follow the account, where the feature is available.

## Before calling it done

Watch it once without sound and once at phone size. Then use `video-review`.

## What short video doesn't need

- A new effect in every sentence
- Every word highlighted
- A fake cursor, notification or message presented as real
- Another creator's exact look. Take the layout logic and use the person's own brand
