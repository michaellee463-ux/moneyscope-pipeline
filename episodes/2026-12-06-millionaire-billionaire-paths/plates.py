"""3D plates (Blender scenes) for this episode. Each function builds one scene with the
kit in pipeline/scene3d.py, registers its animation on K.anim and returns the camera and
the 3D points the 2D labels are pinned to. Chart heights come from spec.json scene["rows"],
so the number gate (verify.py) sees every plotted value.

K.sc = this scene's entry in spec.json, K.T(ref) = time of a narration word, K.t0/K.t1 = scene window.
"""
import math

import scene3d as s3

LETTERS = "abcdefghij"


def _gold_house(loc, s=1.0, detail=True, parent=None, body_mat=None):
    return s3.house(loc, s, parent=parent, detail=detail,
                    body_mat=body_mat or s3.mat("gold", 0.25, 0.4, 0.3), roof_mat=s3.mat("#B87F00", 0.25, 0.42, 0.12))


def field(K):
    """Hook: a neighbourhood of homes, one in five is gold (a millionaire household)."""
    s3.floor(fade=(30.0, 62.0), grid=2.1)
    glow = s3.own_mat("gold", 0.25, 0.4, 0.45, "goldhouse")
    roof_g = s3.mat("#B87F00", 0.25, 0.42, 0.2)
    body_d, roof_d = s3.mat("#3B4F84", 0.0, 0.6), s3.mat("#2B3B68", 0.0, 0.6)
    pick = [1, 3, 0, 4, 2, 0, 3, 1, 4, 2, 1, 3, 0, 4]
    for r in range(14):
        for c in range(5):
            g = pick[r] == c
            s3.house(((c - 2) * 2.1, r * 2.35, 0), 1.0, detail=r < 6, body_mat=glow if g else body_d, roof_mat=roof_g if g else roof_d)
    s3.studio(target=(0, 6, 0), s=1.7)
    loc0, tgt0 = (0, -16.5, 13.0), (0, 8.0, 0.0)
    loc1, tgt1 = (0, -10.0, 6.4), (0, 6.0, 0.2)
    cam = s3.camera(loc1, tgt1, lens=35)
    K.anim.cam(cam, K.t0, 2.7, loc0, tgt0, loc1, tgt1)
    K.anim.glow(glow, K.T("0:about") - 0.05, 0.8, 0.45, 1.0, peak=2.6)
    return {"cam": cam, "anchors": {}}


def lots_three(K):
    """Three millionaire homes; only one of them has a business on its lot."""
    s3.floor()
    s3.studio(target=(0, 0, 0.4), s=1.0)
    xs = (-2.2, 0.0, 2.2)
    anchors = {}
    for i, x in enumerate(xs):
        h = _gold_house((x, 1.25, 0), 1.45)
        K.anim.pop(h, K.t0 + 0.05 + 0.12 * i, 0.42)
        s3.pad((x, -1.3, 0), 1.8, 1.5)
        anchors["house_" + LETTERS[i]] = (x, 1.25, 1.75)
        anchors["pad_" + LETTERS[i]] = (x, -1.3, 0.35)
        anchors["front_" + LETTERS[i]] = (x, -2.2, 0.0)
    sh = s3.shop((xs[0], -1.3, 0.06), 1.3)
    K.anim.pop(sh, K.T("2:business") - 0.15, 0.45)
    tgt = (0, -0.3, 0.45)
    cam = s3.camera(s3.cam_pose(tgt, 14.9, 33), tgt, lens=40)
    return {"cam": cam, "anchors": anchors}


def _ten(K, special=None):
    xs = (-3.4, -1.7, 0.0, 1.7, 3.4)
    ys = (1.45, -1.05)
    out = []
    for j, y in enumerate(ys):
        for i, x in enumerate(xs):
            k = j * 5 + i
            h = _gold_house((x, y, 0), 1.0)
            K.anim.pop(h, K.t0 + 0.03 + 0.035 * k, 0.4)
            out.append((h, x, y))
    return out, xs, ys


