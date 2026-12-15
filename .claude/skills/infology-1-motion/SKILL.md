---
name: "infology-1-motion"
description: Motion-design rulebook for Infology short videos (explainer, history/economics storytelling, map-based, vintage-paper collage, miniature-diorama and drone-fly-through styles) with the ZIGZAG brand layer (official fonts, blue
---

# Infology 1 Motion

A motion language distilled from five reference videos. It tells you **which style to pick**, then **how every layer, camera move and transition should behave** so the video feels like one coherent Infology product rather than a pile of effects.

The reasoning behind the rules: these videos hold attention with *one clear move at a time*. Each beat has a single hero element, everything else is calm background or slow drift. Motion is always motivated (it reveals, points, or travels) and never decorative. When in doubt, move less, but move it with better easing.

## Brand layer — read first for any ZIGZAG video

Whenever the video is for ZIGZAG (or the user says Zigzag / زيجزاج, or asks for "الهوية"), read `references/brand.md` **before** designing anything and apply it to every text and logo element:

- **Fonts**: Montserrat ExtraBold (Latin headlines/CTA), Montserrat Medium (captions/body), Barlow Condensed Light with wide tracking (tagline-style labels), Cairo (Arabic). These are the guideline's *candidates*: say so in your hand-over, and swap them when the user confirms official fonts.
- **Color**: brand blue **#015482** for highlight boxes, lines, arrows and CTA; white as the clean ground. Replaces the generic blue/red overlay accents in the style files.
- **Logo**: use the files in `assets/brand/` untouched (no redraw, retype, stretch, crop, effects); clear space ≥ the height of the Z. Never recreate the wordmark with a font.
- **Ending**: every video closes with the logo, the live-text tagline **BUILT FOR MOTION.** and a CTA.

For non-ZIGZAG Infology videos, ignore this layer and use the style's own palette and fonts.

## Workflow

1. **Pick the style** (table below). If the user didn't say, infer from the topic and format (vertical 9:16 narrated story → Style A; a single hero shot/route → B/C/D/E). Say which one you chose.
2. **Set the format**: 9:16 @ 30 fps for narrated/social (A, C, E); 16:9 @ 24 fps for cinematic fly-through (D); 16:9 @ 30 fps for map-route (B). Keep fps constant in a video.
3. **Break the script into scenes → beats.** Scene = one background/setting (6–10 s in Style A). Beat = one new idea/element (2–3 s). Read `references/layers.md` for what enters on each beat.
4. **Assign camera + transition per scene** using `references/camera-zoom.md` and `references/transitions.md`.
5. **Apply the brand layer** (ZIGZAG): fonts, #015482 overlays, logo intro/watermark/end card per `references/brand.md`.
6. **Output** in the format requested (storyboard table, timeline JSON, code, or generation prompts). Use `assets/motion_presets.json` for durations/easing so numbers stay consistent.
7. **Self-check** against the checklist at the bottom.

## The five styles

| ID | Name | Looks like | Format | Cuts | Reference file |
|---|---|---|---|---|---|
| A | **Paper-Collage Explainer** (دوكيودراما الورق) | Vintage maps, newsprint, cut-out photos with white edge, stamps, red string, wood desk; burned-in word-highlight captions | 9:16, 30 fps, 60–70 s | Scene every ~9 s, new element every ~2–3 s | `references/styles.md#a` |
| B | **Vintage Map Route** | Parchment world map, a vehicle (biplane) travelling a route, drifting clouds | 16:9, 30 fps, ~10 s | None, one continuous shot | `#b` |
| C | **Pop-up Book Dioramas** | Open book with a 3D miniature world rising from the page, tiny human figure, particles | 9:16, 30 fps, 30–60 s | Hard cut every 2.5–5 s | `#c` |
| D | **FPV Fly-Through** | Drone flight over a landmark, dramatic sky, god rays | 16:9, 24 fps, ~15 s | None, one continuous shot | `#d` |
| E | **Tilt-Shift Miniature Map** | A tiny diorama of a city sitting on an old map on a wooden table, shallow depth of field | 9:16, 30 fps, ~8 s | None | `#e` |

Read `references/styles.md` for the full spec of the chosen style before building.

## Universal rules (all styles)

- **One hero per beat.** Only one element performs a big move; others hold still or drift ≤ 1 %/s.
- **Camera never stops.** Even "static" scenes get a slow push-in (≈ +2–4 % per second at most in Style A, +3–4 %/s in E, +2 %/s in B). A frozen frame reads as a slideshow.
- **Ease everything.** Entrances: ease-out (decelerate, slight overshoot for props). Exits: ease-in. Camera: ease-in-out or linear-slow. Never linear for objects.
- **Depth through parallax.** Background moves least, foreground most (ratio ≈ 1 : 1.5 : 2.5). Add soft blur/shadow to foreground layers to sell depth.
- **Warm, aged palette** in A/B/C/E (parchment tan, sepia, teal-grey map ocean, accent red #C8322B for strings/stamps, highlight blue #2F6FDE for captions). D is cool storm-blue sky with warm sand ground (teal–orange).
- **Sync to voice.** In narrated styles, element entrances land on the *noun* being spoken (± 0.15 s). Captions advance word-by-word.
- **Safe zones for 9:16**: keep captions in the lower third (≈ 75–80 % of height), nothing important in the top 8 % or bottom 8 %.
- **Rhythm**: vary scene length slightly (±15 %) so cuts don't feel metronomic, but keep beats on the voice cadence.

## Detailed references (read on demand)

- `references/styles.md` — full profile of A–E: composition, palette, typical layers, timing, pacing.
- `references/layers.md` — how to animate **images / cut-outs, text, captions, lines, arrows, stamps, particles**; entrance/exit recipes with durations and easing; stacking order; shadow rules.
- `references/camera-zoom.md` — zoom in / zoom out / pan / orbit / FPV rules, speeds, when to use each, how to combine with parallax.
- `references/transitions.md` — scene-to-scene transitions (slide-over paper, jigsaw assemble, whip/blur fly-in, wood-desk reveal, match-cut, hard cut) and when each fits.
- `references/brand.md` — ZIGZAG fonts (family, weight, tracking, sizes), colors, logo rules and logo motion, brand motion rules, voice.
- `assets/brand/` — logo master, transparent and tight-cropped PNGs, and the source guidelines PDF.
- `assets/motion_presets.json` — machine-readable durations, easings, scale values, colors and the `brand` block (fonts, logo files).

## Provenance note

The numbers come from frame-by-frame inspection and optical-flow estimates of the five reference clips, then rounded into rules. Treat them as strong defaults, not laws; if the user supplies a new reference, measure it and update the presets.

## Output checklist

- [ ] Style chosen and stated; format/fps match the style.
- [ ] Every beat has exactly one hero move and a stated easing.
- [ ] Every scene has a camera move (even if subtle) and a stated transition in.
- [ ] Entrances land on spoken keywords (if narrated).
- [ ] Parallax layers have different speeds; foreground has shadow/blur.
- [ ] Captions (A): uppercase, highlighted word follows voice, lower third, ≤ 2 lines.
- [ ] No more than 3 simultaneous moving elements except during a transition.
- [ ] ZIGZAG: fonts from `brand.md` (not defaults), overlays in #015482, logo untouched with clear space, end card with BUILT FOR MOTION. + CTA, and a note that fonts are guideline candidates.
