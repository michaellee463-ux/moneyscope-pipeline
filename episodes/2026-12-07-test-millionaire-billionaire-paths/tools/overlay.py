"""2D layer for this episode: every on-screen word and number, drawn at full 1080x1920 over the 3D frames.

All strings come from spec.json (so pipeline/verify.py covers every number), all times from timeline.py
(spoken-word cues) and all tracked label positions from build/anchors.json (exported by scene3d.py).

Usage:
  python overlay.py <episode_dir> still 1,60,200     # test frames -> build/preview/NNNN.jpg
  python overlay.py <episode_dir> frames [a b]       # all frames -> build/frames/NNNN.png (then pipeline/finalize.py)
  python overlay.py <episode_dir> thumb              # thumbnail.jpg (1080x1920) from build/thumb3d.png
"""
import json
import math
import sys
from multiprocessing import Pool
from pathlib import Path

from fontTools.ttLib import TTFont
from PIL import Image, ImageDraw, ImageFilter, ImageFont

EP = Path(sys.argv[1]).resolve()
MODE = sys.argv[2]
sys.path.insert(0, str(EP / "tools"))
from timeline import FPS, Timeline, ease_out  # noqa: E402

TL = Timeline(EP)
P = TL.plan()
SC = TL.SCENES
SPEC = TL.spec
SCN = {s["id"]: s for s in SPEC["scenes"]}
NF = TL.nframes
B = EP / "build"
W, H = 1080, 1920
FONT_PATH = str(EP.parents[1] / "assets" / "fonts" / "ArchivoBlack-Regular.ttf")
FALLBACK = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
CMAP = set(TTFont(FONT_PATH).getBestCmap())
WHITE, GOLD, GREEN, RED, DIM = (255, 255, 255), (245, 183, 0), (43, 214, 123), (255, 77, 77), (159, 176, 208)
NAVY, PILL, GREEN2 = (10, 22, 48), (5, 11, 26), (23, 153, 90)
try:
    ANCH = json.loads((B / "anchors.json").read_text())
except FileNotFoundError:
    ANCH = {}

_fonts, _sprites = {}, {}


def font(size, fb=False):
    k = (size, fb)
    if k not in _fonts:
        _fonts[k] = ImageFont.truetype(FALLBACK if fb else FONT_PATH, size)
    return _fonts[k]


def runs(text):
    out = []
    for ch in text:
        fb = ord(ch) not in CMAP and ch != " "
        if out and out[-1][1] == fb:
            out[-1][0] += ch
        else:
            out.append([ch, fb])
    return out


def measure(text, size, tab=False):
    if tab:
        dw = max(font(size).getlength(d) for d in "0123456789")
        return sum(dw if ch.isdigit() else font(size).getlength(ch) for ch in text)
    return sum(font(size, fb).getlength(s) for s, fb in runs(text))


