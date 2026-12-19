"""3D plates (Blender scenes) for this episode. Each function builds one scene with the
kit in pipeline/scene3d.py, registers its animation on K.anim and returns the camera and
the 3D points the 2D labels are pinned to. Chart sizes come from spec.json scene["rows"],
so the number gate (verify.py) sees every plotted value.

K.sc = this scene's entry in spec.json, K.T(ref) = time of a narration word, K.t0/K.t1 = scene window.
Colours used all through: inheritances and gifts = gold, self-made / own saving = green, everything else = steel blue.
"""
import math

import scene3d as s3

LETTERS = "abcdefghij"


def _pawn(loc, s=1.0, color="gold", material=None):
    """A simple game-piece person: cone body and a round head."""
    r = s3.root("pawn", loc, s)
    m = material or s3.mat(color, 0.15, 0.42, 0.22)
    s3.cyl(0.27, 0.66, m, parent=r, bevel=0.03, r2=0.1)
    s3.sphere(0.2, m, loc=(0, 0, 0.84), parent=r)
    return r


def _coins(loc, s=1.0):
    """Two stacks of gold coins: a windfall."""
    r = s3.root("coins", loc, s)
    g = s3.mat("gold", 1.0, 0.3, 0.15)
    for dx, dy, k in ((-0.25, 0.08, 6), (0.3, -0.14, 3)):
        for j in range(k):
            s3.cyl(0.3, 0.085, g, loc=(dx + 0.025 * ((j * 7) % 3 - 1), dy + 0.02 * ((j * 5) % 3 - 1), j * 0.1),
                   parent=r, bevel=0.015)
    return r


def _nest_egg(loc, s=1.0, name="egg"):
    """A golden egg in a nest: money saved and invested over time."""
    r = s3.root("nestegg", loc, s)
    s3.nest((0, 0, 0), 1.0, parent=r)
    m = s3.own_mat("gold", 1.0, 0.3, 0.12, name)
    s3.egg((0, 0, 0.1), 0.4, material=m, parent=r)
    return r, m


def _paths(egg_name="egg"):
    """Three answers people give, one on each stand: a gift (inherited), a nest egg (self-made), coins (a windfall).
    An illustration, not a chart: the three stands are the same size."""
    xs, ph = (-2.3, 0.0, 2.3), 0.45
    for x in xs:
        s3.pedestal((x, 0, 0), 1.02, ph)
    g = s3.gift((xs[0], 0, ph), 2.0)
    n, _ = _nest_egg((xs[1], 0, ph), 1.25, egg_name)
    c = _coins((xs[2], 0, ph), 1.6)
    tops = (ph + 1.22, ph + 1.45, ph + 1.02)
    anchors = {}
    for i, x in enumerate(xs):
        anchors["over_" + LETTERS[i]] = (x, 0, tops[i])
        anchors["under_" + LETTERS[i]] = (x, -1.1, 0)
    return anchors, (g, n, c)


def paths(K):
    """Hook: inherited, self-made or a windfall. Everything is on screen from the first frame."""
    s3.floor()
    s3.studio(target=(0, 0, 1.0), s=1.3)
    anchors, props = _paths()
    tgt1 = (0, 0, 1.7)
    loc1 = s3.cam_pose(tgt1, 15.2, 13)
    tgt0 = (0, 0, 1.8)
    loc0 = s3.cam_pose(tgt0, 16.4, 14.6)
    cam = s3.camera(loc1, tgt1, lens=40)
    K.anim.cam(cam, K.t0, 1.6, loc0, tgt0, loc1, tgt1)
    for i, p in enumerate(props):  # a wave across the three answers on the question
        K.anim.bump(p, K.T("1") + 0.08 + 0.3 * i, 0.4, 0.13)
    return {"cam": cam, "anchors": anchors}


