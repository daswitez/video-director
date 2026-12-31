# Video Director

A complete guide to editing video with an AI assistant, from an empty computer to a finished file. It's a set of 21 skills that work together. Use one, or start at the beginning.

It coordinates the tools you have and shows you where to get the ones you don't. Each skill also knows when someone else's skill would do the job better, and offers it. **Nothing from other people is included.** Every tool and skill is linked to its official source, with its license.

## Install

You need [Node.js](https://nodejs.org) 22.20 or newer.

```bash
npx skills add daswitez/video-director
```

The installer asks which skills you want and which assistants you use. It works with Claude Code, Codex, Cursor, Gemini CLI, GitHub Copilot, OpenCode, Windsurf and [many more](https://github.com/vercel-labs/skills/blob/main/docs/agents.md).

| You want | Add to the command |
| --- | --- |
| To have it in every project | `-g` |
| All 21 skills | `--skill '*'` |
| Only one | `--skill video-shorts` |
| To choose the assistant | `-a claude-code -a codex` |
| To look before installing | `--list` |

If the assistant doesn't find the skills, for example on Windows, install again with `--copy`. To update later, use `npx skills update`.

Then open your assistant and type `/video-setup`, or `/video-diagnosis` if you aren't sure what you need. If yours doesn't use slash commands, write "use the video-setup skill".

## The skills

| Type this | It helps you |
| --- | --- |
| `/video-director` | Decide what to do next, and run a whole video |
| `/video-diagnosis` | Find what your video needs, and which skill fits |
| `/video-setup` | Install everything, one tool at a time, or create the full starter project |
| `/video-brand` | Define a look that's yours |
| `/video-study` | Break down a video you like |
| `/video-story` | Find the story, its shape and its tension |
| `/video-script` | Fix the words, the opening and the cuts |
| `/video-plan` | Decide what's on screen, and why |
| `/video-edit` | Turn raw footage into a rough cut with rhythm |
| `/video-shorts` | Make Reels, TikToks and Shorts in sixteen looks |
| `/video-youtube` | Edit long videos people stay for |
| `/video-clips` | Turn a long video into short ones |
| `/video-captions` | Make captions accurate and readable |
| `/video-graphics` | Design motion graphics |
| `/video-3d` | Create 3D shots |
| `/video-color` | Correct color, match shots and choose a look |
| `/video-sound` | Fix the voice and choose music |
| `/video-cover` | Make YouTube thumbnails and Reel covers |
| `/video-review` | Find what's wrong before posting |
| `/video-export` | Make the final files |
| `/video-learn` | Learn from the results |

You don't need to remember them. Describe what you want, and the assistant can choose.

## A good first hour

1. `/video-setup shorts`
2. `/video-brand`
3. `/video-shorts` with a 30-second script
4. `/video-review` on the result

## Examples

- "Here's a talking-head clip. Make it a Reel in the Builder look, with my brand."
- "Give me three different openings for this script and say which one you'd post."
- "This looks gray and my two cameras don't match. Fix it, then make it feel like a rainy forest."
- "I filmed all day and I don't know where to start. Make a rough cut."
- "Find the five best clips in this podcast."
- "Give me three thumbnail ideas for this video and check them at phone size."
- "My videos look amateur and I don't know why."
- "This feels slow. Tell me where, and why."

## The starter project

`/video-setup full workflow` creates a Remotion project that's ready to edit in. It finds the frame of every spoken word, keeps captions, graphics and sound on it, and takes numbered frames for review. It also has tools to put text behind a person and to hide a face. The code is ours and MIT, and everything it depends on is downloaded from its source.

It can also download the complete collection of specialist skills behind this setup, 60 skills from 19 sources, each from its own author.

## The reference library

`library/references/` has notes on fourteen creators, story structure with five lessons, editing, a guide to challenge videos, sixteen looks for short video, eleven styles, fifteen cinematic films by topic, color, openings, graphics, motion timing, sound, 3D, twelve cover patterns, a finished edit plan and six code examples. They're links and written notes, with no copied footage. The notes say what we saw and what's only our opinion.

## Good to know

- The assistant shows you what it will install and asks first. Skills from the internet can run code on your computer.
- Remotion is free for individuals and teams of up to three people. Larger companies need a license.
- The scripts run on your computer and send nothing anywhere.
- Your brand lives in your own project, not in this folder.
- This project isn't connected to the creators or tools it mentions.

## Changing the skills

Each skill carries its own copy of the examples and scripts it uses, so it works alone. The originals are in `library/`. Edit them there, then run:

```bash
python tools/build.py
```

It copies the files and checks that nothing is missing. In `library/references/README.md` there's a guide to adding your own examples.

## License

[MIT](LICENSE). You can use, change and share it. The tools it links to have their own licenses.