def sprite(text, size, fill, sw=None, tab=False, shadow=True):
    """-> (RGBA image, cx, cy): cx/cy = centre of the text (cap height) inside the image"""
    k = (text, size, fill, sw, tab, shadow)
    if k in _sprites:
        return _sprites[k]
    sw = max(2, round(size * 0.075)) if sw is None else sw
    pad = sw + 16
    tw = measure(text, size, tab)
    w, h = int(tw + 2 * pad + 2), int(size * 1.30 + 2 * pad)
    base = pad + int(size * 0.98)

    def draw(d, dx, dy, col, stroke):
        x = pad + dx
        if tab:
            dw = max(font(size).getlength(c) for c in "0123456789")
            for ch in text:
                adv = dw if ch.isdigit() else font(size).getlength(ch)
                off = (dw - font(size).getlength(ch)) / 2 if ch.isdigit() else 0
                d.text((x + off, base + dy), ch, font=font(size), fill=col, anchor="ls", stroke_width=sw, stroke_fill=stroke)
                x += adv
        else:
            for s, fb in runs(text):
                d.text((x, base + dy), s, font=font(size, fb), fill=col, anchor="ls", stroke_width=sw, stroke_fill=stroke)
                x += font(size, fb).getlength(s)
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    if shadow:
        sh = Image.new("L", (w, h), 0)
        draw(ImageDraw.Draw(sh), 0, max(3, size // 16), 150, 150)
        sh = sh.filter(ImageFilter.GaussianBlur(max(3, size // 14)))
        im.putalpha(sh)
    top = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    draw(ImageDraw.Draw(top), 0, 0, fill + (255,), PILL + (255,))
    im = Image.alpha_composite(im, top)
    res = (im, pad + tw / 2, base - size * 0.36)
    if len(_sprites) < 4000:
        _sprites[k] = res
    return res


def rrect(w, h, r, fill, outline=None, ow=0):
    k = ("rr", w, h, r, fill, outline, ow)
    if k not in _sprites:
        im = Image.new("RGBA", (w * 2, h * 2), (0, 0, 0, 0))
        ImageDraw.Draw(im).rounded_rectangle((0, 0, w * 2 - 1, h * 2 - 1), r * 2, fill=fill, outline=outline, width=ow * 2)
        _sprites[k] = im.resize((w, h), Image.LANCZOS)
    return _sprites[k]


def back_out(u):
    c1, c3 = 1.70158, 2.70158
    return 1 + c3 * (u - 1) ** 3 + c1 * (u - 1) ** 2


def wrap(text, size, maxw):
    lines, cur = [], ""
    for wd in text.split(" "):
        t = (cur + " " + wd).strip()
        if cur and measure(t, size) > maxw:
            lines.append(cur); cur = wd
        else:
            cur = t
    return lines + [cur]


class Ov:
    def __init__(self, f, base):
        self.f, self.t, self.im = f, (f - 1) / FPS, base

    def A(self, name):
        a = ANCH[name][min(self.f, NF) - 1]
        return a[0], a[1]

    def paste(self, spr, x, y, alpha=1.0):
        if alpha < 0.999:
            spr = spr.copy(); spr.putalpha(spr.getchannel("A").point(lambda v: int(v * alpha)))
        self.im.paste(spr, (int(round(x)), int(round(y))), spr)

    def T(self, text, x, y, size, fill, t0=None, t1=None, anchor="mm", tab=False, maxw=None, pop=True, scale=1.0, alpha=1.0, sw=None, bg=False):
        """text centred (mm) / left (lm) / right (rm) at x,y; pops in at t0, fades out before t1"""
        t = self.t
        if t0 is not None and t < t0:
            return
        if t1 is not None and t >= t1:
            return
        if maxw:
            mw = measure(text, size, tab)
            if mw > maxw:
                size = max(12, int(size * maxw / mw))
        s, a = scale, alpha
        if t0 is not None:
            u = (t - t0) / 0.24
            if u < 1:
                if pop:
                    s *= 0.55 + 0.45 * back_out(max(0.0, u))
                a *= min(1.0, u * 3 + 0.34)
        if t1 is not None and t > t1 - 0.14:
            a *= max(0.0, (t1 - t) / 0.14)
        if bg:
            self.pill(x, y, measure(text, size, tab) + 44, size + 26, PILL + (205,), a)
        im, cx, cy = sprite(text, size, fill, sw, tab)
        if abs(s - 1) > 0.004:
            im = im.resize((max(1, int(im.width * s)), max(1, int(im.height * s))), Image.BICUBIC)
            cx, cy = cx * s, cy * s
        tw = measure(text, size, tab) * s
        ox = {"mm": cx, "lm": cx - tw / 2, "rm": cx + tw / 2}[anchor]
        self.paste(im, x - ox, y - cy, a)

    def lines(self, text, x, y, size, fill, maxw, t0=None, t1=None, anchor="mm", lh=1.22):
        ls = wrap(text, size, maxw)
        for i, ln in enumerate(ls):
            self.T(ln, x, y + (i - (len(ls) - 1) / 2) * size * lh, size, fill, t0, t1, anchor)
        return len(ls)

    def line(self, pts, col, width=4, t0=None, alpha=0.9):
        if t0 is not None and self.t < t0:
            return
        xs, ys = [p[0] for p in pts], [p[1] for p in pts]
        x0, y0 = int(min(xs)) - 12, int(min(ys)) - 12
        w, h = int(max(xs) - x0) + 12, int(max(ys) - y0) + 12
        if w > 1400 or h > 2400 or w < 2 or h < 2:
            return
        im = Image.new("RGBA", (w * 2, h * 2), (0, 0, 0, 0))
        d = ImageDraw.Draw(im)
        q = [((x - x0) * 2, (y - y0) * 2) for x, y in pts]
        d.line(q, fill=PILL + (230,), width=(width + 4) * 2, joint="curve")
        d.line(q, fill=col + (255,), width=width * 2, joint="curve")
        r = (width + 4) * 2
        d.ellipse((q[-1][0] - r, q[-1][1] - r, q[-1][0] + r, q[-1][1] + r), fill=col + (255,), outline=PILL + (255,), width=4)
        self.paste(im.resize((w, h), Image.LANCZOS), x0, y0, alpha)

    def pill(self, cx, cy, w, h, fill, alpha=1.0, r=None, outline=None, ow=0):
        self.paste(rrect(int(w), int(h), int(r if r is not None else h // 2), fill, outline, ow), cx - w / 2, cy - h / 2, alpha)


def pulse(t, tp, amp=0.12, d=0.36):
    u = (t - tp) / d
    return 1 + amp * math.sin(math.pi * u) if 0 < u < 1 else 1.0


def fmt(n):
    return f"{int(round(n)):,}"


# ------------------------------------------------------------------ scenes


def sc_hook(o, s, t0, t1):
    t = o.t
    o.T(s["kicker"], 540, 150, 30, GOLD, maxw=1000)
    o.T(s["title"], 540, 248, 132, WHITE, maxw=1000, scale=pulse(t, 0.05, 0.05, 0.5))
    pl = pulse(t, TL.cue(0, "millionaires"), 0.14)
    pr = pulse(t, TL.cue(0, "billionaires"), 0.14)
    ax, ay = o.A("gold1"); bx, by = o.A("mega_top"); fx, fy = o.A("mega_front")
    o.line([(250, 497), (ax, ay)], GREEN, 3)
    o.line([(800, 497), (bx + 0.45 * (fx - bx), by + 0.45 * (fy - by))], GOLD, 3)
    o.T(s["left_num"], 270, 378, 86, GREEN, scale=pl)
    o.T(s["left_lab"], 270, 437, 27, WHITE, maxw=470)
    o.T(s["left_sub"], 270, 470, 24, DIM)
    o.T(s["right_num"], 800, 378, 86, GOLD, scale=pr)
    o.T(s["right_lab"], 800, 437, 27, WHITE)
    o.T(s["right_sub"], 800, 470, 24, DIM, maxw=500)       # stays clear of the block, which rises to y 490 by the end of the shot


def sc_accounts(o, s, t0, t1):
    t = o.t
    o.T(s["sub"], 540, 168, 34, GOLD, t0 + 0.02, maxw=1000, pop=False)
    u = (t - P["acc_t0"]) / (P["acc_t1"] - P["acc_t0"])
    n = 0 if u <= 0 else (s["count_to"] if u >= 1 else s["count_to"] * ease_out(u))
    done = u >= 1
    o.T(fmt(n), 540, 288, 156, GREEN if done else WHITE, tab=True, scale=pulse(t, P["acc_t1"], 0.10, 0.4))
    o.T(s["label"], 540, 398, 38, WHITE, TL.cue(1, "retirement") - 0.05, maxw=1000)
    o.T(s["unit"], 540, 1284, 26, GOLD, P["acc_t0"] + 0.5, TL.cue(1, "hold") - 0.04, pop=False, bg=True)
    o.T(s["note"], 540, 1284, 25, WHITE, TL.cue(1, "hold"), maxw=980, pop=False, bg=True)


def sc_stairs(o, s, t0, t1):
    t = o.t
    o.T(s["title"], 540, 168, 38, GOLD, t0 + 0.02, maxw=1000, pop=False)
    o.T(s["chip_age"], 540, 252, 76, WHITE, P["age_t"])
    o.T(s["chip_years"], 540, 338, 54, GREEN, P["years_t"])
    o.T(s["chip_rate"], 540, 416, 50, WHITE, P["rate_t"])
    o.T(s["chip_rate2"], 540, 470, 28, DIM, P["rate2_t"], pop=False)
    h = (P["climb_t1"] - P["climb_t0"]) / 25
    yr = max(0, min(25, int((t - P["climb_t0"]) / h + 1e-6)))
    hx, hy = o.A("hero")
    if yr >= 1:
        txt = f'{s["year_word"]} {yr}'
        o.pill(hx, hy - 52, measure(txt, 34) + 44, 58, PILL + (215,), outline=GREEN + (255,), ow=3)
        o.T(txt, hx, hy - 52, 34, WHITE, sw=0)
    gx, gy = o.A("gold1")
    o.T(s["goal"], gx - 56, gy - 122, 48, GOLD, P["climb_t1"] - 0.25)


def sc_survey(o, s, t0, t1):
    t = o.t
    o.T(s["title"], 540, 168, 38, GOLD, t0 + 0.15, maxw=1000, pop=False)
    o.T(s["note"], 540, 1284, 25, WHITE, t0 + 0.9, pop=False, bg=True)
    a, r = P["sv_79"], P["sv_reset"]
    if t < r:
        o.T(s["big1"], 540, 300, 190, GREEN, a)
        o.T(s["lab1"], 540, 420, 54, WHITE, a + 0.12)
    else:
        u = min(1.0, (t - r) / 0.25)
        o.T(s["big1"] + " " + s["lab1"], 540, 232, 36, GREEN, maxw=1000, alpha=min(1.0, 0.3 + u))
        b = P["sv_8in10"]
        o.T(s["big2"], 540, 338, 150, GOLD, b)
        o.T(s["lab2"], 540, 442, 38, WHITE, b + 0.9, maxw=1000)


def sc_careers(o, s, t0, t1):
    o.T(s["title"], 540, 268, 76, WHITE, t0 + 0.02, maxw=1000)
    for i, it in enumerate(s["items"]):
        x, y = o.A(f"car{i}")
        o.T(it, x, y, 60, [GREEN, GOLD, WHITE, GREEN, GOLD][i], P["car_t"][i], anchor="lm")


def sc_caution(o, s, t0, t1):
    t = o.t
    tb = P["ca_bofa"]
    if t < tb:                                      # the weakness of the survey, said plainly
        u = (t - P["ca_stamp"]) / 0.20
        if u > 0:
            sc_ = 1.0 if u >= 1 else 2.2 - 1.2 * u
            w = measure(s["stamp"], 118) + 90
            o.pill(540, 262, w * sc_, 170 * sc_, RED[:3] + (0,), min(1.0, u * 2), r=22, outline=RED + (255,), ow=9)
            o.T(s["stamp"], 540, 262, 118, RED, scale=sc_, alpha=min(1.0, u * 2))
        o.T(s["c1"], 540, 392, 46, WHITE, P["ca_c1"], maxw=1000)
        o.T(s["c2"], 540, 453, 28, WHITE, P["ca_c2"], maxw=960, pop=False, bg=True)
    else:                                           # what a second study found
        o.T(s["stamp"], 540, 166, 40, RED, maxw=1000)
        o.T(s["title2"], 540, 234, 52, WHITE, tb, maxw=1000)
        o.T(s["sub2"], 540, 288, 28, GOLD, tb + 0.15, maxw=1000, pop=False)
        o.T(s["big"], 540, 376, 100, GREEN, P["ca_1in4"], maxw=1000, scale=pulse(t, P["ca_hop"], 0.08, 0.4))
        rows = [("g1", "l1", "d1", GREEN), ("g2", "l2", "d2", GOLD), ("g3", "l3", "d3", RED)]
        for i, (g, l, d, col) in enumerate(rows):
            ta = P["ca_groups"] + 0.25 + 0.3 * i
            y = 1090 + 78 * i
            o.T(s[g], 128, y, 58, col, ta, anchor="mm")
            o.T(s[l], 222, y - 16, 36, WHITE, ta, anchor="lm", pop=False)
            o.T(s[d], 222, y + 21, 24, DIM, ta, anchor="lm", pop=False, maxw=820)


def sc_question(o, s, t0, t1):
    ws = [t0 + 0.05, TL.cue(6, "billionaires"), TL.cue(6, "get")]
    o.T(s["lines"][0], 540, 205, 84, WHITE, ws[0], t1)
    o.T(s["lines"][1], 540, 312, 122, GOLD, ws[1], t1, maxw=1010)
    o.T(s["lines"][2], 540, 420, 84, WHITE, ws[2], t1)
    gx, gy = o.A("gold1")
    o.T(s["goal"], gx, gy - 30, 44, GOLD, None, t1)


def sc_scale(o, s, t0, t1):
    t = o.t
    tn = P["ubs_num"]
    if t < tn - 0.05:
        o.pill(540, 312, 820, 336, PILL + (175,), min(1.0, (t - t0) / 0.2, (tn - 0.05 - t) / 0.14), r=30)   # cubes fall behind this text
        o.T(s["eq1"], 540, 200, 92, GOLD, t0 + 0.05, tn - 0.05)
        o.T(s["eq2"], 540, 290, 50, WHITE, TL.cue(7, "is") - 0.05, tn - 0.05)
        u = (t - P["mega_t0"]) / (P["mega_t1"] - P["mega_t0"])
        if u > 0:
            n = min(s["count_to"], max(1, s["count_to"] * u))
            o.T(fmt(n), 540, 378, 78, GREEN if u >= 1 else WHITE, None, tn - 0.05, tab=True, scale=pulse(t, P["mega_t1"], 0.12, 0.4))
            o.T(s["unit"], 540, 438, 27, DIM, None, tn - 0.05)
    else:
        u = min(1.0, (t - tn) / 0.75)
        num = int(s["num"].replace(",", ""))
        o.T(fmt(num * ease_out(u)) if u < 1 else s["num"], 540, 250, 164, GOLD, tn, tab=True)
        o.T(s["num_lab"], 540, 358, 44, WHITE, tn + 0.15, maxw=1000)
        o.T(s["num_sub"], 540, 408, 27, WHITE, tn + 0.3, pop=False, bg=True)


def sc_ubs(o, s, t0, t1):
    t = o.t
    o.T(s["title"], 540, 168, 38, GOLD, t0 + 0.02, maxw=1000, pop=False)
    for side, a, b, col, word in (("left", P["ubs_l0"], P["ubs_l1"], GREEN, "colL_top"), ("right", P["ubs_r0"], P["ubs_r1"], GOLD, "colR_top")):
        if t < a:
            continue
        x, y = o.A(word)
        x = max(215, min(865, x))
        y -= 0 if side == "left" else 44          # the short column shows its top face: keep the label clear of it
        u = min(1.0, (t - a) / (b - a))
        num = int(s[side + "_num"].replace(",", ""))
        o.T(fmt(num * ease_out(u)) if u < 1 else s[side + "_num"], x, y - 138, 92, col, tab=True, scale=pulse(t, b, 0.10, 0.35))
        o.T(s[side + "_lab"], x, y - 68, 36, WHITE, a + 0.1, pop=False, maxw=420)
        o.T(s[side + "_sub"], x, y - 28, 28, col, a + 0.25, pop=False)
    o.T(s["note"], 540, 1286, 24, WHITE, P["ubs_note"], pop=False, maxw=1000, bg=True)


def sc_stakes(o, s, t0, t1):
    t = o.t
    o.T(s["title"], 540, 168, 38, GOLD, t0 + 0.02, maxw=1000, pop=False)
    o.T(s["big"], 620, 268, 112, GREEN, P["stk_73"], maxw=820, scale=pulse(t, P["stk_lab"], 0.08, 0.4))
    o.T(s["big_lab"], 620, 356, 44, WHITE, P["stk_73"] + 0.15, maxw=820, scale=pulse(t, P["stk_lab"], 0.10, 0.4))
    cols = [GREEN, GREEN2, GOLD, WHITE]
    lcol = [GREEN, GREEN, GOLD, WHITE]
    tb = P["stk_seg"][1] + 0.42                      # both company-stake blocks have landed
    if t >= tb:
        x0, y0 = o.A("seg1_lt"); x1, y1 = o.A("seg0_lb")
        xb = max(26, min(x0, x1) - 34)
        im = Image.new("RGBA", (40 * 2, int(y1 - y0 + 12) * 2), (0, 0, 0, 0))
        d = ImageDraw.Draw(im)
        hh = int(y1 - y0) * 2
        d.line([(60, 10), (14, 10), (14, 10 + hh), (60, 10 + hh)], fill=GREEN + (255,), width=10, joint="curve")
        o.paste(im.resize((40, int(y1 - y0 + 12)), Image.LANCZOS), xb - 7, y0 - 5, min(1.0, (t - tb) / 0.2))
    for i in range(4):
        ta = P["stk_seg"][i] + 0.40
        x, y = o.A(f"seg{i}_r")
        x += 30
        o.T(s[f"seg{i + 1}"], x, y - 20, 54, lcol[i], ta, anchor="lm")
        o.T(s[f"seg{i + 1}_lab"], x, y + 24, 27, WHITE, ta + 0.08, anchor="lm", pop=False, maxw=1045 - x)


def sc_paths(o, s, t0, t1):
    t = o.t
    out = max(0.0, min(1.0, (t1 - t) / 0.14))       # fade-out factor for the pills (T() fades the text the same way)
    o.T(s["left_title"], 56, 180, 44, GREEN, P["pa_left"], t1, anchor="lm", maxw=478)
    for i, ln in enumerate(wrap(s["left_body"], 33, 390)):
        o.T(ln, 56, 233 + 40 * i, 33, WHITE, P["pa_left2"], t1, anchor="lm", pop=False)
    o.T(s["right_title"], 1024, 180, 44, GOLD, P["pa_right"], t1, anchor="rm", maxw=478)
    for i, ln in enumerate(wrap(s["right_body"], 33, 440)):
        o.T(ln, 1024, 233 + 40 * i, 33, WHITE, P["pa_right2"], t1, anchor="rm", pop=False)
    te = P["pa_ex"] + 0.25
    if t >= te:
        o.pill(540, 366, 1000, 112, PILL + (160,), min(1.0, (t - te) / 0.2) * out, r=20)
    o.T(s["ex_title"], 540, 340, 23, DIM, te, t1, pop=False, maxw=960)
    o.T(s["ex_body"], 540, 386, 34, WHITE, te + 0.1, t1, pop=False, maxw=960)
    tb = P["pa_banner"]
    if t >= tb:
        u = min(1.0, (t - tb) / 0.2) * out
        w = measure(s["banner"], 56) + 80
        o.pill(540, 484, w, 96, RED + (240,), u, r=22)
        o.T(s["banner"], 540, 484, 56, WHITE, tb, t1, sw=0)


def sc_end(o, s, t0, t1):
    t = o.t
    o.T(s["q"][0], 540, 204, 108, WHITE, P["end_q"], maxw=1000)
    o.T(s["q"][1], 540, 318, 108, GOLD, TL.cue(11, "are") - 0.02, maxw=1000)
    tf = P["end_follow"]
    if t >= tf:
        u = min(1.0, (t - tf) / 0.2)
        w = measure(s["follow"], 50) + 90
        o.pill(540, 432, w, 92, GREEN + (240,), u)
        o.T(s["follow"], 540, 432, 50, NAVY, tf, sw=0, pop=False)
    o.T(s["sub"], 540, 512, 28, WHITE, tf + 0.5, pop=False, bg=True)


SCENE_FN = {"hook": sc_hook, "accounts": sc_accounts, "stairs": sc_stairs, "survey": sc_survey, "careers": sc_careers,
            "caution": sc_caution, "question": sc_question, "scale": sc_scale, "ubs": sc_ubs, "stakes": sc_stakes,
            "paths": sc_paths, "end": sc_end}
NO_PREFIX = ("scale", "paths", "end", "question")

# ------------------------------------------------------------------ fixed layers


def gradients(y_bot=1150):
    g = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    px = g.load()
    for y in range(H):
        a = 0.0
        if y < 600:
            a = 0.62 * (1 - y / 600) ** 1.4
        if y > y_bot:
            a = max(a, 0.90 * min(1.0, (y - y_bot) / 420) ** 1.2)
        if a > 0:
            for x in range(W):
                px[x, y] = PILL + (int(255 * a),)
    return g


GRAD = None
CHUNKS = [c + (i,) for i in range(len(TL.S)) for c in TL.chunks(i)]


def caption(o):
    t = o.t
    cur = [c for c in CHUNKS if c[1] <= t < c[2]]
    if not cur:
        return
    text, c0, c1, _ = cur[-1]
    size = 56
    while measure(text, size) > 900 and size > 30:
        size -= 2
    words = text.split(" ")
    sp = measure(" ", size)
    widths = [measure(w_, size) for w_ in words]
    tw = sum(widths) + sp * (len(words) - 1)
    u = 1.0 if c0 <= 0 else min(1.0, (t - c0) / 0.10)
    cy = 1396 + (1 - u) * 10
    o.pill(540, cy, tw + 76, 104, PILL + (224,), 0.4 + 0.6 * u, r=30)
    x = 540 - tw / 2
    for w_, ww in zip(words, widths):
        core = w_.strip(",.;:?!")
        em = any(ch.isdigit() for ch in core) or (len(core) > 1 and core.isupper())
        o.T(w_, x, cy, size, GOLD if em else WHITE, anchor="lm", alpha=0.4 + 0.6 * u, sw=0)
        x += ww + sp


def chrome(o, sid, s):
    o.pill(540, 5, W, 10, (255, 255, 255, 36), r=0)
    wbar = max(10, int(W * min(1.0, o.f / NF)))
    o.pill(wbar / 2, 5, wbar, 10, GREEN + (255,), r=0)
    bw = measure("MONEYSCOPE", 30)
    o.pill(540 - bw / 2 - 20, 76, 16, 16, GREEN + (255,))
    o.T("MONEYSCOPE", 540 + 8, 76, 30, WHITE, sw=2)
    tag = s.get("tag", "")
    if sid == "caution" and o.t < P["ca_bofa"]:      # still talking about the survey: keep its source on screen
        tag = SCN["careers"]["tag"]
    if tag:
        if sid not in NO_PREFIX:
            tag = "Source: " + tag
        ls = wrap(tag, 24, 960)
        for i, ln in enumerate(ls[:3]):
            o.T(ln, 540, 1502 + 33 * i, 24, DIM, sw=2)


def scene_at(t):
    for sid, (a, b) in SC.items():
        if a <= t < b:
            return sid, a, b
    sid = list(SC)[-1]
    return (sid,) + SC[sid]


def load3d(f):
    p = B / "frames3d" / f"{f:04d}.png"
    if p.exists():
        # 3x3 median removes the 8-bit dither speckle of the 4-sample render before the upscale (cleaner flats, smaller file)
        return Image.open(p).convert("RGB").filter(ImageFilter.MedianFilter(3)).resize((W, H), Image.LANCZOS)
    p = B / "preview3d" / f"{f:04d}.png"                      # layout tests only
    if MODE == "still" and p.exists():
        return Image.open(p).convert("RGB").resize((W, H), Image.LANCZOS)
    return Image.new("RGB", (W, H), NAVY)


def compose(f):
    global GRAD
    if GRAD is None:
        GRAD = gradients()
    base = load3d(f)
    base.paste(GRAD, (0, 0), GRAD)
    o = Ov(f, base)
    sid, a, b = scene_at(o.t)
    SCENE_FN[sid](o, SCN[sid], a, b)
    caption(o)
    chrome(o, sid, SCN[sid])
    return base


def work(f):
    compose(f).save(B / "frames" / f"{f:04d}.png", compress_level=1)
    return f


def thumb():
    s = SPEC["thumbnail"]
    p = B / "thumb3d.png"
    base = Image.open(p).convert("RGB").resize((W, H), Image.LANCZOS)
    g = gradients(1500)
    base.paste(g, (0, 0), g)
    o = Ov(1, base); o.t = 99.0
    a = json.loads((B / "thumb_anchors.json").read_text())
    o.T(s["kicker"], 540, 150, 40, GOLD, maxw=1000)
    o.T(s["title"], 540, 300, 168, WHITE, maxw=1030)
    o.line([(260, 640), tuple(a["gold1"])], GREEN, 4)
    o.line([(800, 640), tuple(a["mega_top"])], GOLD, 4)
    o.T(s["left_num"], 270, 480, 112, GREEN)
    o.T(s["left_lab"], 270, 566, 31, WHITE, maxw=470)
    o.T(s["right_num"], 800, 480, 112, GOLD)
    o.T(s["right_lab"], 800, 566, 31, WHITE)
    o.T(s["footer"], 540, 1560, 30, DIM, maxw=1000)
    bw = measure("MONEYSCOPE", 34)
    o.pill(540 - bw / 2 - 22, 72, 18, 18, GREEN + (255,))
    o.T("MONEYSCOPE", 540 + 8, 72, 34, WHITE, sw=2)
    base.save(EP / "thumbnail.jpg", quality=93)
    print("thumbnail.jpg", base.size)


if __name__ == "__main__":
    if MODE == "still":
        out = B / "preview"; out.mkdir(exist_ok=True)
        for f in [int(x) for x in sys.argv[3].split(",")]:
            compose(f).save(out / f"{f:04d}.jpg", quality=90)
        print("stills written")
    elif MODE == "frames":
        (B / "frames").mkdir(exist_ok=True)
        a, b = (int(sys.argv[3]), int(sys.argv[4])) if len(sys.argv) > 4 else (1, NF)
        missing = [f for f in range(a, b + 1) if not (B / "frames3d" / f"{f:04d}.png").exists()]
        if missing:
            raise SystemExit(f"3D frames missing: {len(missing)} (first {missing[:5]})")
        with Pool(4) as pool:
            for i, f in enumerate(pool.imap_unordered(work, range(a, b + 1), chunksize=8)):
                if (i + 1) % 300 == 0:
                    print("composited", i + 1, flush=True)
        print("frames written", b - a + 1)
    elif MODE == "thumb":
        thumb()
