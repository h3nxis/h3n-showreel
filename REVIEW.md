# REVIEW — THE COMPOUND ENGINEER (H3N résumé showreel)

Delivery render: `h3n-showreel.mp4` — 1920×1080, 30 fps, 600 frames, 20.000 s, H.264 High
(yuv420p, 11.66 Mbps) + AAC-LC 48 kHz stereo (206 kbps), 29,676,061 bytes (28.3 MB).
Rendered from the checked state after the fresh-eyes fixes (§4).
Studio preview: http://localhost:3002/#project/h3n-showreel (`npx hyperframes preview --background`
is running; `npx hyperframes preview --stop` ends it).

---

## 1. Creative calls, and the storylines not built

- **Built: THE COMPOUND ENGINEER** (full treatment in `STORYLINES.md`). H3N is read as a
  chemical formula: the film opens on an equation it has to answer — `CHEMISTRY + CODE → ?`
  — and pays it off at the midpoint when orange **CHEM** and cobalt **CODE** collide and
  become one N with three H atoms: NH₃, i.e. H3N. The role line "CHEM & SOFTWARE ENGINEER"
  is stated in the first second (kicker) and is the final lock-up on the end card.
- **Not built: EQUIVALENCE POINT** — a titration as a story of two disciplines: a magenta
  drop falls through an acid-yellow lab until the indicator flips pink (`color == pink`) and
  a test suite turns green; tagline "NOT A BRIDGE. THE FLIP."
- **Not built: REACTION → RUNTIME** — one 14 px ink stroke that keeps changing jobs (bond →
  pipe → `|>` → wire → arrow → underline) while three inputs converge on one output; tagline
  "FROM REACTION TO RUNTIME."
- **One device carries the whole film:** every scene hands its successor its ground. The
  lime "?" disc turns into paper (S1→S2); the hex reactor scales up into cobalt (S2→S3);
  the returned `"H3N"` token expands into the lime split field (S3→S4); the lime field
  splits into CHEM | CODE, collides, becomes the molecule, and a 1-frame lime flash cuts to
  the paper H3N card (S4); the paper card hard-cuts into an eight-shot, eight-8th-note
  montage (S5); the montage's last frame is the end card's wordmark at identical geometry,
  so ink→bone reads as one match cut while cobalt braces slam around it (S5→S6).
- **Palette as a rule, not a mood:** five flat inks (ink, bone, oxide orange, cobalt, acid
  lime) plus the 60/300 px lab-notebook grid and an 85 % grain tile. Lime is rationed to
  mean "live / the result / the answer": the question mark, the stoichiometric 3, the RUN
  button and token, the bonds, the highlight bars, the SHIP tile.
- **Type as voice:** Anton condensed for display (40–62 % of frame height in hero shots),
  JetBrains Mono for the lab/terminal voice (equations, code, kickers, notes), Archivo as
  fallback. No serif, no rounded sans, no UI chrome outside the react.js panel.
- **Facts vs invention:** no employers, metrics, degrees, dates or job titles appear
  anywhere. The only real-world content is the chemistry (Haber–Bosch: N₂ + 3H₂ → 2NH₃,
  Fe catalyst, ≈450 °C, 200 atm, ΔH° −92.4 kJ/mol, exothermic — the 450 °C is shown without
  the "≈" to keep the annotation at six words) and the person's own name and role.
- **Sound:** an original 120 BPM electronic cue (A minor, four-on-the-floor, 16th-note bass
  and arp, claps, hats, sub impacts) synthesized from scratch in `tools/make_soundtrack.py`,
  with a half-time break at 10.0 s, a snare-roll build and drop on 12.0 s, a cadence under
  the end card, and a −14 LUFS / −1.4 dBTP master. Pixabay-licensed bundled SFX
  (pop, whoosh-short, whoosh, click, click-soft, typing, impact-bass-1) are placed on the
  visible actions: +CODE, ?, the NH₃ pops, the hex and disc wipes, typing and the RUN click,
  the H3N token, the split and plus, the three H-atom bonds, the collision, the drop, the
  eight montage cuts, the role bar.

## 2. What was measured, what was only looked at, what nobody checked

**Measured (tool output):**

