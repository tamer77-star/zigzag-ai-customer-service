"""Days 2-14 of the 14-day plan: one reel spec per day, timed to Mamdoh's voice-over word timings.

Writes reels/dayNN-*.json (render with marketing/tools/zz_motion_reel.py) and days.json (voice file, end-card
start and cover frame per day). Prices: zigzag-bags.com on 16/12/2026. Offers: owner, 15/12/2026.
"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
A = "/home/user/maghraby995-maker/creator-video-studio/assets/brand"
BL = "#015482"
W = "color:#fff"


def img(slug, style, at=0, move="whip", dur=0.35):
    return {"t": "img", "src": f"{A}/{slug}.png", "style": style, "in": at, "move": move, "dur": dur}


def txt(html, cls, style, at, move="up", dur=0.45, base=None):
    e = {"t": "txt", "cls": cls, "html": html, "style": style, "in": at, "move": move, "dur": dur}
    if base:
        e["base"] = base
    return e


def center(html, cls, top, at, move="up", white=False, size=None, dur=0.45):
    st = f"left:0;width:1080px;text-align:center;top:{top}px;direction:rtl" + (";" + W if white else "")
    if size:
        st += f";font-size:{size}px"
    return txt(html, cls, st, at, move, dur)


def right(html, cls, top, at, move="up", white=False, size=None):
    return txt(html, cls, f"right:84px;top:{top}px;white-space:nowrap" + (";" + W if white else "") + (f";font-size:{size}px" if size else ""), at, move)


def price(p, top, at, on_blue=False, rot=-4, size=None, suffix=" جنيه"):
    col = f"background:#fff;color:{BL}" if on_blue else f"background:{BL};color:#fff"
    st = f"left:50%;top:{top}px;white-space:nowrap;{col};padding:4px 40px 20px;border-radius:18px"
    if size:
        st += f";font-size:{size}px"
    return txt(f"<bdi>{p}</bdi>{suffix}", "ar h1", st, at, "slam", 0.3, f"translateX(-50%) rotate({rot}deg)")


def box(html, top, at, on_blue=False, size=None):
    col = f"background:#fff;color:{BL}" if on_blue else f"background:{BL};color:#fff"
    st = f"left:50%;top:{top}px;white-space:nowrap;{col};padding:4px 40px 20px;border-radius:18px;direction:rtl"
    if size:
        st += f";font-size:{size}px"
    return txt(html, "ar h1", st, at, "slam", 0.3, "translateX(-50%)")


def giant(s, top, at, white=False, size=380):
    return txt(s, "name", f"left:0;width:1080px;text-align:center;top:{top}px;font-size:{size}px;line-height:1" + (";" + W if white else ""), at, "slam", 0.3)


def name(s, top, at, white=False, size=None, move="up"):
    return center(s, "name", top, at, move, white, size)


def panel(style, at=0):
    return {"t": "txt", "cls": "", "html": "", "style": style, "in": at, "move": "fade", "dur": 0.2}


HERO = "left:200px;top:300px;width:680px;height:860px"
HERO_HI = "left:200px;top:250px;width:680px;height:820px"


def endcard(start, cta, site=True):
    cta_html = (f"<span class='cta' style='font-size:56px'>{cta} <bdi>zigzag-bags.com</bdi></span>" if site else
                f"<span class='cta' style='font-size:54px'>{cta} <bdi>01112407111</bdi></span>")
    return {"start": start, "end": round(start + 3.4, 2), "push": [1, 1], "els": [
        {"t": "img", "src": f"{A}/logo_tight.png", "style": "left:216px;top:600px;width:648px", "in": 0.1, "move": "settle", "dur": 0.6},
        center("BUILT FOR MOTION.", "tag", 1090, 1.0, "fade"),
        txt(cta_html, "", "left:0;width:1080px;text-align:center;top:1230px;direction:rtl", 0.5, "up", 0.4)]}


def S(start, end, els, bg=None, push=(1, 1.05), texture=False):
    d = {"start": start, "end": end, "push": list(push), "els": els}
    if bg:
        d["bg"] = bg
    if texture:
        d["texture"] = True
    return d


DAYS = {}

# ---- day 2 · 23/12 · style 5 kinetic · 5% online · full blue ----------------------------------------------------
DAYS["day02-online5-s5"] = dict(vo="VO_D02_ONLINE5.mp3", cover=4.3, wm=(0, 9.2), wipes=[], scenes=[
    S(0, 1.0, [giant("5%", 520, 0.05, True), center("وفّر", "ar h1", 940, 0.4, "up", True, 200)], BL),
    S(1.0, 3.0, [center("ادفع", "ar h1", 600, 0.04, "up", False, 220), center("أونلاين", "ar h1", 860, 0.4, "up", False, 220),
                 center("من موقع زيجزاج", "sub", 1180, 1.3)]),
    S(3.0, 5.2, [center("خصم", "ar h1", 470, 0.05, "up", True, 160), giant("5%", 690, 0.84, True, 420),
                 center("على طلبك", "ar h1", 1140, 1.72, "up", True)], BL),
    S(5.2, 5.82, [img("curly-image", HERO_HI, 0, "pop"), name("CURLY", 1110, 0.05), price(599, 1260, 0.1)], push=(1, 1.03)),
    S(5.82, 6.45, [img("sprint-image", HERO_HI, 0, "pop"), name("SPRINT", 1110, 0.05, True), price(650, 1260, 0.1, True)], BL, (1, 1.03)),
    S(6.45, 7.2, [img("beauty-image", HERO_HI, 0, "pop"), name("BEAUTY", 1110, 0.05), price(520, 1260, 0.1)], push=(1, 1.03)),
    S(7.2, 9.2, [center("اختار شنطتك", "ar h1", 640, 0.04, "up", True), box("ادفع أونلاين", 860, 0.96, True),
                 center("ووفّر <bdi>5%</bdi>", "ar h1", 1100, 1.9, "up", True)], BL),
    endcard(9.2, "ادفع أونلاين على")])

# ---- day 3 · 24/12 · style 1 fast · GRAND CROSS 399 · alternating ------------------------------------------------
DAYS["day03-grand-cross-s1"] = dict(vo="VO_D03_GRAND-CROSS.mp3", cover=0.95, wm=(0, 9.85), wipes=[], scenes=[
    S(0, 1.1, [img("grand-cross-image", HERO, 0, "slam"), price(399, 1200, 0.45, True), name("GRAND CROSS", 1450, 0.2, True, 100, "whip")], BL),
    S(1.1, 3.15, [img("grand-cross-hover", HERO, 0, "whip"), price(399, 1220, 0.1, size=150), center("بس!", "ar h1", 1450, 1.5)], push=(1, 1.06)),
    S(3.15, 5.6, [img("grand-cross-image", HERO, 0, "whip"), right("جيب رئيسي بسوستة", "ar h2", 1200, 0.05, "up", True),
                  right("وجيب قدّام بسوستة", "sub", 1350, 1.17, "up", True)], BL),
    S(5.6, 7.05, [img("grand-cross-hover", HERO, 0, "whip"), right("حزام كتف بيتظبط", "ar h2", 1200, 0.05)], push=(1.04, 1.12)),
    S(7.05, 9.85, [giant("4", 520, 0.07, True), center("ألوان", "ar h1", 930, 0.42, "up", True),
                   center("خفيفة ومعاك في كل خروجة", "sub", 1150, 0.85, "up", True)], BL),
    endcard(9.85, "اطلبها على واتساب", site=False)])

# ---- day 4 · 25/12 · style 3 offer · bundle 520 + 399 → free shipping · full blue ---------------------------------
DAYS["day04-bundle-free-shipping-s3"] = dict(vo="VO_D04_BUNDLE.mp3", cover=4.8, wm=(0, 8.45), wipes=[], scenes=[
    S(0, 2.2, [img("beauty-image", "left:240px;top:300px;width:600px;height:780px", 0, "slam"), name("BEAUTY", 1120, 0.2, True),
               price(520, 1280, 0.6, True)], BL),
    S(2.2, 5.0, [img("beauty-image", "left:40px;top:380px;width:480px;height:640px", 0, "fade", 0.1),
                 txt("+", "name", f"left:0;width:1080px;text-align:center;top:560px;font-size:160px;{W}", 0.05, "pop"),
                 img("grand-cross-image", "left:560px;top:380px;width:480px;height:640px", 0.1, "whip"),
                 txt("<bdi>520</bdi>", "name", f"left:150px;top:1060px;font-size:96px;{W}", 0.1, "fade"),
                 txt("<bdi>399</bdi>", "name", f"left:690px;top:1060px;font-size:96px;{W}", 1.1, "slam", 0.3),
                 center("GRAND CROSS", "name", 1230, 0.5, "up", True, 80)], BL, (1, 1.03)),
    S(5.0, 7.15, [center("طلبك عدّى", "ar h1", 520, 0.1), giant("750", 700, 0.78, False, 360), center("جنيه", "ar h1", 1080, 1.2)]),
    S(7.15, 8.45, [box("الشحن علينا", 760, 0.05, True, 130), center("شحن مجاني لو طلبك فوق <bdi>750</bdi> جنيه", "sub", 1040, 0.4, "up", True)], BL),
    endcard(8.45, "اطلب الاتنين من")])

# ---- day 5 · 26/12 · style 2 product + graphics · EDITOR 920 · white + blue, diagonal wipes -----------------------
DAYS["day05-editor-s2"] = dict(vo="VO_D05_EDITOR.mp3", cover=1.9, wm=(0, 10.45), wipes=[(1.95, 0.5), (10.2, 0.5)], scenes=[
    S(0, 2.2, [img("editor-image", "left:250px;top:290px;width:580px;height:760px", 0, "settle", 0.4),
               center("رايح الجيم<br>ولا مسافر الويكند؟", "ar h2", 1090, 0.1), price(920, 1400, 0.9)], texture=True),
    S(2.2, 4.45, [img("editor-image", HERO, 0, "fade", 0.15), center("Backpack · Travel & Gym", "tag", 1190, 0.05, "fade"),
                  name("EDITOR", 1250, 0.05), price(920, 1420, 0.76)]),
    S(4.45, 6.75, [img("editor-hover", HERO, 0, "settle", 0.5), right("جيبين رئيسيين", "ar h2", 1200, 0.05),
                   {"t": "line", "style": "right:84px;top:1345px;width:520px", "in": 0.5, "move": "draw", "dur": 0.7},
                   right("وجيب قدّام بسوستة", "sub", 1385, 1.07)], push=(1, 1.07)),
    S(6.75, 9.5, [img("editor-image", HERO, 0, "fade", 0.15), right("جيبين شبك على الجنب", "ar h2", 1200, 0.05, size=80),
                  right("وحمّالات مبطّنة", "sub", 1345, 1.45)], push=(1.04, 1.13)),
    S(9.5, 10.45, [img("editor-image", "left:40px;top:420px;width:500px;height:620px", 0, "right"),
                   img("editor-hover", "left:540px;top:420px;width:500px;height:620px", 0.15, "pop"), box("<bdi>6</bdi> ألوان", 1150, 0.06)]),
    endcard(10.45, "اطلبها من")])

# ---- day 6 · 27/12 · style 6 seasonal: mid-term · SPRINT 650 + URBAN CUT 627 -------------------------------------
DAYS["day06-midterm-s6"] = dict(vo="VO_D06_MIDTERM.mp3", cover=1.05, wm=(0, 11.1), wipes=[(5.1, 0.5), (10.85, 0.5)], scenes=[
    S(0, 1.25, [center("موسم الميد تيرم", "tag", 230, 0.05, "fade", True), img("sprint-image", "left:290px;top:320px;width:500px;height:640px", 0, "slam"),
                center("الامتحانات قرّبت", "ar h1", 1020, 0.14, "up", True), price(650, 1250, 0.6, True)], BL),
    S(1.25, 3.5, [img("sprint-image", "left:40px;top:380px;width:500px;height:640px", 0, "fade", 0.1),
                  img("urban-cut-image", "left:540px;top:380px;width:500px;height:640px", 0.1, "whip"),
                  center("شنطتك لازم تشيل<br>كل حاجة!", "ar h2", 1110, 0.1)], texture=True),
    S(3.5, 5.35, [img("sprint-image", HERO, 0, "whip"), name("SPRINT", 1200, 0.05, True), price(650, 1370, 0.45, True)], BL),
    S(5.35, 7.55, [img("urban-cut-image", HERO, 0, "settle", 0.4), name("URBAN CUT", 1200, 0.05), price(627, 1370, 0.75)]),
    S(7.55, 9.7, [img("urban-cut-hover", HERO, 0, "fade", 0.15), right("جيب قدّام كبير", "ar h2", 1200, 0.05),
                  right("وجيبين جنب", "sub", 1345, 1.0)], push=(1.04, 1.12)),
    S(9.7, 11.1, [center("ذاكر وانت مرتاح", "ar h1", 760, 0.05, "up", True)], BL),
    endcard(11.1, "اطلب على واتساب", site=False)])

# ---- day 7 · 28/12 · style 1 fast · POCKET 359 · full blue, cuts on the beat ---------------------------------------
DAYS["day07-pocket-s1"] = dict(vo="VO_D07_POCKET.mp3", cover=2.0, wm=(0, 10.3), wipes=[], scenes=[
    S(0, 3.0, [img("pocket-image", "left:240px;top:300px;width:600px;height:820px", 0, "slam"), name("POCKET", 1180, 0.1, True, None, "whip"),
               price(359, 1360, 0.8, True)], BL),
    S(3.0, 5.7, [img("pocket-hover", HERO, 0, "whip"), right("شنطة كروس صغيرة", "ar h2", 1200, 0.05, "up", True),
                 right("لموبايلك ومحفظتك", "sub", 1345, 1.15, "up", True)], BL),
    S(5.7, 7.7, [img("pocket-image", HERO, 0, "whip"), right("جيب رئيسي بسوستة", "ar h2", 1200, 0.05, "up", True),
                 right("وجيب ورا", "sub", 1345, 1.2, "up", True)], BL, (1.04, 1.12)),
    S(7.7, 9.4, [img("pocket-hover", HERO, 0, "whip"), right("حزام مطبوع بيتظبط", "ar h2", 1200, 0.05, "up", True)], BL),
    S(9.4, 10.3, [giant("4", 520, 0.05, True), center("ألوان", "ar h1", 930, 0.3, "up", True)], BL),
    endcard(10.3, "اطلبها من")])

# ---- day 8 · 29/12 · style 2 (no owner footage yet) · MINIES' CROSS 285 · photo-full, push-through zooms -----------
DAYS["day08-minies-cross-s2"] = dict(vo="VO_D08_MINIES-CROSS.mp3", cover=2.5, wm=(0, 9.05), wipes=[], scenes=[
    S(0, 3.1, [img("minies-cross-image", "left:250px;top:240px;width:580px;height:900px", 0, "settle", 0.4),
               name("MINIES' CROSS", 1180, 0.1, False, 96), price(285, 1340, 0.7)], push=(1, 1.08)),
    S(3.1, 4.7, [img("minies-cross-hover", "left:180px;top:180px;width:720px;height:1000px", 0, "fade", 0.15),
                 right("صغيرة وخفيفة", "ar h2", 1230, 0.1)], push=(1.05, 1.18)),
    S(4.7, 6.85, [img("minies-cross-image", "left:180px;top:180px;width:720px;height:1000px", 0, "fade", 0.15),
                  right("جيب رئيسي", "ar h2", 1230, 0.05), right("وجيب قدّام بسوستة", "sub", 1375, 1.1)], push=(1.05, 1.18)),
    S(6.85, 8.05, [img("minies-cross-hover", "left:180px;top:180px;width:720px;height:1000px", 0, "fade", 0.15),
                   right("حزام بيتظبط", "ar h2", 1230, 0.05)], push=(1.08, 1.2)),
    S(8.05, 9.05, [img("minies-cross-image", "left:40px;top:330px;width:500px;height:760px", 0, "right"),
                   img("minies-cross-hover", "left:540px;top:330px;width:500px;height:760px", 0.12, "pop"), box("<bdi>3</bdi> ألوان", 1170, 0.05)]),
    endcard(9.05, "اطلبها على واتساب", site=False)])

# ---- day 9 · 30/12 · style 6 seasonal: New Year gifts · CROSS 228 · MINIES' 285 · DUAL CROSS 285 · split screen -----
DAYS["day09-newyear-gifts-s6"] = dict(vo="VO_D09_NEWYEAR-GIFTS.mp3", cover=1.5, wm=(0, 8.6), wipes=[], scenes=[
    S(0, 1.8, [center("رأس السنة <bdi>2027</bdi>", "tag", 230, 0.05, "fade", True),
               img("cross-image", "left:40px;top:430px;width:340px;height:380px", 0, "slam"),
               img("minies-cross-image", "left:380px;top:330px;width:320px;height:560px", 0.1, "slam"),
               img("dual-cross-image", "left:700px;top:430px;width:340px;height:380px", 0.2, "slam"),
               center("هدية لراس السنة؟", "ar h1", 960, 0.14, "up", True), box("من <bdi>228</bdi> جنيه", 1180, 0.7, True)], BL),
    S(1.8, 3.75, [img("cross-image", HERO, 0, "whip"), name("CROSS", 1180, 0.05), price(228, 1350, 0.4)]),
    S(3.75, 6.75, [panel(f"left:0;top:0;width:540px;height:1920px;background:{BL};opacity:1"),
                   img("minies-cross-image", "left:40px;top:420px;width:460px;height:720px", 0.05, "whip"),
                   img("dual-cross-image", "left:580px;top:560px;width:460px;height:420px", 0.5, "whip"),
                   txt("MINIES' CROSS", "name", f"left:0;width:540px;text-align:center;top:1190px;font-size:60px;{W}", 0.1, "up"),
                   txt("DUAL CROSS", "name", "left:540px;width:540px;text-align:center;top:1190px;font-size:60px", 1.3, "up"),
                   txt("<bdi>285</bdi> جنيه", "ar h2", f"left:0;width:540px;text-align:center;top:1320px;direction:rtl;{W}", 1.7, "slam", 0.3),
                   txt("<bdi>285</bdi> جنيه", "ar h2", "left:540px;width:540px;text-align:center;top:1320px;direction:rtl", 1.85, "slam", 0.3)],
      push=(1, 1.02)),
    S(6.75, 8.6, [center("هدية عملية", "ar h1", 700, 0.05, "up", True), center("وشكلها حلو", "ar h1", 900, 0.95, "up", True)], BL),
    endcard(8.6, "اطلبها من")])

# ---- day 10 · 31/12 · style 3 offer · FUSION 799 → free shipping · full blue ---------------------------------------
DAYS["day10-fusion-free-shipping-s3"] = dict(vo="VO_D10_FUSION-SHIP.mp3", cover=1.35, wm=(0, 9.3), wipes=[], scenes=[
    S(0, 1.5, [center("آخر يوم في السنة", "sub", 220, 0.05, "fade", True), img("fusion-image", "left:270px;top:330px;width:540px;height:860px", 0, "slam"),
               price(799, 1260, 0.6, True)], BL),
    S(1.5, 3.7, [name("FUSION", 430, 0.05, True, 140, "whip"), giant("799", 640, 0.5, True, 360), center("جنيه", "ar h1", 1010, 0.9, "up", True)], BL),
    S(3.7, 6.9, [center("طلبك فوق", "ar h1", 480, 0.4), giant("750", 660, 1.0, False, 360), box("الشحن علينا", 1110, 2.15, False, 120)]),
    S(6.9, 9.3, [img("fusion-hover", "left:40px;top:380px;width:500px;height:760px", 0, "whip"),
                 img("fusion-image", "left:540px;top:380px;width:500px;height:760px", 0.15, "whip"),
                 center("شنطة ظهر رياضية", "ar h2", 1180, 0.15, "up", True), box("<bdi>7</bdi> ألوان", 1360, 1.3, True)], BL),
    endcard(9.3, "اطلبها من")])

# ---- day 11 · 1/1 · style 5 kinetic · URBAN PRO 759 · white ground --------------------------------------------------
DAYS["day11-urban-pro-s5"] = dict(vo="VO_D11_URBAN-PRO.mp3", cover=2.05, wm=(0, 10.55), wipes=[], scenes=[
    S(0, 1.15, [center("سنة", "ar h1", 600, 0.12, "up", False, 240), center("جديدة", "ar h1", 900, 0.42, "up", False, 240)]),
    S(1.15, 2.3, [img("urban-pro-image", "left:290px;top:300px;width:500px;height:640px", 0.02, "pop"),
                  center("شنطة جديدة!", "ar h1", 1010, 0.05, "up", True), price(759, 1240, 0.35, True)], BL),
    S(2.3, 4.75, [img("urban-pro-image", HERO, 0, "settle", 0.4), name("URBAN PRO", 1200, 0.05), price(759, 1370, 0.66)]),
    S(4.75, 6.85, [center("جيب قدّام", "ar h1", 620, 0.05, "up", True, 170), center("كبير", "ar h1", 830, 0.3, "up", True, 170),
                   center("وجيبين جنب", "ar h1", 1080, 1.17, "up", True)], BL),
    S(6.85, 8.15, [img("urban-pro-hover", HERO, 0, "whip"), right("حمّالات مبطّنة", "ar h2", 1200, 0.05)]),
    S(8.15, 9.35, [giant("6", 520, 0.05, True), center("ألوان", "ar h1", 930, 0.4, "up", True)], BL),
    S(9.35, 10.55, [box("ابدأ السنة صح", 800, 0.05)]),
    endcard(10.55, "اطلب على واتساب", site=False)])

# ---- day 12 · 2/1 · style 1 fast · BEAUTY 520 · alternating -----------------------------------------------------------
DAYS["day12-beauty-s1"] = dict(vo="VO_D12_BEAUTY.mp3", cover=2.0, wm=(0, 9.05), wipes=[], scenes=[
    S(0, 2.65, [img("beauty-image", HERO, 0, "slam"), name("BEAUTY", 1200, 0.1, True, None, "whip"), price(520, 1370, 0.8, True)], BL),
    S(2.65, 5.15, [img("beauty-hover", HERO, 0, "whip"), right("جيب رئيسي واسع", "ar h2", 1200, 0.07),
                   right("وجيب قدّام بسوستة", "sub", 1345, 1.27)]),
    S(5.15, 8.05, [img("beauty-image", HERO, 0, "whip"), right("جيبين جنب", "ar h2", 1200, 0.05, "up", True),
                   right("وحمّالات مبطّنة بتتظبط", "sub", 1345, 1.0, "up", True)], BL, (1.04, 1.12)),
    S(8.05, 9.05, [giant("5", 520, 0.03), center("ألوان", "ar h1", 930, 0.35)]),
    endcard(9.05, "اختار لونك من")])

# ---- day 13 · 3/1 · style 2 · URBAN CUT 627 · white + blue, diagonal wipes ------------------------------------------
DAYS["day13-urban-cut-s2"] = dict(vo="VO_D13_URBAN-CUT.mp3", cover=1.0, wm=(0, 8.85), wipes=[(2.4, 0.5), (8.6, 0.5)], scenes=[
    S(0, 1.15, [img("urban-cut-image", "left:40px;top:360px;width:500px;height:640px", 0, "slam"),
                img("urban-cut-hover", "left:540px;top:360px;width:500px;height:640px", 0.1, "slam"),
                box("<bdi>5</bdi> ألوان", 1080, 0.15), price(627, 1300, 0.6)], texture=True),
    S(1.15, 2.65, [img("urban-cut-hover", HERO, 0, "fade", 0.15), center("اختار اللي يشبهك!", "ar h2", 1210, 0.05)], texture=True),
    S(2.65, 5.15, [img("urban-cut-image", HERO, 0, "settle", 0.4), name("URBAN CUT", 1200, 0.05), price(627, 1370, 0.65)]),
    S(5.15, 7.5, [img("urban-cut-hover", HERO, 0, "fade", 0.15), right("جيب قدّام كبير", "ar h2", 1200, 0.05),
                  {"t": "line", "style": "right:84px;top:1345px;width:520px", "in": 0.5, "move": "draw", "dur": 0.7},
                  right("بسوستة، وجيبين جنب", "sub", 1385, 1.5)], push=(1, 1.07)),
    S(7.5, 8.85, [img("urban-cut-image", HERO, 0, "fade", 0.15), right("حمّالات مبطّنة", "ar h2", 1200, 0.05)], push=(1.04, 1.13)),
    endcard(8.85, "اطلبها على واتساب", site=False)])

# ---- day 14 · 4/1 · style 6 seasonal: next term + 5% online · CURLY 599 · URBAN CLASSIC 740 · SPRINT 650 -------------
DAYS["day14-next-term-s6"] = dict(vo="VO_D14_NEXT-TERM.mp3", cover=1.3, wm=(0, 10.5), wipes=[], scenes=[
    S(0, 1.5, [img("curly-image", "left:30px;top:380px;width:340px;height:520px", 0, "slam"),
               img("urban-classic-hover", "left:370px;top:380px;width:340px;height:520px", 0.1, "slam"),
               img("sprint-image", "left:710px;top:380px;width:340px;height:520px", 0.2, "slam"),
               center("جاهز للترم الجاي؟", "ar h1", 980, 0.1, "up", True), box("من <bdi>599</bdi> جنيه", 1200, 0.7, True)], BL),
    S(1.5, 3.4, [img("curly-image", HERO, 0, "whip"), name("CURLY", 1200, 0.05), price(599, 1370, 0.4)], push=(1, 1.06)),
    S(3.4, 5.6, [img("urban-classic-hover", HERO, 0, "whip"), name("URBAN CLASSIC", 1200, 0.05, True, 100), price(740, 1370, 0.9, True)], BL, (1, 1.06)),
    S(5.6, 7.7, [img("sprint-image", HERO, 0, "whip"), name("SPRINT", 1200, 0.05), price(650, 1370, 0.7)], push=(1, 1.06)),
    S(7.7, 10.5, [center("ادفع أونلاين", "ar h1", 470, 0.05, "up", True), giant("5%", 660, 1.1, True, 400),
                  center("خصم <bdi>5%</bdi> لو دفعت أونلاين", "sub", 1120, 1.8, "up", True)], BL),
    endcard(10.5, "اطلب من")])


def main():
    out = HERE / "reels"
    out.mkdir(exist_ok=True)
    meta = {}
    for key, d in DAYS.items():
        ec = d["scenes"][-1]
        spec = {"end": ec["end"], "watermark": list(d["wm"]), "wipes": [{"at": a, "dur": b} for a, b in d["wipes"]], "scenes": d["scenes"]}
        (out / f"{key}.json").write_text(json.dumps(spec, ensure_ascii=False, indent=1), encoding="utf-8")
        meta[key] = {"vo": d["vo"], "endcard": ec["start"], "end": ec["end"], "cover": d["cover"]}
    (HERE / "days.json").write_text(json.dumps(meta, ensure_ascii=False, indent=1), encoding="utf-8")
    print(len(DAYS), "specs")


if __name__ == "__main__":
    main()
