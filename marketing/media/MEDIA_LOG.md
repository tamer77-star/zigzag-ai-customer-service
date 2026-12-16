# ZIGZAG media log

Every file Claude produces goes in `marketing/media/<YYYY-MM-DD>/`, one folder per day, and gets one line here.
Status: REVIEW = waiting for the owner · APPROVED · SCHEDULED (Metricool) · PUBLISHED.

Daily routine (owner's PC, PowerShell):
1. `git -C C:\media\zigzag-studio pull`
2. `Copy-Item C:\media\zigzag-studio\marketing\media\* C:\media\ZIGZAG-MEDIA\ -Recurse -Force`
3. Files stay on GitHub (owner decision, 15/12/2026): the repository is public and is the source for Metricool.
Metricool keeps its own copy of anything already scheduled.

## 2026-12-15

Copied to `C:\media\ZIGZAG-MEDIA\2026-12-15\` on 2026-12-15; removed from GitHub the same day.

| File | Type | Campaign | Status |
|---|---|---|---|
| ZIGZAG_IG_CAROUSEL_BUILT-FOR-MOTION_AR_1080x1350_s01..s05_v01_REVIEW.png | Carousel, 5 slides | BUILT FOR MOTION | SCHEDULED (Metricool) |
| ZIGZAG_IG_POST_FUSION_AR_1080x1350_v01_REVIEW.png | Feed post | BUILT FOR MOTION | SCHEDULED (Metricool) |
| ZIGZAG_IG_REEL_BUILT-FOR-MOTION-A_AR_1080x1920_v01_REVIEW.mp4 | Reel 14.8 s | BUILT FOR MOTION | PUBLISHED 15/12 17:44 (Riyadh): IG https://www.instagram.com/reel/Dg-Rd_DhoMI/ · FB https://facebook.com/reel/1483626513945957 · TikTok https://www.tiktok.com/@royalvault4/video/7719541657955290388 |
| ~~ZIGZAG_IG_REEL_BUILT-FOR-MOTION-B_AR_1080x1920_v01_REVIEW.mp4~~ (replaced by v02) | Reel 13.2 s | BUILT FOR MOTION | SCHEDULED (Metricool) |
| ~~ZIGZAG_IG_REEL_FUSION_AR_1080x1920_v01_REVIEW.mp4~~ (replaced by v02) | Reel 19.0 s | BUILT FOR MOTION | SCHEDULED (Metricool) |
| ~~ZIGZAG_IG_REEL_LINEUP_AR_1080x1920_v01_REVIEW.mp4~~ (replaced by v02) | Reel 17.6 s | BUILT FOR MOTION | SCHEDULED (Metricool) |
| ZIGZAG_IG_REEL_BUILT-FOR-MOTION-A_AR_1080x1920_v02_MUSIC.mp4 | Reel + music | BUILT FOR MOTION | NOT USED (owner kept the published v01) |
| ZIGZAG_IG_REEL_BUILT-FOR-MOTION-B_AR_1080x1920_v02_MUSIC.mp4 | Reel + music | BUILT FOR MOTION | SCHEDULED (Metricool, replaces v01) |
| ZIGZAG_IG_REEL_FUSION_AR_1080x1920_v02_MUSIC.mp4 | Reel + music | BUILT FOR MOTION | SCHEDULED (Metricool, replaces v01) |
| ZIGZAG_IG_REEL_LINEUP_AR_1080x1920_v02_MUSIC.mp4 | Reel + music | BUILT FOR MOTION | SCHEDULED (Metricool, replaces v01) |
| ../brand/02_MUSIC/ZIGZAG_MUSIC_built-for-motion_118bpm_20s_v01.mp3 | Music, 20 s, ElevenLabs Music v2.5 (generated 15/12, free plan) | brand | REVIEW — check licence before publishing |
| ZIGZAG_IG_REEL_DUAL-CROSS_AR_1080x1920_v01_REVIEW.mp4 | Reel 19.4 s, infology-1-motion + brand layer, music | DUAL CROSS | PUBLISHED 15/12 19:48 (Riyadh): IG https://www.instagram.com/reel/Dg-fqoSSCFI/ · FB https://facebook.com/reel/1505068878491286 · TikTok https://www.tiktok.com/@royalvault4/video/7719573590361902337 |
| ZIGZAG_IG_REEL_CURLY_S1_AR_1080x1920_v01_REVIEW.mp4 | Reel 14.6 s · style 1 fast product motion · hook: price slam (599 جنيه, live site 15/12) · transitions: hard cuts + whip · layout: blue/white alternating · CTA WhatsApp | CURLY | SCHEDULED 16/12: IG+FB 21:00 (id 470133897) · TikTok 18:00 (id 470133985), Riyadh time |
| ZIGZAG_IG_REEL_OFFER-FREE-SHIPPING_S3_AR_1080x1920_v01_REVIEW.mp4 | Reel 14.6 s · style 3 offers · offer: free shipping over 750 (owner, 15/12) · hook: number 750 · products FUSION 799 / URBAN PRO 759 / EDITOR 920 (live site 15/12) · transitions: whip + slam cuts · layout: full blue · CTA site | OFFER | SCHEDULED 17/12: IG+FB 21:00 (id 470134473) · TikTok 18:00 (id 470134578), Riyadh time |
| ../brand/03_VOICE/VO_TEST_URBAN-CLASSIC_MAMDOH.mp3 · _SATTAR.mp3 | Voice-over test, 14 s, ElevenLabs eleven_v4 (16/12, old free account) | 14-day plan day 1 | REVIEW — owner picks a voice |

## 2026-12-16

| File | Type | Campaign | Status |
|---|---|---|---|
| ZIGZAG_IG_REEL_URBAN-CLASSIC_S2_VO_AR_1080x1920_v01_REVIEW.mp4 | Reel 15.8 s · 14-day plan day 1 (22/12) · style 2 · hook: question · VO Mamdoh · price 740 (site 16/12) · diagonal wipes · white + blue · CTA site | URBAN CLASSIC | REVIEW |

Covers (16/12): `covers/ZIGZAG_COVER_*.jpg` set as thumbnails on all scheduled reels (CURLY, OFFER-FREE-SHIPPING, FUSION, LINEUP, BUILT-FOR-MOTION-B). Metricool post ids after the update: CURLY 470989263 / 470989324 · OFFER 470989423 / 470989497 · FUSION 470989607 / 470989694 · LINEUP 470989808 / 470989883 · B 470989991 / 470990047 (IG+FB / TikTok).
Already published without a cover: BUILT-FOR-MOTION-A and DUAL-CROSS — covers ready in `covers/` for the owner to set in the Instagram app.

14-day plan (22/12 → 4/1), all with Mamdoh voice-over, music ducked, designed blue/product covers in `covers/`:

| Day | Publish | File | Style | Status |
|---|---|---|---|---|
| 1 | 22/12 | ZIGZAG_IG_REEL_URBAN-CLASSIC_S2_VO_AR_1080x1920_v01_REVIEW.mp4 | style 2 | SCHEDULED: IG+FB 21:00 (id 471108155) · TikTok 18:00 (id 471108250), Riyadh time, with cover |
| 2 | 23/12 | ZIGZAG_IG_REEL_D02-ONLINE5-S5_VO_AR_1080x1920_v01_REVIEW.mp4 | style 5 kinetic | SCHEDULED: IG+FB 21:00 (id 471108423) · TikTok 18:00 (id 471108521), Riyadh time, with cover |
| 3 | 24/12 | ZIGZAG_IG_REEL_D03-GRAND-CROSS-S1_VO_AR_1080x1920_v01_REVIEW.mp4 | style 1 fast | SCHEDULED: IG+FB 21:00 (id 471108622) · TikTok 18:00 (id 471108692), Riyadh time, with cover |
| 4 | 25/12 | ZIGZAG_IG_REEL_D04-BUNDLE-FREE-SHIPPING-S3_VO_AR_1080x1920_v01_REVIEW.mp4 | style 3 offer | SCHEDULED: IG+FB 20:00 (id 471108805) · TikTok 18:00 (id 471108915), Riyadh time, with cover |
| 5 | 26/12 | ZIGZAG_IG_REEL_D05-EDITOR-S2_VO_AR_1080x1920_v01_REVIEW.mp4 | style 2 product + graphics | SCHEDULED: IG+FB 20:00 (id 471109102) · TikTok 18:00 (id 471109173), Riyadh time, with cover |
| 6 | 27/12 | ZIGZAG_IG_REEL_D06-MIDTERM-S6_VO_AR_1080x1920_v01_REVIEW.mp4 | style 6 seasonal | SCHEDULED: IG+FB 21:00 (id 471109274) · TikTok 18:00 (id 471109365), Riyadh time, with cover |
| 7 | 28/12 | ZIGZAG_IG_REEL_D07-POCKET-S1_VO_AR_1080x1920_v01_REVIEW.mp4 | style 1 fast | SCHEDULED: IG+FB 21:00 (id 471109495) · TikTok 18:00 (id 471109584), Riyadh time, with cover |
| 8 | 29/12 | ZIGZAG_IG_REEL_D08-MINIES-CROSS-S2_VO_AR_1080x1920_v01_REVIEW.mp4 | style 2 product + graphics | SCHEDULED: IG+FB 21:00 (id 471109942) · TikTok 18:00 (id 471110024), Riyadh time, with cover |
| 9 | 30/12 | ZIGZAG_IG_REEL_D09-NEWYEAR-GIFTS-S6_VO_AR_1080x1920_v01_REVIEW.mp4 | style 6 seasonal | SCHEDULED: IG+FB 21:00 (id 471110112) · TikTok 18:00 (id 471110194), Riyadh time, with cover |
| 10 | 31/12 | ZIGZAG_IG_REEL_D10-FUSION-FREE-SHIPPING-S3_VO_AR_1080x1920_v01_REVIEW.mp4 | style 3 offer | SCHEDULED: IG+FB 21:00 (id 471110296) · TikTok 18:00 (id 471110409), Riyadh time, with cover |
| 11 | 01/01 | ZIGZAG_IG_REEL_D11-URBAN-PRO-S5_VO_AR_1080x1920_v01_REVIEW.mp4 | style 5 kinetic | SCHEDULED: IG+FB 20:00 (id 471110537) · TikTok 18:00 (id 471110664), Riyadh time, with cover |
| 12 | 02/01 | ZIGZAG_IG_REEL_D12-BEAUTY-S1_VO_AR_1080x1920_v01_REVIEW.mp4 | style 1 fast | SCHEDULED: IG+FB 20:00 (id 471110865) · TikTok 18:00 (id 471110976), Riyadh time, with cover |
| 13 | 03/01 | ZIGZAG_IG_REEL_D13-URBAN-CUT-S2_VO_AR_1080x1920_v01_REVIEW.mp4 | style 2 product + graphics | SCHEDULED: IG+FB 21:00 (id 471111084) · TikTok 18:00 (id 471111158), Riyadh time, with cover |
| 14 | 04/01 | ZIGZAG_IG_REEL_D14-NEXT-TERM-S6_VO_AR_1080x1920_v01_REVIEW.mp4 | style 6 seasonal | SCHEDULED: IG+FB 21:00 (id 471111260) · TikTok 18:00 (id 471111382), Riyadh time, with cover |

Scheduled 16/12 in Metricool after owner approval («جدول»): all 14 days on Instagram + Facebook (Reel) and TikTok, each with its designed cover via videoThumbnailUrl. Cairo time = Riyadh − 1 h.
