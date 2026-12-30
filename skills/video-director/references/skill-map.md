# Skill map: who does what

Use this to choose the engine first, then the fewest specialists that cover the job. One or two is usually enough. Links and licenses are in `references/tools.md`.

## Choose the engine

| Situation | Suggested engine | Why |
| --- | --- | --- |
| A project already exists | Whatever it uses | Moving engines is rarely worth it |
| Synced talking head, templates, many versions of one video | **Remotion** | Reusable components and exact control by frame |
| Someone who knows HTML and CSS but not React | **HyperFrames** | Plain web files, no build step |
| They want ready-made blocks to adapt | **HyperFrames** | Its registry has hundreds |
| Cuts, trims, resizing, audio, subtitles from a file | **FFmpeg** alone | An animation engine would be extra work |
| Realistic 3D or complex models | **Blender**, then import the render | Three.js gets slow and hard to light |
| They finish in Premiere, Resolve, Final Cut or CapCut | Any, exporting transparent graphics | The person keeps control of the final edit |

Give one recommendation with the reason, instead of a list of options.

## Choose the specialists

| Job | Skill to look for | Where |
| --- | --- | --- |
| Remotion rules, captions, maps, rendering | `remotion-best-practices` and its companions | remotion-dev/skills |
| HyperFrames | `hyperframes`, `hyperframes-registry` | heygen-com/hyperframes |
| Cutting raw footage | `video-use` | browser-use/video-use |
| Clips from a long video | `clipify` or `shorts` | louisedesadeleer/clipify or AgriciDaniel/claude-shorts |
| Titles, hooks and thumbnails for YouTube | `title-craft`, `hook-writing`, `thumbnail-design` | thecraighewitt/skills |
| Planning visuals over a talking head | `motion-plan` | blixvip/skills |
| Natural-feeling movement | `animation-principles` | iart-ai/motion-design-skills |
| Springs and physical movement | `spring-animation` | notedit/happy-skills |
| Logos and backgrounds | `logo-animation`, `motion-background` | iart-ai/motion-design-skills |
| Logo and brand promos in Remotion | `remotion-motion-graphics` | Boriwatopal/agent-skill-remotion-motion-graphics |
| A hand-made look | `motion-video` | mos-ski/motion-video-skill |
| Avoiding a generic design | `frontend-design`, `theme-factory` | anthropics/skills |
| Writing the look down | `design-md` | moesuito/claude-skill-design-md |
| Art direction, color, framing | `motion-art-direction`, `color-motion`, `shot-composition` | iart-ai/motion-design-skills |
| Animated type | `kinetic-typography` | iart-ai/kinetic-typography-skills |
| Vertical video and captions | `short-form-video`, `caption-animation` | iart-ai/tiktok-video-skills |
| Explainers and diagrams | `explainer-video`, `diagram-animation` | iart-ai/explainer-video-skills |
| Charts | `chart-animation` | iart-ai/data-animation-skills |
| Transitions | `gl-transitions` | gl-transitions/gl-transitions |
| Cutting to music | `beat-sync-editing` | iart-ai/motion-design-skills |
| Sound effects | `sound-design` | whaleyxbt/claude-motion |
| 3D | `threejs-lighting`, `threejs-materials`, `threejs-animation` | CloudAI-X/threejs-skills |
| Blender or FFmpeg | `blender`, `ffmpeg` | digitalsamba/agent-video-toolkit |
| After Effects | `ae-extendscript`, or `after-effects` | blixvip/skills, or iart-ai/motion-design-skills |
| Rebuilding the structure of a reference | `reverse-any-video` | heygen-com/hyperframes |
| Critique | `review-loop` | whaleyxbt/claude-motion |

Two repositories use the name `threejs-animation`. Installing both can overwrite one, so choose one.

The skills in this set all start with `video-`, such as `video-shorts`, so they don't clash with others. If one is missing, offer to install it with the same `npx skills add` command, or do that step with what's here.

## Common combinations

- **Everything, as code:** the full workflow in `video-setup`, with a starter project.
- **YouTube talking head:** Whisper, one engine, its official skill. Add `motion-plan` if the plan feels thin.
- **Reels from a long video:** Whisper, FFmpeg, `short-form-video`, `caption-animation`.
- **Explainer without footage:** one engine, `explainer-video`, `animation-principles`.
- **Product film:** Remotion with `@remotion/three`, `threejs-lighting`, `sound-design`.
- **Graphics for another editor:** one engine, exporting ProRes 4444 or another format with transparency.

## When skills disagree

They will, because each was written by someone with different taste. Keep the person's request first, then the brand, then the direction agreed in the plan. Within what's left, prefer the calmer advice, since adding energy later is easier than removing clutter.
