"""3D plates (Blender scenes) for this episode. Each function builds one scene with the
kit in pipeline/scene3d.py, registers its animation on K.anim and returns the camera and
the 3D points the 2D labels are pinned to. Chart sizes come from spec.json scene["rows"],
so the number gate (verify.py) sees every plotted value.

K.sc = this scene's entry in spec.json, K.T(ref) = time of a narration word, K.t0/K.t1 = scene window.
Colours used all through: lower income = steel blue, middle income = gold, upper income = green.
"""
import math

import scene3d as s3

LETTERS = "abcdefghij"
ROOF = {"gold": "#B87F00", "green": "#178F4E", "steel": "#3B4F84"}


def _house(loc, s, color, body_mat=None, detail=True):
    body = body_mat or (s3.mat("steel", 0.0, 0.55, 0.06) if color == "steel" else s3.mat(color, 0.25, 0.4, 0.3))
    return s3.house(loc, s, detail=detail, body_mat=body, roof_mat=s3.mat(ROOF[color], 0.25, 0.42, 0.12))


def _pawn(loc, s=1.0, color="gold", material=None):
    """A simple game-piece person: cone body and a round head."""
    r = s3.root("pawn", loc, s)
    m = material or s3.mat(color, 0.15, 0.42, 0.22)
    s3.cyl(0.27, 0.66, m, parent=r, bevel=0.03, r2=0.1)
    s3.sphere(0.2, m, loc=(0, 0, 0.84), parent=r)
    return r


def _podium(glow_name="midhouse"):
    """Three steps with a home on each: lower, middle, upper. An illustration, not a chart."""
    xs, hs, sizes, cols = (-2.35, 0.0, 2.35), (0.45, 0.95, 1.45), (1.2, 1.5, 1.8), ("steel", "gold", "green")
    anchors, glow, houses = {}, None, []
    for i, x in enumerate(xs):
        s3.pedestal((x, 0, 0), 1.05, hs[i])
        if i == 1:
            glow = s3.own_mat("gold", 0.25, 0.4, 0.3, glow_name)
            houses.append(_house((x, 0, hs[i]), sizes[i], cols[i], body_mat=glow))
        else:
            houses.append(_house((x, 0, hs[i]), sizes[i], cols[i]))
        anchors["over_" + LETTERS[i]] = (x, 0, hs[i] + sizes[i] * 1.1)
        anchors["under_" + LETTERS[i]] = (x, -1.15, 0)
    return anchors, glow, houses


def podium(K):
    """Hook: lower, middle and upper as three steps. Everything is on screen from the first frame."""
    s3.floor()
    s3.studio(target=(0, 0, 1.2), s=1.3)
    anchors, glow, houses = _podium()
    tgt1 = (0, 0, 2.05)
    loc1 = s3.cam_pose(tgt1, 17.8, 12)
    tgt0 = (0, 0, 2.2)
    loc0 = s3.cam_pose(tgt0, 19.4, 14.5)
    cam = s3.camera(loc1, tgt1, lens=40)
    K.anim.cam(cam, K.t0, 1.6, loc0, tgt0, loc1, tgt1)
    # each home answers its own words: lower line, the middle band, upper line; then a wave on the question
    K.anim.bump(houses[0], K.T("0:fifty-eight") - 0.05, 0.4, 0.13)
    K.anim.glow(glow, K.T("0:to") - 0.05, 0.8, 0.3, 0.6, peak=2.0)
    K.anim.bump(houses[2], K.T("0:one") - 0.05, 0.4, 0.13)
    for i, h in enumerate(houses):
        K.anim.bump(h, K.T("1") + 0.05 + 0.28 * i, 0.4, 0.13)
    return {"cam": cam, "anchors": anchors}


