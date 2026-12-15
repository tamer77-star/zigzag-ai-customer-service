# Layer animation rules (الطبقات)

"Layer" = any independent element: background, photo cut-out, prop, text, caption, line, arrow, stamp, particle. Contents: [stack order](#stack) · [images](#images) · [text](#text) · [captions](#captions) · [lines/arrows/shapes](#shapes) · [particles & ambient](#ambient) · [exits](#exits) · [timing table](#timing)

## Stack order (bottom → top) <a id="stack"></a>
1. Background surface (wood desk / newsprint / parchment) — moves least.
2. Anchor map or sheet of paper for the scene — stays for the whole scene.
3. Props and clutter (gold bars, stamps, banknotes, clips) — small, often at the edges.
4. Hero cut-out (vault, building, coin, skyline, mountain photo) — centered, largest.
5. Graphics (red string, glow, arrows, stamp words, tags).
6. Captions — always on top, never animated with the scene's camera (they stay screen-locked).

Camera moves (push-in, pan) apply to layers 1–5 together, with parallax factors 1.0 / 1.0 / 1.2 / 1.0–1.3 / 1.0. Captions ignore the camera.

## Images / cut-outs <a id="images"></a>

- **Look**: cutout with white torn edge (≈ 6–10 px), desaturated B/W or sepia, soft shadow (offset 6–10 px down-right, blur 12–20 px, 30–40 % black).
- **Entrance types** (pick one per element, rotate between beats so it doesn't repeat):
  - *Drop-in*: from above the frame, slight rotation (−8° → 0°), lands with 3–5 % overshoot and settle. 0.5–0.7 s, ease-out-back.
  - *Slide-in from edge*: from the nearest edge, 15–25 % of frame distance, with 2–4° rotation decaying to 0. 0.5 s, ease-out-cubic.
  - *Scale-pop*: 0.85 → 1.03 → 1.0 with fade 0 → 1. 0.4–0.5 s.
  - *Paper slide-over*: a whole sheet slides over the scene (see transitions).
  - *Stack build*: several small items (parcels, bars) enter one after another, 0.12–0.2 s stagger, each a short drop-in.
- **Hold**: after landing, the element drifts ≤ 1 %/s (scale or position) so it never freezes.
- **Hero emphasis**: scale 1.0 → 1.06 over the beat; the hero is 40–60 % of frame width.
- **Shadow**: shadow grows slightly while the element is "in the air" (blur 30 px, opacity 20 %) and tightens at landing — this makes drops feel physical.
- **Pairing**: a prop that is related (gold bars beside a vault) enters 0.2–0.4 s *after* the hero, from the opposite side.

## Text on objects (labels, tags, tapes) <a id="text"></a>
- Typewriter-style uppercase or handwritten script ("Safe Haven") on small paper labels with a tape/pin. The *label* animates (drop/slide-in with 2–5° tilt), the text inside does not type on.
- Stamp words (CONFIDENTIAL, ARCHIVE): **stamp slam** — scale 1.4 → 1.0 and opacity 0 → 1 in 0.15 s, then 1 px shake for 0.1 s; ink color red, 85 % opacity, rotated −8° to −12°; multiple stamps land 0.2–0.3 s apart.
- Map labels (country names, oceans) are part of the map: never animate separately. Highlight a region by glow (red, 0 → 60 % opacity over 0.5 s, soft pulse 1.5 s period) instead of changing text.
- Titles/key numbers (if needed): fade + 20 px rise, 0.5 s ease-out; hold ≥ 1.5 s; one title at a time.

## Captions (burned-in, Style A) <a id="captions"></a>
- **ZIGZAG videos**: font, weight and highlight color come from `brand.md` (Montserrat Medium/ExtraBold, Cairo for Arabic, highlight #015482 with white text), overriding the generic values below. Captions and the logo never overlap.
- Position: horizontally centered, vertical center ≈ 78 % of height. Max width ≈ 85 %.
- Font: heavy sans, uppercase, 34–40 px at 720 wide; white with dark shadow/outline.
- **Word highlight**: rounded rectangle (#2F6FDE, radius 4 px, padding 4 px horizontal) behind the currently spoken word. It *snaps* (no tween, or ≤ 0.05 s) from word to word. Highlight lasts the word's spoken duration (≈ 0.3–0.5 s).
- Chunking: 3–6 words per chunk, break at natural phrase boundaries; chunk swaps instantly with no animation (or a 0.08 s crossfade). Max 2 lines.
- Captions are screen-locked: unaffected by camera zoom/pan and by transitions (they stay on during slide-overs).

## Lines, arrows, shapes <a id="shapes"></a>
- **Red string / route lines**: *draw-on* from origin to destination, 0.6–1.0 s per line, ease-in-out; draw 4–6 lines with 0.1–0.15 s stagger from one hub (fan-out). Pin dots (gold) pop at endpoints (scale 0 → 1.2 → 1 in 0.2 s). Stroke ≈ 3 px, slight curve (arcs), subtle shadow.
- **Arrows** (dark paper): fly in from outside the frame toward a target, converge in 0.5–0.7 s ease-out; then pulse ±4 % scale at 1.2 s period. Use to show pressure/conflict/inflow. Eight directions max.
- **Region glow**: tint + outer glow on the focus region, 0.5 s fade-in; keep for the whole beat.
- **Charts/graph marks** (mountain photo + arrow): arrow wipes along its direction 0.5 s; bars grow from baseline 0.5 s with 0.08 s stagger.
- **Connectors between elements** (red thread linking photos/book/stamps): draw-on after the elements land, never before.

## Particles & ambient <a id="ambient"></a>
- Always have at least one ambient motion in non-collage styles: butterflies/embers/dust rising, clouds drifting, water shimmer, a tiny figure walking.
- Particles move 3–8 % of frame height per second, with random drift and fade-out; density low (≤ 30 visible).
- Clouds (Style B): 2–3 blurred banks, opacity 40–70 %, moving at 40–60 % of the map speed.

## Exits <a id="exits"></a>
- Prefer *replacement* over exit: the next element lands on top. When something must leave: slide out the way it came, 0.3 s ease-in, or covered by the next sheet.
- Fade-outs ≤ 0.25 s. No spins, no shrink-to-zero.

## Timing table <a id="timing"></a>

| Action | Duration | Easing |
|---|---|---|
| Drop-in with settle | 0.5–0.7 s | ease-out-back (overshoot 3–5 %) |
| Slide-in | 0.4–0.5 s | ease-out-cubic |
| Scale-pop | 0.4–0.5 s | ease-out-back |
| Stamp slam | 0.15 s + 0.1 s shake | ease-out-expo |
| Line draw-on | 0.6–1.0 s | ease-in-out |
| Arrow converge | 0.5–0.7 s | ease-out-cubic |
| Glow fade-in | 0.5 s | ease-out |
| Highlight word jump | ≤ 0.05 s | step |
| Exit slide | 0.3 s | ease-in-cubic |
| Hero idle drift | whole beat | linear, ≤ 1 %/s |

Stagger between sibling elements: 0.1–0.2 s. Never start more than 3 entrances inside the same 0.3 s.
