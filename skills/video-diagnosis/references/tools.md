# Setup: what to download and where

Everything here is downloaded from its own source. Nothing is bundled with these skills. Install only what the job needs.

The setup check shows what's already on the computer. Links and licenses were checked on December 30, 2026. Installation steps change, so follow the official page when it differs from this one.

## Start here

Most videos need only these.

| Tool | What it's for | Get it | License |
| --- | --- | --- | --- |
| **Node.js** | Runs Remotion and HyperFrames | [nodejs.org](https://nodejs.org) | MIT |
| **FFmpeg** | Cutting, converting, audio, inspecting frames | [ffmpeg.org/download](https://ffmpeg.org/download.html) | LGPL or GPL, depending on the build |
| **Python 3** | Runs the small scripts in these skills | [python.org](https://www.python.org/downloads/) | PSF |
| **Remotion** | Video made with React | [remotion.dev](https://www.remotion.dev/docs/) | Free for individuals and teams of up to 3. [Larger companies pay](https://www.remotion.dev/docs/license/faq) |
| **HyperFrames** | Video made with HTML and GSAP | [github.com/heygen-com/hyperframes](https://github.com/heygen-com/hyperframes) | Apache-2.0. Needs Node 22.19 or newer, and the skills installer needs 22.20. Some style templates are paid |

Starting a project:

```bash
npx create-video@latest --skills     # new Remotion project with its official skills
npx remotion skills add              # add the skills to an existing Remotion project
npx skills add heygen-com/hyperframes   # HyperFrames skills; choose "Core Skills"
```

The `video-setup` skill also has a **starter project** for Remotion, with word timing, frame review and reusable pieces ready to use. `references/full-workflow.md` there explains it.

Packages in the starter, all installed from npm: `@remotion/transitions`, `motion-blur`, `noise`, `paths`, `shapes`, `lottie`, `google-fonts`, `layout-utils`, `media-utils` and `install-whisper-cpp` (Remotion's license), and [`@gl-transitions/remotion`](https://www.npmjs.com/package/@gl-transitions/remotion) (MIT).

## Transcription

Word timing is what lets graphics land on the right word. All of these run on the user's own computer.

| Tool | Choose it when | Link | License |
| --- | --- | --- | --- |
| **whisper.cpp** | The project already uses Remotion, through [`@remotion/install-whisper-cpp`](https://www.remotion.dev/docs/install-whisper-cpp/), or there's no Python setup | [ggml-org/whisper.cpp](https://github.com/ggml-org/whisper.cpp) | MIT |
| **faster-whisper** | Python is available and speed matters | [SYSTRAN/faster-whisper](https://github.com/SYSTRAN/faster-whisper) | MIT |
| **WhisperX** | Word timing has to be tighter, or there are several speakers | [m-bain/whisperX](https://github.com/m-bain/whisperX) | BSD-2-Clause |

With whisper.cpp, `large-v3-turbo` (1.6 GB) is a good balance on a recent computer, and `small` (0.5 GB) suits an older one. A larger model is more accurate and slower. Always correct names and unusual words by hand.

## Cutting a person out of the background

| Tool | Choose it when | Link | License |
| --- | --- | --- | --- |
| **The editor's own remover** | One or two short clips. Try this first | Premiere, Resolve, Final Cut, CapCut | Part of the editor |
| **MediaPipe** | Quick and light, soft edges are fine | [google-ai-edge/mediapipe](https://github.com/google-ai-edge/mediapipe) | Apache-2.0 |
| **Robust Video Matting** | Cleaner motion, with an NVIDIA card | [PeterL1n/RobustVideoMatting](https://github.com/PeterL1n/RobustVideoMatting) | GPL-3.0 |
| **rembg** | Still images | [danielgatis/rembg](https://github.com/danielgatis/rembg) | MIT, with separate licenses for models |
| **MatAnyone 2** | Fine hair detail in personal projects | [pq-yang/MatAnyone2](https://github.com/pq-yang/MatAnyone2) | **Non-commercial only** |

## 3D

| Tool | What it's for | Link | License |
| --- | --- | --- | --- |
| **Three.js** | The base for 3D in both engines | [mrdoob/three.js](https://github.com/mrdoob/three.js) | MIT |
| **@remotion/three** | Three.js inside Remotion | [remotion.dev/docs/three](https://www.remotion.dev/docs/three) | Remotion's license |
| **React Three Fiber** and **drei** | Easier 3D scenes in React | [fiber](https://github.com/pmndrs/react-three-fiber), [drei](https://github.com/pmndrs/drei) | MIT |
| **Blender** | Modeling, heavy scenes, realistic light | [blender.org](https://www.blender.org/download/) | GPL. Your renders are yours |
| **Blender MCP** | Lets the assistant control Blender | [ahujasid/blender-mcp](https://github.com/ahujasid/blender-mcp) | GPL-3.0. It can run any code in Blender, so save first |

In a Remotion project: `npx remotion add @remotion/three`

## Useful extras

| Tool | What it's for | Link | License |
| --- | --- | --- | --- |
| **auto-editor** | First pass at removing silences | [WyattBlue/auto-editor](https://github.com/WyattBlue/auto-editor) | Public domain |
| **PySceneDetect** | Finding cuts accurately in existing video | [Breakthrough/PySceneDetect](https://github.com/Breakthrough/PySceneDetect) | BSD-3-Clause |
| **librosa** | Finding beats in music | [librosa/librosa](https://github.com/librosa/librosa) | ISC |
| **Lottie** | Playing After Effects animations | [airbnb/lottie-web](https://github.com/airbnb/lottie-web) | MIT |
| **DaVinci Resolve** | Editing and the most complete free color tools | [blackmagicdesign.com](https://www.blackmagicdesign.com/products/davinciresolve) | Free version, or paid Studio |
| **davinci-resolve-mcp** | Lets the assistant control Resolve. We haven't tested it | [samuelgursky/davinci-resolve-mcp](https://github.com/samuelgursky/davinci-resolve-mcp) | MIT |
| **GSAP** | Animation in HyperFrames | [gsap.com](https://gsap.com) | [Free standard license](https://gsap.com/standard-license), not open source |
| **OpenCV** | Reading and changing frames with Python | [opencv/opencv-python](https://github.com/opencv/opencv-python) | MIT, and Apache-2.0 for OpenCV |
| **Manim** | Math and technical animation | [ManimCommunity/manim](https://github.com/ManimCommunity/manim) | MIT |

## Specialist skills

The [`skills` command](https://github.com/vercel-labs/skills) installs from GitHub:

```bash
npx skills add OWNER/REPO --list                # see what's inside, installs nothing
npx skills add OWNER/REPO --skill SKILL-NAME    # install one skill
```

Read a skill before installing it. The command also has `--no-telemetry` for people who prefer not to send usage data. The `video-diagnosis` skill can choose one for a job.

| Repository | What it adds | License |
| --- | --- | --- |
| [remotion-dev/skills](https://github.com/remotion-dev/skills) | Official Remotion rules | Remotion's license |
| [heygen-com/hyperframes](https://github.com/heygen-com/hyperframes) | HyperFrames, ready-made blocks, media | Apache-2.0 |
| [iart-ai/motion-design-skills](https://github.com/iart-ai/motion-design-skills) | Animation principles, color, composition, beat sync, logos, backgrounds, After Effects | MIT |
| [iart-ai/kinetic-typography-skills](https://github.com/iart-ai/kinetic-typography-skills) | Animated type | MIT |
| [iart-ai/tiktok-video-skills](https://github.com/iart-ai/tiktok-video-skills) | Captions and vertical video | MIT |
| [iart-ai/explainer-video-skills](https://github.com/iart-ai/explainer-video-skills) | Explainers, diagrams, whiteboard, isometric | MIT |
| [iart-ai/data-animation-skills](https://github.com/iart-ai/data-animation-skills) | Animated charts and infographics | MIT |
| [iart-ai/webgl-animation-skills](https://github.com/iart-ai/webgl-animation-skills) | Three.js, particles, shaders | MIT |
| [notedit/happy-skills](https://github.com/notedit/happy-skills) | Springs and physics, GSAP, promo videos | MIT |
| [Boriwatopal/agent-skill-remotion-motion-graphics](https://github.com/Boriwatopal/agent-skill-remotion-motion-graphics) | Logo and brand graphics in Remotion | MIT |
| [mos-ski/motion-video-skill](https://github.com/mos-ski/motion-video-skill) | Product videos with a hand-made feel | MIT |
| [anthropics/skills](https://github.com/anthropics/skills) | Design direction, themes, generative art | Each skill has its own. The design ones are Apache-2.0 |
| [moesuito/claude-skill-design-md](https://github.com/moesuito/claude-skill-design-md) | Writes a visual identity as a `DESIGN.md` file | Apache-2.0 |
| [CloudAI-X/threejs-skills](https://github.com/CloudAI-X/threejs-skills) | Three.js in depth: light, materials, models | MIT |
| [gl-transitions/gl-transitions](https://github.com/gl-transitions/gl-transitions) | Shader transitions | MIT |
| [ashad001/remotion-transitions](https://github.com/ashad001/remotion-transitions) | Custom Remotion transitions | MIT |
| [isaacrowntree/color-grade-ai](https://github.com/isaacrowntree/color-grade-ai) | Correction LUTs fitted by measurement. We haven't tested it. Needs Ruby and Python | MIT |
| [browser-use/video-use](https://github.com/browser-use/video-use) | Cutting footage by conversation | MIT |
| [digitalsamba/agent-video-toolkit](https://github.com/digitalsamba/agent-video-toolkit) | FFmpeg, Blender, screen recording | MIT |
| [louisedesadeleer/clipify](https://github.com/louisedesadeleer/clipify) | Long video to vertical clips that follow the speaker | MIT |
| [AgriciDaniel/claude-shorts](https://github.com/AgriciDaniel/claude-shorts) | Scores and captions clips from a long video | MIT |
| [thecraighewitt/skills](https://github.com/TheCraigHewitt/skills) | YouTube titles, hooks, thumbnails, channel strategy | MIT |
| [blixvip/skills](https://github.com/blixvip/skills) | Talking-head planning, After Effects scripting, thumbnails | MIT |
| [whaleyxbt/claude-motion](https://github.com/whaleyxbt/claude-motion) | Motion taste, sound design, review loop | MIT |
| [NewTurn2017/make-awesome-video](https://github.com/NewTurn2017/make-awesome-video) | Director's notes and quality checks | MIT |
| [dev-isaacmello/extreme-motion-design](https://github.com/dev-isaacmello/extreme-motion-design) | High-end motion design (in Portuguese) | MIT |
| [Vincentwei1021/video-shotcraft](https://github.com/Vincentwei1021/video-shotcraft) | Product videos | Apache-2.0 |
| [Vibha-Ramprakash/claude-video-effects](https://github.com/Vibha-Ramprakash/claude-video-effects) | 56 effects around a person | **Unclear for paid work.** The README allows client videos and the LICENSE file says non-commercial. Ask the author |

## Music, sound, footage and models

Check the license on the page of each item, because one site can hold several.

| Source | Good for | Watch for |
| --- | --- | --- |
| [YouTube Audio Library](https://www.youtube.com/audiolibrary) | Music and effects for YouTube | Some tracks need credit |
| [Freesound](https://freesound.org) | Sound effects | Each file has its own license, some non-commercial |
| [Pexels](https://www.pexels.com) and [Pixabay](https://pixabay.com) | Stock footage and photos | Recognizable people and brands |
| [Poly Haven](https://polyhaven.com) | 3D models, textures, lighting | [CC0](https://polyhaven.com/license), free for any use |
| [Google Fonts](https://fonts.google.com) | Fonts | Keep the license with the project |
