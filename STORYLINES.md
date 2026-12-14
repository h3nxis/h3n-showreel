# STORYLINES — H3N résumé showreel (20 s, 16:9, music only)

**Recommendation and what was built: THE COMPOUND ENGINEER.** A stranger can read one
equation in the first two seconds ("CHEMISTRY + CODE → ?") and gets the answer before the
film is half over — H3N is a chemical formula *and* a name, and "compound" means both a
substance made of bonded elements and a thing made of parts. Every later scene has to pay
for that line, so no prior chemistry or software knowledge is needed to follow it.

Assumption line: self-contained 20 s, 1920×1080, 30 fps, music + sound design, no voice, no
paid assets (fonts are open-licensed files in `assets/fonts/`, SFX are Pixabay Content
License, score is original and synthesized in `tools/make_soundtrack.py`).

---

## 1. THE COMPOUND ENGINEER — *built*

- **Device:** type carries the argument, and the answer to an equation is literally
  assembled out of its two operands. **Form:** object-to-object chain — every scene ends on
  a shape that expands into the next scene's ground (a "?" disc becomes paper, a hex
  viewport becomes cobalt, a lime code token becomes the split world, a flash becomes the
  paper card), closed by a hard-cut montage and a match cut into the end card.
- **What the viewer sees and feels:** one continuous build. Two worlds that look nothing
  alike — orange lab-notebook chemistry and electric-cobalt code — slam into each other at
  the midpoint, and out of the collision comes one molecule: N with three H atoms, i.e.
  ammonia, i.e. H3N. It feels fast, colourful and deliberate: the "wow" is recognition
  ("the name *is* the formula") rather than decoration.
- **First two seconds, exactly:** frame 0 is an orange field with giant ink "CHEMISTRY"
  across the frame, a flask with rising bubbles on the right, a small molecule chain and a
  code call `react(chem, code) → ?` along the bottom, and the kicker "H3N — RÉSUMÉ
  SHOWREEL · CHEM & SOFTWARE ENGINEER" on top. At 0.5 s a cobalt slab with bone "+ CODE"
  punches in and the two words lock side by side; at 1.0 s a lime "?" disc pops on the
  downbeat; the arrow draws; at 1.6 s the "?" disc scales up 17×, turns bone, and the
  question mark has become the next world.
- **Beats:** hook "CHEMISTRY + CODE → ?" (0–2) → **CHEM**: *matter, transformed* — Haber–Bosch
  N₂ + 3H₂ → 2NH₃ in a hex reactor with feed molecules, impeller and two NH₃ products
  leaving the outlet (2–6) → **CODE**: *logic, compiled* — react.js editor, cursor clicks
  RUN, the function returns `"H3N"` at 8.0 s and the token flies out to become the next
  ground (6–10) → **FUSION**: orange CHEM | cobalt CODE squeeze, collide at 11.0, become one
  N + three H on ink; flash cut at 12.0 to paper: giant H3N, `CHEM + CODE → H3N`, THE
  [COMPOUND] ENGINEER (10–14) → **MONTAGE**: 8 hard-cut shots of 0.25 s — BOND. / {BUILD.} /
  REACT. / ▶RUN. / SHIP. ↗ / COMPOUND. / ONE NAME. / H3N (14–16) → **END CARD**: H3N in
  cobalt braces, kicker, role bar "CHEM & SOFTWARE ENGINEER", held to 20.0 (16–20).
- **Look:** five flat printing inks and nothing else — ink `#101012`, bone paper `#F2EEE3`
  with a 60 px lab-notebook grid, oxide orange `#FF4A14` (`#D8370A` for orange text on
  paper), cobalt `#2338F5`, acid lime `#D6FF3B` reserved for what is *live / the result*
  (the "?", the "3" stoichiometry, the token, the bonds, the highlight). Anton condensed
  display 184–670 px; JetBrains Mono for the lab / terminal voice; Archivo for small caps.
  512 px grain tile at 85% over every frame; hard offset shadows in one family (9–18 px),
  never blur except on entering elements.
