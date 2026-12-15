# Camera, zoom in / zoom out, pan (الزوم)

Contents: [principles](#p) · [zoom in](#zi) · [zoom out](#zo) · [pan/tracking](#pan) · [orbit/tilt/crane](#orbit) · [FPV](#fpv) · [per style cheat sheet](#cheat) · [implementation notes](#impl)

## Principles <a id="p"></a>
1. **Motivated**: zoom in to focus/reveal, zoom out to show context/relationships, pan to follow travel.
2. **Always moving, never shaky**: slow constant drift keeps the frame alive. Keep it smooth (ease-in-out or very gentle linear), no random handheld jitter in flat-lay styles.
3. **One camera move per shot.** Combine at most a push-in with a small pan/tilt.
4. **Camera ends where the next shot begins**: end a push-in tight on the hero before a cut; start the next shot wide (the pattern "tight → cut → wide" in Style C keeps energy).
5. **Pivot on the subject**, not the frame center: set the transform origin on the hero or the focus region so it stays anchored while the rest scales around it.

## Zoom in (push-in) <a id="zi"></a>
- **Slow push (ambient)**: +1.5–2.5 %/s (Style A), +2 %/s (B), +3–4 %/s (E). Total over a 9 s scene ≈ ×1.15–1.25.
- **Punch-in (emphasis)**: ×1.5–2.2 within 0.8–1.5 s, ease-out-expo, usually at a scene start when a new idea lands, or on a reveal (a seal, a stamp, the focus country). Follow with the slow push.
- **Dolly-in (3D styles C/E)**: real camera move toward the diorama; parallax shows foreground items passing faster than background. Total ×1.1–1.4 per 5 s.
- Use zoom in on: the key noun/number, the hero cut-out, a region being highlighted, the start of a new scene.

## Zoom out (pull-out) <a id="zo"></a>
- Speed: −1.5 to −3 %/s, or a *reveal pull-out* ×0.6–0.8 over 1.5–2.5 s, ease-in-out.
- Use to: reveal the whole system after a detail ("one → many"), show scale (tiny figure vs. huge world), or close a scene.
- In Style C, **alternate push-in and pull-out** on consecutive shots; this is the main source of rhythm in a montage of otherwise similar compositions.
- Rare in Style A except at the end (final world-map scene can pull out slightly to give closure).

## Pan / tracking <a id="pan"></a>
- Tracking follows a traveling subject (plane, route line): camera pan ≈ 5 % of frame width per second in the travel direction; subject stays in the upper-middle third and slightly *behind* the frame's center-of-motion so the viewer sees where it is going.
- Flat-lay drift: ≤ 1–2 % of frame width per second, direction consistent within a scene (don't ping-pong).
- Reveal pan: pushing a map across the frame to uncover a new region (e.g., Africa → Asia) is allowed, 3–5 s, ease-in-out.

## Orbit / tilt / crane <a id="orbit"></a>
- **Orbit** (C/E): ≤ 10–15° of yaw over the shot, never a full circle.
- **Tilt-down crane** (E): start wide and high, drift down and in; focus band of tilt-shift stays on the hero so the blur shifts as the camera moves.
- Keep horizon roll under ±3° in these shots.

## FPV (Style D) <a id="fpv"></a>
- Speed profile: **fast → medium → slow**. Measured forward-flow scale growth ≈ ×5.3 (0–5 s), ×4.0 (5–10 s), ×2.7 (10–15 s).
- Roll: banked turns up to ≈ 15–20° early, **zero by the final third** so the shot lands level.
- Pass close to a secondary hero (Sphinx) for a parallax moment around the middle, finish centered on the main landmark.
- Add subtle lens distortion + vignette; keep god rays/sky motion slow (clouds drift 1–2 %/s).
- 24 fps; motion blur on (180° shutter equivalent).

## Per-style cheat sheet <a id="cheat"></a>

| Style | Base move | Strength | Extra |
|---|---|---|---|
| A Collage | Slow push-in on whole flat-lay | +1.5–2.5 %/s | Punch-in ×1.5–2 at some scene starts; captions screen-locked |
| B Map route | Tracking pan + push-in | pan 5 %/s, total ×1.25 | Cloud layer parallax at 0.5× |
| C Pop-up books | Dolly-in / pull-out alternating | ×1.1–1.4 per 5 s | Slight orbit, particles |
| D FPV | Forward flight, bank | fast → slow | Level out, center landmark |
| E Tilt-shift | Crane-in + tilt down | total ×1.3 / 8 s | Parallax model vs. map |

## Implementation notes <a id="impl"></a>
- Remotion/After Effects/CSS: animate one parent "camera" group's `scale` and `translate`, with `transform-origin` on the hero. Per-layer parallax = extra translate multiplier (1.0 bg, 1.2 mid, 1.5 fg).
- Use `interpolate`/keyframes with eased curves; for slow constant pushes use `scale = 1 + rate * t` (not easing) so speed is steady.
- For AI video tools, express camera in the prompt: "slow cinematic dolly-in, slight parallax, shallow depth of field" / "slow pull-out reveal" / "FPV drone flight, banking, speeds down, ends centered on the pyramid".
- ffmpeg zoompan example (slow push-in, 9 s @ 30 fps): `zoompan=z='1+0.0008*on':d=270:s=720x1280:fps=30` (≈ +2.4 %/s).
