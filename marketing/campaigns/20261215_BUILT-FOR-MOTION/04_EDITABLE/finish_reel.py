"""Finish a ZIGZAG reel rendered by Creator Video Studio (workflows/intro-slides_zigzag.py).

Takes the silent slides video and the beat list the renderer printed (pop / hit / whip lines),
puts the studio's synthesized SFX on those beats over a quiet atmos bed, appends the white logo
end card, and writes one upload-ready MP4 (1080x1920, H.264 + AAC).

Usage:
  python finish_reel.py <slides.mp4> <render.log> <endcard.mp4> <out.mp4>
SFX come from the studio's assets/sfx (python workflows/synth-sfx.py makes them; no downloads).
"""
import re
import subprocess
import sys
from pathlib import Path

STUDIO = Path("/home/user/maghraby995-maker/creator-video-studio")
SFX = STUDIO / "assets" / "sfx"
LEVEL = {"pop": ("pop", -13), "hit": ("hit-soft", -7), "whip": ("whoosh-in", -9)}


def dur(f):
    return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                                          "-of", "csv=p=0", str(f)]).strip())


def main():
    slides, log, endcard, out = map(Path, sys.argv[1:5])
    beats = [(k, float(t)) for k, t in re.findall(r"^\s+(pop|hit|whip)\s+([\d.]+)", log.read_text(), re.M)]
    d_slides, d_end = dur(slides), dur(endcard)
    total = d_slides + d_end
    ev = [(LEVEL[k][0], max(0.0, t - (0.10 if k == "whip" else 0)), LEVEL[k][1]) for k, t in beats]
    ev.append(("boom", d_slides + 0.05, -8))          # the logo lands
    args = ["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-i", str(slides), "-i", str(endcard),
            "-stream_loop", "-1", "-i", str(SFX / "atmos.wav")]
    for n, _, _ in ev:
        args += ["-i", str(SFX / f"{n}.wav")]
    f = ["[0:v][1:v]concat=n=2:v=1:a=0,format=yuv420p[v]",
         f"[2:a]atrim=0:{total:.3f},volume=-16dB,afade=t=in:d=0.4,afade=t=out:st={total - 1.2:.3f}:d=1.2[bed]"]
    for i, (n, t, db) in enumerate(ev):
        ms = int(t * 1000)
        f.append(f"[{i + 3}:a]volume={db}dB,adelay={ms}|{ms}[e{i}]")
    f.append("[bed]" + "".join(f"[e{i}]" for i in range(len(ev))) +
             f"amix=inputs={len(ev) + 1}:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000,atrim=0:{total:.3f}[a]")
    args += ["-filter_complex", ";".join(f), "-map", "[v]", "-map", "[a]", "-r", "30", "-c:v", "libx264", "-crf", "18",
             "-preset", "slow", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", "-t", f"{total:.3f}", str(out)]
    subprocess.run(args, check=True)
    print(f"{out} ({total:.2f} s, {len(ev)} sfx)")


if __name__ == "__main__":
    main()
