"""Compose the final frames: 3D plates (render3d.py) + crisp 2D text, counters and captions.

Usage: python3 compose.py <episode_dir> [--plates build/plates] [--frames 1,200,...] [--out build/frames] [--jobs 4]

Every frame is 1080x1920 (a Short) or, when spec.json says "format": "long", 1920x1080 (the Wednesday
long-form: captions and source line at the bottom, brand + chapter name at the top, progress bar on the top
edge). For each scene the plate is held on its last drawn 3D frame
between movements and given a slow push-in, then the scene's overlays from spec.json are
drawn on top (text, count-up numbers, chips, crosses), then the word-timed captions,
the brand header, the progress bar and the source line. Output: build/frames/NNNN.png,
which finalize.py encodes with build/mix.wav.

Overlay fields (spec.json scenes[].overlays[]):
  t: text | count | chip | cross | dim      text: "LINE ONE\nLINE TWO", [..] marks a highlight
  x, y (pixels, centre) or anchor (+dx, dy)  size, color, hi, font (black|bold|semi), maxw, align
  at: {"in": timeref, "out": timeref}        fx: pop | fade | rise | settle | none
  count: count_to, decimals, prefix, suffix, dur, ease ("io" = in step with a 3D sweep)
         group (false = no thousands separator, for a year), keys [{"at": timeref, "to": value, "dur": s}, ...]
         (a counter that runs in steps, each step tied to a narration word; starts at count_from)
Shapes (drawn at 2x and scaled down, so edges stay smooth; they fade out with at.out like text):
  rect: w, h, fill, fill_alpha, radius, outline, outline_w, grow ("x" = from the left, "y" = from the bottom), dur
  line: pts [[x, y] | {"anchor": name, "dx": 0, "dy": 0}, ...], color, width, arrow (true), dur  (drawn progressively)
  ring: r, width, color, track (colour of the full circle behind), frac (0..1 of the circle), dur
Scene fields: "plate" (own 3D plate) or "plate_from" (hold another scene's last frame), "tag" (source line),
  "bg": {"blur": 7, "dim": 0.6} (soften + darken the held plate behind a 2D card), "drift" (slow push-in).
"""
import difflib
import json
import math
import re
import sys
from functools import lru_cache
from multiprocessing import Pool
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(HERE))
import wordtimes  # noqa: E402

W, H, FPS = 1080, 1920, 30
TAIL_S = 2.8
XF = 5  # crossfade frames between scenes
FONTS = {"black": ROOT / "assets" / "fonts" / "ArchivoBlack-Regular.ttf",
         "bold": ROOT / "assets" / "fonts" / "Inter-Bold.otf",
         "semi": ROOT / "assets" / "fonts" / "Inter-SemiBold.otf"}
C = {"bg": (10, 22, 48), "navy": (10, 22, 48), "pill": (5, 11, 26), "green": (43, 214, 123), "gold": (245, 183, 0),
     "red": (255, 77, 77), "white": (255, 255, 255), "dim": (159, 176, 208), "steel": (140, 164, 226), "ink": (8, 16, 36),
     "blue": (86, 146, 255), "paper": (244, 246, 250), "teal": (25, 182, 164)}
CAP_Y, TAG_Y = 1400, 1492
LONG = False
LAY = {"cap_size": 58, "cap_maxw": 900, "cap_chars": 24, "cap_comma": 11, "tag_size": 27, "tag_maxw": 1010, "tag_gap": 36,
       "text_maxw": 980, "chip_maxw": 940}
G = {}


def set_format(long_form):
    """Shorts stay 1080x1920 with the layout above. A long-form episode is 1920x1080 with its own layout."""
    global W, H, CAP_Y, TAG_Y, LONG
    LONG = bool(long_form)
    if LONG:
        W, H = 1920, 1080
        CAP_Y, TAG_Y = 950, 1040
        LAY.update(cap_size=46, cap_maxw=1560, cap_chars=44, cap_comma=22, tag_size=24, tag_maxw=1800, tag_gap=30,
                   text_maxw=1760, chip_maxw=1700)


