"""Thumbnail from spec.json["thumbnail"].

Shorts (the default) get a VERTICAL 1080x1920 (9:16) cover. That is the shape YouTube asks for on Shorts
and the shape of a TikTok cover; a 16:9 picture on a Short gets cropped or ignored. Long-form
(spec "format": "long") keeps the 1280x720 (16:9) thumbnail.
On the vertical cover everything that matters stays between y 240 and 1680: some grids crop a cover to
3:4, and feeds put the title and buttons over the bottom.

A long-form spec with "lines" gets the landscape poster (3D still + left-aligned headline, see landscape_poster).

Three layouts, chosen by what the spec gives:

  poster: a big headline over a picture (3D episodes)
    {"image": "build/thumb_plate.png",     # optional still, drawn by render3d.py --thumb from plates.THUMB
     "kicker": "FEDERAL RESERVE DATA",     # small gold badge
     "lines": [["HOW DO", "white"], ["MILLIONAIRES", "gold"], ["MAKE THEIR", "white"], ["MONEY?", "green", 230]],
     "text_bottom": 930}                   # optional: the headline block ends above this y (where the picture's subject starts)
    each line is [text, color, optional largest font size]

  two numbers
    {"kicker": "THE REAL COST OF BLACK FRIDAY",
     "left":  {"value": "$1,000", "label": "YOU BUY",  "color": "green", "bar": 1000},
     "right": {"value": "$1,441", "label": "YOU PAY",  "color": "red",   "bar": 1441},
     "footer": "22.36% APR · $35/month"}

  bar chart
    {"kicker": "...", "headline": "ONLY 10%: BUSINESS", "bars": [[label, value, value_text, color], ...], "footer": "..."}

Usage: python thumbnail.py <episode_dir> [--out file.jpg]  ->  <episode_dir>/thumbnail.jpg
"""
import json
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
FONT = str(ROOT / "assets" / "fonts" / "ArchivoBlack-Regular.ttf")
C = {"bg": "#0A1630", "bg2": "#10214A", "grid": "#16295A", "green": "#2BD67B",
     "gold": "#F5B700", "red": "#FF4D4D", "white": "#FFFFFF", "dim": "#9FB0D0", "navy": "#0A1630"}
VW, VH = 1080, 1920          # Shorts cover
SAFE_TOP, SAFE_BOTTOM = 240, 1680


def fit(draw, text, max_w, start):
    s = start
    while s > 10:
        f = ImageFont.truetype(FONT, s)
        if draw.textlength(text, font=f) <= max_w:
            return f
        s -= 2
    return ImageFont.truetype(FONT, s)


def shade(hexc, k):
    h = hexc.lstrip("#")
    return tuple(max(0, min(255, int(int(h[i:i + 2], 16) * k))) for i in (0, 2, 4))


# ------------------------------------------------------------------ vertical cover (Shorts)
def v_text(d, text, y, font, fill, stroke=8, cx=VW / 2):
    """Draw `text` centred on cx with its visible top at y. Returns the y of its visible bottom."""
    x0, top, x1, bot = d.textbbox((0, 0), text, font=font)
    d.text((cx - (x0 + x1) / 2, y - top), text, font=font, fill=fill, stroke_width=stroke, stroke_fill=C["navy"])
    return y + (bot - top)


def v_grid(im, d):
    for x in range(0, VW, 72):
        d.line([(x, 0), (x, VH)], fill=C["grid"], width=2)
    for y in range(0, VH, 72):
        d.line([(0, y), (VW, y)], fill=C["grid"], width=2)
    d.polygon([(0, 1240), (VW, 760), (VW, VH), (0, VH)], fill=C["bg2"])


def v_kicker(d, text, y=SAFE_TOP + 14):
    kf = fit(d, text, 900, 46)
    x0, top, x1, bot = d.textbbox((0, 0), text, font=kf)
    w, h = x1 - x0, 76
    left = (VW - w) / 2 - 24
    d.rectangle([left, y, left + w + 48, y + h], fill=C["gold"])
    d.text((left + 24 - x0, y + (h - (bot - top)) / 2 - top), text, font=kf, fill=C["navy"])
    return y + h