- **Sound:** original 120 BPM electronic cue in A minor (four-on-the-floor kick, funky 16th
  bass, 16th arp with a filter/octave lift in the code world, claps, hats, sub impacts on
  bar lines 0 / 2 / 6 / 10 / 12 / 16 / 18 s, a half-time break at 11.0 followed by a snare
  roll and drop at 12.0); SFX on visible actions — pops for +CODE, ?, NH₃, the H3N token,
  each H-atom bond, plus and SHIP; whooshes on every wipe; typing and a click on RUN;
  impacts on the collision and the drop.

---

## 2. EQUIVALENCE POINT — not built

- **Device:** a titration as a love story between two disciplines — acid meets base until
  the indicator flips. **Form:** one continuous take that pushes into the flask; the liquid
  surface becomes a terminal screen at the equivalence point (the one moment the two are
  equal), then pulls out through the code editor's minimap into the end card.
- **What the viewer sees and feels:** a yellow-lit lab bench, a magenta drop hanging and
  falling; every drop types one line of a test suite; at the moment the colour holds pink,
  `color == pink` returns true and the whole board turns green. Satisfying, precise,
  slightly nerdy — a "got it" smile at the equivalence point.
- **First two seconds, exactly:** black bench, a burette tip in extreme close-up, a single
  drop swells in slow motion; on the drop's impact the frame flashes acid yellow and the
  title "EQUIVALENCE POINT" is already sitting in the liquid's reflection.
- **Beats:** hook (drop swells, 0–1.5) → titrate: three drops, three assertions
  (1.5–6) → indicator flips pink, `color == pink` (6–9) → camera dives into the flask and
  out into the test runner, all green (9–13) → montage of the two languages side by side
  (13–16) → end card "H3N — CHEM & SOFTWARE ENGINEER" (16–20).
- **Look:** acid-yellow bench paper, magenta `#FF1F8F` endpoint, black 2 px mono
  annotations, lab glass in flat line + white highlight; tests green `#19C37D`.
- **Sound:** 100 BPM minimal techno with a dripping water motif; a pitch-bent "plink" on
  each drop, all music drops out for 0.4 s before the pink flip, then returns with a bright
  chord.
- **Why not built:** the double meaning needs a viewer who knows what an equivalence point
  is before the first 3 s land; the compound-formula story reads to anyone, and its
  colliding-colour midpoint gives a bigger showreel moment.

---

## 3. REACTION → RUNTIME — not built

- **Device:** one 14 px stroke that keeps changing jobs — a bond, a pipe, a code cursor
  `|>`, a wire, an arrow, an underline — while three inputs (N₂, 3 H₂, an idea) converge to
  one output. **Form:** one frame that rebuilds: the stroke stays anchored in the same
  place while everything around it is swapped, a match-cut chain across the full 20 s.
- **What the viewer sees and feels:** hypnotic, quiet, clever. You spend the first half
  second wondering what the line is, and then enjoy it becoming six different things; by
  the end the line underlines the name.
- **First two seconds, exactly:** off-white frame, one lime horizontal stroke at centre;
  it splits into three branches that connect an N and three H atoms; each atom is labelled
  as it lands; the stroke snaps back to one line just as the orange word "CHEM" wipes in
  underneath.
- **Beats:** hook: one stroke → NH₃ diagram (0–3) → stroke becomes a process pipe in a
  P&ID-style diagram with three feed arrows → one output (3–7) → stroke rotates 90° into a
  terminal cursor, types `import chem` (7–11) → stroke becomes an editor wire connecting
  three nodes into one node (11–15) → the three inputs' names stack into one wordmark
  (15–17.5) → the stroke underlines "H3N" and "CHEM & SOFTWARE ENGINEER" (17.5–20).
- **Look:** ink `#101012` and bone `#EFEBE0` only, plus one lime `#C8F53C` stroke and
  orange `#FF4A14` call-outs; Helvetica-like grotesque, oversized; no shadows, no grain,
  everything on a 12-column grid.
- **Sound:** 110 BPM stripped dub-techno: sub pulse, rim clicks, tape delay; a single
  woody "tock" whenever the stroke changes job; near-silence under the final underline.
- **Why not built:** the restraint is beautiful but leaves a 20 s showreel with fewer
  distinct high-energy beats; if a calmer, more conceptual cut is ever wanted, this is the
  one to switch to — all copy and timings above are ready to board.