# ------------------------------------------------------------------ easing
def clamp(x, a=0.0, b=1.0):
    return a if x < a else b if x > b else x


def ease_out(p):
    return 1 - (1 - p) ** 3


def ease_out_back(p):
    c1 = 1.70158
    return 1 + (c1 + 1) * (p - 1) ** 3 + c1 * (p - 1) ** 2


def ease_io(p):  # same curve as scene3d.Anim.sweep, so a counter can run in step with a 3D ring
    return 4 * p ** 3 if p < 0.5 else 1 - (-2 * p + 2) ** 3 / 2


# ------------------------------------------------------------------ text tiles
@lru_cache(maxsize=None)
def font(kind, size):
    return ImageFont.truetype(str(FONTS[kind]), int(size))


def _segments(line):
    """'ONLY [1 IN 10]' -> [('ONLY ', False), ('1 IN 10', True)]"""
    out = []
    for i, part in enumerate(re.split(r"[\[\]]", line)):
        if part:
            out.append((part, i % 2 == 1))
    return out


def _line_w(line, f):
    return sum(f.getlength(seg) for seg, _ in _segments(line))


@lru_cache(maxsize=512)
def text_tile(text, kind="black", size=80, color="white", hi="gold", maxw=980, stroke=None, shadow=True, align="center", gap=1.12):
    lines = text.split("\n")
    f = font(kind, size)
    while max(_line_w(ln, f) for ln in lines) > maxw and size > 14:
        size -= 2
        f = font(kind, size)
    sw = int(round(size * 0.075)) if stroke is None else stroke
    asc, desc = f.getmetrics()
    lh = int(round((asc + desc) * gap * 0.86))
    widths = [_line_w(ln, f) for ln in lines]
    pad = sw + 26
    tw, th = int(max(widths)) + 2 * pad, lh * len(lines) + 2 * pad
    base = Image.new("RGBA", (tw, th), (0, 0, 0, 0))
    d = ImageDraw.Draw(base)

    def draw(fill_stroke):
        for li, ln in enumerate(lines):
            x = pad + (max(widths) - widths[li]) * (0.5 if align == "center" else 0.0 if align == "left" else 1.0)
            y = pad + li * lh
            for seg, is_hi in _segments(ln):
                if fill_stroke:
                    d.text((x, y), seg, font=f, fill=C["ink"] + (255,), stroke_width=sw, stroke_fill=C["ink"] + (255,))
                else:
                    d.text((x, y), seg, font=f, fill=C[hi if is_hi else color] + (255,))
                x += f.getlength(seg)
    if sw:
        draw(True)
    if shadow:
        a = base.split()[3] if sw else None
        if a is None:
            draw(False)
            a = base.split()[3]
        sh = Image.new("RGBA", (tw, th), (0, 0, 0, 0))
        sh.putalpha(a.filter(ImageFilter.GaussianBlur(9)).point(lambda v: int(v * 0.55)))
        out = Image.new("RGBA", (tw, th), (0, 0, 0, 0))
        out.alpha_composite(sh, (0, 7))
        out.alpha_composite(base)
        base = out
        d = ImageDraw.Draw(base)
    draw(False)
    return base