def median_row(K):
    """Seven homes lined up from lowest to highest income (an illustration); the one in the exact middle,
    the median, steps forward in gold."""
    s3.floor()
    s3.studio(target=(0, 0, 0.4), s=1.3)
    body_d, roof_d = s3.mat("steel", 0.0, 0.55, 0.06), s3.mat(ROOF["steel"], 0.0, 0.6)
    for i in range(7):
        if i == 3:
            continue
        h = s3.house(((i - 3) * 1.0, 0.95, 0), 0.6 + 0.07 * i, body_mat=body_d, roof_mat=roof_d)
        K.anim.pop(h, K.t0 + 0.04 + 0.05 * i, 0.4)
    glow = s3.own_mat("gold", 0.25, 0.4, 0.3, "medhouse")
    ped = s3.pedestal((0, -0.9, 0), 1.1, 0.16)
    K.anim.pop(ped, K.t0 + 0.04, 0.4)
    mh = s3.house((0, -0.9, 0.16), 1.55, body_mat=glow, roof_mat=s3.mat(ROOF["gold"], 0.25, 0.42, 0.12))
    K.anim.pop(mh, K.T("2:median") - 0.12, 0.45)
    K.anim.glow(glow, K.T("2:eighty-seven") - 0.05, 0.8, 0.3, 0.55, peak=1.8)
    tgt = (0, 0, 1.0)
    cam = s3.camera(s3.cam_pose(tgt, 14.6, 20), tgt, lens=40)
    return {"cam": cam, "anchors": {"center_over": (0, -0.9, 1.95), "center_front": (0, -2.05, 0), "row_over": (0, 0.95, 1.1)}}


def rulebars(K):
    """Two-thirds of the median, the median, double the median: three floor bars (orthographic, lengths to scale)."""
    s3.floor(grid=0)
    s3.studio(target=(0, 0, 0.2), s=1.25)
    rows = K.sc["rows"]
    vmax = max(r["value"] for r in rows)
    x0, full, dep, hgt, gap = -3.65, 4.9, 0.78, 0.5, 1.9
    times = (K.T("3:two-thirds") - 0.12, K.t0 + 0.1, K.T("3:double") - 0.12)
    anchors = {}
    n = len(rows)
    for i, r in enumerate(rows):
        y = ((n - 1) / 2 - i) * gap
        L = full * r["value"] / vmax
        verts = [(0, -dep / 2, 0), (L, -dep / 2, 0), (L, dep / 2, 0), (0, dep / 2, 0),
                 (0, -dep / 2, hgt), (L, -dep / 2, hgt), (L, dep / 2, hgt), (0, dep / 2, hgt)]
        faces = [(0, 3, 2, 1), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)]
        b = s3.mesh_obj("bar", verts, faces, s3.mat(r["color"], 0.0, 0.4, 0.3), loc=(x0, y, 0), bevel=0.035)
        K.anim.grow(b, times[i], 0.6, axis=0)
        anchors["start_" + LETTERS[i]] = (x0, y + dep / 2, hgt)
        anchors["end_" + LETTERS[i]] = (x0 + L, y, hgt)
    tgt = (0, 0, 0)
    cam = s3.camera(s3.cam_pose(tgt, 30, 52), tgt, ortho=8.6)
    return {"cam": cam, "anchors": anchors}


def donut3(K):
    """Share of adults in each income tier: a ring split to the plotted percentages (orthographic)."""
    s3.floor(grid=2.0)
    s3.studio(target=(0, 0, 0.3), s=1.15)
    rows = K.sc["rows"]  # lower, middle, upper
    track = s3.arc(1.5, 2.75, 0.14, 0, 2 * math.pi, s3.mat("ped", 0.0, 0.5), loc=(0, 0, 0), coll="set")
    K.anim.pop(track, K.t0 + 0.03, 0.4)
    cols = ("steel", "gold", "green")
    words = ("4:three", "4:half", "4:two")
    hts = (0.26, 0.4, 0.3)
    a = math.pi / 2
    anchors = {}
    for k in (1, 0, 2):  # clockwise from the top: middle (spoken first), lower, upper
        a1 = a - 2 * math.pi * rows[k]["value"] / 100.0
        seg = s3.arc(1.5, 2.75, hts[k], 0, 1, s3.mat(cols[k], 0.0, 0.4, 0.45), loc=(0, 0, 0.14))
        K.anim.sweep(seg, K.T(words[k]) - 0.1, 0.7, a, a1)
        am = (a + a1) / 2
        anchors["mid_" + "lmu"[k]] = (2.12 * math.cos(am), 2.12 * math.sin(am), 0.14 + hts[k])
        a = a1
    tgt = (0, 0, 0.2)
    cam = s3.camera(s3.cam_pose(tgt, 30, 47), tgt, ortho=7.9)
    anchors.update(center=(0, 0, 0.2), top=(0, 2.75, 0), bottom=(0, -2.75, 0))
    return {"cam": cam, "anchors": anchors}


