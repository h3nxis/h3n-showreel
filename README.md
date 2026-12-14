<div align="center">

# H3N — THE COMPOUND ENGINEER

### A 20-second motion-graphics résumé showreel for **H3N · CHEM & SOFTWARE ENGINEER**

[![Poster — the end card: cobalt braces around the H3N wordmark, the kicker THE COMPOUND ENGINEER, and the role bar CHEM & SOFTWARE ENGINEER](docs/poster.jpg)](h3n-showreel.mp4)

**▶ [Play the showreel — `h3n-showreel.mp4`](h3n-showreel.mp4)** — 20.0 s · 1920×1080 · 30 fps · stereo 48 kHz

</div>

---

## The idea

**H3N is a chemical formula — ammonia, NH₃ — so the film opens on an equation it has to answer: `CHEMISTRY + CODE → ?`** … and pays it off at the midpoint, when orange **CHEM** and cobalt **CODE** collide and become one N bonded to three H atoms. The name *is* the answer, and "compound" means both a substance made of bonded elements and a career made of two disciplines.

## What plays

| Time | Scene | What happens |
| --- | --- | --- |
| 0–2 s | **Hook** | Orange field, giant "CHEMISTRY", a bubbling flask and `react(chem, code) → ?`. A cobalt "+ CODE" slab punches in at 0.5 s, a lime "?" disc pops at 1.0 s — then the "?" scales up, turns bone, and becomes the paper of the next scene. |
| 2–6 s | **CHEM** | Bone lab paper: "CHEM / MATTER, TRANSFORMED.", the Haber–Bosch equation `N₂ + 3H₂ → 2NH₃`. N₂ and 3 H₂ feed down two pipes into a hex reactor; two NH₃ molecules pop out of the liquid and rocket through the outlet. The hexagon opens into solid cobalt. |
| 6–10 s | **CODE** | Cobalt world framed by giant lime braces: "SOFTWARE / ENGINEER / LOGIC, COMPILED." A react.js editor types itself; a cursor clicks RUN; the execution trace steps down the three lines; `"H3N"` pops out at 8.0 s, flies to centre and expands into lime. |
| 10–14 s | **FUSION** | The lime splits into **CHEM** | **CODE**, a lime "+" snaps onto the seam at 10.5 s, the panels squeeze and collide at 11.0 s. On ink, one N and three H atoms bond into NH₃. A 1-frame lime flash cuts at 12.0 s to the paper card: **H3N**, `CHEM + CODE → H3N`, **THE [COMPOUND] ENGINEER**. |
| 14–16 s | **Montage** | Eight hard cuts of 0.25 s on 8th notes: BOND. / {BUILD.} / REACT. / ▶RUN. / SHIP. ↗ / COMPOUND. / ONE NAME. / H3N. |
| 16–20 s | **End card** | The last H3N match-cuts from ink to bone with identical geometry; cobalt braces slam around it, the kicker and the role bar **CHEM & SOFTWARE ENGINEER** land, ghost hexagons drift slowly, hold to 20.0 s. |

## Storyboard

![Storyboard sheet — each of the six scenes at +0.3 s and at its middle](docs/storyboard-sheet.jpg)

*Each scene at start + 0.3 s and at its middle, from `npx hyperframes snapshot --review`.*

## The eight-shot montage (14.0–16.0 s)

![Montage sheet — eight 0.25 s shots: BOND., {BUILD.}, REACT., RUN., SHIP., COMPOUND., ONE NAME., H3N](docs/montage-sheet.jpg)

## Under the hood

