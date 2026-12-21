"""3D plates (Blender scenes) for this episode. Each function builds one scene with the kit in
pipeline/scene3d.py, registers its animation on K.anim and returns the camera and the 3D points the
2D labels are pinned to. Every plotted size comes from spec.json scene["rows"], so the number gate
(verify.py) sees every value that is drawn.

K.sc = this scene's entry in spec.json, K.T(ref) = time of a narration word, K.t0/K.t1 = scene window.
Narration cues for the 3D moves are not hard-coded here: scenes.py puts them in the scene's "at" entry
(for example "at": {"start": "6-0.08", "up": "6:twenty-one-0.1"}) and the plate reads K.sc["at"]["up"].
Colours all through: stocks = green, bonds = gold, losses = red, everything neutral = steel blue.

The two line charts (ride, under) use an orthographic camera that looks at the chart plane head-on with a
small downward tilt, so heights are to scale. Anything that sits a little in front of or behind the chart
plane is moved up or down by depth x tan(tilt), so it lands on screen exactly where its value belongs.
"""
import json
import math
from pathlib import Path

import bpy

import scene3d as s3

LET = "abcdefghij"
PAD_H = 0.06                     # height of the dark pad under a column (scene3d.pad)
TILT = 12.0                      # camera tilt of the line charts, degrees
TAN = math.tan(math.radians(TILT))


def _series(rows, name):
    return [r for r in rows if r.get("series") == name]


def _tube(name, pts, color, radius, emit):
    """A round 3D line through the points; bevel_factor_end draws it up to a fraction of its segments."""
    cu = bpy.data.curves.new(name, "CURVE")
    cu.dimensions = "3D"
    sp = cu.splines.new("POLY")
    sp.points.add(len(pts) - 1)
    for p, c in zip(sp.points, pts):
        p.co = (c[0], c[1], c[2], 1.0)
    cu.bevel_depth = radius
    cu.bevel_resolution = 4
    cu.use_fill_caps = True
    cu.bevel_factor_mapping_end = "RESOLUTION"   # every segment (one year) gets an equal share of 0..1
    ob = bpy.data.objects.new(name, cu)
    s3.link(ob)
    m = s3.own_mat(color, 0.0, 0.35, emit, name + "_m")
    cu.materials.append(m)
    return ob, cu, m


def _drawn(curves, dots, f):
    """Show the lines up to step f (may be fractional) and put each glowing dot on the head of its line."""
    for cu, pts in curves:
        n = len(pts) - 1
        cu.bevel_factor_end = min(1.0, max(f / n, 1e-4))
        cu.update_tag()
    for dot, pts in dots:
        n = len(pts) - 1
        g = min(max(f, 0.0), n)
        i = min(int(g), n - 1)
        q = g - i
        dot.location = tuple(pts[i][k] + (pts[i + 1][k] - pts[i][k]) * q for k in range(3))


