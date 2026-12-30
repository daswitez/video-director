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

## The complete collection

These are all the video and design skills from other authors that the author of this set uses: 60 from 19 sources, plus the ones under the commands. Offer them when someone asks for everything. Show the list, get one yes for it, then run one line at a time and check that the skills appear before the next. Run them in the project folder, and add `-a` with the person's assistant, such as `-a claude-code`.

```bash
npx skills add remotion-dev/skills --skill remotion-best-practices remotion-captions remotion-create remotion-docs remotion-elements remotion-interactivity remotion-maps remotion-markup remotion-multimedia remotion-render remotion-studio remotion-upgrade
npx skills add heygen-com/hyperframes --skill hyperframes hyperframes-cli hyperframes-registry media-use reverse-any-video style-sampling figma remotion-to-hyperframes slideshow
npx skills add iart-ai/motion-design-skills --skill after-effects animation-principles beat-sync-editing color-motion logo-animation motion-art-direction motion-background remotion-video shot-composition
npx skills add iart-ai/kinetic-typography-skills --skill kinetic-typography
npx skills add iart-ai/tiktok-video-skills --skill caption-animation short-form-video
npx skills add blixvip/skills --skill ae-extendscript motion-animate motion-assets motion-design motion-pipeline motion-plan shader-ui thumbnail
npx skills add whaleyxbt/claude-motion --skill review-loop sound-design web-sims
npx skills add anthropics/skills --skill algorithmic-art canvas-design frontend-design theme-factory
npx skills add digitalsamba/agent-video-toolkit --skill ffmpeg remotion
npx skills add gl-transitions/gl-transitions --skill gl-transitions
npx skills add ashad001/remotion-transitions --skill remotion-transitions
npx skills add notedit/happy-skills --skill spring-animation
npx skills add Boriwatopal/agent-skill-remotion-motion-graphics --skill remotion-motion-graphics
npx skills add mos-ski/motion-video-skill --skill motion-video
npx skills add NewTurn2017/make-awesome-video --skill make-awesome-video
npx skills add dev-isaacmello/extreme-motion-design --skill extreme-motion-design
npx skills add Vincentwei1021/video-shotcraft --skill video-shotcraft
npx skills add browser-use/video-use --skill video-use
npx skills add moesuito/claude-skill-design-md --skill design-md
```

Left out of the commands on purpose:

- **`effects`**, from Vibha-Ramprakash/claude-video-effects. Its license file says non-commercial and its README allows client work, so the person decides after reading both. `npx skills add Vibha-Ramprakash/claude-video-effects`
- **`motion-design`**, from whaleyxbt/claude-motion. The one from blixvip/skills has the same name, and the second would replace the first.
- **Commands for working faster**, from blixvip/skills, such as `asap`, `huh` and `github`. They aren't about video. `npx skills add blixvip/skills --list` shows them.

When two disagree, the project's own `AGENTS.md` wins, then the video's `DESIGN` file.