| Check | Result |
| --- | --- |
| `npx hyperframes check --json` | `ok: true`, exit 0 — lint 0 errors / 1 warning, runtime 0 / 0, layout 0 errors / 0 warnings / 14 info, motion 0, contrast 61 checked / 61 passed, craft 16 warnings (all `line_unread` on the montage), audio 0 |
| `ffprobe h3n-showreel.mp4` | 1920×1080, H.264 High, yuv420p, 30/1 fps, 600 frames, 20.000 s; AAC-LC 48 kHz stereo, 20.000 s; 11.87 Mbps overall |
| `ffmpeg ebur128` on `assets/audio/h3n-showreel-mix.wav` | −14.0 LUFS integrated, LRA 2.3 LU, true peak −1.4 dBFS |
| `npx hyperframes audio h3n-showreel.mp4 --json` | sound present, 0 silence regions, 119 onsets, −14.1 LUFS integrated, short-term max −12.7, true peak −1.3 dBFS, 0 clipped samples; loudest moment 11.07 s (the collision) |
| Rendered-frame inspection | 22 frames from the first full render at 0.0, 0.6, 1.2, 1.8, 2.1, 3.5, 4.0, 5.75, 6.5, 7.5, 8.2, 9.7, 10.6, 11.15, 11.9, 12.05, 12.9, 14.14, 15.39, 16.15, 16.9, 19.9 s, plus 16 frames from the final render at 3.82, 4.0, 4.08, 7.5, 8.0, 14.25, 14.75, 15.0, 15.25, 15.5, 15.75, 15.85, 16.0, 16.2, 16.75, 19.95 s and full-res crops of the S3 panel (8.0 s) and S2 reactor (4.0 s) |

**Looked at (still frames, my eye):** the three review sheets (`tools/review/review-beats.jpg`,
`review-seam-01…05.jpg`, `review-phone.jpg`), the 8 montage shots at +0.14 s, the S2 notes and
subscript fixes, the S4 molecule assembly strip (11.60–11.96 s), the S2 reaction strip
(3.70–5.15 s), and the 22 rendered frames above. The phone sheet (360 px wide) was read
for legibility: CHEMISTRY, CHEM, MATTER TRANSFORMED., SOFTWARE ENGINEER, BUILD., BOND.,
COMPOUND., ONE NAME., H3N and the role bar all read at that width; the kicker, code lines
and reactor notes are texture at that size, by design.

**Nobody checked:** the sound by ear. The score and mix were written, mastered and measured
only as numbers (loudness, true peak, onset times, spectral balance, beat detection at
120 BPM, confidence 0.83). No one has listened to whether the synthesized timbres are
pleasant, whether the half-time break lands, or whether the SFX sit well under the music —
only that they exist, sit at the planned timestamps, do not clip or go silent, and hit
−14 LUFS. Motion was judged from stills and strips, not from real-time playback.

## 3. Notes from the review pass

Format: `priority · time · where · problem → change · what stays`.

- P1 · 1.6–2.0 s · S1 "?" disc wipe · the disc's squash tween overlapped the start of its
  17× expansion for 0.03 s on `scale` (two GSAP tweens on one property) → squash shortened
  to 0.05 s so expansion starts clean → the wipe reads as one accelerating move. Fixed.
- P1 · 2.0–6.0 s · S2 "MATTER," / "TRANSFORMED." · the 112 px subtitle sat 7 px lower than
  its 114 px mask, clipping the comma of MATTER, and the notes block (11 words) was below
  its readable-time floor (`line_unread`, 2.36 s vs 2.85 s) → mask raised to 132 px and the
  6 px negative margin removed; notes split into two short lines (6 and 4 words), revealed
  at 2.62 s and faded out at 5.12–5.26 s before the cobalt hex wipe reaches them (which
  also cleared a contrast warning under the wipe). Fixed; verified at 3.3 s and 5.0 s.
- P1 · 10.36–10.82 s · S4 "+" disc · the pop tween (to 0.82 s) overlapped the squeeze
  tween (from 0.74 s) on `scale`, and the pop started 0.1 s late relative to the 10.5 s
  beat → pop start 0.46 → 0.36 s, duration 0.38 s (ends 0.74 s), so it lands on 10.5 s and
  the squeeze takes over with no overlap. Fixed; verified at 10.45 / 10.55 / 10.70 s.
- P1 · 11.56–12.0 s · S4 third H atom · after hiding the molecule layer under the paper
  (see next line) the H was on screen 0.36 s vs a 0.40 s floor → H-br start 1.56 → 1.48 s,
  bond-br 1.75 → 1.67 s, matching pop SFX 11.78 → 11.70 s; the NH₃ is now complete and
  held for ~0.15 s before the flash instead of arriving on the cut. Fixed; verified
  11.60–11.96 s.