# ---------------------------------------------------------------------------------------------- hook / bonds / century
def towers(K):
    """Two columns, heights to scale: what the same starting money became in stocks (green) and in bonds
    (gold). Bonds end at under 1% of the stock column, so their column is a thin gold tile.
    scene "mode": "wide" (the hook: orthographic, both columns whole), "close" (camera down at the gold tile,
    the green column runs out of the top of the picture) or "grow" (the 100-year study: the columns rise)."""
    s3.floor(grid=0)
    rows = K.sc["rows"]  # stocks, bonds
    vmax = max(r["value"] for r in rows)
    full, w = 5.4, 1.55
    xs = (-1.45, 1.55)
    mirror = -1.0 if K.sc.get("mirror") else 1.0
    mode = K.sc.get("mode", "wide")
    at = K.sc["at"]
    s3.studio(target=(0, 0, 2.0), s=1.35)
    anchors, objs, mats = {}, [], []
    for i, r in enumerate(rows):
        x = xs[i] * mirror
        h = full * r["value"] / vmax
        s3.pad((x, 0, 0), w + 0.55, w + 0.55)
        m = s3.own_mat(r["color"], 0.0, 0.4, 0.28 if i == 0 else 0.55, "col_" + LET[i])
        b = s3.box(w, w, h, m, loc=(x, 0, PAD_H), bevel=min(0.04, h * 0.25))  # on top of the pad, or the thin tile is hidden
        objs.append(b)
        mats.append(m)
        anchors["top_" + LET[i]] = (x, 0, PAD_H + h)
        anchors["base_" + LET[i]] = (x, -w / 2 - 0.3, 0)
        anchors["mid_" + LET[i]] = (x, -w / 2, PAD_H + h / 2)
    tgt = (0.0, 0, full * 0.44)
    yaw1 = 20 * mirror
    loc1 = s3.cam_pose(tgt, 30, 24, yaw1)
    if mode == "close":
        ctgt = (xs[1] * mirror - 0.75 * mirror, 0, 1.15)
        cam = s3.camera(s3.cam_pose(ctgt, 8.6, 14, 34 * mirror), ctgt, lens=40)
        t = K.T(at["bump"])
        K.anim.bump(objs[1], t, 0.5, 0.2)
        K.anim.glow(mats[1], t, 0.6, 0.55, 0.9, peak=2.4)
        anchors["wall"] = (xs[0] * mirror, -w / 2, 1.9)
    elif mode == "grow":
        cam = s3.camera(loc1, tgt, ortho=9.6)
        t = K.T(at["grow"])
        for i, b in enumerate(objs):
            K.anim.grow(b, t + 0.16 * i, 0.55, axis=2)
        K.anim.glow(mats[0], t + 0.6, 0.5, 0.28, 0.5, peak=1.2)
    else:  # wide: everything is there on the first frame; the camera swings a little, the green column flashes
        cam = s3.camera(loc1, tgt, ortho=9.6)
        loc0 = s3.cam_pose(tgt, 30, 26, 28 * mirror)
        K.anim.cam(cam, K.t0, 1.0, loc0, tgt, loc1, tgt)
        if "glow" in at:
            K.anim.glow(mats[0], K.T(at["glow"]), 0.5, 0.28, 0.42, peak=1.15)
    return {"cam": cam, "anchors": anchors}


# ---------------------------------------------------------------------------------------------- the ride
X0, X1 = -3.30, 3.40
V0 = 30.0          # dollar value at the floor of the log chart (the lines never go below it)
ZTOP = 5.3


def _ride_points(rows):
    st, bo = _series(rows, "stocks"), _series(rows, "bonds")
    n = len(st) - 1
    vmax = max(r["value"] for r in st + bo)
    k = ZTOP / math.log10(vmax / V0)

    def z(v):
        return math.log10(v / V0) * k

    def x(i):
        return X0 + (X1 - X0) * i / n
    ys, yb = 0.0, -0.03
    ps = [(x(i), ys, z(r["value"]) - ys * TAN) for i, r in enumerate(st)]
    pb = [(x(i), yb, z(r["value"]) - yb * TAN) for i, r in enumerate(bo)]
    years = [int(r["label"]) for r in st]
    return ps, pb, years, z, x


def _ride_stage(z, x, years, grid_values=(100, 1000, 10000, 100000, 1000000), tick_years=(1950, 1975, 2000)):
    """Back panel, one gridline per power of ten and faint lines at the tick years."""
    s3.box(X1 - X0 + 0.7, 0.05, ZTOP + 0.45, s3.mat("bg2", 0.0, 0.6, 0.0), loc=((X0 + X1) / 2, 0.22, 0), bevel=0.02, coll="set")
    gm = s3.mat("slate", 0.0, 0.6, 0.9)
    gm0 = s3.mat("dim", 0.0, 0.6, 0.9)
    d = 0.14
    for v in grid_values:
        s3.box(X1 - X0 + 0.5, 0.012, 0.016 if v > 100 else 0.022, gm if v > 100 else gm0,
               loc=((X0 + X1) / 2, d, z(v) - d * TAN - 0.008), bevel=0, coll="set")
    tm = s3.mat("grid", 0.0, 0.6, 0.8)
    for y in tick_years:
        s3.box(0.012, 0.012, ZTOP + 0.2, tm, loc=(x(years.index(y)), d, -d * TAN), bevel=0, coll="set")