@lru_cache(maxsize=256)
def chip_tile(text, kind="black", size=56, color="navy", fill="gold", maxw=940, padx=34, pady=18, alpha=255):
    f = font(kind, size)
    lines = text.split("\n")
    while max(f.getlength(ln) for ln in lines) > maxw - 2 * padx and size > 14:
        size -= 2
        f = font(kind, size)
    asc, desc = f.getmetrics()
    lh = int((asc + desc) * 0.98)
    tw = int(max(f.getlength(ln) for ln in lines)) + 2 * padx
    th = lh * len(lines) + 2 * pady
    m = 24
    im = Image.new("RGBA", (tw + 2 * m, th + 2 * m), (0, 0, 0, 0))
    sh = Image.new("L", im.size, 0)
    ImageDraw.Draw(sh).rounded_rectangle([m, m + 8, m + tw, m + th + 8], radius=min(th // 2, 34), fill=150)
    im.putalpha(sh.filter(ImageFilter.GaussianBlur(10)))
    im.paste((0, 0, 0), [0, 0, im.width, im.height], im.split()[3])
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([m, m, m + tw, m + th], radius=min(th // 2, 34), fill=C[fill] + (alpha,))
    for li, ln in enumerate(lines):
        d.text((m + (tw - f.getlength(ln)) / 2, m + pady + li * lh - desc * 0.12), ln, font=f, fill=C[color] + (255,))
    return im


@lru_cache(maxsize=8)
def cross_tile(size=110):
    s = int(size)
    im = Image.new("RGBA", (s + 40, s + 40), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    for wd, col in ((int(s * 0.3), C["ink"] + (255,)), (int(s * 0.19), C["red"] + (255,))):
        d.line([(20, 20), (20 + s, 20 + s)], fill=col, width=wd)
        d.line([(20 + s, 20), (20, 20 + s)], fill=col, width=wd)
    return im


@lru_cache(maxsize=512)
def rect_tile(w, h, fill, fill_alpha, radius, outline, outline_w, kq, grow):
    """Rounded panel or bar. kq = 0..60: how much of it is drawn (grow "x" from the left, "y" from the bottom)."""
    S, m = 2, 6
    im = Image.new("RGBA", ((w + 2 * m) * S, (h + 2 * m) * S), (0, 0, 0, 0))
    k = kq / 60
    ww, hh = (w * k, h) if grow == "x" else (w, h * k) if grow == "y" else (w, h)
    if ww >= 1 and hh >= 1:
        y0 = m + (h - hh) if grow == "y" else m
        ImageDraw.Draw(im).rounded_rectangle(
            [m * S, y0 * S, (m + ww) * S, (y0 + hh) * S], radius=min(radius, ww / 2, hh / 2) * S,
            fill=C[fill] + (int(fill_alpha),) if fill else None, outline=C[outline] + (255,) if outline else None,
            width=int(outline_w * S))
    return im.resize((w + 2 * m, h + 2 * m), Image.LANCZOS)


@lru_cache(maxsize=512)
def line_tile(pts, color, width, kq, arrow):
    """Polyline drawn up to kq/60 of its length (round ends, optional arrow head). Returns (tile, left, top)."""
    S = 2
    m = int(width * 4 + 8)
    x0, y0 = min(p[0] for p in pts) - m, min(p[1] for p in pts) - m
    x1, y1 = max(p[0] for p in pts) + m, max(p[1] for p in pts) + m
    im = Image.new("RGBA", (int((x1 - x0) * S), int((y1 - y0) * S)), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    seg = [math.dist(pts[i], pts[i + 1]) for i in range(len(pts) - 1)]
    left = sum(seg) * kq / 60
    path = [pts[0]]
    for i, ln in enumerate(seg):
        if left <= 0 or ln <= 0:
            break
        q = min(1.0, left / ln)
        path.append((pts[i][0] + (pts[i + 1][0] - pts[i][0]) * q, pts[i][1] + (pts[i + 1][1] - pts[i][1]) * q))
        left -= ln
    col = C[color] + (255,)
    if len(path) > 1:
        pp = [((x - x0) * S, (y - y0) * S) for x, y in path]
        end = pp[-1]
        if arrow:  # stop the stroke at the base of the head so the tip stays sharp
            ax, ay = pp[-1][0] - pp[-2][0], pp[-1][1] - pp[-2][1]
            n = math.hypot(ax, ay) or 1.0
            ax, ay = ax / n, ay / n
            hl, hw = width * 3.4 * S, width * 1.9 * S
            base = (end[0] - ax * hl, end[1] - ay * hl)
            if math.dist(pp[-2], end) > hl:
                pp[-1] = base
            d.polygon([end, (base[0] - ay * hw, base[1] + ax * hw), (base[0] + ay * hw, base[1] - ax * hw)], fill=col)
        d.line(pp, fill=col, width=int(width * S), joint="curve")
        r = width * S / 2
        for cx, cy in ([pp[0]] if arrow else [pp[0], pp[-1]]):
            d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=col)
    return im.resize((int(x1 - x0), int(y1 - y0)), Image.LANCZOS), int(x0), int(y0)


@lru_cache(maxsize=256)
def ring_tile(r, width, color, track, kq, frac):
    """Circle outline swept clockwise from 12 o'clock: kq/60 of `frac` of the circle is drawn."""
    S = 2
    size = int(2 * r + width + 12)
    im = Image.new("RGBA", (size * S, size * S), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    box = [(6 + width / 2) * S, (6 + width / 2) * S, (size - 6 - width / 2) * S, (size - 6 - width / 2) * S]
    if track:
        d.arc(box, 0, 360, fill=C[track] + (255,), width=int(width * S))
    if kq > 0:
        d.arc(box, -90, -90 + 360 * frac * kq / 60, fill=C[color] + (255,), width=int(width * S))
    return im.resize((size, size), Image.LANCZOS)


def paste(canvas, tile, cx, cy, scale=1.0, alpha=1.0, align="center"):
    if alpha <= 0.004 or scale <= 0.01:
        return
    if abs(scale - 1.0) > 0.004:
        tile = tile.resize((max(1, int(tile.width * scale)), max(1, int(tile.height * scale))), Image.BICUBIC)
    if alpha < 0.996:
        tile = tile.copy()
        tile.putalpha(tile.split()[3].point(lambda v: int(v * alpha)))
    x = cx - tile.width / 2 if align == "center" else cx - 26 if align == "left" else cx - tile.width + 26
    canvas.alpha_composite(tile, (int(round(x)), int(round(cy - tile.height / 2))))


# ------------------------------------------------------------------ episode data
def load(ep, plates_dir):
    ep = Path(ep).resolve()
    b = ep / "build"
    spec = json.loads((ep / "spec.json").read_text())
    set_format(spec.get("format") == "long")
    tim = json.loads((b / "timings.json").read_text())
    words = json.loads((b / "words.json").read_text())["words"]
    total = tim["duration"] + TAIL_S
    qc = b / "audio_qc.json"
    if qc.exists():
        total = json.loads(qc.read_text())["duration"]
    T = lambda ref: wordtimes.resolve(ref, tim, words)  # noqa: E731
    scenes = []
    starts = [T(sc["at"]["start"]) for sc in spec["scenes"]]
    for i, sc in enumerate(spec["scenes"]):
        t0, t1 = starts[i], starts[i + 1] if i + 1 < len(starts) else total
        src = sc.get("plate_from") or sc["id"]
        mp = Path(plates_dir) / src / "meta.json"
        meta = json.loads(mp.read_text()) if mp.exists() else None
        ovs = []
        for o in sc.get("overlays", []):
            o = dict(o)
            at = o.get("at", {})
            o["_in"] = T(at["in"]) if "in" in at else t0
            o["_out"] = T(at["out"]) if "out" in at else None
            if "keys" in o:  # a stepped counter: every step starts on its own narration word
                o["keys"] = [dict(k, _t=T(k["at"])) for k in o["keys"]]
            ovs.append(o)
        scenes.append({"id": sc["id"], "t0": t0, "t1": t1, "f0": int(math.floor(t0 * FPS + 1e-6)) + 1, "src": src, "meta": meta,
                       "overlays": ovs, "tag": sc.get("tag", ""), "drift": sc.get("drift", 0.05), "hold": sc.get("plate_from") is not None, "bg": sc.get("bg")})
    chapters = [(tim["sentences"][c["start_sentence"]]["start"] if c["start_sentence"] else 0.0, c.get("short") or c["title"])
                for c in spec.get("chapters", [])]
    G.update(ep=ep, spec=spec, tim=tim, words=words, total=total, scenes=scenes, plates=Path(plates_dir), chapters=chapters,
             nframes=int(-(-total * FPS // 1)), captions=build_captions(spec, tim, words))


def _norm(w):
    return re.sub(r"[^a-z0-9$%+]", "", w.lower())


def build_captions(spec, tim, words):
    """Caption chunks with a start/end time for every caption word (aligned to the spoken words)."""
    chunks = []
    for i, s in enumerate(spec["sentences"]):
        st = tim["sentences"][i]
        say = [w for w in words if w["s"] == i]
        cap = s["caption"].split()
        sm = difflib.SequenceMatcher(a=[_norm(c) for c in cap], b=[_norm(w["w"]) for w in say], autojunk=False)
        times = [None] * len(cap)
        for tag, a0, a1, b0, b1 in sm.get_opcodes():
            if tag == "equal":
                for k in range(a1 - a0):
                    times[a0 + k] = [say[b0 + k]["start"], say[b0 + k]["end"]]
            elif tag == "replace":
                t0, t1 = say[b0]["start"], say[b1 - 1]["end"]
                tot = sum(len(c) for c in cap[a0:a1])
                acc = 0
                for k in range(a0, a1):
                    times[k] = [t0 + (t1 - t0) * acc / tot, t0 + (t1 - t0) * (acc + len(cap[k])) / tot]
                    acc += len(cap[k])
            elif tag == "insert" and a0 > 0 and times[a0 - 1]:
                times[a0 - 1][1] = say[b1 - 1]["end"]
        last = st["start"]
        for k in range(len(cap)):
            if times[k] is None:
                times[k] = [last, last]
            last = times[k][1]
        groups, cur = [], []
        for k, c in enumerate(cap):
            if cur and (len(" ".join(cap[j] for j in cur + [k])) > LAY["cap_chars"]
                        or (cap[cur[-1]][-1] in ",:;" and len(" ".join(cap[j] for j in cur)) >= LAY["cap_comma"])):
                groups.append(cur)
                cur = []
            cur.append(k)
        if cur:
            groups.append(cur)
        if len(groups) > 1 and len(" ".join(cap[j] for j in groups[-1])) < 8:
            tail = groups.pop()  # (not `groups[-2] += groups.pop()`: that stored the merged chunk one slot too early,
            groups[-1] += tail   #  so a chunk was lost and shown twice, or the build stopped when there were two chunks)
        nxt = tim["sentences"][i + 1]["start"] if i + 1 < len(tim["sentences"]) else st["end"] + 0.6
        for gi, g in enumerate(groups):
            a = times[g[0]][0] - 0.04 if gi else st["start"] - 0.02
            z = times[groups[gi + 1][0]][0] - 0.04 if gi + 1 < len(groups) else min(st["end"] + 0.3, nxt - 0.03)
            chunks.append({"t0": a, "t1": z, "words": [(cap[k], times[k][0], times[k][1]) for k in g]})
    return chunks


# ------------------------------------------------------------------ layers
@lru_cache(maxsize=1)
def scrims():
    top = Image.new("L", (1, H), 0)
    hi, lo, ka, kb = (300, 800, 0.60, 0.82) if LONG else (700, 1230, 0.66, 0.78)
    for y in range(H):
        a = 0.0
        if y < hi:
            a = ka * (1 - y / hi) ** 1.35
        elif y > lo:
            a = kb * ((y - lo) / (H - lo)) ** 1.1
        top.putpixel((0, y), int(255 * a))
    im = Image.new("RGBA", (W, H), C["bg"] + (0,))
    im.putalpha(top.resize((W, H)))
    return im


@lru_cache(maxsize=6)
def plate_raw(path):
    return Image.open(path).convert("RGB")


@lru_cache(maxsize=6)
def plate_soft(path, blur, dim):
    """A held plate behind a 2D card: blurred and darkened so the card's text is what the eye reads."""
    im = plate_raw(path).filter(ImageFilter.GaussianBlur(blur))
    return Image.blend(im, Image.new("RGB", im.size, C["bg"]), dim)


def plate_for(sc, f):
    meta = sc["meta"]
    if not meta:
        return None
    frames = meta["frames"]
    pick = frames[0]
    if sc["hold"]:
        pick = frames[-1]
    else:
        # Plates are addressed relative to the start of their scene, so a plate drawn before the
        # narration was re-recorded (same motion, other absolute frame numbers) is still valid.
        fq = f - sc["f0"] + meta["f0"]
        for x in frames:
            if x <= fq:
                pick = x
            else:
                break
    p = G["plates"] / sc["src"] / f"f{pick:05d}.png"
    if not p.exists():  # not drawn yet (preview): fall back to the nearest drawn frame
        have = sorted(int(q.stem[1:]) for q in p.parent.glob("f*.png"))
        if not have:
            return None
        pick = max([x for x in have if x <= pick] or have[:1])
        p = p.parent / f"f{pick:05d}.png"
    if sc.get("bg"):
        return plate_soft(str(p), sc["bg"].get("blur", 6), sc["bg"].get("dim", 0.55))
    return plate_raw(str(p))


def zoom_of(sc, t):
    k = clamp((t - sc["t0"]) / max(0.1, sc["t1"] - sc["t0"]))
    return 1.0 + sc["drift"] * k


def anchor_px(sc, name, z, focus=(0.5, 0.5)):
    u, v = sc["meta"]["anchors"][name]
    return W * (u * z - focus[0] * (z - 1)), H * (v * z - focus[1] * (z - 1))


def fmt_num(v, decimals, group=True):
    return f"{v:,.{decimals}f}" if group else f"{v:.{decimals}f}"


def draw_overlay(canvas, sc, o, t, z):
    t_in = o["_in"]
    if t < t_in:
        return
    kind = o["t"]
    fx = o.get("fx", "pop")
    p = clamp((t - t_in) / o.get("fxdur", 0.3))
    alpha, scale, dy = 1.0, 1.0, 0.0
    if fx == "pop":
        scale, alpha = ease_out_back(p), clamp(p * 3)
    elif fx == "fade":
        alpha = p
    elif fx == "rise":
        alpha, dy = clamp(p * 1.6), (1 - ease_out(p)) * 46
    elif fx == "settle":
        scale = 1.07 - 0.07 * ease_out(clamp((t - t_in) / 0.45))
    if o["_out"] is not None:
        alpha *= clamp((o["_out"] - t) / 0.18)
    if alpha <= 0:
        return
    if kind == "dim":
        a = int(255 * o.get("alpha", 0.5) * alpha)
        canvas.alpha_composite(Image.new("RGBA", (W, H), C["bg"] + (a,)))
        return
    if "anchor" in o and sc["meta"]:
        x, y = anchor_px(sc, o["anchor"], z)
        x, y = x + o.get("dx", 0), y + o.get("dy", 0)
    else:
        x, y = o.get("x", W / 2), o.get("y", H / 2)
    y += dy
    align = o.get("align", "center")
    if kind in ("rect", "line", "ring"):
        kq = int(round(60 * ease_out(clamp((t - t_in) / max(0.01, o.get("dur", 0.5))))))
        if kind == "rect":
            grow = o.get("grow", "")
            tile = rect_tile(int(o["w"]), int(o["h"]), o.get("fill", "pill"), int(255 * o.get("fill_alpha", 0.86)),
                             o.get("radius", 26), o.get("outline", ""), o.get("outline_w", 3), kq if grow else 60, grow)
            paste(canvas, tile, x, y, scale if fx == "pop" else 1.0, alpha)
        elif kind == "ring":
            paste(canvas, ring_tile(o.get("r", 60), o.get("width", 12), o.get("color", "gold"), o.get("track", ""), kq,
                                    o.get("frac", 1.0)), x, y, 1.0, alpha)
        else:
            pts = []
            for q in o["pts"]:
                if isinstance(q, dict):
                    ax, ay = anchor_px(sc, q["anchor"], z)
                    pts.append((int(round(ax + q.get("dx", 0))), int(round(ay + q.get("dy", 0) + dy))))
                else:
                    pts.append((int(q[0]), int(q[1] + dy)))
            tile, lx, ly = line_tile(tuple(pts), o.get("color", "white"), o.get("width", 6), kq, bool(o.get("arrow")))
            if alpha < 0.996:
                tile = tile.copy()
                tile.putalpha(tile.split()[3].point(lambda v: int(v * alpha)))
            canvas.alpha_composite(tile, (max(0, lx), max(0, ly)), (max(0, -lx), max(0, -ly)))
        return
    if kind == "cross":
        paste(canvas, cross_tile(o.get("size", 110)), x, y, scale, alpha)
        return
    if kind == "count":
        ez = ease_io if o.get("ease") == "io" else ease_out
        if "keys" in o:  # stepped: each key runs from where the one before it ended
            v = o.get("count_from", 0)
            for key in o["keys"]:
                if t < key["_t"]:
                    break
                v = v + (key["to"] - v) * ez(clamp((t - key["_t"]) / max(0.01, key.get("dur", 0.9))))
        else:
            k = ez(clamp((t - t_in) / o.get("dur", 0.9)))
            v = o.get("count_from", 0) + (o["count_to"] - o.get("count_from", 0)) * k
        text = o.get("prefix", "") + fmt_num(v, o.get("decimals", 0), o.get("group", True)) + o.get("suffix", "")
    else:
        text = o["text"]
    if kind == "chip":
        tile = chip_tile(text, o.get("font", "black"), o.get("size", 56), o.get("color", "navy"), o.get("fill", "gold"),
                         o.get("maxw", LAY["chip_maxw"]), alpha=o.get("fill_alpha", 255))
        paste(canvas, tile, x, y, scale, alpha)
        return
    tile = text_tile(text, o.get("font", "black"), o.get("size", 80), o.get("color", "white"), o.get("hi", "gold"),
                     o.get("maxw", LAY["text_maxw"]), o.get("stroke"), o.get("shadow", True), align)
    paste(canvas, tile, x, y, scale, alpha, align)


def scene_frame(sc, t, f):
    z = zoom_of(sc, t)
    pl = plate_for(sc, f)
    if pl is None:
        im = Image.new("RGB", (W, H), C["bg"])
    else:
        pw, ph = pl.size
        l, tp = pw * 0.5 * (1 - 1 / z), ph * 0.5 * (1 - 1 / z)
        im = pl.resize((W, H), Image.LANCZOS, box=(l, tp, l + pw / z, tp + ph / z))
        if pw < W:
            im = im.filter(ImageFilter.UnsharpMask(radius=1.4, percent=45, threshold=2))
    im = im.convert("RGBA")
    im.alpha_composite(scrims())
    for o in sc["overlays"]:
        draw_overlay(im, sc, o, t, z)
    if sc["tag"]:
        lines = sc["tag"].split("\n")
        for li, ln in enumerate(lines):
            tile = text_tile(ln, "semi", LAY["tag_size"], "dim", "white", LAY["tag_maxw"], 0, False)
            paste(im, tile, W / 2, TAG_Y + li * LAY["tag_gap"], 1.0, 0.94)
    return im


def draw_caption(canvas, t):
    for ch in G["captions"]:
        if ch["t0"] <= t < ch["t1"]:
            break
    else:
        return
    size = LAY["cap_size"]
    f = font("black", size)
    text = " ".join(w for w, _, _ in ch["words"])
    while f.getlength(text) > LAY["cap_maxw"] and size > 30:
        size -= 2
        f = font("black", size)
    tw = f.getlength(text)
    asc, desc = f.getmetrics()
    padx, pady = 34, 20
    bw, bh = int(tw + 2 * padx), int(asc + desc + 2 * pady)
    tile = Image.new("RGBA", (bw + 8, bh + 8), (0, 0, 0, 0))
    d = ImageDraw.Draw(tile)
    d.rounded_rectangle([4, 4, 4 + bw, 4 + bh], radius=30, fill=C["pill"] + (226,))
    x = 4 + padx
    sp = f.getlength(" ")
    for w, a, b in ch["words"]:
        active = a - 0.03 <= t < max(b, a + 0.12)
        d.text((x, 4 + pady - desc * 0.1), w, font=f, fill=(C["gold"] if active else C["white"]) + (255,))
        x += f.getlength(w) + sp
    k = clamp((t - ch["t0"]) / 0.1)
    paste(canvas, tile, W / 2, CAP_Y, 0.93 + 0.07 * ease_out(k), clamp(k * 2))


@lru_cache(maxsize=1)
def brand_tile():
    return text_tile("MONEYSCOPE", "black", 36, "gold", "gold", 600, 4, True)


@lru_cache(maxsize=16)
def chapter_tile(title):
    return text_tile(title.upper(), "bold", 25, "white", "gold", 900, 3, True, "right")


def draw_chrome_long(canvas, t):
    """Long-form: progress bar on the top edge with a notch at every chapter, brand left, chapter name right."""
    d = ImageDraw.Draw(canvas)
    d.rectangle([0, 0, W, 7], fill=(34, 48, 88, 255))
    d.rectangle([0, 0, max(4, W * clamp(t / G["total"])), 7], fill=C["gold"] + (255,))
    name = ""
    for t0, title in G["chapters"]:
        if t0 > 0:
            x = int(W * t0 / G["total"])
            d.rectangle([x - 1, 0, x + 1, 7], fill=C["ink"] + (255,))
        if t0 <= t + 1e-6:
            name = title
    bt = brand_tile()
    paste(canvas, bt, 36 + bt.width / 2, 54, 1.0, 0.96)
    if name:
        ct = chapter_tile(name)
        canvas.alpha_composite(ct, (W - 30 - ct.width, 54 - ct.height // 2))


def draw_chrome(canvas, t):
    if LONG:
        draw_chrome_long(canvas, t)
        return
    paste(canvas, brand_tile(), W / 2, 150, 1.0, 0.96)
    d = ImageDraw.Draw(canvas)
    x0, x1, y = 120, W - 120, 196
    d.rounded_rectangle([x0, y, x1, y + 6], radius=3, fill=(255, 255, 255, 46))
    k = clamp(t / G["total"])
    d.rounded_rectangle([x0, y, x0 + max(6, (x1 - x0) * k), y + 6], radius=3, fill=C["gold"] + (255,))


def frame(f):
    t = (f - 1) / FPS
    scs = G["scenes"]
    i = max(k for k, sc in enumerate(scs) if sc["f0"] <= f) if f >= scs[0]["f0"] else 0
    sc = scs[i]
    im = scene_frame(sc, t, f)
    if i > 0 and f - sc["f0"] < XF:
        prev = scene_frame(scs[i - 1], t, f)
        a = (f - sc["f0"] + 1) / (XF + 1)
        im = Image.blend(prev, im, a)
    draw_caption(im, t)
    draw_chrome(im, t)
    return im.convert("RGB")


def _work(args):
    f, out = args
    frame(f).save(Path(out) / f"{f:04d}.png", compress_level=1)
    return f


def main():
    args = sys.argv[1:]
    ep = Path(args[0]).resolve()
    opt = lambda k, d: args[args.index(k) + 1] if k in args else d  # noqa: E731
    plates = Path(opt("--plates", str(ep / "build" / "plates")))
    if not plates.is_absolute():
        plates = ep / plates
    out = Path(opt("--out", str(ep / "build" / "frames")))
    out.mkdir(parents=True, exist_ok=True)
    load(ep, plates)
    sel = opt("--frames", "")
    frames = [int(x) for x in sel.split(",")] if sel else list(range(1, G["nframes"] + 1))
    missing = [sc["id"] for sc in G["scenes"] if not sc["meta"]]
    if missing and not sel:
        raise SystemExit(f"COMPOSE: no 3D plates for scenes {missing} (run render3d.py first)")
    jobs = int(opt("--jobs", 4))
    if jobs > 1 and len(frames) > 8:
        with Pool(jobs) as pool:
            for k, f in enumerate(pool.imap_unordered(_work, [(f, str(out)) for f in frames], chunksize=8)):
                if k % 300 == 0:
                    print(f"composed {k}/{len(frames)}", flush=True)
    else:
        for f in frames:
            _work((f, str(out)))
    print(f"COMPOSE DONE: {len(frames)} frames of {G['nframes']} -> {out}", flush=True)


if __name__ == "__main__":
    main()