def lots_ten(K):
    """Ten millionaire homes; for one of them the business is the biggest asset."""
    s3.floor()
    s3.studio(target=(0, 0, 0.4), s=1.2)
    lots, xs, ys = _ten(K)
    h, x, y = lots[8]
    t = K.T("2:one") - 0.12
    K.anim.unpop(h, t, 0.22)
    sh = s3.shop((x, y, 0), 1.3, body="green")
    K.anim.pop(sh, t + 0.12, 0.45)
    ring = s3.arc(1.0, 1.16, 0.05, 0, 2 * math.pi, s3.mat("green", 0.0, 0.4, 2.2), loc=(x, y, 0.01))
    K.anim.pop(ring, t + 0.12, 0.45)
    tgt = (0, 0.1, 0.3)
    cam = s3.camera(s3.cam_pose(tgt, 19.4, 35), tgt, lens=40)
    return {"cam": cam, "anchors": {"special": (x, y, 1.35), "special_front": (x, y - 0.95, 0.0), "back_mid": (0, ys[0], 1.4),
                                    "front_mid": (0, ys[1] - 0.9, 0.0)}}


def gifts(K):
    """Ten millionaire homes; about half of them received an inheritance or a large gift (a gift box)."""
    s3.floor()
    s3.studio(target=(0, 0, 0.4), s=1.2)
    lots, xs, ys = _ten(K)
    t = K.T("3:received") - 0.1
    for k in range(5):
        _, x, y = lots[k]
        g = s3.gift((x, y, 1.3), 1.2)
        g.rotation_euler = (0, 0, 0.35)
        K.anim.pop(g, t + 0.06 * k, 0.42)
    tgt = (0, 0.1, 0.5)
    cam = s3.camera(s3.cam_pose(tgt, 19.8, 33, 9), tgt, lens=40)
    return {"cam": cam, "anchors": {"back_mid": (0, ys[0], 2.0), "front_mid": (0, ys[1] - 0.95, 0.0),
                                    "front_left": (xs[0], ys[1] - 0.95, 0.0), "front_right": (xs[4], ys[1] - 0.95, 0.0)}}


def duo(K):
    """What most millionaire households share: a home and a retirement account (nest egg)."""
    s3.floor()
    s3.studio(target=(0, 0, 0.7), s=1.0)
    xs = (-1.55, 1.55)
    anchors = {}
    for i, x in enumerate(xs):
        p = s3.pedestal((x, 0, 0), 1.2, 0.24)
        K.anim.pop(p, K.t0 + 0.04 + 0.1 * i, 0.4)
        anchors["under_" + LETTERS[i]] = (x, -1.4, 0.0)
        anchors["over_" + LETTERS[i]] = (x, 0, 2.3)
    anchors["mid_over"] = (0, 0, 2.3)
    anchors["mid_under"] = (0, -1.4, 0.0)
    h = _gold_house((xs[0], 0, 0.24), 1.5)
    K.anim.pop(h, K.T("4:home") - 0.12, 0.42)
    ne = s3.root("nestegg", (xs[1], 0, 0.24), 1.45)
    s3.nest(parent=ne)
    s3.egg((0, 0, 0.1), 0.4, parent=ne)
    K.anim.pop(ne, K.T("4:retirement") - 0.1, 0.42)
    tgt = (0, -0.1, 0.8)
    cam = s3.camera(s3.cam_pose(tgt, 14.6, 24), tgt, lens=40)
    return {"cam": cam, "anchors": anchors}