def ride(K):
    """Growth of $100 from the start of 1928 to the end of 2025, year-end values, on a log scale (each gridline
    is ten times the one below). Green = S&P 500 with dividends, gold = 10-year U.S. Treasury bonds. The lines
    are drawn in steps that follow the narration (K.sc["race"]); the same steps drive the year counter."""
    s3.floor(fade=(52, 76), grid=0)
    s3.studio(target=(0, 0, 2.6), s=1.55)
    rows = K.sc["rows"]
    ps, pb, years, z, x = _ride_points(rows)
    _ride_stage(z, x, years)
    _, cs, _ = _tube("stocks", ps, "green", 0.05, 0.75)
    _, cb, _ = _tube("bonds", pb, "gold", 0.05, 0.75)
    ds = s3.sphere(0.115, s3.mat("green", 0.0, 0.3, 2.2), loc=ps[0])
    db = s3.sphere(0.115, s3.mat("gold", 0.0, 0.3, 2.2), loc=pb[0])
    curves, dots = [(cs, ps), (cb, pb)], [(ds, ps), (db, pb)]
    prev, first = 0.0, True
    for key in K.sc["race"]:
        f1 = float(years.index(key["year"]))

        def fn(p, a=prev, b=f1):
            _drawn(curves, dots, a + (b - a) * s3.ease_io(p))
        K.anim.add(K.T(key["at"]), key["dur"], fn, (lambda: _drawn(curves, dots, 0.0)) if first else None)
        prev, first = f1, False
    tgt = ((X0 + X1) / 2, 0, 2.7)
    cam = s3.camera(s3.cam_pose(tgt, 60, TILT, 0), tgt, ortho=9.0)
    anchors = {"origin": (X0, 0, 0), "top_left": (X0, 0, ZTOP), "s_end": ps[-1], "b_end": pb[-1], "start": ps[0]}
    for v, name in ((100, "g100"), (1000, "g1k"), (10000, "g10k"), (100000, "g100k"), (1000000, "g1m")):
        anchors[name] = (X0, 0, z(v))
    for y in (1928, 1932, 1936, 1950, 1975, 2000, 2008, 2025):
        i = years.index(y)
        anchors[f"s{y}"] = ps[i]
        anchors[f"b{y}"] = pb[i]
        anchors[f"t{y}"] = (x(i), -0.02, 0.0)
    return {"cam": cam, "anchors": anchors}


