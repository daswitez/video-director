# The full workflow

Everything needed to edit talking-head videos and motion graphics as code, with each graphic on its word. It's the setup the author of these skills uses, without their brand or footage.

## The idea

One table holds the frame of every spoken word. Captions, graphics, zooms and sounds read from it, so a video stays in sync and a correction happens in one place.

**Footage, word times, corrected text, direction, scenes, frame review, export, archive.** `AGENTS.md` in the starter project explains each step, so any assistant that opens the folder can follow it.

## Install in this order

| # | What | How | Size |
| --- | --- | --- | --- |
| 1 | Node.js, FFmpeg, Python | As in the setup table | |
| 2 | Starter project | Copy `assets/starter` from the `video-setup` skill to a new folder. Rename `gitignore.txt` to `.gitignore`. Run `npm install`, then `npm run check` | About 350 packages |
| 3 | First render | `npm run frames -- --render Template --words src/template/words.ts --guides`, then open the sheet | Remotion downloads a browser the first time |
| 4 | Whisper | `npm run words -- public/source/<short clip>` downloads whisper.cpp and the `large-v3-turbo` model | 1.6 GB. `--model small` is 0.5 GB |
| 5 | Cutouts and hidden faces | A virtual environment in `.venv`, then `pip install mediapipe opencv-python numpy` | Optional |
| 6 | HyperFrames | `npx hyperframes init my-graphics`, in a separate folder | Optional |
| 7 | Specialist skills | The list below | Small |

If a project already exists, keep it, and copy only the parts it lacks, such as `tools/` and `src/lib/`.

## Specialist skills

Start with the first group. Add from the others when a job needs them, because an assistant chooses worse from sixty skills than from ten.

| Group | Repository | Skills |
| --- | --- | --- |
| **Start** | remotion-dev/skills | `remotion-best-practices`, `remotion-captions`, `remotion-markup`, `remotion-render` |
| | blixvip/skills | `motion-plan` |
| | iart-ai/motion-design-skills | `animation-principles`, `motion-art-direction`, `shot-composition` |
| | iart-ai/tiktok-video-skills | `short-form-video`, `caption-animation` |
| | whaleyxbt/claude-motion | `review-loop`, `sound-design` |
| **Graphics** | iart-ai/kinetic-typography-skills | `kinetic-typography` |
| | iart-ai/motion-design-skills | `color-motion`, `motion-background`, `logo-animation`, `beat-sync-editing` |
| | notedit/happy-skills | `spring-animation` |
| | Boriwatopal/agent-skill-remotion-motion-graphics | `remotion-motion-graphics` |
| | mos-ski/motion-video-skill | `motion-video` |
| | remotion-dev/skills | `remotion-maps` |
| | gl-transitions/gl-transitions, ashad001/remotion-transitions | Transitions |
| | dev-isaacmello/extreme-motion-design | `extreme-motion-design` |
| **Design** | anthropics/skills | `frontend-design`, `canvas-design`, `theme-factory`, `algorithmic-art` |
| | moesuito/claude-skill-design-md | `design-md` |
| **HyperFrames** | heygen-com/hyperframes | `hyperframes`, `hyperframes-cli`, `hyperframes-registry`, `media-use`, `reverse-any-video`, `style-sampling` |
| **Footage** | browser-use/video-use | `video-use` |
| | Vibha-Ramprakash/claude-video-effects | Effects that follow a face. Check its license first |
| **Other** | NewTurn2017/make-awesome-video, Vincentwei1021/video-shotcraft | Quality checks, product films |
| | iart-ai/motion-design-skills, blixvip/skills | `after-effects`, `ae-extendscript` |

Links and licenses are in `references/tools.md`. Install with `npx skills add OWNER/REPO --skill NAME`.

When two disagree, the project's own `AGENTS.md` wins, then the video's `DESIGN` file.