def rings(K):
    """Two ring gauges that fill to the plotted percentages (home, retirement accounts)."""
    s3.floor(grid=2.0)
    s3.studio(target=(0, 0, 0.3), s=1.1)
    rows = K.sc["rows"]
    xs = (-2.1, 2.1)
    cols = ("gold", "green")
    words = ("5", "5:eighty-seven")
    anchors = {}
    for i, x in enumerate(xs):
        track = s3.arc(1.22, 1.72, 0.1, 0, 2 * math.pi, s3.mat("ped", 0.0, 0.5), loc=(x, 0, 0), coll="set")
        K.anim.pop(track, K.t0 + 0.03 + 0.1 * i, 0.4)
        val = s3.arc(1.22, 1.72, 0.16, 0, 1, s3.mat(cols[i], 0.0, 0.4, 0.9), loc=(x, 0, 0.1))
        a0 = math.pi / 2
        K.anim.sweep(val, K.T(words[i]) + 0.02, 1.0, a0, a0 - 2 * math.pi * rows[i]["value"] / 100.0)
        anchors["top_" + LETTERS[i]] = (x, 1.72, 0.0)
        anchors["bottom_" + LETTERS[i]] = (x, -1.72, 0.0)
        anchors["mid_" + LETTERS[i]] = (x, 0, 0.6)
    h = _gold_house((xs[0], 0.1, 0), 1.25)
    K.anim.pop(h, K.t0 + 0.08, 0.42)
    ne = s3.root("nestegg", (xs[1], 0.05, 0), 1.25)
    s3.nest(parent=ne)
    s3.egg((0, 0, 0.1), 0.4, parent=ne)
    K.anim.pop(ne, K.t0 + 0.18, 0.42)
    tgt = (0, 0, 0.3)
    cam = s3.camera(s3.cam_pose(tgt, 30, 40), tgt, ortho=8.6)
    return {"cam": cam, "anchors": anchors}


def hbars(K):
    """Horizontal bar chart on the floor (orthographic, so lengths are exactly to scale)."""
    s3.floor(grid=0)
    s3.studio(target=(0, 0, 0.2), s=1.25)
    rows = K.sc["rows"]
    vmax = max(r["value"] for r in rows)
    x0, full, dep, hgt, gap = -3.95, 6.3, 0.56, 0.4, 1.42
    anchors = {}
    t = K.T("5:and") - 0.05
    n = len(rows)
    for i, r in enumerate(rows):
        y = ((n - 1) / 2 - i) * gap
        L = full * r["value"] / vmax
        verts = [(0, -dep / 2, 0), (L, -dep / 2, 0), (L, dep / 2, 0), (0, dep / 2, 0),
                 (0, -dep / 2, hgt), (L, -dep / 2, hgt), (L, dep / 2, hgt), (0, dep / 2, hgt)]
        faces = [(0, 3, 2, 1), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)]
        m = s3.own_mat(r["color"], 0.0, 0.4, 0.22, "bar_" + LETTERS[i])
        b = s3.mesh_obj("bar", verts, faces, m, loc=(x0, y, 0), bevel=0.035)
        K.anim.grow(b, t + 0.07 * i, 0.6, axis=0)
        if r.get("flash"):
            K.anim.glow(m, K.T("5:six") - 0.05, 0.7, 0.22, 0.55, peak=1.6)
        anchors["start_" + LETTERS[i]] = (x0, y + dep / 2, hgt)
        anchors["end_" + LETTERS[i]] = (x0 + L, y, hgt)
    tgt = (0, 0, 0)
    cam = s3.camera(s3.cam_pose(tgt, 30, 52), tgt, ortho=9.7)
    return {"cam": cam, "anchors": anchors}


def eggs(K):
    """Three nests; one of the three holds a big golden egg (a million in retirement accounts)."""
    s3.floor()
    s3.studio(target=(0, 0, 0.6), s=1.0)
    xs = (-2.3, 0.0, 2.3)
    anchors = {}
    silver = s3.mat("#B9C4DC", 0.6, 0.35, 0.05)
    small = []
    for i, x in enumerate(xs):
        n = s3.nest((x, 0, 0), 1.25)
        K.anim.pop(n, K.t0 + 0.04 + 0.09 * i, 0.4)
        e = s3.egg((x, 0, 0.14), 0.3, material=silver)
        K.anim.pop(e, K.t0 + 0.16 + 0.09 * i, 0.4)
        small.append(e)
        anchors["under_" + LETTERS[i]] = (x, -1.05, 0.0)
        anchors["over_" + LETTERS[i]] = (x, 0, 1.3)
    t = K.T("6:one") - 0.1
    K.anim.unpop(small[1], t, 0.2)
    gm = s3.own_mat("gold", 1.0, 0.28, 0.2, "bigegg")
    big = s3.egg((xs[1], 0, 0.14), 0.66, material=gm)
    K.anim.pop(big, t + 0.1, 0.5)
    K.anim.glow(gm, t + 0.1, 0.7, 0.2, 0.3, peak=1.2)
    anchors["over_big"] = (xs[1], 0, 2.15)
    tgt = (0, -0.1, 0.8)
    cam = s3.camera(s3.cam_pose(tgt, 15.2, 22), tgt, lens=40)
    return {"cam": cam, "anchors": anchors}