# ---------------------------------------------------------------------------------------------- cushion
def cushion(K):
    """One tile for every year the S&P 500 lost money (26 of the 98 years), in date order. The tiles of the
    years in which 10-year Treasury bonds rose turn gold and lift; the years both fell turn red and stay low.
    A count, not a chart of sizes: every tile is the same size."""
    s3.floor()
    s3.studio(target=(0, 0, 0.3), s=1.35)
    rows = K.sc["rows"]  # label = year, value = size of the bond return that year (%), up = bonds rose
    cols, pitch, size = 6, 1.02, 0.84
    nrow = -(-len(rows) // cols)
    gold = s3.own_mat("steel", 0.0, 0.45, 0.1, "bonds_up")
    red = s3.own_mat("steel", 0.0, 0.45, 0.1, "both_down")
    anchors, up, down = {}, [], []
    for k, r in enumerate(rows):
        c, rr = k % cols, k // cols
        px, py = (c - (cols - 1) / 2) * pitch, ((nrow - 1) / 2 - rr) * pitch
        rise = bool(r["up"])
        b = s3.box(size, size, 0.16, gold if rise else red, loc=(px, py, 0), bevel=0.03)
        K.anim.pop(b, K.t0 + 0.04 + 0.012 * k, 0.34)
        (up if rise else down).append(b)
        anchors["tile_" + "abcdefghijklmnopqrstuvwxyz"[k]] = (px, py, 0.27 if rise else 0.16)
    t_up, t_dn = K.T(K.sc["at"]["up"]), K.T(K.sc["at"]["down"])

    def tint(m, c0, c1, e1):
        b = m.node_tree.nodes["Principled BSDF"]

        def init():
            b.inputs["Base Color"].default_value = c0
            b.inputs["Emission Color"].default_value = c0
            b.inputs["Emission Strength"].default_value = 0.1

        def fn(p):
            q = s3.ease_out(p)
            col = tuple(c0[i] + (c1[i] - c0[i]) * q for i in range(4))
            b.inputs["Base Color"].default_value = col
            b.inputs["Emission Color"].default_value = col
            b.inputs["Emission Strength"].default_value = 0.1 + (e1 - 0.1) * q
        return fn, init
    fn, init = tint(gold, s3.lin("steel"), s3.lin("gold"), 0.5)
    K.anim.add(t_up, 0.55, fn, init)
    fn, init = tint(red, s3.lin("steel"), s3.lin("red"), 0.45)
    K.anim.add(t_dn, 0.5, fn, init)
    for j, b in enumerate(up):  # the gold years lift (the pop above owns x/y scale, this owns the height)
        base = tuple(b.scale)

        def lift(p, b=b, base=base):
            b.scale = (base[0], base[1], base[2] * (1 + 0.7 * s3.ease_out(p)))
        K.anim.add(t_up + 0.01 * j, 0.45, lift)
    tgt = (0, -0.1, 0.1)
    cam = s3.camera(s3.cam_pose(tgt, 17.5, 43), tgt, lens=40)
    anchors.update(front=(0, -nrow * pitch / 2 - 0.3, 0), back=(0, nrow * pitch / 2 + 0.2, 0))
    return {"cam": cam, "anchors": anchors}


# ---------------------------------------------------------------------------------------------- under water
def under(K):
    """Buying power of $100 of 10-year Treasury bonds from the end of 1940 (after inflation), year by year to
    the end of 1991, linear scale from zero. The blue block ends at the 1940 level: while the gold line is
    inside it, the investment buys less than it did in 1940."""
    s3.floor(fade=(52, 76), grid=0)
    s3.studio(target=(0, 0, 2.2), s=1.5)
    rows = K.sc["rows"]
    level = rows[0]["value"]
    xa, xb, zl = -3.2, 3.2, 3.2
    n = len(rows) - 1
    yl = -0.03
    pts = [(xa + (xb - xa) * i / n, yl, zl * r["value"] / level - yl * TAN) for i, r in enumerate(rows)]
    d = 0.2
    s3.box(xb - xa + 0.5, 0.05, zl, s3.mat("blue", 0.0, 0.5, 0.16), loc=(0, d, -d * TAN), bevel=0, coll="set")
    s3.box(xb - xa + 0.5, 0.03, 0.03, s3.mat("white", 0.0, 0.4, 1.6), loc=(0, d - 0.04, zl - (d - 0.04) * TAN - 0.015), bevel=0, coll="set")
    _, cu, _ = _tube("realbonds", pts, "gold", 0.055, 0.8)
    dot = s3.sphere(0.12, s3.mat("gold", 0.0, 0.3, 2.2), loc=pts[0])
    curves, dots = [(cu, pts)], [(dot, pts)]
    key = K.sc["race"][0]
    K.anim.add(K.T(key["at"]), key["dur"], lambda p: _drawn(curves, dots, n * s3.ease_io(p)), lambda: _drawn(curves, dots, 0.0))
    tgt = (0, 0, 2.0)
    cam = s3.camera(s3.cam_pose(tgt, 60, TILT, 0), tgt, ortho=8.4)
    low = min(range(len(rows)), key=lambda i: rows[i]["value"])
    anchors = {"start": pts[0], "end": pts[-1], "low": pts[low], "level_l": (xa, 0, zl), "level_r": (xb, 0, zl),
               "level_m": (0, 0, zl), "floor_l": (xa, 0, 0), "floor_r": (xb, 0, 0), "floor_low": (pts[low][0], 0, 0)}
    return {"cam": cam, "anchors": anchors}


# ---------------------------------------------------------------------------------------------- cubes
def _cube_mesh(name, cells, size, material, loc):
    """Cubes at `cells` (positions relative to `loc`, which becomes the object's origin, so it pops in place)."""
    verts, faces = [], []
    h = size / 2
    for cx, cy, cz in cells:
        b = len(verts)
        verts += [(cx - h, cy - h, cz), (cx + h, cy - h, cz), (cx + h, cy + h, cz), (cx - h, cy + h, cz),
                  (cx - h, cy - h, cz + size), (cx + h, cy - h, cz + size), (cx + h, cy + h, cz + size), (cx - h, cy + h, cz + size)]
        faces += [(b, b + 3, b + 2, b + 1), (b + 4, b + 5, b + 6, b + 7), (b, b + 1, b + 5, b + 4),
                  (b + 1, b + 2, b + 6, b + 5), (b + 2, b + 3, b + 7, b + 6), (b + 3, b, b + 4, b + 7)]
    return s3.mesh_obj(name, verts, faces, material, loc=loc, bevel=0.012, smooth=False)


def cubes(K):
    """Buying power after inflation, 1928 to 2025, counted in cubes: one cube is what the $100 could buy at
    the start. Bonds end with about 4 cubes, stocks with 618 (a 7 by 7 tower, 12 full layers and 30 on top)."""
    s3.floor()
    s3.studio(target=(0.3, 0, 1.6), s=1.45)
    rows = K.sc["rows"]  # bonds, stocks (times the starting buying power)
    nb, ns = int(round(rows[0]["value"])), int(round(rows[1]["value"]))
    size, pitch, side = 0.27, 0.3, 7
    xb, xs_ = -2.25, 0.75
    s3.pad((xb, 0, 0), 1.2, 1.2)
    s3.pad((xs_, 0, 0), side * pitch + 0.6, side * pitch + 0.6)
    gm = s3.mat("gold", 0.3, 0.35, 0.45)
    t_b, t_s = K.T(K.sc["at"]["bonds"]), K.T(K.sc["at"]["stocks"])
    for j in range(nb):
        c = _cube_mesh(f"bond{j}", [(0, 0, 0)], size, gm, (xb, 0, j * pitch))
        K.anim.pop(c, t_b + 0.07 * j, 0.32)
    gr = s3.mat("green", 0.0, 0.4, 0.3)
    layers = -(-ns // (side * side))
    for L in range(layers):
        cells = []
        for k in range(side * side):
            if L * side * side + k >= ns:
                break
            cells.append(((k % side - (side - 1) / 2) * pitch, ((side - 1) / 2 - k // side) * pitch, 0))
        ob = _cube_mesh(f"layer{L}", cells, size, gr, (xs_, 0, L * pitch))
        K.anim.pop(ob, t_s + 0.055 * L, 0.3)
    top = layers * pitch
    tgt = (-0.45, 0, 1.5)
    cam = s3.camera(s3.cam_pose(tgt, 14.0, 15, -24), tgt, lens=40)
    anchors = {"bond_top": (xb, 0, nb * pitch), "bond_base": (xb, -0.8, 0), "stock_top": (xs_, 0, top),
               "stock_base": (xs_, -side * pitch / 2 - 0.4, 0), "stock_mid": (xs_ - side * pitch / 2, -side * pitch / 2, top / 2)}
    return {"cam": cam, "anchors": anchors}


# ---------------------------------------------------------------------------------------------- thumbnail
def thumb(K):
    """Thumbnail still: the finished chart (both lines, 1928 to 2025), framed in the lower half of a 9:16
    picture so the headline has the upper half. The brand mark that thumbnail.py draws at y=1660 lands
    under the $100 line, clear of both lines."""
    spec = json.loads((Path(__file__).resolve().parent / "spec.json").read_text())
    rows = next(sc for sc in spec["scenes"] if sc["id"] == "ride")["rows"]
    s3.floor(fade=(52, 76), grid=0)
    s3.studio(target=(0, 0, 2.6), s=1.55)
    ps, pb, years, z, x = _ride_points(rows)
    _ride_stage(z, x, years)
    _tube("stocks", ps, "green", 0.075, 0.95)
    _tube("bonds", pb, "gold", 0.075, 0.95)
    s3.sphere(0.17, s3.mat("green", 0.0, 0.3, 2.4), loc=ps[-1])
    s3.sphere(0.17, s3.mat("gold", 0.0, 0.3, 2.4), loc=pb[-1])
    tgt = ((X0 + X1) / 2, 0, 5.85)
    cam = s3.camera(s3.cam_pose(tgt, 60, TILT, 0), tgt, ortho=8.3)
    return {"cam": cam}


THUMB = thumb  # render3d.py --thumb draws this once at 1080x1920 into build/thumb_plate.png

PLATES = {"towers": towers, "ride": ride, "cushion": cushion, "under": under, "cubes": cubes}