- P0 · 12.2 s · S4 layout audit · the molecule's atom glyphs sat under the visible paper
  layer and were reported as overlapping the H3N glyphs → `#s4-mol-layer` is set
  `autoAlpha: 0` at local 1.99 s (the same instant the paper appears inside the flash) →
  layout errors cleared. Fixed.
- P2 · all scenes · grain overlays (85 % opacity PNG) were treated by the layout audit as
  opaque full-frame covers (`first_frame_empty`, `canvas_covered`, `text_occluded`) →
  `data-layout-ignore` added to every grain div; S2 molecule-sprite `<text>` labels
  (15–18 px, pictograms not reading text) marked `data-layout-ignore` as well. Fixed.
- P2 · 8.0–9.8 s · S3 token and 12.0 s flash · repeated `fromTo` on the same element with
  no stable baseline → the second tween on `#s3-token` and `#s4-flash` became a plain
  `to()` (its start value is already 1.0 / 0 at that time). Lint warnings cleared. Fixed.
- P2 · 15.0 s · S5 shot 5 first frame · each montage shot faded its wrapper in from
  20–25 % opacity over 0.05 s, so the exact cut frame of shots 2–8 was a washed-out flash →
  first kept as the cut's "pop", then superseded by the fresh-eyes P1 below and removed
  (grounds are now full-strength on every cut frame; only the heroes animate in). Fixed.
- P2 · 6.0–6.9 s · S3 intro · the react.js panel slides in (0.24–0.76 s) while the
  "ENGINEER" letters are still rising, so for a few frames they overlap in the top-left
  quadrant → in motion the panel enters from the right over empty blue and the title rises
  behind/beside it; the rest state (from 0.85 s) has 30+ px clear on all sides. Not changed.
- P2 · 3.85–4.10 s · S2 reactor · the two NH₃ product sprites and their starbursts overlap
  in the reactor's lower centre for ~2 frames before separating up and out → first read as
  a double pop on the beat; the fresh-eyes pass flagged the bursts themselves as muddy (see
  §4) and they were rebuilt. Fixed.

## 4. Fresh-eyes pass

A sub-agent was given only `STORYBOARD.md`, `SPEC.md` and the review sheets (no code, no
project history) and asked for one sentence per beat frame and ranked P0/P1 lines. It
returned **no P0s, three P1s and three KEEP notes**; all three P1s were fixed and
re-verified.

- P1 · 15.00 s (also 14.25, 14.75, 15.25, 15.50, 15.75) · S5 montage cut frames · each
  shot's wrapper faded in from autoAlpha 0.2–0.3 over the bone root, so cut frames rendered
  washed out — 15.0 s pale peach, and shot 8's ink ground grey-washed for ~4 of its 7.5
  frames, half of the match-cut shot → wrapper alpha fades removed: shots 3–7 appear at
  full-strength ground on frame 1 with their heroes still landing in 3–4 frames; shots 2
  and 8 keep only the scale + blur focus-pull (cobalt and ink stay opaque) → verified at
  14.25, 14.75, 15.0, 15.25, 15.50, 15.75, 15.82, 15.90 and 16.0 s. Two shots (4 and 7)
  now show one frame (33 ms) of pure ground before the hero lands, which reads as the cut.
- P1 · 7.46–8.2 s · S3 editor, line 1 · the cursor parked after clicking RUN sat on top of
  the `=>` at the end of `const react = (c, s) =>`, hiding half the token for ~0.7 s
  through the 8.0 s downbeat → landing offset x −236 → −180 px so the cursor body clears
  the line's end by ≥ 14 px while the tip still sits inside the RUN button → verified at
  7.5, 8.0 and 8.25 s: the line is fully readable and the click still reads on the button.
- P1 · 3.74–4.4 s · S2 reactor, NH₃ product pop · both 190 px starbursts faded their alpha
  over orange (reading muddy yellow-ochre), overlapped each other and stacked on the
  impeller, so the one moment the chemistry visibly reacts read as a smeared yellow cluster
  → bursts resized to 150 px and centred on the two product spawn points (1300, 650) and
  (1465, 640); keyframes changed to hold solid lime through the pop (no alpha fade over
  orange) with a fast `power4.in` exit, total 0.29 s, so burst 1 is gone before burst 2
  peaks → verified at 3.82, 3.92, 4.00, 4.08, 4.20 and 4.35 s: two crisp outlined lime
  stars, then clean sprites flying to the outlet.
