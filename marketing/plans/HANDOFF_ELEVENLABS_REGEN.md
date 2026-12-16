# Handoff — regenerate voice-over and music on the new ElevenLabs account

Goal: re-make all audio of the 14-day plan on the owner's paid ElevenLabs account (tamerelhendy2), so it has a commercial licence, then re-mix the reels and update the scheduled Metricool posts before 22/12/2026.

1. Confirm the ElevenLabs connector is on the new account (account_get_usage).
2. Voice: find "Mamdoh" with creative_list_voices on the new account (old id 68MRVrnQAt8vLbu0FCzw), model eleven_v4, `[excited]`, 1 take. Scripts: `voice` field of each spec in `marketing/campaigns/20261222_14-DAY/04_EDITABLE/reels/*.json` (day 1: day01-urban-classic-s2.json). Save over `marketing/brand/03_VOICE/VO_D{nn}_*.mp3` (day 1: new file VO_D01_URBAN-CLASSIC.mp3).
3. Music: regenerate a ~20 s 118 bpm upbeat motion track, save as `marketing/brand/02_MUSIC/ZIGZAG_MUSIC_built-for-motion_118bpm_20s_v02.mp3`, point finish_days.py to it.
4. Re-run `04_EDITABLE/finish_days.py` (same file names), check durations and loudness (~-14 LUFS), commit and push.
5. Metricool (blogId 6673007): the scheduled posts copied the old mp4 to static.metricool.com, so update each with updateScheduledPost (same media raw URL + videoThumbnailUrl). Post ids are in `marketing/plans/2026-12-22_14-DAY-REELS-PLAN.md` (status section) and MEDIA_LOG.md.
6. Rules: `.claude/skills/zigzag-reels/SKILL.md`. Nothing new goes live without owner approval.
