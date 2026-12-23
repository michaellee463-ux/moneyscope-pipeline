"""3D plates (Blender scenes) for this long-form episode, landscape 16:9. Each function builds one scene with
the kit in pipeline/scene3d.py, registers its animation on K.anim and returns the camera and the 3D points
the 2D labels are pinned to. Every chart size comes from spec.json scene["rows"], so the number gate
(verify.py) sees every plotted value, and every bar starts at zero.

K.sc = this scene's entry in spec.json, K.T(ref) = time of a narration word, K.t0/K.t1 = scene window.
The narration cues for the 3D moves are kept in the scene's "at" entry.
Colours: gold = median pay, green = the highest value in a chart, blue = men, teal = women.
All charts use one orthographic camera, so every bar is foreshortened by the same factor.
"""
import json
import math
from pathlib import Path

import scene3d as s3  # isort: skip  (imports bpy first)
import bpy

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
LET = "abcdefghij"
PITCH, YAW, DIST, ORTHO = 12, 10, 60, 17.6
FULL = 3.7        # height of the tallest bar in a chart
W_BAR, GAP = 1.25, 2.05
EMIT = 0.26


def _stage(z=2.2, s=2.0, x=0.0):
    s3.floor(fade=(52.0, 76.0), grid=0)
    s3.studio(target=(x, 0, z), s=s)


def _cam(x=0.0, ortho=ORTHO, base_row=775, rows=1080):
    """Orthographic chart camera. The floor point (x, 0, 0) lands on screen row `base_row` of `rows`."""
    upp = ortho * 9 / 16 / rows                      # world units per screen row
    z = (base_row - rows / 2) * upp / math.cos(math.radians(PITCH))
    tgt = (x, 0, z)
    return s3.camera(s3.cam_pose(tgt, DIST, PITCH, YAW), tgt, ortho=ortho)


# ------------------------------------------------------------------ median pay by age (hook and the age-by-age build)
def _agebars(K):
    """Seven columns, one per age group, heights to scale. Returns (bars, materials, anchors, index of the tallest)."""
    rows = K.sc["rows"]
    vmax = max(r["value"] for r in rows)
    n = len(rows)
    bars, mats, anchors = [], [], {}
    for i, r in enumerate(rows):
        x = (i - (n - 1) / 2) * GAP
        h = FULL * r["value"] / vmax
        m = s3.own_mat("green" if r["value"] == vmax else "gold", 0.0, 0.4, EMIT, "bar_" + LET[i])
        bars.append(s3.box(W_BAR, W_BAR, h, m, loc=(x, 0, 0), bevel=0.04))
        mats.append(m)
        anchors["top_" + LET[i]] = (x, 0, h)
        anchors["base_" + LET[i]] = (x, -W_BAR / 2, 0)
    peak = max(range(n), key=lambda i: rows[i]["value"])
    return bars, mats, anchors, peak


def agebars(K):
    """Hook: every age group at full height from the first frame. The bars that are read light up in turn."""
    _stage()
    bars, mats, anchors, peak = _agebars(K)
    at = K.sc["at"]
    K.anim.glow(mats[0], K.T(at["teen"]) - 0.1, 0.5, EMIT, EMIT, peak=1.5)
    K.anim.glow(mats[peak], K.T(at["peak"]) - 0.1, 0.6, EMIT, 0.5, peak=1.7)
    for i in range(peak + 1, len(bars)):
        K.anim.glow(mats[i], K.T(at["older"]) - 0.1, 0.5, EMIT, EMIT, peak=1.2)
    return {"cam": _cam(), "anchors": anchors}


def agebuild(K):
    """The age-by-age chapter: each column rises when its age group is read."""
    _stage()
    bars, mats, anchors, peak = _agebars(K)
    at = K.sc["at"]
    for b, ref in zip(bars, at["grow"]):
        K.anim.grow(b, K.T(ref) - 0.1, 0.6, axis=2)
    K.anim.glow(mats[peak], K.T(at["peak"]) - 0.1, 0.6, EMIT, 0.5, peak=1.7)
    return {"cam": _cam(), "anchors": anchors}