def poll(K):
    """What millionaires told The Harris Poll: three bars, heights to scale (orthographic)."""
    s3.floor(grid=0)
    s3.studio(target=(0, 0, 1.8), s=1.2)
    rows = K.sc["rows"]  # self-made, inherited, windfall
    vmax = max(r["value"] for r in rows)
    width, spacing, full = 1.5, 2.3, 5.0
    words = ("2:seventy-nine", "2:twelve", "2:five")
    anchors = {}
    for i, r in enumerate(rows):
        x = (i - 1) * spacing
        h = full * r["value"] / vmax
        s3.pad((x, 0, 0), width + 0.5, width + 0.5)
        m = s3.own_mat(r["color"], 0.0, 0.4, 0.22, "bar_" + LETTERS[i])
        b = s3.box(width, width, h, m, loc=(x, 0, 0), bevel=0.04)
        K.anim.grow(b, K.t0 + 0.12 + 0.2 * i, 0.55, axis=2)
        K.anim.glow(m, K.T(words[i]) - 0.05, 0.5, 0.22, 0.5, peak=1.7)  # each bar lights up on its own number
        anchors["top_" + LETTERS[i]] = (x, 0, h)
        anchors["base_" + LETTERS[i]] = (x, -width / 2 - 0.25, 0)
    tgt = (0.0, 0, full * 0.42)
    cam = s3.camera(s3.cam_pose(tgt, 30, 24, 20), tgt, ortho=9.6)
    return {"cam": cam, "anchors": anchors}


def halves(K):
    """Ten millionaire households in two groups of five (48.55% and 51.45% each round to five in ten): the five on
    the left have received an inheritance or a large gift and turn gold; the five on the right have received none."""
    s3.floor()
    s3.studio(target=(0, 0, 0.6), s=1.25)
    gx = (-1.9, 1.9)
    spots = ((-1.05, 0.7), (0.0, 0.7), (1.05, 0.7), (-0.6, -0.5), (0.6, -0.5))
    grey = s3.mat("steel", 0.0, 0.5, 0.08)
    gm = s3.own_mat("steel", 0.0, 0.5, 0.08, "gotone")
    k, right = 0, []
    for g, x0 in enumerate(gx):
        s3.pedestal((x0, 0.1, 0), 1.72, 0.14)
        for dx, dy in spots:
            p = _pawn((x0 + dx, dy, 0.14), 1.25, material=gm if g == 0 else grey)
            K.anim.pop(p, K.t0 + 0.03 + 0.035 * k, 0.4)
            if g == 1:
                right.append(p)
            k += 1
    b = gm.node_tree.nodes["Principled BSDF"]
    c0, c1 = s3.lin("steel"), s3.lin("gold")

    def init():
        b.inputs["Base Color"].default_value = c0
        b.inputs["Emission Color"].default_value = c0
        b.inputs["Emission Strength"].default_value = 0.08

    def fn(p):
        q = s3.ease_out(p)
        col = tuple(c0[i] + (c1[i] - c0[i]) * q for i in range(4))
        b.inputs["Base Color"].default_value = col
        b.inputs["Emission Color"].default_value = col
        b.inputs["Emission Strength"].default_value = 0.08 + 0.42 * q
    K.anim.add(K.T("3:half") - 0.1, 0.6, fn, init)
    gift = s3.gift((gx[0], -0.62, 0.14), 1.5)
    K.anim.pop(gift, K.T("3:inheritance") - 0.1, 0.45)
    for j, p in enumerate(right):  # the half with no inheritance answers its own words
        K.anim.bump(p, K.T("3:none") - 0.1 + 0.04 * j, 0.36, 0.14)
    tgt = (0, 0.1, 1.0)
    cam = s3.camera(s3.cam_pose(tgt, 15.8, 27), tgt, lens=40)
    anchors = {}
    for g, x0 in enumerate(gx):
        anchors["over_" + LETTERS[g]] = (x0, 0.7, 1.75)
        anchors["front_" + LETTERS[g]] = (x0, -1.72, 0.0)
    return {"cam": cam, "anchors": anchors}