def _vbars(K, t_start, stagger, dur, width, spacing, full, yaw, ortho, pitch=24):
    rows = K.sc["rows"]
    vmax = max(r["value"] for r in rows)
    n = len(rows)
    anchors, objs = {}, []
    for i, r in enumerate(rows):
        x = (i - (n - 1) / 2) * spacing
        h = full * r["value"] / vmax
        b = s3.box(width, width, h, s3.mat(r["color"], 0.0, 0.4, 0.22), loc=(x, 0, 0), bevel=0.04)
        K.anim.grow(b, t_start + stagger * i, dur, axis=2)
        anchors["top_" + LETTERS[i]] = (x, 0, h)
        anchors["base_" + LETTERS[i]] = (x, -width / 2, 0)
        objs.append((b, x, h))
    tgt = (0, 0, full * 0.42)
    cam = s3.camera(s3.cam_pose(tgt, 30, pitch, yaw), tgt, ortho=ortho)
    return cam, anchors, objs


def agebars(K):
    """Share of each age group that is a millionaire household (vertical bars, orthographic)."""
    s3.floor(grid=0)
    s3.studio(target=(0, 0, 1.6), s=1.15)
    cam, anchors, _ = _vbars(K, K.T("7") + 0.12, 0.13, 0.55, 0.92, 1.28, 4.3, 20, 8.6)
    return {"cam": cam, "anchors": anchors}


def stairs(K):
    """Business ownership climbs with net worth; a shop lands on the top step."""
    s3.floor(grid=0)
    s3.studio(target=(0, 0, 1.8), s=1.2)
    cam, anchors, objs = _vbars(K, K.T("8") + 0.05, 0.3, 0.5, 1.12, 1.5, 4.5, 20, 8.9)
    _, x, h = objs[-1]
    sh = s3.shop((x, 0.05, h), 0.86)
    K.anim.pop(sh, K.T("8:own") - 0.12, 0.45)
    return {"cam": cam, "anchors": anchors}


def towers(K):
    """The very top: a skyline of towers rising."""
    s3.floor()
    s3.studio(target=(0, 0, 2.5), s=1.5)
    hs = (2.3, 3.6, 4.9, 6.3, 4.4, 3.1, 2.0)
    for i, h in enumerate(hs):
        x = (i - 3) * 1.3
        gold = i == 3
        t = s3.tower((x, 0.9 if i % 2 else 0.0, 0), 1.0, 1.0, h, body="gold" if gold else "glass", win="warm" if not gold else "white")
        K.anim.grow(t, K.t0 + 0.05 + 0.07 * abs(i - 3), 0.75, axis=2)
    tgt = (0, 0, 3.2)
    cam = s3.camera(s3.cam_pose(tgt, 21.5, 9), tgt, lens=40)
    return {"cam": cam, "anchors": {"top": (0, 0, 6.5), "base": (0, -0.8, 0)}}


