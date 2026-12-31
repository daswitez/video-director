# Video Director

Edit video by talking to your AI assistant. It's a set of 21 skills that teach it how to find a story, cut footage, add captions, fix color and sound, design graphics and export, and when to leave things alone.

It works in any style and with your own brand. It coordinates the tools you have and shows you where to get the ones you don't. **Nothing from other people is included.** Every tool and skill is linked to its official source, with its license.

## Start

You need [Node.js](https://nodejs.org) 22.20 or newer to install it. In your project folder, run:

```bash
npx skills add daswitez/video-director --skill "*"
```

Choose your assistant when it asks. It works with Claude Code, Codex, Cursor, Gemini CLI, GitHub Copilot, OpenCode, Windsurf and [many more](https://github.com/vercel-labs/skills/blob/main/docs/agents.md).

Then open the assistant in that folder and type:

```
/video-director I have a clip of me talking. Help me turn it into a Reel.
```

That's the only one you need to remember. It looks at what you have, installs what's missing if you agree, and brings in the other skills. If your assistant doesn't use slash commands, write "use the video-director skill". You can write in your own language.

## What to say

| You have | Say something like |
| --- | --- |
| **An idea** | "I want to make a video about why I quit my job. Find the story." |
| **A script** | "Give me three different openings and say which one you'd post." |
| **Footage** | "I filmed all day and I don't know where to start. Make a rough cut." |
| **A long video** | "Find the five best clips in this podcast." |
| **A cut that needs finishing** | "Add captions and music, and fix the color. It looks gray." |
| **A finished video** | "This feels slow. Tell me where, and why." |
| **A video you love** | "How is this edited? Make mine feel like that, with my brand." |
| **A problem** | "My videos look amateur and I don't know why." |

## Two ways to work

| | Quick | With animated graphics |
| --- | --- | --- |
| **You can** | Cut, turn horizontal into vertical, caption, color, add music, export | All of that, plus graphics on each word, 3D and templates |
| **You need** | FFmpeg, Python and a free transcription tool | Also Remotion or HyperFrames |
| **Good for** | Your first video, and most talking videos | Explainers, channels with a designed look |

Start with the quick one. `/video-setup` installs either, one tool at a time.

## The skills

Use one directly when you know what you want.

**Before filming**

| Type this | It helps you |
| --- | --- |
| `/video-story` | Find the story, its shape and its tension |
| `/video-script` | Fix the words and the opening |
| `/video-study` | Break down a video you like |
| `/video-brand` | Define a look that's yours |

**Making it**

| Type this | It helps you |
| --- | --- |
| `/video-edit` | Turn raw footage into a rough cut with rhythm |
| `/video-plan` | Decide what's on screen, and why |
| `/video-shorts` | Make Reels, TikToks and Shorts in sixteen looks |
| `/video-youtube` | Edit long videos people stay for |
| `/video-clips` | Turn a long video into short ones |

**Finishing it**

| Type this | It helps you |
| --- | --- |
| `/video-color` | Correct color, match shots and choose a look |
| `/video-sound` | Fix the voice and add music |
| `/video-graphics` | Design motion graphics |
| `/video-3d` | Create 3D shots |
| `/video-captions` | Make captions accurate and readable |
| `/video-cover` | Make YouTube thumbnails and Reel covers |
| `/video-review` | Find what's wrong before posting |
| `/video-export` | Make the final files |

**At any time**

| Type this | It helps you |
| --- | --- |
| `/video-director` | Decide what to do next, and run a whole video |
| `/video-setup` | Install what you need, one tool at a time |
| `/video-diagnosis` | Find out why a video isn't working |
| `/video-learn` | Learn from the results |

## More ways to install

| You want | Add to the command |
| --- | --- |
| To have it in every project | `-g` |
| Only one skill | `--skill video-shorts` instead of `--skill "*"` |
| To choose the assistant | `-a claude-code -a codex` |
| To look before installing | `--list` |

If the assistant doesn't find the skills, for example on Windows, install again with `--copy`. To update later, use `npx skills update`.

## The starter project

`/video-setup full workflow` creates a Remotion project that's ready to edit in. It finds the frame of every spoken word, keeps captions, graphics and sound on it, and takes numbered frames for review. It also has tools to put text behind a person and to hide a face. The code is ours and MIT, and everything it depends on is downloaded from its source.

It can also download the complete collection of specialist skills behind this setup, 60 skills from 19 sources, each from its own author.

## The reference library

`library/references/` has notes on fourteen creators, story structure with five lessons, editing, a guide to challenge videos, sixteen looks for short video, eleven styles, fifteen cinematic films by topic, color, openings, graphics, motion timing, sound, 3D, twelve cover patterns, a finished edit plan and six code examples. They're links and written notes, with no copied footage. The notes say what we saw and what's only our opinion.

## Good to know

- It recommends, and you decide. Taste, truth and what to publish are yours.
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
