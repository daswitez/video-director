---
name: video-setup
description: Installs everything needed to edit video, one tool at a time, checking each before moving on, and can create a complete Remotion starter project with word timing, frame review and reusable pieces. Use when someone is starting out, asks what to download, wants Remotion, HyperFrames, FFmpeg, Whisper, Blender or a video skill installed, moves to a new computer, or gets an error because a tool is missing.
license: MIT
---

# Setup

`SKILL_FOLDER` below means the folder that holds this file. If `python` isn't found, try `python3`.

Take the person from an empty computer to a first rendered video, one tool at a time. Many people here have never opened a terminal, so do the work for them and explain each step in one plain sentence.

Links, licenses and alternatives are in `references/tools.md`.

## 1. Look before installing

Run this from the project folder:

```bash
python SKILL_FOLDER/scripts/check_setup.py
```

If Python itself is missing, check each tool directly, for example with `node --version` and `ffmpeg -version`. Read `video-setup.md` too if it exists, since it shows where a previous session stopped.

## 2. Agree on the list once

Ask what they want to make, unless they said it already. Then show a short list with what each item is for, its rough size, any cost, and what's already there. Get one yes for the list.

| Goal | Install |
| --- | --- |
| **The quickest start:** cutting, vertical video, captions, color and music | FFmpeg, Python and transcription. Nothing else |
| **Animated graphics, for shorts or YouTube** | Node.js, FFmpeg, one engine, its official skill, transcription |
| **3D as well** | Add `@remotion/three`. Add Blender only for realistic scenes |
| **Finishing in Premiere, Resolve or CapCut** | The quickest start, plus an engine if they want animated graphics. Their editor does the final cut |
| **The full workflow** | A starter project with word timing, frame review, cutouts and the specialist skills. Follow `references/full-workflow.md` |

If they aren't sure, suggest the quickest start. They can have a finished video today, and add an engine when they want animated graphics.

Suggest the full workflow to people who will make videos often and want graphics that follow the voice. For one video, it's too much. Twenty overlapping skills make worse decisions than three good ones, so add them as jobs need them.

When an engine is needed, suggest Remotion for most people. Suggest HyperFrames if they know HTML and not React, or if Remotion's license doesn't fit their company.

## 3. Install one at a time

For each item: say what it is, install it, check it, record it, then continue. Never start the next one while one is failing, because errors pile up and become hard to separate.

| # | Item | Windows | Mac | Check |
| --- | --- | --- | --- | --- |
| 1 | Node.js | `winget install -e --id OpenJS.NodeJS.LTS` | `brew install node` | `node --version`, 22.20 or newer |
| 1 | Python | `winget install -e --id Python.Python.3.13` | `brew install python` | `python --version`, 3.10 or newer |
| 2 | FFmpeg | `winget install -e --id Gyan.FFmpeg` | `brew install ffmpeg` | `ffmpeg -version` |
| 3 | Engine: Remotion | `npx create-video@latest --skills` | same | `npx remotion versions` in the project |
| 3 | Or the starter project | Copy `SKILL_FOLDER/assets/starter` to a new folder, then `npm install` | same | `npm run check` |
| 3 | Engine: HyperFrames | `npx hyperframes init my-video` | same | `npx hyperframes preview` |
| 4 | Engine's skill | `npx remotion skills add`, or `npx hyperframes skills update` | same | It appears in the setup check |
| 5 | Transcription | See below | same | A 10-second clip becomes text with times |
| 6 | 3D | `npx remotion add @remotion/three` | same | A still of a simple shape |
| 7 | Blender | `winget install -e --id BlenderFoundation.Blender` | `brew install --cask blender` | It opens |

On Linux, use the system's package manager, and Node's official instructions if its version is too old. On a Mac without Homebrew, use the installers linked in `references/tools.md`.

**Transcription.** The starter project has it ready, as `npm run words`. In another Remotion project, add `@remotion/install-whisper-cpp` through `npx remotion add` and follow [its page](https://www.remotion.dev/docs/install-whisper-cpp/). For everything else, use Python: make a virtual environment, run `pip install faster-whisper`, then try it with `python SKILL_FOLDER/scripts/transcribe.py CLIP --model base`. Write the path of that environment's Python in `video-setup.md`, because the other skills need it for transcription. The model downloads on first use, so say its size first.

**Specialist skills** come last. If someone wants the whole collection, `references/full-workflow.md` has it, with a command for each source. Otherwise, one at a time:

```bash
npx skills add OWNER/REPO --list
npx skills add OWNER/REPO --skill SKILL-NAME
```

Read the skill's files before installing it. If anything looks unrelated to video, such as reading passwords or sending files away, stop and tell the person.

## 4. When to stop and ask

One yes covers the list. Pause again only for a paid license, an administrator password, a download over about 2 GB, replacing a version another project uses, or something that wasn't on the list. The person types passwords themselves.

## 5. Keep a record

Write `video-setup.md` in the project and update it after every item:

```markdown
# Video setup
Computer: Windows 11 · Goal: shorts and YouTube · Updated: [date]

- [x] Node.js 22.24, checked
- [x] FFmpeg 9.1, checked
- [ ] Remotion: next
```

Another session, or another assistant, can then continue from the same place.

## 6. Prove it works

With an engine, render a three-second test video and open it. With the quickest start, put captions on ten seconds of their own footage, using `video-captions`. Setup is finished when the person has seen a video made on their own computer. Then suggest one next step, usually `/video-brand` or `/video-shorts`.

## Common problems

| Problem | Try |
| --- | --- |
| "Command not found" right after installing | Open a new terminal. The old one doesn't know the new location |
| `npx` is blocked in PowerShell | Run it as `npx.cmd`, which avoids changing the computer's script policy |
| Remotion can't download its browser | Check the network, then point it to an installed Chrome with `--browser-executable` |
| 3D renders blank | Add `--gl=angle` |
| Transcription is very slow | Use a smaller model, or a shorter clip to test |
| Paths with spaces fail | Put the path in quotes |

After two failed attempts at the same step, stop. Show the exact error, explain what it probably means, and offer another route.