def donut(K):
    """Self-made share vs heirs: a 3D ring split to the plotted percentages."""
    s3.floor(grid=2.0)
    s3.studio(target=(0, 0, 0.3), s=1.15)
    rows = K.sc["rows"]
    f = rows[0]["value"] / 100.0
    track = s3.arc(1.5, 2.75, 0.14, 0, 2 * math.pi, s3.mat("ped", 0.0, 0.5), loc=(0, 0, 0), coll="set")
    K.anim.pop(track, K.t0 + 0.03, 0.4)
    a0 = math.pi / 2
    a1 = a0 - 2 * math.pi * f
    g = s3.arc(1.5, 2.75, 0.42, 0, 1, s3.mat("green", 0.0, 0.4, 0.5), loc=(0, 0, 0.14))
    K.anim.sweep(g, K.T("10") + 0.02, 1.0, a0, a1)
    h = s3.arc(1.5, 2.75, 0.26, 0, 1, s3.mat("gold", 0.3, 0.38, 0.4), loc=(0, 0, 0.14))
    K.anim.sweep(h, K.T("10:and#2") - 0.05, 0.6, a1, a0 - 2 * math.pi)
    am, bm = (a0 + a1) / 2, (a1 + a0 - 2 * math.pi) / 2
    tgt = (0, 0, 0.2)
    cam = s3.camera(s3.cam_pose(tgt, 30, 47), tgt, ortho=7.9)
    return {"cam": cam, "anchors": {"center": (0, 0, 0.2), "self_mid": (2.12 * math.cos(am), 2.12 * math.sin(am), 0.56),
                                    "heir_mid": (2.12 * math.cos(bm), 2.12 * math.sin(bm), 0.4),
                                    "top": (0, 2.75, 0), "bottom": (0, -2.75, 0)}}


def pattern(K):
    """Ordinary assets (home + nest egg) vs owning a business (tower). Each label sits above its object."""
    s3.floor()
    s3.studio(target=(0, 0, 1.4), s=1.2)
    pl = s3.pedestal((-2.2, 0, 0), 2.0, 0.22)
    pr = s3.pedestal((2.2, 0, 0), 1.3, 0.22)
    K.anim.pop(pl, K.t0 + 0.05, 0.4)
    K.anim.pop(pr, K.t0 + 0.15, 0.4)
    h = _gold_house((-2.85, 0.4, 0.22), 1.6)
    ne = s3.root("nestegg", (-1.3, -0.6, 0.22), 1.3)
    s3.nest(parent=ne)
    s3.egg((0, 0, 0.1), 0.4, parent=ne)
    t = K.T("11:most") - 0.1
    K.anim.pop(h, t, 0.42)
    K.anim.pop(ne, t + 0.14, 0.42)
    tw = s3.tower((2.2, 0, 0.22), 1.4, 1.4, 4.0, body="gold", win="white")
    K.anim.grow(tw, K.T("11:biggest") - 0.1, 0.9, axis=2)
    tgt = (-0.35, 0, 2.3)
    cam = s3.camera(s3.cam_pose(tgt, 18.6, 14), tgt, lens=40)
    return {"cam": cam, "anchors": {"left_under": (-2.2, -2.1, 0), "right_under": (2.2, -1.45, 0),
                                    "left_over": (-2.2, 0, 2.3), "right_over": (2.2, 0, 4.5)}}


def thumb(K):
    """Thumbnail still (no animation): the three places the money sits. A gold home, a golden nest egg
    (retirement accounts) and a gold tower (a business), each on its own pedestal, framed low in a 9:16
    picture so the headline has the upper half."""
    s3.floor()
    s3.studio(target=(0, 0, 1.4), s=1.2)
    s3.pedestal((-2.15, 0.3, 0), 1.35, 0.22)
    s3.pedestal((0.05, -0.9, 0), 1.05, 0.22)
    s3.pedestal((2.15, 0.3, 0), 1.05, 0.22)
    _gold_house((-2.15, 0.3, 0.22), 1.7)
    ne = s3.root("nestegg", (0.05, -0.9, 0.22), 1.5)
    s3.nest(parent=ne)
    s3.egg((0, 0, 0.1), 0.4, parent=ne)
    s3.tower((2.15, 0.3, 0.22), 1.3, 1.3, 3.4, body="gold", win="white")
    tgt = (-0.15, 0, 3.9)
    cam = s3.camera(s3.cam_pose(tgt, 15.0, 15), tgt, lens=40)
    return {"cam": cam}


THUMB = thumb  # render3d.py --thumb draws this once at 1080x1920 into build/thumb_plate.png

PLATES = {"field": field, "lots_three": lots_three, "lots_ten": lots_ten, "gifts": gifts, "duo": duo, "rings": rings,
          "hbars": hbars, "eggs": eggs, "agebars": agebars, "stairs": stairs, "towers": towers, "donut": donut, "pattern": pattern}