- KEEP notes from the sub-agent (unchanged): the S5 shot 8 → S6 match cut (identical H3N
  geometry while the ground flips ink → bone and the letters invert), the S4 fusion build
  (lime split → "+" on the seam → squeeze → collision → N + 3 H bonding on ink), and the
  S3 editor's inert-to-live RUN state with the stepped execution trace.
- Artifact note (not a film finding): the individual PNGs written by `snapshot --review`
  were permuted relative to their filenames in this run; the contact sheets (`review-beats.jpg`,
  `review-seam-*.jpg`, `review-phone.jpg`) were in the right order and were what both
  passes relied on, together with fresh `--at` snapshots for every check.

## 5. Warnings kept on purpose

- **`line_unread` × 16 (craft):** every one is a word or caption inside the eight 0.25 s
  montage shots (S5, 14.0–16.0 s). The eight-shot, eight-8th-note flash montage is the
  form; each shot's hero word lands in 3–4 frames and holds to the cut, and the montage's
  job is rhythm and colour, with its full sentences (BOND / BUILD / REACT / RUN / SHIP /
  COMPOUND / ONE NAME / H3N) restated at readable length in the scenes before and after it.
- **`timeline_track_too_dense` (lint):** the same eight nested `.clip` shots in one
  composition; splitting them into eight files would hide the 0.25 s grid that makes the
  montage editable in one place.
- **Info-level layout notes, not errors:** the S3 title's per-letter spans extend past
  their masks during the rise (that is the reveal mechanism); `#s4-plus` overlaps the
  CHEM/CODE letters for 0.16 s as it blows up at the collision; the H3N glyphs overshoot
  the canvas edge during the 12.0 s slam (scale 1.18 → 1.0 over 0.5 s, settles inside).
- **Deliberate speed flashes:** the 1-frame lime flash over the collision (11.975–12.005 s)
  and the flash cut at 12.0 s; the 1-frame ground-only frames at the montage cuts into
  shots 4 and 7 (33 ms each, the hero lands on the following frame).
- **No animation holds flagged `dead_stretch`:** the 13.1–14.0 s paper card and the
  17.0–20.0 s end card both carry continuous slow rotation of the ghost hexagons, so the
  holds are alive without moving any reading text.

## 6. Weakest shot, and what I would change with more time

The weakest shot is **S2 (CHEM, 2–6 s)**. It is the longest single hold (4 s) and its left
column is set by the time the first 0.9 s is over; the story of the scene — two feeds going
in, two NH₃ molecules coming out — happens inside a reactor occupying the right half. The
conversion moment itself (the double pop at 3.8–4.0 s) now lands cleanly after the
fresh-eyes rebuild, but the feed molecules still vanish into the reactor's top pipe and the
products appear in the liquid with no visible link between cause and effect. With more
time I would (a) send the feed molecules visibly down to the liquid surface and let them
disappear into a short "consumed" flash just before the products pop, so the transformation
is legible without reading the labels; (b) let the two NH₃ sprites leave from the two spawn
points on a clearer path to the outlet instead of converging through the middle; and
(c) enlarge the annotation notes from 28 px to 32 px so they sit above the type floor
rather than on it. Everything else in the film was built to the same standard; this is the
one scene where the choreography explains less than the others.

Fonts (Anton, Archivo, JetBrains Mono — open licences, woff2 in `assets/fonts/`), grain
tile (generated in-project), score and SFX sources are listed in section 7.

## 7. Sources and credits

- **Score:** original, composed and synthesized for this film in `tools/make_soundtrack.py`
  (Python + numpy/scipy); mastering gain and look-ahead limiter in the same script. No
  third-party music.
- **SFX:** decoded from the sound library bundled with the HyperFrames media skill (Pixabay
  Content License — free for commercial use, no attribution required): `pop`,
  `whoosh-short`, `whoosh`, `click`, `click-soft`, `typing`, `impact-bass-1` (sources kept
  in `tools/sfx_src/`).
- **Fonts:** Anton (Vernon Adams), Archivo (Omnibus-Type), JetBrains Mono (JetBrains) —
  all SIL Open Font License 1.1, woff2 files in `assets/fonts/`.
- **No stock footage, photographs or AI-generated images were used.** Every visual is HTML,
  CSS, inline SVG and GSAP; the grain tile was generated in-project.
