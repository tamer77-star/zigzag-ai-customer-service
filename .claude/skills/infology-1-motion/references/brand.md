# ZIGZAG brand layer (الهوية) — typography, color, logo

Source: *ZIGZAG BAGS Brand Identity Guidelines 2026, Master Document v1.2* (copy in `assets/brand/ZIGZAG_BAGS_Brand_Identity_Guidelines_v1.2.pdf`). Apply this file to **every motion video made for ZIGZAG** (or whenever the user says Zigzag / زيجزاج / Royal Vault's Zigzag line). It overrides the font and accent values in the style files; scene art (maps, paper, dioramas) keeps its own look.

Contents: [status](#status) · [fonts](#fonts) · [colors](#colors) · [logo](#logo) · [motion rules from the brand](#motion) · [voice](#voice) · [how it overrides the styles](#override)

## Status of the data (read first) <a id="status"></a>
- **Verified in the guidelines**: logo structure, tagline wording, white background, primary blue **#015482** (RGB 1, 84, 130): the fill of the official vector logo `print.svg`, confirmed by the owner as the brand blue (15/12/2026). Style Guide v1.0 lists #025383 (sampled from a raster); do not use it.
- **Recommendations only (pending brand approval)**: exact font families, extended palette. Use the candidates below as working defaults, and say so in the hand-over line ("fonts are the guideline candidates, not yet approved"). The moment the user supplies official fonts, replace the family names in this file and in `assets/motion_presets.json` (`brand.fonts`).
- Orange, lime and extra blues from earlier drafts are **not** official: don't use them.
- A dark neutral is **pending approval**: for dark text/backgrounds use #015482 on white by default; if a dark neutral is unavoidable, use near-black #0B1F2D and flag it as provisional.

## Fonts <a id="fonts"></a>
| Role | Family (candidate) | Weight | Case / tracking | Use in motion |
|---|---|---|---|---|
| Latin headline / on-screen titles | **Montserrat** | ExtraBold 800 (Bold 700 allowed) | UPPERCASE, tracking 0 to +2 % | Scene titles, key numbers, CTA |
| Latin body / subtitles / captions | **Montserrat** | Medium 500 (Regular 400 for long text) | Sentence or UPPERCASE for burned-in captions | Word-highlight captions, lower thirds |
| Tagline-style supporting text | **Barlow Condensed** (alt. Roboto Condensed) | Light 300 | UPPERCASE, wide tracking ≈ +35–45 % | Small labels, "BUILT FOR MOTION." line, section tags |
| Arabic headline | **Cairo** (alt. IBM Plex Sans Arabic) | ExtraBold 800 / Bold 700 | No tracking added | Arabic titles and CTA |
| Arabic body / captions | **Cairo** | SemiBold 600 / Medium 500 | — | Arabic captions (RTL) |

Rules
- Load from Google Fonts (`Montserrat:wght@500;700;800`, `Barlow+Condensed:wght@300`, `Cairo:wght@500;600;700;800`). In ffmpeg/Remotion/After Effects, install the same files locally; never fall back silently to Arial/Helvetica.
- **Never retype the logo's lettering** (ZIGZAG wordmark, tagline inside the lockup) with these fonts: only the supplied logo artwork shows the wordmark. The tagline may appear as live text *separately* from the logo (end card), in Barlow Condensed Light.
- Arabic and English in one frame: Arabic is the larger/primary line when the audience is Egyptian; keep the same weight class across both scripts; RTL layout for Arabic captions, highlight box moves right-to-left word by word.
- Sizes at 720×1280 (scale proportionally): headline 64–84 px, caption 36–40 px, supporting label 22–26 px with wide tracking, CTA 44–52 px.
- Caption text color: white with a soft dark shadow on busy scenes, or #015482 on light scenes. Highlight box: **#015482** with white text (replaces the generic blue #2F6FDE in Style A).

## Colors <a id="colors"></a>
| Token | Hex | Use |
|---|---|---|
| `brand_blue` | **#015482** (RGB 1, 84, 130) | Logo, highlight boxes, lines, arrows, CTA button fill, text on light |
| `white` | **#FFFFFF** | Logo background, text on blue, clean end cards |
| `provisional_dark` | #0B1F2D | Only if a dark neutral is required; flag as provisional |

- Keep the brand layer **restrained**: blue and white carry the overlays (titles, captions, highlights, lines, CTA). Scene artwork may use its own palette (Style A tans, Style C golds), but the overlay graphics on top of it use the brand blue.
- Contrast: white on #015482 is high-contrast (≈ 8:1). Don't put #015482 text on dark photo areas.
- Packaging/e-commerce style frames: dominant logo, restrained blue, lots of white.

## Logo <a id="logo"></a>
Files in `assets/brand/`:
- `zigzag-logo-master.png` — the supplied artwork exactly as given (1280×1024, stacked lockup on white). Use on white or light frames.
- `zigzag-logo-transparent.png` — same artwork, white keyed out to alpha, same canvas (1280×1024) so built-in clear space is preserved. Use over light photos and paper textures.
- `zigzag-logo-transparent-tight.png` — transparent, trimmed to the artwork (≈ 921×568); you must add clear space yourself.
- Source is a flat raster. For print or large formats request SVG/EPS/transparent masters from the brand owner. No white/reversed or compact variant has been supplied, so **do not invent one**: on dark or busy footage, place the logo on a white card/plate instead of recoloring it.

Rules (from the guidelines)
- Never redraw, retype, stretch, skew, rotate, crop or add effects (no glow, outline, bevel, shadow on the logo itself). A soft shadow under a *white card* that holds the logo is fine.
- Clear space ≥ the height of the letter Z (the Z symbol) on all sides.
- Minimum size: keep the tagline legible; for a 720-px-wide frame the tight logo should be ≥ 220 px wide.

Logo motion (the logo may be *revealed*, never distorted)
- **Intro (optional, 1.2–1.8 s)**: logo fades in 0 → 100 % with a 4–6 % scale settle (0.94 → 1.0), ease-out-cubic, or is revealed by a **45° diagonal wipe** (see transitions) that echoes the Z's cuts. Hold ≥ 0.8 s.
- **Watermark during the film**: tight transparent logo, 18–22 % of frame width, at 60–70 % opacity in a top corner inside the safe zone; static (no motion), never overlapping captions.
- **End card (always)**: white (or very light) background, logo centered at 55–65 % of frame width, then the live-text tagline **BUILT FOR MOTION.** and a CTA button (brand blue fill, white Montserrat ExtraBold text). Sequence: logo settle (0.6 s) → tagline fades in 0.3 s later → CTA slides up 0.3 s later → hold 2 s.
- Logo is the only element that never gets parallax, blur or camera motion.

## Motion rules from the brand guidelines <a id="motion"></a>
- "Purposeful directional transitions, quick cuts and controlled zooms. Motion should reveal features." → every move points somewhere (left-to-right, up-right along the Z diagonal) and must reveal a product feature or a benefit.
- **Close with BUILT FOR MOTION. and a clear CTA.** Every video ends with the end card above.
- Graphic language: directional lines, **diagonal cuts echoing the Z symbol**; zigzag/chevron patterns only as a restrained secondary texture (≤ 10 % opacity, background only).
- Social format: bold headline, product-first visual, **one** benefit or offer per video.
- Advertising structure: show use → state one benefit → close with tagline.
- Product visuals: accurate details and scale, true product colors (never tint product shots with the brand blue).

## Voice for on-screen copy <a id="voice"></a>
Confident, friendly, direct, energetic, concise. Egyptian Arabic for local social content; clear English otherwise. No invented specs, prices or warranty claims: use [PLACEHOLDER] if unverified. Model names exactly as written: ZIGZAG DINOSAUR, ZIGZAG CAPITAL.

## How the brand layer overrides the styles <a id="override"></a>
| Item | Default in styles | For ZIGZAG |
|---|---|---|
| Caption highlight | #2F6FDE | **#015482** |
| Accent lines/arrows | red #C8322B | **#015482** (red only if the scene art itself needs it, e.g., red string in Style A: keep as scene art, not as overlay) |
| Headline/caption font | generic bold sans | **Montserrat ExtraBold/Medium** (Arabic: **Cairo**) |
| Small labels | typewriter | **Barlow Condensed Light**, wide tracking |
| Transition | per style | add **45° diagonal wipe**; use paper slide-over/whip only if the scene art is paper-collage |
| Ending | hold on last scene | **End card: logo + BUILT FOR MOTION. + CTA** |
