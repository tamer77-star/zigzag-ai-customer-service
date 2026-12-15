"""ZIGZAG product reel renderer following the infology-1-motion skill (brand layer + Style C pacing).

One hero move per beat, every scene has a camera push, 45-degree diagonal wipes in brand blue between
chapters, a static watermark, and the brand end card (logo settle -> BUILT FOR MOTION. -> CTA -> hold).
Timings and easings come from .claude/skills/infology-1-motion/assets/motion_presets.json.

Usage: python zz_motion_reel.py <spec.json> <out.mp4>
The spec lists scenes (start, end, kind, text, image, push) and wipes; see reels/*.json.
"""
import json
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PRESETS = json.loads((ROOT / ".claude/skills/infology-1-motion/assets/motion_presets.json").read_text())
STUDIO = Path("/home/user/maghraby995-maker/creator-video-studio/assets")
FONTS = STUDIO / "fonts/brand"
W, H, FPS = 1080, 1920, 30
BLUE = PRESETS["brand"]["colors"]["brand_blue"]


def page(spec):
    css = f"""
@font-face{{font-family:ZA;src:url('{(FONTS/'Cairo.ttf').as_uri()}');font-weight:200 1000}}
@font-face{{font-family:ZL;src:url('{(FONTS/'Montserrat.ttf').as_uri()}');font-weight:100 900}}
@font-face{{font-family:ZT;src:url('{(FONTS/'BarlowCondensed-Light.ttf').as_uri()}');font-weight:300}}
*{{margin:0;box-sizing:border-box}}
html,body{{width:{W}px;height:{H}px;overflow:hidden;background:#fff}}
body{{font-family:ZL,ZA,sans-serif;color:{BLUE}}}
.sc{{position:absolute;inset:0;background:#fff;overflow:hidden;visibility:hidden}}
.cam{{position:absolute;inset:0;transform-origin:50% 45%}}
.tex{{position:absolute;inset:-20%;opacity:.06;background:repeating-linear-gradient(135deg,{BLUE} 0 4px,transparent 4px 90px)}}
.el{{position:absolute;opacity:0;will-change:transform,opacity}}
.ar{{font-family:ZA,ZL;direction:rtl;font-weight:800}}
.h1{{font-size:120px;line-height:1.15}}
.h2{{font-size:96px;line-height:1.15}}
.sub{{font-family:ZA,ZL;direction:rtl;font-weight:600;font-size:56px;line-height:1.35}}
.name{{font-family:ZL;font-weight:800;font-size:124px;letter-spacing:2px;direction:ltr}}
.tag{{font-family:ZT;font-weight:300;font-size:46px;letter-spacing:.4em;text-transform:uppercase;direction:ltr}}
.box{{background:{BLUE};color:#fff;padding:6px 30px 18px;border-radius:14px}}
.line{{position:absolute;height:10px;background:{BLUE};transform-origin:100% 50%}}
.img{{object-fit:contain}}
.wipe{{position:absolute;left:-60%;top:-60%;width:220%;height:220%;background:{BLUE};transform-origin:50% 50%;
  box-shadow:0 0 0 14px #fff;visibility:hidden}}
.wm{{position:absolute;left:84px;top:170px;width:240px;opacity:0;background:#fff;padding:12px 16px;border-radius:16px}}  /* logo on a white plate: allowed on any ground */
.cta{{font-family:ZA,ZL;font-weight:800;font-size:66px;background:{BLUE};color:#fff;border-radius:60px;padding:16px 64px 28px;direction:rtl}}
"""
    body = []
    for i, sc in enumerate(spec["scenes"]):
        els = []
        for j, e in enumerate(sc["els"]):
            st = e.get("style", "")
            if e["t"] == "img":
                els.append(f'<img id="e{i}_{j}" class="el img" src="{Path(e["src"]).resolve().as_uri()}" style="{st}">')
            elif e["t"] == "line":
                els.append(f'<div id="e{i}_{j}" class="line" style="{st}"></div>')
            else:
                els.append(f'<div id="e{i}_{j}" class="el {e.get("cls", "")}" style="{st}">{e["html"]}</div>')
        tex = '<div class="tex"></div>' if sc.get("texture") else ""
        bg = f'background:{sc["bg"]};' if sc.get("bg") else ""
        body.append(f'<div class="sc" id="s{i}" style="{bg}"><div class="cam" id="c{i}">{tex}{"".join(els)}</div></div>')
    wm = (STUDIO / "brand/logo_tight.png").as_uri()
    body.append(f'<img class="wm" id="wm" src="{wm}">')
    body.append('<div class="wipe" id="wp"></div>')
    js = "const SPEC=" + json.dumps(spec) + ";" + r"""
const E={oc:t=>1-Math.pow(1-t,3), ob:t=>{const c1=1.70158*0.9,c3=c1+1;return 1+c3*Math.pow(t-1,3)+c1*Math.pow(t-1,2)},
 io:t=>t<.5?4*t*t*t:1-Math.pow(-2*t+2,3)/2, ic:t=>t*t*t, lin:t=>t};
const cl=(x)=>Math.max(0,Math.min(1,x));
function anim(el,e,t){
  const a=e.in??0, d=e.dur??0.45, k=cl((t-a)/d), ease=E[e.ease||'ob'](k);
  let o=k>0?Math.min(1,k*2.2):0, tr='';
  const m=e.move||'pop';
  if(m==='pop'){const s=0.85+0.15*ease; tr=`scale(${s})`;}
  else if(m==='up'){tr=`translateY(${(1-ease)*70}px)`;}
  else if(m==='right'){tr=`translateX(${(1-ease)*-90}px)`;}
  else if(m==='fade'){o=E.oc(k);}
  else if(m==='settle'){const s=0.94+0.06*E.oc(k); tr=`scale(${s})`; o=E.oc(k);}
  else if(m==='slam'){const q=E.oc(k); tr=`scale(${1.4-0.4*q})`; o=k>0?1:0;}
  else if(m==='whip'){const q=E.oc(k); tr=`translateX(${(1-q)*700}px)`; el.style.filter=`blur(${(1-q)*30}px)`;}
  else if(m==='draw'){el.style.transform=`scaleX(${E.io(k)})`; el.style.opacity=k>0?1:0; return;}
  if(e.out!=null){const q=cl((t-e.out)/0.3); o*=1-E.ic(q); tr+=` translateY(${-40*E.ic(q)}px)`;}
  el.style.opacity=o; el.style.transform=(e.base||'')+' '+tr; if(m!=='whip') el.style.filter='';
}
window.seek=(t)=>{
  SPEC.scenes.forEach((sc,i)=>{
    const s=document.getElementById('s'+i), on=t>=sc.start&&t<sc.end; s.style.visibility=on?'visible':'hidden';
    if(!on) return;
    const k=(t-sc.start)/(sc.end-sc.start), p=sc.push||[1,1.04], pan=sc.pan||[0,0];
    document.getElementById('c'+i).style.transform=`translate(${pan[0]*k}px,${pan[1]*k}px) scale(${p[0]+(p[1]-p[0])*E.io(k)})`;
    sc.els.forEach((e,j)=>anim(document.getElementById(`e${i}_${j}`),{...e,in:sc.start+(e.in??0),out:e.out!=null?sc.start+e.out:null},t));
  });
  const w=SPEC.wipes.find(w=>t>=w.at&&t<w.at+w.dur), wp=document.getElementById('wp');
  if(w){const k=E.io((t-w.at)/w.dur); const d=-2400+4800*k; wp.style.visibility='visible';
    wp.style.transform=`rotate(-45deg) translateX(${d}px)`;} else wp.style.visibility='hidden';
  const wm=SPEC.watermark, el=document.getElementById('wm');
  el.style.opacity=(t>=wm[0]&&t<wm[1])?(wm[2]??0.65):0;
};
"""
    return f"<!doctype html><html><head><meta charset='utf-8'><style>{css}</style></head><body>{''.join(body)}<script>{js}</script></body></html>"


def main():
    spec = json.loads(Path(sys.argv[1]).read_text())
    out = Path(sys.argv[2])
    from playwright.sync_api import sync_playwright
    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        (tmp / "reel.html").write_text(page(spec), encoding="utf-8")
        with sync_playwright() as p:
            b = p.chromium.launch(executable_path="/opt/pw-browsers/chromium")
            pg = b.new_page(viewport={"width": W, "height": H})
            pg.goto((tmp / "reel.html").as_uri())
            pg.evaluate("document.fonts.ready.then(()=>true)")
            pg.wait_for_timeout(300)
            n = round(spec["end"] * FPS)
            for i in range(n):
                pg.evaluate(f"seek({i / FPS})")
                pg.screenshot(path=str(tmp / f"f{i:05d}.png"))
            b.close()
        subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-framerate", str(FPS), "-i", str(tmp / "f%05d.png"),
                        "-vf", "format=yuv420p", "-c:v", "libx264", "-crf", "16", "-preset", "medium", str(out)], check=True)
    print(out)


if __name__ == "__main__":
    main()