def v_brand(d, y=1648):
    v_text(d, "MONEYSCOPE", y, ImageFont.truetype(FONT, 38), C["gold"], stroke=5)


def v_poster(ep, im, d, t):
    img = ep / t["image"] if t.get("image") else None
    if img and img.exists():
        bg = Image.open(img).convert("RGB")
        k = max(VW / bg.width, VH / bg.height)  # cover the frame, centred
        bg = bg.resize((round(bg.width * k), round(bg.height * k)), Image.LANCZOS)
        im.paste(bg, ((VW - bg.width) // 2, (VH - bg.height) // 2))
        # darken the top a little so the headline reads on any picture
        ramp = Image.new("L", (1, VH))
        ramp.putdata([int(120 * max(0.0, 1 - y / 1000)) for y in range(VH)])
        im.paste(Image.new("RGB", (VW, VH), C["navy"]), mask=ramp.resize((VW, VH)))
    else:
        if t.get("image"):
            print(f"note: {t['image']} not found, using the plain background (run render3d.py --thumb first)")
        v_grid(im, d)
    y = SAFE_TOP + 14
    if t.get("kicker"):
        y = v_kicker(d, t["kicker"], y) + 30
    room = t.get("text_bottom", 930) - y
    sizes = []
    for ln in t["lines"]:
        cap = ln[2] if len(ln) > 2 else 250
        sizes.append(fit(d, ln[0], 960, cap).size)
    gap = 0.2

    def block(scale):
        fonts = [ImageFont.truetype(FONT, max(12, int(s * scale))) for s in sizes]
        hs = [d.textbbox((0, 0), ln[0], font=f)[3] - d.textbbox((0, 0), ln[0], font=f)[1] for ln, f in zip(t["lines"], fonts)]
        gaps = [int(f.size * gap) for f in fonts[1:]]
        return fonts, hs, gaps, sum(hs) + sum(gaps)

    scale = 1.0
    fonts, hs, gaps, total = block(scale)
    while total > room and scale > 0.3:
        scale -= 0.02
        fonts, hs, gaps, total = block(scale)
    y += max(0, (room - total) // 2)
    for i, (ln, f) in enumerate(zip(t["lines"], fonts)):
        y = v_text(d, ln[0], y, f, C[ln[1] if len(ln) > 1 else "white"], stroke=max(6, f.size // 16))
        if i < len(gaps):
            y += gaps[i]
    if t.get("footer"):
        v_text(d, t["footer"], 1560, fit(d, t["footer"], 960, 34), C["dim"], stroke=4)
    v_brand(d)


def v_two(im, d, t):
    v_grid(im, d)
    y = v_kicker(d, t["kicker"]) if t.get("kicker") else SAFE_TOP
    maxb = max(t["left"]["bar"], t["right"]["bar"])
    tops = (y + 56, 990)
    for side, top in ((t["left"], tops[0]), (t["right"], tops[1])):
        col = C[side["color"]]
        bot = v_text(d, side["value"], top, fit(d, side["value"], 940, 230), col)
        bot = v_text(d, side["label"], bot + 34, fit(d, side["label"], 900, 58), C["white"], stroke=5)
        w = max(40, int(900 * side["bar"] / maxb))
        d.rectangle([90, bot + 34, 90 + w, bot + 34 + 78], fill=col)
        d.polygon([(90, bot + 34), (90 + w, bot + 34), (90 + w + 18, bot + 20), (108, bot + 20)], fill=shade(col, 1.3))
    d.polygon([(490, 880), (590, 880), (540, 950)], fill=C["white"])  # arrow from the first number down to the second
    if t.get("footer"):
        v_text(d, t["footer"], 1540, fit(d, t["footer"], 960, 36), C["dim"], stroke=4)
    v_brand(d)


def v_bars(im, d, t):
    v_grid(im, d)
    y = (v_kicker(d, t["kicker"]) if t.get("kicker") else SAFE_TOP) + 44
    words = t["headline"].split()
    lines = [" ".join(words[:2]), " ".join(words[2:])] if len(words) > 2 else [t["headline"]]
    for j, ln in enumerate(lines):
        y = v_text(d, ln, y, fit(d, ln, 960, 150), C["white"] if j == 0 else C["gold"]) + 30
    rows = t["bars"]
    left, right, base, top = 100, 980, 1440, max(y + 150, 800)
    slot = (right - left) / len(rows)
    bw, dx, dy = slot * 0.64, 22, 16
    maxv = max(r[1] for r in rows)
    later = []
    for i, (lab, v, vt, c) in enumerate(rows):
        c = c or "gold"
        x = left + i * slot + (slot - bw) / 2
        h = (base - top) * v / maxv
        yy = base - h
        d.polygon([(x, yy), (x + bw, yy), (x + bw + dx, yy - dy), (x + dx, yy - dy)], fill=shade(C[c], 1.35))
        d.polygon([(x + bw, base), (x + bw + dx, base - dy), (x + bw + dx, yy - dy), (x + bw, yy)], fill=shade(C[c], 0.6))
        d.rectangle([x, yy, x + bw, base], fill=C[c])
        v_text(d, lab, base + 20, fit(d, lab, slot - 10, 38), C["white"], stroke=4, cx=x + bw / 2)
        if vt:
            later.append((x, yy, bw, vt, c))
    for x, yy, bw, vt, c in later:
        vf = fit(d, vt, slot - 8, 76)  # no wider than its own slot, so it never runs into the next bar
        hh = d.textbbox((0, 0), vt, font=vf)
        v_text(d, vt, yy - dy - 22 - (hh[3] - hh[1]), vf, C[c], stroke=6, cx=x + bw / 2 + dx / 2)
    if t.get("footer"):
        v_text(d, t["footer"], 1540, fit(d, t["footer"], 960, 34), C["dim"], stroke=4)
    v_brand(d)


def vertical(ep, t, out):
    im = Image.new("RGB", (VW, VH), C["bg"])
    d = ImageDraw.Draw(im)
    if "lines" in t:
        v_poster(ep, im, d, t)
        kind = "poster"
    elif "bars" in t:
        v_bars(im, d, t)
        kind = "bars"
    else:
        v_two(im, d, t)
        kind = "two numbers"
    im.save(out, quality=92)
    print(f"{out.name} written (vertical 1080x1920, {kind})")


# ------------------------------------------------------------------ 16:9 thumbnail (long-form)
def draw_bars(im, d, t):
    W, H = im.size
    rows = t["bars"]
    left, right, base, top = 520, 1190, 610, 230
    slot = (right - left) / len(rows)
    bw, dx, dy = slot * 0.62, 20, 14
    maxv = max(r[1] for r in rows)
    later = []
    for i, (lab, v, vt, c) in enumerate(rows):
        c = c or "gold"
        x = left + i * slot + (slot - bw) / 2
        h = (base - top) * v / maxv
        y = base - h
        d.polygon([(x, y), (x + bw, y), (x + bw + dx, y - dy), (x + dx, y - dy)], fill=shade(C[c], 1.35))
        d.polygon([(x + bw, base), (x + bw + dx, base - dy), (x + bw + dx, y - dy), (x + bw, y)], fill=shade(C[c], 0.6))
        d.rectangle([x, y, x + bw, base], fill=C[c])
        lf = fit(d, lab, slot, 34)
        lw = d.textlength(lab, font=lf)
        d.text((x + bw / 2 - lw / 2, base + 12), lab, font=lf, fill=C["white"])
        if vt:
            later.append((x, y, bw, vt, c))
    for x, y, bw, vt, c in later:
        vf = ImageFont.truetype(FONT, 56)
        vw = d.textlength(vt, font=vf)
        d.text((min(W - 30 - vw, max(x - 30, x + bw / 2 - vw / 2)), y - 86), vt, font=vf, fill=C[c], stroke_width=5, stroke_fill=C["navy"])
    words = t["headline"].split()
    lines = [" ".join(words[:2]), " ".join(words[2:])] if len(words) > 2 else [t["headline"]]
    for j, ln in enumerate(lines):
        f = fit(d, ln, 440, 110)
        d.text((60, 170 + j * 125), ln, font=f, fill=C["white"] if j == 0 else C["gold"], stroke_width=6, stroke_fill=C["navy"])
    ff = ImageFont.truetype(FONT, 30)
    d.text((60, 672), t.get("footer", ""), font=ff, fill=C["dim"])
    bf = ImageFont.truetype(FONT, 30)
    bw_ = d.textlength("MONEYSCOPE", font=bf)
    d.text((W - 60 - bw_, 672), "MONEYSCOPE", font=bf, fill=C["gold"])


def landscape_poster(ep, t, out):
    """Long-form poster (1280x720): a 3D still from render3d.py --thumb with a big left-aligned headline.
    {"image": "build/thumb_plate.png", "kicker": "...", "lines": [[text, color, optional largest size], ...],
     "text_w": 800 (width of the headline block), "footer": "..."}"""
    W, H = 1280, 720
    im = Image.new("RGB", (W, H), C["bg"])
    d = ImageDraw.Draw(im)
    img = ep / t["image"] if t.get("image") else None
    if img and img.exists():
        bg = Image.open(img).convert("RGB")
        k = max(W / bg.width, H / bg.height)
        bg = bg.resize((round(bg.width * k), round(bg.height * k)), Image.LANCZOS)
        im.paste(bg, ((W - bg.width) // 2, (H - bg.height) // 2))
        # darken the headline side so the words read on any picture
        tw = t.get("text_w", 800)
        ramp = Image.new("L", (W, 1))
        ramp.putdata([int(170 * max(0.0, min(1.0, (tw + 140 - x) / 240))) for x in range(W)])
        im.paste(Image.new("RGB", (W, H), C["navy"]), mask=ramp.resize((W, H)))
    else:
        if t.get("image"):
            print(f"note: {t['image']} not found, using the plain background (run render3d.py --thumb first)")
        for x in range(0, W, 64):
            d.line([(x, 0), (x, H)], fill=C["grid"], width=2)
        for y in range(0, H, 64):
            d.line([(0, y), (W, y)], fill=C["grid"], width=2)
    x0, y = 54, 42
    tw = t.get("text_w", 800)
    if t.get("kicker"):
        kf = fit(d, t["kicker"], tw - 48, 40)
        a, top, b, bot = d.textbbox((0, 0), t["kicker"], font=kf)
        d.rectangle([x0, y, x0 + (b - a) + 44, y + 64], fill=C["gold"])
        d.text((x0 + 22 - a, y + (64 - (bot - top)) / 2 - top), t["kicker"], font=kf, fill=C["navy"])
        y += 64 + 26
    room = (H - 84) - y
    sizes = [fit(d, ln[0], tw, ln[2] if len(ln) > 2 else 190).size for ln in t["lines"]]

    def block(scale):
        fonts = [ImageFont.truetype(FONT, max(12, int(sz * scale))) for sz in sizes]
        hs = [d.textbbox((0, 0), ln[0], font=f)[3] - d.textbbox((0, 0), ln[0], font=f)[1] for ln, f in zip(t["lines"], fonts)]
        gaps = [int(f.size * 0.2) for f in fonts[1:]]
        return fonts, hs, gaps, sum(hs) + sum(gaps)

    scale = 1.0
    fonts, hs, gaps, total = block(scale)
    while total > room and scale > 0.3:
        scale -= 0.02
        fonts, hs, gaps, total = block(scale)
    y += max(0, (room - total) // 2)
    for i, (ln, f) in enumerate(zip(t["lines"], fonts)):
        a, top, b, bot = d.textbbox((0, 0), ln[0], font=f)
        d.text((x0 - a, y - top), ln[0], font=f, fill=C[ln[1] if len(ln) > 1 else "white"],
               stroke_width=max(5, f.size // 16), stroke_fill=C["navy"])
        y += bot - top
        if i < len(gaps):
            y += gaps[i]
    ff = ImageFont.truetype(FONT, 28)
    if t.get("footer"):
        d.text((x0, H - 60), t["footer"], font=fit(d, t["footer"], tw, 28), fill=C["dim"], stroke_width=3, stroke_fill=C["navy"])
    bw = d.textlength("MONEYSCOPE", font=ff)
    d.text((W - 50 - bw, H - 60), "MONEYSCOPE", font=ff, fill=C["gold"], stroke_width=3, stroke_fill=C["navy"])
    im.save(out, quality=93)
    print(f"{out.name} written (16:9, poster)")


def landscape(t, out):
    W, H = 1280, 720
    im = Image.new("RGB", (W, H), C["bg"])
    d = ImageDraw.Draw(im)
    for x in range(0, W, 64):
        d.line([(x, 0), (x, H)], fill=C["grid"], width=2)
    for y in range(0, H, 64):
        d.line([(0, y), (W, y)], fill=C["grid"], width=2)
    d.polygon([(0, 470), (W, 170), (W, H), (0, H)], fill=C["bg2"])

    # kicker badge
    kf = fit(d, t["kicker"], 1100, 46)
    kw = d.textlength(t["kicker"], font=kf)
    d.rectangle([60, 40, 60 + kw + 40, 40 + 74], fill=C["gold"])
    d.text((80, 50), t["kicker"], font=kf, fill=C["navy"])

    if "bars" in t:  # 3D bar-chart thumbnail (rows: [label, value, value_text, color])
        draw_bars(im, d, t)
        im.save(out, quality=92)
        print(f"{out.name} written (16:9, bars)")
        return
    # two bars with big numbers
    base_y = 660
    maxb = max(t["left"]["bar"], t["right"]["bar"])
    for side, x0 in ((t["left"], 90), (t["right"], 690)):
        h = int(300 * side["bar"] / maxb)
        d.rectangle([x0, base_y - h, x0 + 500, base_y], fill=C[side["color"]])
        vf = fit(d, side["value"], 500, 150)
        vw = d.textlength(side["value"], font=vf)
        short = h < 70  # bar too short to hold its label: label goes above the bar in white
        d.text((x0 + 250 - vw / 2, base_y - h - 175 - (55 if short else 0)), side["value"], font=vf, fill=C[side["color"]],
               stroke_width=6, stroke_fill=C["navy"])
        lf = ImageFont.truetype(FONT, 44)
        lw = d.textlength(side["label"], font=lf)
        d.text((x0 + 250 - lw / 2, base_y - h - 62 if short else base_y - 62), side["label"], font=lf,
               fill=C["white"] if short else C["navy"])
    # arrow between
    d.polygon([(600, 360), (650, 395), (600, 430)], fill=C["white"])
    ff = ImageFont.truetype(FONT, 30)
    d.text((90, 672), t.get("footer", ""), font=ff, fill=C["dim"])
    bf = ImageFont.truetype(FONT, 30)
    bw = d.textlength("MONEYSCOPE", font=bf)
    d.text((W - 60 - bw, 672), "MONEYSCOPE", font=bf, fill=C["gold"])
    im.save(out, quality=92)
    print(f"{out.name} written (16:9)")


def main(ep, out=None):
    ep = Path(ep)
    spec = json.loads((ep / "spec.json").read_text())
    t = spec["thumbnail"]
    out = Path(out) if out else ep / "thumbnail.jpg"
    if spec.get("format") == "long":
        if "lines" in t:
            landscape_poster(ep, t, out)
        else:
            landscape(t, out)
    else:
        vertical(ep, t, out)


if __name__ == "__main__":
    a = sys.argv[1:]
    main(a[0], a[a.index("--out") + 1] if "--out" in a else None)