def slice_(K):
    """Millionaire households' net worth as one column; the gold slice at the bottom is the part traced to
    inheritances and gifts (18.7%), the rest is everything else (orthographic, heights to scale)."""
    s3.floor(grid=0)
    s3.studio(target=(0, 0, 1.8), s=1.2)
    rows = K.sc["rows"]  # inheritances and gifts, everything else
    tot = sum(r["value"] for r in rows)
    full, w, x = 5.0, 2.3, -1.5
    h0 = full * rows[0]["value"] / tot
    h1 = full * rows[1]["value"] / tot
    s3.pad((x, 0, 0), w + 0.6, w + 0.6)
    gm = s3.own_mat("gold", 0.0, 0.4, 0.3, "transfers")
    a = s3.box(w, w, h0, gm, loc=(x, 0, 0), bevel=0.04)
    b = s3.box(w, w, h1, s3.mat("steel", 0.0, 0.5, 0.1), loc=(x, 0, h0), bevel=0.04)
    K.anim.grow(a, K.t0 + 0.1, 0.4, axis=2)
    K.anim.grow(b, K.t0 + 0.38, 0.6, axis=2)
    K.anim.glow(gm, K.T("4:under") - 0.05, 0.8, 0.3, 0.75, peak=2.2)
    # labels sit to the right of the column: these points are on its right-hand outline as the camera sees it
    anchors = {"mid_a": (x + w / 2, w / 2, h0 / 2), "mid_b": (x + w / 2, w / 2, h0 + h1 / 2),
               "top": (x, 0, full), "base": (x, -w / 2 - 0.3, 0)}
    tgt = (0.0, 0, full * 0.42)
    cam = s3.camera(s3.cam_pose(tgt, 30, 24, -20), tgt, ortho=9.6)
    return {"cam": cam, "anchors": anchors}


def estimates(K):
    """All U.S. household wealth as two equal columns; the gold part of each is the share traced to inheritances
    and gifts under one growth assumption (26% and 51%), orthographic, heights to scale."""
    s3.floor(grid=0)
    s3.studio(target=(0, 0, 1.8), s=1.2)
    rows = K.sc["rows"]  # 3% growth, 5% growth
    full, w = 4.6, 1.9
    xs = (-1.75, 1.75)
    words = ("5:twenty-six", "5:fifty-one")
    steel = s3.mat("steel", 0.0, 0.5, 0.1)
    anchors = {}
    for i, r in enumerate(rows):
        hg = full * r["value"] / 100.0
        s3.pad((xs[i], 0, 0), w + 0.5, w + 0.5)
        col = s3.box(w, w, full, steel, loc=(xs[i], 0, 0), bevel=0.04)
        K.anim.grow(col, K.t0 + 0.1 + 0.2 * i, 0.6, axis=2)
        gm = s3.own_mat("gold", 0.0, 0.4, 0.35, "share_" + LETTERS[i])
        g = s3.box(w + 0.05, w + 0.05, hg, gm, loc=(xs[i], 0, 0), bevel=0.04)  # a gold sleeve that fills from the floor
        K.anim.grow(g, K.T(words[i]) - 0.15, 0.7, axis=2)
        anchors["top_" + LETTERS[i]] = (xs[i], 0, full)
        anchors["mid_" + LETTERS[i]] = (xs[i], -w / 2, hg / 2)
        anchors["base_" + LETTERS[i]] = (xs[i], -w / 2 - 0.25, 0)
    tgt = (0.0, 0, full * 0.45)
    cam = s3.camera(s3.cam_pose(tgt, 30, 22, 0), tgt, ortho=9.0)
    return {"cam": cam, "anchors": anchors}