def sizes(K):
    """Household size moves the lines: one person on the left, a family of four on the right."""
    s3.floor()
    s3.studio(target=(0, 0, 0.8), s=1.1)
    xs = (-1.9, 1.9)
    anchors = {}
    for i, x in enumerate(xs):
        ped = s3.pedestal((x, 0, 0), 1.45, 0.24)
        K.anim.pop(ped, K.t0 + 0.04 + 0.1 * i, 0.4)
        anchors["under_" + LETTERS[i]] = (x, -1.7, 0.0)
        anchors["over_" + LETTERS[i]] = (x, 0, 2.15)
    single = _pawn((xs[0], 0, 0.24), 1.5, "gold")
    K.anim.pop(single, K.T("5:single") - 0.12, 0.42)
    fam = ((-0.62, 0.28, 1.45), (0.62, 0.28, 1.45), (-0.28, -0.6, 0.95), (0.46, -0.66, 0.8))
    for j, (dx, dy, s) in enumerate(fam):
        p = _pawn((xs[1] + dx, dy, 0.24), s, "green")
        K.anim.pop(p, K.T("5:family") - 0.12 + 0.08 * j, 0.42)
    tgt = (0, -0.1, 1.25)
    cam = s3.camera(s3.cam_pose(tgt, 15.8, 22), tgt, lens=40)
    return {"cam": cam, "anchors": anchors}


def poverty(K):
    """Ten people; about one in ten (10.2%) lives below the official poverty line and turns red."""
    s3.floor()
    s3.studio(target=(0, 0, 0.5), s=1.25)
    xs, ys = (-3.2, -1.6, 0.0, 1.6, 3.2), (1.25, -1.05)
    grey = s3.mat("steel", 0.0, 0.5, 0.08)
    sp = s3.own_mat("steel", 0.0, 0.5, 0.08, "poor")
    k = 0
    for j, y in enumerate(ys):
        for i, x in enumerate(xs):
            special = j == 1 and i == 0
            p = _pawn((x, y, 0), 1.3, material=sp if special else grey)
            K.anim.pop(p, K.t0 + 0.03 + 0.035 * k, 0.4)
            k += 1
    b = sp.node_tree.nodes["Principled BSDF"]
    c0, c1 = s3.lin("steel"), s3.lin("red")

    def init():
        b.inputs["Base Color"].default_value = c0
        b.inputs["Emission Color"].default_value = c0
        b.inputs["Emission Strength"].default_value = 0.08

    def fn(p):
        q = s3.ease_out(p)
        col = tuple(c0[i] + (c1[i] - c0[i]) * q for i in range(4))
        b.inputs["Base Color"].default_value = col
        b.inputs["Emission Color"].default_value = col
        b.inputs["Emission Strength"].default_value = 0.08 + 0.75 * q
    t = K.T("6:one") - 0.1
    K.anim.add(t, 0.6, fn, init)
    ring = s3.arc(0.62, 0.76, 0.05, 0, 2 * math.pi, s3.mat("red", 0.0, 0.4, 2.0), loc=(xs[0], ys[1], 0.01))
    K.anim.pop(ring, t + 0.05, 0.45)
    tgt = (0, 0.1, 1.15)
    cam = s3.camera(s3.cam_pose(tgt, 19.6, 30), tgt, lens=40)
    return {"cam": cam, "anchors": {"special_over": (xs[0], ys[1], 1.5), "special_front": (xs[0], ys[1] - 0.85, 0.0),
                                    "back_mid": (0, ys[0], 1.6), "front_mid": (0, ys[1] - 0.95, 0.0)}}


