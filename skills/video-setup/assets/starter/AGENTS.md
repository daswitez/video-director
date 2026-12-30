# Editing video as code

A guide for any assistant working in this folder. Videos here are made in Remotion and follow the voice word by word.

## Making a video

1. **Footage.** Put it in `public/source/` and leave it as it is. Processed versions go in `public/<video>/`.
2. **Word times.** `npm run words -- public/source/<file> --lang en` writes `out/words/<file>.words.ts`.
3. **Text.** Correct what was misheard, especially names. Keep the way the person speaks.
4. **Direction.** Copy `DESIGN.md` to `DESIGN-<video>.md` and fill it in before animating. It holds the look and the plan.
5. **Scenes.** Copy `src/template/` to `src/<video>/`, paste the words into `words.ts`, change `theme.ts`, and register the composition in `src/Root.tsx`.
6. **Review.** `npm run frames -- --render <Composition> --words src/<video>/words.ts --guides`, then look at the sheets in `out/frames/`.
7. **Export.** `npm run export -- <Composition> out/<name>.mp4`.
8. **Archive.** Once it's approved, move the video's source, footage and exports to an archive folder. Nothing gets deleted.

## Commands

| Command | What it does |
| --- | --- |
| `npm run dev` | Opens Remotion Studio to preview |
| `npm run check` | Checks types and code |
| `npm run words -- <video>` | Finds the frame of each word. Add `--compare src/<video>/words.ts` to test a table against the audio |
| `npm run frames -- <video> --every 15` | Numbered frames and contact sheets |
| `npm run export -- <Composition> out/<name>.mp4` | High-quality H.264 to publish |
| `npm run master -- <Composition> out/<name>.mov` | ProRes, to continue in another editor |
| `npm run transparent -- <Composition> out/<name>.mov` | ProRes 4444 with transparency, for graphics over footage |
| `python tools/person.py cutout ...` | Cuts a person out, to put text behind them |
| `python tools/person.py censor ...` | Hides a face behind large pixels |

## The pieces in `src/lib/`

| File | What it gives |
| --- | --- |
| `timeline.ts` | `at("phrase", i)` and `end("phrase")` read the word table |
| `anim.ts` | `useF`, `ramp`, `sp` (spring), `keys`, `shake`, `rnd` |
| `Scenes.tsx` | Shows each scene in its range. `checkScenes` stops the render if there's a gap |
| `Say.tsx` | A phrase that appears word by word, with highlights |
| `Captions.tsx` | `chunk(P)` and `<Captions>`, which can hide while a graphic says the same thing |
| `Plate.tsx` | The footage, with soft zooms |
| `Sfx.tsx` | A sound whose loudest point lands on a frame |

Also installed: transitions (including shader ones, which render with `--gl=angle`), motion blur, noise, paths, shapes, Lottie, Google Fonts and text measuring. Keep all `remotion` and `@remotion/*` packages on the same version.

## Why it's built this way

- **Everything depends on the current frame.** CSS transitions, clocks and `Math.random()` change between renders. Use `rnd("name")` for variation.
- **Every time comes from `words.ts`.** When something is out of sync, one number changes and the captions, scenes and sounds all follow.
- **Times are written at 30 fps**, even when the video runs at 60. `useF()` converts them.
- **One scene at a time**, overlapping only during a transition.
- **The face stays clear.** Measure where it is in each video and write it in the design file. Full-screen scenes are the exception.
- **Each video has its own look**, taken from its subject and footage.

## Ask the person before

Paying for something, uploading footage, generating media or voices, publishing, or adding on-screen text the speaker doesn't say.

## When delivering

Give the path, length, resolution and size of each file. List any text you wrote, and say what was checked and what wasn't.