# ------------------------------------------------------------------ men and women by age
def sexbars(K):
    """Median weekly pay of men (blue) and women (teal) in every age group, heights to scale."""
    _stage()
    rows = K.sc["rows"]
    vmax = max(r["value"] for r in rows)
    ages = sorted({r["age"] for r in rows})
    n = len(ages)
    w, d, off = 0.62, 1.0, 0.36
    anchors, got = {}, {}
    t0 = K.t0 + 0.15
    for r in rows:
        i = ages.index(r["age"])
        men = r["sex"] == "men"
        x = (i - (n - 1) / 2) * GAP + (-off if men else off)
        h = FULL * r["value"] / vmax
        m = s3.own_mat("blue" if men else "teal", 0.0, 0.4, 0.3, f"{r['sex']}_{r['age']}")
        b = s3.box(w, d, h, m, loc=(x, 0, 0), bevel=0.03)
        K.anim.grow(b, t0 + 0.07 * i + (0.0 if men else 0.12), 0.55, axis=2)
        anchors[("m_" if men else "w_") + r["age"]] = (x, 0, h)
        got[(r["sex"], r["age"])] = (m, h, r["value"])
    for i, a in enumerate(ages):
        xc = (i - (n - 1) / 2) * GAP
        anchors["base_" + a] = (xc, -d / 2, 0)
        anchors["pair_" + a] = (xc, 0, max(got[("men", a)][1], got[("women", a)][1]))
    for sex in ("men", "women"):  # the highest median of each series flashes when it is read
        best = max((k for k in got if k[0] == sex), key=lambda k: got[k][2])
        K.anim.glow(got[best][0], K.T(K.sc["at"][sex]) - 0.1, 0.6, 0.3, 0.62, peak=1.8)
    return {"cam": _cam(), "anchors": anchors}


# ------------------------------------------------------------------ where the lines are for all workers
def ladder(K):
    """First decile, first quartile, median, third quartile and ninth decile of weekly pay: five steps to scale,
    each rising when it is read. The last one (where the top 10% starts) is green."""
    _stage(x=0.9)
    rows = K.sc["rows"]
    vmax = max(r["value"] for r in rows)
    n = len(rows)
    w, d, gap, shift = 1.6, 1.25, 2.7, 0.9
    anchors = {}
    for i, (r, ref) in enumerate(zip(rows, K.sc["at"]["grow"])):
        x = (i - (n - 1) / 2) * gap + shift
        h = FULL * r["value"] / vmax
        last = i == n - 1
        m = s3.own_mat("green" if last else "gold", 0.0, 0.4, EMIT, "step_" + LET[i])
        b = s3.box(w, d, h, m, loc=(x, 0, 0), bevel=0.04)
        K.anim.grow(b, K.T(ref) - 0.1, 0.7 if last else 0.55, axis=2)
        if last:
            K.anim.glow(m, K.T(ref) + 0.65, 0.6, EMIT, 0.5, peak=1.7)
        anchors["top_" + LET[i]] = (x, 0, h)
        anchors["base_" + LET[i]] = (x, -d / 2, 0)
    return {"cam": _cam(), "anchors": anchors}


