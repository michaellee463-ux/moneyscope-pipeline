"""1280x720 thumbnail from spec.json["thumbnail"].

spec["thumbnail"] = {
  "kicker": "THE REAL COST OF BLACK FRIDAY",      # small gold badge
  "left":  {"value": "$1,000", "label": "YOU BUY",  "color": "green", "bar": 1000},
  "right": {"value": "$1,441", "label": "YOU PAY",  "color": "red",   "bar": 1441},
  "footer": "22.36% APR · $35/month"
}
Usage: python thumbnail.py <episode_dir>  ->  <episode_dir>/thumbnail.jpg
"""
import json
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
FONT = str(ROOT / "assets" / "fonts" / "ArchivoBlack-Regular.ttf")
C = {"bg": "#0A1630", "bg2": "#10214A", "grid": "#16295A", "green": "#2BD67B",
     "gold": "#F5B700", "red": "#FF4D4D", "white": "#FFFFFF", "dim": "#9FB0D0", "navy": "#0A1630"}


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
        if True:
            vf = ImageFont.truetype(FONT, 56)
            vw = d.textlength(vt, font=vf)
            d.text((min(W - 30 - vw, max(x - 30, x + bw / 2 - vw / 2)), y - 86), vt, font=vf, fill=C[c], stroke_width=5, stroke_fill=C["navy"])
    hf = ImageFont.truetype(FONT, 92)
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


def main(ep):
    ep = Path(ep)
    t = json.loads((ep / "spec.json").read_text())["thumbnail"]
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
        im.save(ep / "thumbnail.jpg", quality=92)
        print("thumbnail.jpg written (bars)")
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
    im.save(ep / "thumbnail.jpg", quality=92)
    print("thumbnail.jpg written")


if __name__ == "__main__":
    main(sys.argv[1])
