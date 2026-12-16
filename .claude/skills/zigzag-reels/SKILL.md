---
name: zigzag-reels
description: Daily ZIGZAG BAGS social reels (9:16) in six rotating ad styles — fast product motion, real product + animated graphics, offers & prices, shopping diary, kinetic typography, seasonal — with the product and price visible in the first 2 seconds and no two days alike.
---

# ZIGZAG reels — six ad styles, one new look every day

The owner's brief (15/12/2026): ads that stop the scroll fast and show the products and prices clearly; keep the
ZIGZAG identity fixed; one offer or one product group per video; a clear call to visit or order; 9:16; product and
price on screen within the first 2 seconds; a different variation every day so viewers never get bored.
Recommended base combination: **real product photos + animated price/offer graphics + fast editing**.

Always also apply the brand layer of `infology-1-motion` (`references/brand.md`): colours, fonts, logo, end card
(logo → BUILT FOR MOTION. → CTA). Render with `marketing/tools/zz_motion_reel.py` (spec JSON → MP4), finish sound with
the music bed + SFX, log every file in `marketing/media/MEDIA_LOG.md`.

## The six styles

| # | Style | What the viewer sees | Pace | Needs |
|---|---|---|---|---|
| 1 | **Fast product motion** (موشن سريع للمنتجات) | Close-ups of the real bag that slam/whip in and out, price badge pops on the first beat | Cut every 0.8–1.5 s, 10–15 s total | Product photos (site) |
| 2 | **Real product + motion graphics** (تصوير واقعي مع جرافيك متحرك) | Product on a clean background (or in the store), animated headline tags such as «وصل حديثًا» / «عرض الأسبوع», price card | 2–3 s per shot, 15–20 s | Photos; store footage if the owner sends it |
| 3 | **Offers & prices** (ستايل العروض والأسعار) | Strong blue/white blocks, huge numbers, discount badge or countdown; the offer terms stay readable for ≥ 2 s | 12–15 s | **An owner-approved offer** (value, dates, conditions). No offer → do not use this style |
| 4 | **Shopping diary** (يوميات التسوق) | Short real clips of a person choosing or packing bags, quick cuts, simple captions | 15–20 s | **Real footage from the owner** (phone video is fine). Never fake people or testimonials |
| 5 | **Kinetic typography** (موشن تايبوجرافي) | Few words in fast rhythm («وفّر» «جرّب» «وصل جديد»), product appears between words, one message | 8–12 s | Photos |
| 6 | **Seasonal** (ستايل موسمي) | Season/occasion cue (back to uni, exams, winter, New Year, Ramadan, Eid, summer travel) in the overlays, selected products | 12–18 s | Calendar below; season art stays secondary to the product |

## Hard rules

- **Product + price in the first 2 s.** Frame 0–60 shows the bag and its price (or the offer value).
- **Prices come from the live site**, fetched on the day of rendering (`/category/all` page data → `defaultprice`,
  `defaultsaleprice`, `hassale`). Show the sale price only when `hassale` is 1; show stock words only if stock > 0.
  Write prices as «599 جنيه». If the owner gives a different price in chat, the owner wins.
- **Verified service facts only**: cash on delivery and online payment (site settings). No free-shipping, discount,
  delivery-time or warranty claim unless the owner states it for that campaign.
- **Product facts** only from `marketing/brand/01_PRODUCT_SOURCE/PRODUCT_FACTS.md` or visible in the photo. Skip a fact
  that the page states two ways (e.g. Dual Cross dimensions).
- **One offer or one product group per video**, one CTA: «اطلب من zigzag-bags.com» or «اطلب على واتساب 01112407111»
  (WhatsApp number from the site settings).
- Out of stock (stock 0) → do not feature it.

## Cover (thumbnail) — mandatory for every reel

The owner's finding (16/12/2026): reels whose first frame is white show as blank tiles on the Instagram profile and
nobody opens them. So every reel gets a designed cover:
- 1080×1920 JPG in `marketing/media/covers/ZIGZAG_COVER_<PRODUCT>_1080x1920.jpg`: the bag (real photo), the price or
  the offer, brand blue ground or a strong product frame — never a mostly white frame.
- Keep the key content inside the central 1080×1440 area (the 3:4 crop Instagram shows on the profile grid).
- Set it on every Metricool post as `videoThumbnailUrl` (raw GitHub URL) for Instagram, Facebook and TikTok.
- TikTok @royalvault4 is a Business account (owner confirmed 16/12), so the cover set via `videoThumbnailUrl` applies on TikTok too.
- A frame of the reel where product + price are fully on screen is fine; text-only frames get a designed cover instead.

## Owner-approved offers (stated by the owner in chat, 15/12/2026)

| Offer | Exact wording to use | Status |
|---|---|---|
| Free shipping on orders over 750 EGP | «شحن مجاني لو طلبك فوق 750 جنيه» | Running on the site, no end date given |
| 5 % off when paying online | «خصم 5% لو دفعت أونلاين» | Running on the site, no end date given |

One offer per video. No countdown or «لفترة محدودة» unless the owner gives an end date. Re-check with the owner
before each new campaign that both are still running.

## Voice-over (owner's choice, 16/12/2026)

Every new reel gets an Egyptian colloquial voice-over: ElevenLabs voice **Mamdoh** (`68MRVrnQAt8vLbu0FCzw`), model
`eleven_v4`, `[excited]` tag at the start, one take. 25–35 words; product name or offer in the first sentence; numbers
written as words («سبعمية وأربعين جنيه»). Time the scenes to the word timings the generation returns; music ducks
under the voice, SFX stay light. Reels already published or scheduled before 16/12 keep their sound as is.

## Daily variety (no two days alike)

Rotate on five axes and log them in `MEDIA_LOG.md`, so each new reel differs from the previous 3 on at least 3 axes:
1. **Style** 1–6 (default week: 1, 2, 5, 1, 2, 6, 3-if-offer-else-5; style 4 whenever owner footage arrives).
2. **Product / group**: never the same hero two days running; alternate backpacks / cross & waist bags / bundles.
3. **Hook type** (first 2 s): price slam · question · problem («إيدك مليانة؟») · number («9 ألوان») · new-arrival tag.
4. **Transition family**: 45° diagonal wipe · hard cuts on beat · whip/blur · push-through zoom · split screen.
5. **Layout / colour weight**: white ground + blue type · full blue ground + white type · split blue/white · photo-full.
Music: vary the track or at least the section used; keep SFX on beats.

## Seasonal calendar (Egypt)

| Window | Theme | Products |
|---|---|---|
| Late Dec – mid Jan | New Year, mid-year exams («الميد تيرم») | Backpacks for uni/school |
| Feb | Second term back to uni | Backpacks |
| Ramadan (≈ Feb/Mar 2027) | Ramadan nights, gifts | Cross bags, gift picks |
| Eid al-Fitr / al-Adha | Eid gifts, outings | Cross & waist bags |
| Jun – Aug | Summer travel, outings | Waist bags, Adventure, travel picks |
| Sep – Oct | Back to school / uni | Backpacks |

## Output per reel

Spec JSON in `marketing/campaigns/<campaign>/04_EDITABLE/reels/`, MP4 in `marketing/media/<date>/` named
`ZIGZAG_IG_REEL_<PRODUCT>_S<style#>_AR_1080x1920_v01_REVIEW.mp4`, caption in the campaign's captions file, one log line
with style, product, hook, transition, layout, price source and date.
