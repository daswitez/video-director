# Color, explained

**Correction** makes the picture true and even. **Grading** gives it a feeling. Correction comes first, because a look placed on top of a mistake turns each shot into a different color.

| File | What's inside |
| --- | --- |
| This page | The order, reading scopes, skin, matching, phones and log |
| `looks.md` | Ten looks, what each is for, and how to build your own |
| `lessons/` | Three colorists' methods, studied one by one from the full transcript |
| `learn.md` | Free guides and videos, and what to watch in each |

## The order

| Step | Question | Tool |
| --- | --- | --- |
| 1. Convert | Is it log or HDR? Turn it into normal color first | Color management, or the camera maker's LUT |
| 2. Exposure | Is the important thing bright enough? | Exposure, offset |
| 3. Balance | Do white things look white, in this light? | Temperature and tint |
| 4. Contrast | Are there real darks, without losing hair and clothes? | Contrast, with the pivot on middle gray so brightness stays put |
| 5. Match | Do neighboring shots belong together? | Compare with one chosen shot |
| 6. Fix parts | Is one color or area distracting? | Hue curves, masks |
| 7. Look | What should it feel like? | Wheels, curves or a LUT, at partial strength |
| 8. Finish | Does it need grain or a vignette? | Last, and lightly |

Colorists argue about details, and most of them agree on the shape: convert, then balance, then style. Large corrections go before small ones, since fixing exposure often fixes half of the rest.

Do steps 1 to 4 on one good shot of each scene. Match the others to it. Then put one look over everything.

### Look first or look last?

Two colorists we studied closely, Cullen Kelly and Waqas Qazi, agree on nearly everything: convert properly, use the same named steps on every shot, set exposure for the subject, one tool per job, and never repair with a LUT. They differ on when the look goes on.

| | Look last (`lessons/waqas-qazi.md`) | Look first, work under it (`lessons/cullen-kelly.md`) |
| --- | --- | --- |
| **How** | Match everything neutrally, then add the look on top | Choose the look early, keep it at the end of the chain, and correct while seeing it |
| **Good for** | One scene, a new client, a look not decided yet | A series, one camera and room, many shots |
| **Risk** | The look changes the balance, and shots need a second pass | A wrong look bends every correction |

In both cases the look sits after the corrections in the chain, and it's identical on every shot.

### Two rules that save the most work

- **React.** At each step ask if anything is needed. Often it isn't.
- **Darken what distracts** before brightening the subject. If exposure was set for the subject, it's already right.

## Reading scopes

Eyes adapt. After ten minutes, a green picture looks normal. Scopes don't adapt, so use them to check what you see and not to decide for you.

| Scope | Shows | Look for |
| --- | --- | --- |
| **Waveform** | Brightness, with the same left and right as the picture | Flat lines at the top or bottom, where detail is lost |
| **Parade** | Red, green and blue separately | Something gray in the picture, where all three should be level |
| **Vectorscope** | Which color, by angle, and how strong, by distance from the center | A cloud pushed to one side, which means a cast |
| **Histogram** | How much of the picture is dark or bright | A pile against either wall |

Choose the scope by the question: waveform for brightness and contrast, parade for balance, vectorscope for too much color, histogram for lost darks. Extreme saturation can look normal on a waveform. `lessons/darren-mostyn.md` reads three real shots this way.

Before correcting a spike, find out what it is. It may be a red sweater.

Pure black at 0 and pure white at 100 aren't targets. Fog has no black, and a night street has almost no white. Moving a warm night to the center of the vectorscope makes it neutral and takes the night away.

## Skin

- On a vectorscope, skin of every tone falls near one line, between yellow and red, at about half past ten on a clock. It's the color of blood under the skin. It's a guide, and a sunset or a neon light can move it for good reason.
- **Brightness depends on the person and the scene.** Printed charts give ranges by ethnicity, and they're rough. A better test: does this person look like themselves, in this light? Deep skin shouldn't be lifted until it goes gray, and pale skin shouldn't be pushed until it's flat.
- Highlights on deep skin carry its shape. Keep them, and keep the color in the darker parts.
- Grade the whole picture first. Isolate skin only if it's still wrong, because a hard selection shows on moving faces.
- Hands count as skin. When the face is hidden or small, compare hands between shots.
- If a look damages skin, lower its strength before trying to repair it.

## Matching shots

1. Choose the reference: the shot people see longest.
2. Put both side by side, as still images.
3. Match brightness first, then contrast, then temperature and tint, then saturation.
4. Compare the same thing in both: a face, a wall, a shirt.
5. Use false color, if the editor has it, on one thing that appears in every shot, such as a hand. Different bands mean different exposure.
6. Watch the cut itself, twice, with your eyes relaxed. If you don't notice it, stop.

Two shots with different subjects **should** measure differently. A person by a window and the street outside don't need the same waveform.

## What did the camera record?

| Footage | How it looks | What to do |
| --- | --- | --- |
| **Normal (Rec.709)** | Finished | Correct gently. There's less room |
| **Log** (S-Log3, C-Log3, V-Log, D-Log M, Apple Log) | Gray and flat | Convert with that exact camera setting, then correct |
| **Phone HDR** (HLG or Dolby Vision) | Bright on the phone, strange in some editors | Convert to standard color, or turn HDR off before filming |
| **A finished look from the phone** | Strong already | Leave it. A second look on top usually breaks it |

- A **conversion LUT** translates one camera's log. The wrong one gives odd contrast and odd skin. A **creative LUT** is a look, made for normal footage.
- A LUT can't recover a blown sky, and it can clip bright areas. Correct exposure before it if your editor allows it.
- **8-bit** files, which is most phone and drone footage, have fewer steps. Strong changes leave bands in skies and walls. Keep changes small, and add a little grain.
- In log, follow the camera maker's exposure advice, and film a gray card or a white sheet of paper for two seconds. It solves most of step 3.

**Official conversion LUTs:** [Sony](https://pro.sony/en_IN/technology/professional-video-lut-look-up-table), [Canon](https://www.canon.co.uk/software/canon-luts/), [DJI](https://www.dji.com/lut). For others, search the camera maker's own site for "LUT". Premiere, DaVinci Resolve and Final Cut can convert the common ones without a file.

## Before you judge

- Turn off night mode, True Tone and automatic brightness.
- Sit in a room with neutral light, and look away for a minute now and then.
- Check on a phone, since that's probably where people will watch.
- Compare with one still from a video you admire, beside yours.