def _tower(loc, w, d, h, body, win):
    """Tower whose height is exactly h (no cap), so three of them side by side are to scale."""
    r = s3.root("tower", loc)
    s3.box(w, d, h, s3.mat(body, 0.7, 0.28), parent=r)
    wm = s3.mat(win, 0.0, 0.4, 2.0)
    z = 0.2
    while z < h - 0.14:
        s3.box(w + 0.012, d + 0.012, 0.085, wm, loc=(0, 0, z), parent=r, bevel=0)
        z += 0.34
    return r


def skyline(K):
    """10th percentile, median and 90th percentile of household income as three towers (orthographic, heights to scale)."""
    s3.floor(fade=(52.0, 76.0))
    s3.studio(target=(0, 0, 2.4), s=1.5)
    rows = K.sc["rows"]
    vmax = max(r["value"] for r in rows)
    full = 5.4
    xs = (-2.5, 0.0, 2.5)
    looks = (("glass", "warm"), ("glass", "warm"), ("gold", "white"))
    anchors = {}
    for i, r in enumerate(rows):
        h = full * r["value"] / vmax
        t = _tower((xs[i], 0, 0), 1.3, 1.3, h, *looks[i])
        K.anim.grow(t, K.t0 + 0.05 + 0.18 * i, 0.8, axis=2)
        anchors["top_" + LETTERS[i]] = (xs[i], 0, h)
        anchors["base_" + LETTERS[i]] = (xs[i], -0.65, 0)
    tgt = (0, 0, 1.95)
    cam = s3.camera(s3.cam_pose(tgt, 60, 10), tgt, ortho=9.4)
    return {"cam": cam, "anchors": anchors}


def fifths(K):
    """Five equal groups of households and the share of all household income each one receives (orthographic, to scale)."""
    s3.floor(grid=0)
    s3.studio(target=(0, 0, 1.8), s=1.2)
    rows = K.sc["rows"]
    vmax = max(r["value"] for r in rows)
    n, width, spacing, full = len(rows), 1.12, 1.5, 4.5
    anchors = {}
    t0 = K.T("7") + 0.1
    for i, r in enumerate(rows):
        x = (i - (n - 1) / 2) * spacing
        h = full * r["value"] / vmax
        m = s3.own_mat(r["color"], 0.0, 0.4, 0.22, "bar_" + LETTERS[i])
        b = s3.box(width, width, h, m, loc=(x, 0, 0), bevel=0.04)
        K.anim.grow(b, t0 + 0.16 * i, 0.5, axis=2)
        if i == n - 1:
            K.anim.glow(m, K.T("7:fifty-two") - 0.05, 0.7, 0.22, 0.6, peak=1.8)
        anchors["top_" + LETTERS[i]] = (x, 0, h)
        anchors["base_" + LETTERS[i]] = (x, -width / 2, 0)
    tgt = (0.35, 0, full * 0.42)
    cam = s3.camera(s3.cam_pose(tgt, 30, 24, 20), tgt, ortho=8.9)
    return {"cam": cam, "anchors": anchors}


def thumb(K):
    """Thumbnail still (no animation): the three steps (lower, middle, upper) with a home on each,
    framed low in a 9:16 picture so the headline has the upper half."""
    s3.floor()
    s3.studio(target=(0, 0, 1.2), s=1.3)
    _podium("thumbhouse")  # returns anchors, glow material, houses (not needed for a still)
    tgt = (0, 0, 4.35)
    cam = s3.camera(s3.cam_pose(tgt, 16.8, 14), tgt, lens=40)
    return {"cam": cam}


THUMB = thumb  # render3d.py --thumb draws this once at 1080x1920 into build/thumb_plate.png

PLATES = {"podium": podium, "median_row": median_row, "rulebars": rulebars, "donut3": donut3, "sizes": sizes,
          "poverty": poverty, "skyline": skyline, "fifths": fifths}