# ------------------------------------------------------------------ median vs. average (an illustration)
def lineup(K):
    """Five made-up paychecks in a row, lowest to highest. The middle one is the median (green line). The
    average (white line) starts at the same height; when the top paycheck jumps, the average is pulled up
    and the median stays where it was. Heights and both lines are computed from the rows."""
    _stage(z=2.4, x=-3.9)
    rows = K.sc["rows"]
    vals = [r["value"] for r in rows[:-1]]
    jump = rows[-1]["value"]
    after = vals[:-1] + [jump]
    n = len(vals)
    mid = n // 2
    k = 4.9 / jump  # the top paycheck after its jump is the tallest thing in the picture
    w, gap, x0 = 1.0, 1.55, -7.0
    xs = [x0 + i * gap for i in range(n)]
    at = K.sc["at"]
    cols = []
    for i, v in enumerate(vals):
        m = s3.own_mat("gold" if i == n - 1 else "steel", 0.0, 0.4, 0.22, "pay_" + LET[i])
        b = s3.box(w, w, v * k, m, loc=(xs[i], 0, 0), bevel=0.04)
        K.anim.grow(b, K.t0 + 0.15 + 0.08 * i, 0.4, axis=2)
        cols.append((b, m))
    # the middle paycheck turns green when the median is named
    bsdf = cols[mid][1].node_tree.nodes["Principled BSDF"]
    c0, c1 = s3.lin("steel"), s3.lin("green")

    def mid_init():
        bsdf.inputs["Base Color"].default_value = c0
        bsdf.inputs["Emission Color"].default_value = c0
        bsdf.inputs["Emission Strength"].default_value = 0.22

    def mid_fn(p):
        q = s3.ease_out(p)
        c = [c0[j] + (c1[j] - c0[j]) * q for j in range(4)]
        bsdf.inputs["Base Color"].default_value = c
        bsdf.inputs["Emission Color"].default_value = c
        bsdf.inputs["Emission Strength"].default_value = 0.22 + 0.45 * q
    t_mid = K.T(at["mid"]) - 0.1
    K.anim.add(t_mid, 0.5, mid_fn, mid_init)
    # the two lines
    x_l, x_r = xs[0] - 0.75, xs[-1] + 0.75
    xc, length, th = (x_l + x_r) / 2, x_r - x_l, 0.07
    z_med = sorted(vals)[mid] * k
    z_avg0, z_avg1 = sum(vals) / n * k, sum(after) / n * k
    y_med, y_avg = -w / 2 - 0.10, -w / 2 - 0.20
    med = s3.box(length, th, th, s3.mat("green", 0.0, 0.4, 2.4), loc=(xc, y_med, z_med - th / 2), bevel=0)
    avg = s3.box(length, th, th, s3.mat("white", 0.0, 0.4, 2.4), loc=(xc, y_avg, z_avg0 - th / 2), bevel=0)
    K.anim.pop(med, t_mid, 0.35)
    K.anim.pop(avg, K.T(at["avg"]) + 0.05, 0.35)
    # the top paycheck jumps, and the average follows it (same easing: the average is linear in that paycheck)
    top = cols[-1][0]
    ratio = jump / vals[-1]
    t_jump = K.T(at["jump"]) - 0.1

    def jump_fn(p):
        q = s3.ease_io(p)
        top.scale = (1, 1, 1 + (ratio - 1) * q)

    def rise_init():
        avg.location = (xc, y_avg, z_avg0 - th / 2)

    def rise_fn(p):
        q = s3.ease_io(p)
        avg.location = (xc, y_avg, z_avg0 - th / 2 + (z_avg1 - z_avg0) * q)
    K.anim.add(t_jump, 0.9, jump_fn)
    K.anim.add(t_jump, 0.9, rise_fn, rise_init)
    anchors = {"mid_top": (xs[mid], 0, z_med), "tall_top": (xs[-1], 0, jump * k), "med_end": (x_r, y_med, z_med),
               "avg_end": (x_r, y_avg, z_avg1), "base_mid": (xs[mid], -w / 2, 0)}
    return {"cam": _cam(), "anchors": anchors}


# ------------------------------------------------------------------ thumbnail still
def _text(body, loc, size, color="white", emit=1.0):
    cu = bpy.data.curves.new("label", "FONT")
    cu.body = body
    cu.font = bpy.data.fonts.load(str(ROOT / "assets" / "fonts" / "ArchivoBlack-Regular.ttf"), check_existing=True)
    cu.size = size
    cu.extrude = 0.05
    cu.align_x = "CENTER"
    o = bpy.data.objects.new("label", cu)
    s3.link(o, "props")
    o.location = loc
    o.rotation_euler = (math.radians(90 - PITCH), 0, math.radians(-YAW))  # upright, facing the camera
    cu.materials.append(s3.mat(color, 0.0, 0.5, emit))
    return o


def thumb(K):
    """Thumbnail still (no animation): the seven age columns on the right two thirds, the tallest one green with
    its yearly figure above it (weekly median x 52, nearest $100, computed here from the spec's rows). The left
    side is left free for the headline (thumbnail.py, long-form poster)."""
    spec = json.loads((HERE / "spec.json").read_text())
    rows = next(s for s in spec["scenes"] if s["id"] == "ages")["rows"]
    s3.floor(fade=(52.0, 76.0), grid=0)
    s3.studio(target=(0, 0, 3.6), s=2.4)
    full, w, gap = 8.2, 1.5, 2.0
    vmax = max(r["value"] for r in rows)
    n = len(rows)
    for i, r in enumerate(rows):
        x = (i - (n - 1) / 2) * gap
        h = full * r["value"] / vmax
        peak = r["value"] == vmax
        s3.box(w, w, h, s3.mat("green" if peak else "gold", 0.0, 0.4, 0.5 if peak else 0.3), loc=(x, 0, 0), bevel=0.05)
        if peak:
            yearly = int(round(r["value"] * 52, -2))
            _text(f"${yearly:,}", (x, -w / 2, h + 0.8), 1.6)
            _text("AGES " + r["label"], (x, -w / 2, h + 2.6), 0.86, "gold", 0.9)
    return {"cam": _cam(x=-6.29, ortho=26.5, base_row=640, rows=720)}


THUMB = thumb  # render3d.py --thumb draws this once (1280x720 for long-form) into build/thumb_plate.png

PLATES = {"agebars": agebars, "agebuild": agebuild, "sexbars": sexbars, "ladder": ladder, "lineup": lineup}