def stairs(K):
    """Twenty-five equal steps, one for each year of saving (an illustration, not a chart), up to a nest egg."""
    s3.floor()
    s3.studio(target=(0.2, 0, 1.6), s=1.35)
    n, run, depth, rise = 25, 0.2, 1.5, 0.125
    x0 = -3.45
    m = s3.mat("steel", 0.0, 0.45, 0.1)
    for i in range(n):
        b = s3.box(run, depth, rise * (i + 1), m, loc=(x0 + run * (i + 0.5), 0, 0), bevel=0.012)
        K.anim.grow(b, K.t0 + 0.08 + 0.045 * i, 0.35, axis=2)
    top, lw = rise * n, 2.0
    lx = x0 + run * n
    land = s3.box(lw, depth, top, s3.mat("ped", 0.0, 0.5), loc=(lx + lw / 2, 0, 0), bevel=0.02)
    K.anim.grow(land, K.t0 + 0.08 + 0.045 * n, 0.4, axis=2)
    pawn = _pawn((lx + 0.5, 0, top), 1.2, "green")
    K.anim.pop(pawn, K.T("6:average") - 0.12, 0.42)
    ne, eggm = _nest_egg((lx + 1.38, 0, top), 0.72, "stairegg")
    K.anim.pop(ne, K.T("6:twenty-five") - 0.15, 0.45)
    K.anim.glow(eggm, K.T("6:twenty-five") + 0.25, 0.6, 0.12, 0.5, peak=1.8)
    tgt = (0.1, 0, 2.0)
    cam = s3.camera(s3.cam_pose(tgt, 17.4, 12, -10), tgt, lens=40)
    anchors = {"start": (x0, -depth / 2, 0), "mid": (x0 + run * n * 0.5, -depth / 2, top * 0.5),
               "pawn_over": (lx + 0.5, 0, top + 1.3), "egg_over": (lx + 1.38, 0, top + 0.85),
               "land_front": (lx + lw / 2, -depth / 2, top * 0.5), "left_top": (x0 + 0.4, 0, top)}
    return {"cam": cam, "anchors": anchors}


def gauge(K):
    """Share of pay going into the 401(k): a ring where the full circle is 100% of pay; gold = the saver's own
    contributions (17.3%), green = employer money (8.5%). Orthographic, arcs to scale."""
    s3.floor(grid=2.0)
    s3.studio(target=(0, 0, 0.3), s=1.15)
    rows = K.sc["rows"]  # own pay, employer
    s3.arc(1.5, 2.75, 0.14, 0, 2 * math.pi, s3.mat("ped", 0.0, 0.5), loc=(0, 0, 0), coll="set")
    cols, hts = ("gold", "green"), (0.42, 0.42)
    starts = (K.T("7:put") - 0.1, K.T("7:twenty-six") - 0.1)
    a = math.pi / 2
    anchors = {}
    for i, r in enumerate(rows):  # clockwise from the top
        a1 = a - 2 * math.pi * r["value"] / 100.0
        seg = s3.arc(1.5, 2.75, hts[i], 0, 1, s3.mat(cols[i], 0.0, 0.4, 0.45), loc=(0, 0, 0.14))
        K.anim.sweep(seg, starts[i], 0.7, a, a1)
        am = (a + a1) / 2
        anchors["mid_" + LETTERS[i]] = (2.12 * math.cos(am), 2.12 * math.sin(am), 0.14 + hts[i])
        a = a1
    tgt = (0, 0, 0.2)
    cam = s3.camera(s3.cam_pose(tgt, 30, 47), tgt, ortho=7.9)
    anchors.update(center=(0, 0, 0.2), top=(0, 2.75, 0), bottom=(0, -2.75, 0))
    return {"cam": cam, "anchors": anchors}


def thumb(K):
    """Thumbnail still (no animation): a nest egg (self-made) and a gift (inherited) side by side,
    framed low in a 9:16 picture so the headline has the upper half."""
    s3.floor()
    s3.studio(target=(0, 0, 1.0), s=1.3)
    ph = 0.45
    for x in (-1.35, 1.35):
        s3.pedestal((x, 0, 0), 1.12, ph)
    _nest_egg((-1.35, 0, ph), 1.4, "thumbegg")
    s3.gift((1.35, 0, ph), 2.3)
    tgt = (0, 0, 2.75)
    cam = s3.camera(s3.cam_pose(tgt, 10.8, 14), tgt, lens=40)
    return {"cam": cam}


THUMB = thumb  # render3d.py --thumb draws this once at 1080x1920 into build/thumb_plate.png

PLATES = {"paths": paths, "poll": poll, "halves": halves, "slice": slice_, "estimates": estimates,
          "stairs": stairs, "gauge": gauge}