- **HTML → MP4, frame by frame.** [HyperFrames](https://hyperframes.heygen.com) 0.10.44 seeks one paused [GSAP](https://gsap.com) 3.15 timeline per scene through 600 frames and captures each one, so every render is identical.
- **No footage, no stock, no AI images.** Every pixel is flat colour fields, a CSS grid, inline SVG and type. Even the grain is a 512 px noise tile generated in-project.
- **Palette as a rule, not a mood.** Five flat printing inks — ink `#101012`, bone `#F2EEE3`, oxide orange `#FF4A14` (`#D8370A` for orange on paper), cobalt `#2338F5`, acid lime `#D6FF3B` — on a 60 / 300 px lab-notebook grid. Lime is rationed to mean *live / the result*: the "?", the stoichiometric 3, the RUN button and the returned token, the bonds, the highlight bars.
- **One chain of hand-offs.** "?" disc → paper · hex reactor → cobalt · `"H3N"` token → lime split · lime split → collision → NH₃ molecule → flash → paper H3N card → hard cut → eight-shot montage → H3N match cut → end card.
- **Type.** Anton for display (up to 670 px), JetBrains Mono for the lab / terminal voice, Archivo as fallback — woff2 files in `assets/fonts/`, SIL Open Font License 1.1.
- **Sound.** An original 120 BPM electronic score in A minor, synthesized from scratch in Python (`tools/make_soundtrack.py`): four-on-the-floor kick, claps, hats, 16th-note bass, an arp that opens its filter in the code world, sub impacts and risers — half-time break at 10.0 s, snare-roll build and drop on the 12.0 s reveal, cadence under the end card. Pixabay-licensed SFX sit on the visible actions: +CODE, ?, the NH₃ pops, the wipes, typing and the RUN click, the H3N token, "+", the three H bonds, the collision, the drop, each montage cut, the role bar.
- **Facts stay facts.** No employers, metrics, degrees, dates or job titles appear anywhere. The only real-world content is the person's name and role and the chemistry (Haber–Bosch: N₂ + 3H₂ → 2NH₃, Fe catalyst, 450 °C, 200 atm, ΔH° −92.4 kJ/mol, exothermic).

### Specs (measured on the delivered file)

| | |
| --- | --- |
| Video | H.264 High, 1920×1080, yuv420p, 30.00 fps, 600 frames, 20.000 s, 11.66 Mbps |
| Audio | AAC-LC, 48 kHz stereo, 206 kbps — −14.1 LUFS integrated, true peak −1.3 dBFS, 0 clipped samples, no silence |
| File | 28.3 MB — `h3n-showreel.mp4` |
| `npx hyperframes check` | 0 errors (runtime, motion, contrast 61/61, audio all clean); the warnings kept on purpose are explained in `REVIEW.md` |

## Run it locally

```bash
npm run dev      # live Studio preview in the browser
npm run check    # lint + runtime + layout + motion + contrast + craft
npm run render -- -o h3n-showreel.mp4 --quality delivery   # re-render the film (uses hyperframes@0.10.44 via npx)

python tools/make_soundtrack.py   # rebuild the score, SFX layer and master (numpy, scipy, soundfile)
```

## Project layout

```text
index.html               root composition: six scene hosts + the soundtrack clip
compositions/            s1-hook · s2-chem · s3-code · s4-fusion · s5-montage · s6-endcard
assets/
  fonts/                 Anton, Archivo, JetBrains Mono (woff2, OFL)
  audio/                 h3n-showreel-mix.wav — mastered score + SFX (−14.0 LUFS, −1.4 dBTP)
  grain.png              512 px grain tile
tools/
  make_soundtrack.py     score synthesis + SFX placement + look-ahead peak limiter
  sfx_src/               Pixabay-licensed SFX used in the mix
docs/                    poster and review sheets used in this README
h3n-showreel.mp4         the film
STORYLINES.md            three storylines — the one built, and two that were not
SPEC.md                  the director's brief: every adjective turned into a number
STORYBOARD.md            six frames with reads, timings and sound
REVIEW.md                review notes, fresh-eyes pass, warnings kept, credits
```

## Docs

- **[STORYLINES.md](STORYLINES.md)** — the built concept plus two full alternates that were not built: *EQUIVALENCE POINT* (a titration whose indicator flips `color == pink` and turns a test suite green — "NOT A BRIDGE. THE FLIP.") and *REACTION → RUNTIME* (one 14 px stroke changing jobs from bond to pipe to `|>` to underline — "FROM REACTION TO RUNTIME.").
- **[SPEC.md](SPEC.md)** — palette, type scale, motion curves, shot list, QA frames.
- **[STORYBOARD.md](STORYBOARD.md)** — the six-frame board with readable-time windows and sound cues.
- **[REVIEW.md](REVIEW.md)** — what was measured vs only looked at, the fresh-eyes pass (three P1s found and fixed), the weakest shot, the warnings kept on purpose, and credits. Note: the soundtrack was measured by numbers (loudness, peaks, onset times), not heard by ear.

## Credits & license

- **Film, design, code and score:** © 2026 H3N ([@h3nxis](https://github.com/h3nxis)). All rights reserved — this is personal résumé work; please don't republish the film as your own.
- **Fonts:** Anton, Archivo, JetBrains Mono — SIL Open Font License 1.1.
- **SFX:** from the sound library bundled with the HyperFrames media skill — Pixabay Content License (no attribution required).
- **Rendered with:** HyperFrames 0.10.44 + GSAP 3.15. No stock footage, photographs or AI-generated imagery were used.
