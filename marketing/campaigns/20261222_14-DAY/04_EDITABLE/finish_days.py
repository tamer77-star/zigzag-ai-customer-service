"""Render, voice and cover every day in days.json.

For each day: render the silent reel (zz_motion_reel.py), mix Mamdoh's voice-over over the music bed (ducked under the
voice, back up for the end card, last hit placed on the logo) plus light SFX on slams/whips/wipes, loudness -14 LUFS,
and save a cover frame (product + price) for Metricool's videoThumbnailUrl.

Usage: python finish_days.py [day-key ...]
"""
import glob
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
HERE = Path(__file__).resolve().parent
MEDIA = ROOT / "marketing/media/2026-12-16"
COVERS = ROOT / "marketing/media/covers"
VOICE = ROOT / "marketing/brand/03_VOICE"
MUSIC = glob.glob(str(ROOT / "marketing/brand/02_MUSIC/*.mp3"))[0]
SFX = Path("/home/user/maghraby995-maker/creator-video-studio/assets/sfx")
RENDER = ROOT / "marketing/tools/zz_motion_reel.py"
MUSIC_HIT = 16.25      # the track's last hit, in seconds


def run(cmd):
    subprocess.run(cmd, check=True)


def main():
    meta = json.loads((HERE / "days.json").read_text())
    keys = sys.argv[1:] or list(meta)
    MEDIA.mkdir(parents=True, exist_ok=True)
    COVERS.mkdir(parents=True, exist_ok=True)
    for key in keys:
        m = meta[key]
        spec_p = HERE / "reels" / f"{key}.json"
        spec = json.loads(spec_p.read_text())
        silent = Path(f"/tmp/claude-0/s/622744022625/{key}_silent.mp4")
        run(["python3", str(RENDER), str(spec_p), str(silent)])
        T, ec = m["end"], m["endcard"]
        ev = [("whoosh-in", w["at"], -18) for w in spec["wipes"]] + [("hit-soft", ec + 0.15, -14)]
        for sc in spec["scenes"][:-1]:
            for e in sc["els"]:
                mv = e.get("move")
                if mv == "slam":
                    ev.append(("hit-soft", sc["start"] + e.get("in", 0), -17))
                elif mv == "whip":
                    ev.append(("whoosh-in", sc["start"] + e.get("in", 0), -20))
        moff = max(0.0, MUSIC_HIT - (ec + 0.15))
        vo_end = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0",
                                                str(VOICE / m["vo"])]).strip())
        name = key.split("-", 1)[1].upper()
        out = MEDIA / f"ZIGZAG_IG_REEL_D{key[3:5]}-{name}_VO_AR_1080x1920_v01_REVIEW.mp4"
        a = ["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-i", str(silent), "-ss", f"{moff:.2f}", "-i", MUSIC,
             "-i", str(VOICE / m["vo"])]
        for n, _, _ in ev:
            a += ["-i", str(SFX / f"{n}.wav")]
        f = [f"[1:a]atrim=0:{T},volume='if(lt(t,{vo_end:.2f}),0.16,0.55)':eval=frame,afade=t=out:st={T - 1.4:.2f}:d=1.4[m]",
             "[2:a]volume=1.6[v]"]
        for i, (n, t, db) in enumerate(ev):
            ms = int(max(0, t) * 1000)
            f.append(f"[{i + 3}:a]volume={db}dB,adelay={ms}|{ms}[e{i}]")
        f.append("[m][v]" + "".join(f"[e{i}]" for i in range(len(ev))) +
                 f"amix=inputs={len(ev) + 2}:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000,atrim=0:{T}[a]")
        a += ["-filter_complex", ";".join(f), "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k",
              "-movflags", "+faststart", "-t", str(T), str(out)]
        run(a)
        cover = COVERS / f"ZIGZAG_COVER_D{key[3:5]}-{name}_1080x1920.jpg"
        run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-ss", str(m["cover"]), "-i", str(out), "-frames:v", "1",
             "-q:v", "2", str(cover)])
        print("DONE", out.name, flush=True)


if __name__ == "__main__":
    main()
