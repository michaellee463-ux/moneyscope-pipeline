"""3D plates (Blender scenes) for this long-form episode, landscape 16:9. Each function builds one scene with
the kit in pipeline/scene3d.py, registers its animation on K.anim and returns the camera and the 3D points
the 2D labels are pinned to. Chart sizes come from spec.json scene["rows"], so the number gate (verify.py)
sees every plotted value.

K.sc = this scene's entry in spec.json, K.T(ref) = time of a narration word, K.t0/K.t1 = scene window.
Colours used all through: blue = pre-tax dollars, gold = after-tax dollars, green = Roth / open, red = closed.
"""
import math

import scene3d as s3

WY = 0.9      # the wall's centre line (its front face is at WY - 0.2)
WALL_H = 6.4


def _rows(K):
    return {r["label"]: r["value"] for r in K.sc["rows"]}


# ------------------------------------------------------------------ the two doors
def _doors(open_deg=18.0, glow=3.2, fx=-3.0):
    """A wall with a big locked FRONT door (direct Roth IRA contributions) and a small BACK door that
    opens onto green light (contribute to a traditional IRA, then convert). An illustration, not a chart.
    Returns (hinge, glow material, anchors)."""
    s3.floor()
    s3.studio(target=(0, 0, 1.6), s=1.5, key=0.9)
    wall = s3.mat("#1A2B5C", 0.0, 0.7)
    front = WY - 0.2
    # wall, with an opening for the back door (x 2.2..3.8, z 0..2.7)
    s3.box(12.6, 0.4, WALL_H, wall, loc=(-4.1, WY, 0), bevel=0.02, coll="set")
    s3.box(6.6, 0.4, WALL_H, wall, loc=(7.1, WY, 0), bevel=0.02, coll="set")
    s3.box(1.6, 0.4, WALL_H - 2.7, wall, loc=(3.0, WY, 2.7), bevel=0.02, coll="set")
    s3.box(19.4, 0.12, 0.3, s3.mat("#24397A", 0.0, 0.6), loc=(0, front - 0.06, 0), bevel=0.02, coll="set")  # skirting
    # FRONT door: tall double door, barred and padlocked
    s3.box(3.0, 0.14, 3.6, s3.mat("gold", 0.85, 0.32, 0.08), loc=(fx, front - 0.07, 0), bevel=0.03)
    red = s3.mat("#C5372E", 0.05, 0.45, 0.16)
    s3.box(2.62, 0.12, 3.32, red, loc=(fx, front - 0.16, 0.02), bevel=0.02)
    dark = s3.mat("#8E211B", 0.05, 0.5, 0.08)
    for dx in (-0.66, 0.66):
        for z, h in ((0.3, 1.2), (1.85, 1.2)):
            s3.box(1.02, 0.05, h, dark, loc=(fx + dx, front - 0.235, z), bevel=0.02)
    s3.box(0.04, 0.14, 3.32, s3.mat("ink", 0.0, 0.6), loc=(fx, front - 0.2, 0.02), bevel=0)
    steel = s3.mat("#C9D3EA", 0.9, 0.3, 0.05)
    s3.box(3.1, 0.12, 0.22, steel, loc=(fx, front - 0.34, 1.52), bevel=0.03)
    for dx in (-1.5, 1.5):
        s3.box(0.16, 0.2, 0.44, steel, loc=(fx + dx, front - 0.3, 1.41), bevel=0.02)
    lock = s3.mat("gold", 0.9, 0.3, 0.14)
    s3.box(0.58, 0.2, 0.46, lock, loc=(fx, front - 0.5, 0.98), bevel=0.04)
    sh = s3.torus(0.17, 0.05, steel, loc=(fx, front - 0.5, 1.46))
    sh.rotation_euler = (math.pi / 2, 0, 0)
    # BACK door: small, green trim, light behind it
    bx = 3.0
    trim = s3.mat("green", 0.0, 0.4, 1.3)
    s3.box(0.12, 0.16, 2.82, trim, loc=(bx - 0.86, front - 0.08, 0), bevel=0.02)
    s3.box(0.12, 0.16, 2.82, trim, loc=(bx + 0.86, front - 0.08, 0), bevel=0.02)
    s3.box(1.84, 0.16, 0.12, trim, loc=(bx, front - 0.08, 2.7), bevel=0.02)
    gm = s3.own_mat("green", 0.0, 0.5, glow, "backglow")
    s3.box(5.4, 0.06, 4.2, gm, loc=(bx + 0.5, WY + 1.5, 0), bevel=0, coll="set")
    # hinged on the right, so the opening (and the light in it) faces a camera that stands left of the door
    hinge = s3.root("hinge", (bx + 0.8, front - 0.05, 0))
    leaf = s3.mat("#31457F", 0.35, 0.4, 0.04)
    s3.box(1.58, 0.09, 2.66, leaf, loc=(-0.79, 0, 0.02), parent=hinge, bevel=0.02)
    s3.box(1.1, 0.03, 0.9, s3.mat("#263868", 0.3, 0.45), loc=(-0.79, -0.055, 0.3), parent=hinge, bevel=0.015)
    s3.box(1.1, 0.03, 0.9, s3.mat("#263868", 0.3, 0.45), loc=(-0.79, -0.055, 1.5), parent=hinge, bevel=0.015)
    s3.sphere(0.075, s3.mat("gold", 0.9, 0.3, 0.3), loc=(-1.4, -0.12, 1.3), parent=hinge)
    hinge.rotation_euler = (0, 0, math.radians(open_deg))
    anchors = {"front_top": (fx, front - 0.2, 3.95), "front_mid": (fx, front - 0.5, 1.6), "front_floor": (fx, front - 1.3, 0),
               "back_top": (bx, front - 0.2, 3.1), "back_mid": (bx, front - 0.3, 1.4), "back_floor": (bx, front - 1.3, 0),
               "mid_top": (0, front - 0.2, 3.5), "mid": (0, front - 0.3, 1.8)}
    return hinge, gm, anchors


def _swing(K, hinge, t0, dur, a0, a1):
    def init():
        hinge.rotation_euler = (0, 0, math.radians(a0))

    def fn(p):
        hinge.rotation_euler = (0, 0, math.radians(a0 + (a1 - a0) * s3.ease_io(p)))
    K.anim.add(t0, dur, fn, init)


def doors(K):
    """Hook: both doors on screen from the first frame; the back door opens a little further on its word."""
    hinge, gm, anchors = _doors(open_deg=16.0)
    tgt1 = (0, 0.3, 1.95)
    loc1 = s3.cam_pose(tgt1, 11.4, 4)
    tgt0 = (0, 0.3, 2.05)
    loc0 = s3.cam_pose(tgt0, 12.5, 5)
    cam = s3.camera(loc1, tgt1, lens=60)
    K.anim.cam(cam, K.t0, 1.2, loc0, tgt0, loc1, tgt1)
    _swing(K, hinge, K.T("0:backdoor") - 0.1, 0.9, 16.0, 44.0)
    return {"cam": cam, "anchors": anchors}


def doors_legal(K):
    """Why it is legal: closer on the back door, which opens wide when rule two is read."""
    hinge, gm, anchors = _doors(open_deg=30.0, fx=-6.6)  # front door out of this closer view
    tgt = (1.55, 0.3, 1.6)
    cam = s3.camera(s3.cam_pose(tgt, 8.6, 4, 14), tgt, lens=60)
    _swing(K, hinge, K.T("9:since") - 0.1, 1.0, 30.0, 80.0)
    return {"cam": cam, "anchors": anchors}


def thumb(K):
    """Thumbnail still (no animation): the back door wide open on the right third, the wall on the left free for
    the headline (thumbnail.py, long-form poster)."""
    hinge, gm, anchors = _doors(open_deg=72.0, glow=3.6, fx=-6.6)
    tgt = (0.55, 0.3, 1.85)
    cam = s3.camera(s3.cam_pose(tgt, 6.8, 4, 14), tgt, lens=60)
    return {"cam": cam}


# ------------------------------------------------------------------ who needs it: the income ranges
def incomebars(K):
    """Roth IRA income ranges as two floor bars (orthographic, lengths to scale): green = full contribution,
    gold = the phase-out range, red block = no direct contribution from there up. The bars shift to the 2027
    ranges when they are read."""
    s3.floor(grid=0)
    s3.studio(target=(0, 0, 0.2), s=1.45)
    v = _rows(K)
    x0, full, dep, hgt = -6.3, 10.4, 0.82, 0.5
    k = full / v["joint_end_2027"]
    ys = {"single": 1.3, "joint": -1.3}
    t_in = {"single": K.T("3:single") - 0.12, "joint": K.T("4:married") - 0.12}
    t_red = {"single": K.T("3:completely") - 0.1, "joint": K.T("4:fifty-two") - 0.1}
    t27 = K.T("5:moved") - 0.1
    anchors = {}

    def bar(L, color, emit, name):
        verts = [(0, -dep / 2, 0), (L, -dep / 2, 0), (L, dep / 2, 0), (0, dep / 2, 0),
                 (0, -dep / 2, hgt), (L, -dep / 2, hgt), (L, dep / 2, hgt), (0, dep / 2, hgt)]
        faces = [(0, 3, 2, 1), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)]
        return s3.mesh_obj(name, verts, faces, s3.mat(color, 0.0, 0.4, emit), bevel=0.03)

    for who, y in ys.items():
        a26, b26 = v[who + "_start_2026"] * k, v[who + "_end_2026"] * k
        a27, b27 = v[who + "_start_2027"] * k, v[who + "_end_2027"] * k
        g = bar(a26, "green", 0.28, "green_" + who)
        g.location = (x0, y, 0)
        o = bar(b26 - a26, "gold", 0.35, "gold_" + who)
        o.location = (x0 + a26, y, 0)
        r = s3.box(0.16, dep + 0.3, hgt + 0.5, s3.mat("red", 0.0, 0.4, 0.7), loc=(x0 + b26 + 0.08, y, 0), bevel=0.03)

        def grow_init(g=g, o=o, r=r):
            g.hide_render = o.hide_render = r.hide_render = True  # nothing tiny on screen before its cue
            g.scale = (1e-4, 1, 1)
            o.scale = (1e-4, 1, 1)

        def grow(p, g=g, o=o):
            q = s3.ease_out(p)
            g.hide_render = False
            g.scale = (max(1e-4, min(1.0, q / 0.86)), 1, 1)
            o.hide_render = q <= 0.86
            o.scale = (max(1e-4, (q - 0.86) / 0.14) if q > 0.86 else 1e-4, 1, 1)
        K.anim.add(t_in[who], 0.75, grow, grow_init)
        K.anim.pop(r, t_red[who], 0.4)
        K.anim.add(t_red[who], 0.01, lambda p, r=r: setattr(r, "hide_render", False))

        def shift(p, g=g, o=o, r=r, a26=a26, b26=b26, a27=a27, b27=b27, y=y):
            q = s3.ease_io(p)
            a = a26 + (a27 - a26) * q
            b = b26 + (b27 - b26) * q
            g.scale = (a / a26, 1, 1)
            o.location = (x0 + a, y, 0)
            o.scale = ((b - a) / (b26 - a26), 1, 1)
            r.location = (x0 + b + 0.08, y, 0)
        def shift_init(o=o, r=r, a26=a26, b26=b26, y=y):
            # Anim.apply() runs every init before the events, so the gold range and the red block sit at their
            # 2026 places until the shift starts (without this they kept the 2027 places left by the last apply)
            o.location = (x0 + a26, y, 0)
            r.location = (x0 + b26 + 0.08, y, 0)
        K.anim.add(t27, 0.7, shift, shift_init)
        anchors[who + "_left"] = (x0, y + dep / 2, hgt)
        for tag, val in (("a26", a26), ("b26", b26), ("a27", a27), ("b27", b27)):
            anchors[f"{who}_{tag}"] = (x0 + val, y, hgt)
            anchors[f"{who}_{tag}_front"] = (x0 + val, y - dep / 2, 0)
        anchors[who + "_mid"] = (x0 + a26 / 2, y, hgt)
    tgt = (0.25, -0.15, 0)
    cam = s3.camera(s3.cam_pose(tgt, 30, 52), tgt, ortho=14.6)
    return {"cam": cam, "anchors": anchors}


# ------------------------------------------------------------------ the three steps
def _safe(x, color, name):
    m = s3.own_mat(color, 0.4, 0.36, 0.1, name)
    r = s3.root("safe", (x, 0.2, 0.22))
    s3.box(2.0, 1.5, 1.6, m, parent=r, bevel=0.07)
    s3.box(1.5, 0.06, 1.12, s3.mat(color, 0.65, 0.3, 0.03), loc=(0, -0.76, 0.24), parent=r, bevel=0.03)
    st = s3.mat("#DDE5F7", 0.9, 0.28, 0.1)
    s3.cyl(0.21, 0.09, st, loc=(-0.25, -0.79, 0.8), parent=r, rot=(math.radians(90), 0, 0), bevel=0.01)
    s3.box(0.09, 0.09, 0.5, st, loc=(0.42, -0.83, 0.55), parent=r, bevel=0.02)
    for dx in (-0.78, 0.78):
        for dy in (-0.55, 0.55):
            s3.cyl(0.11, 0.1, s3.mat("ink", 0.2, 0.5), loc=(dx, dy, -0.08), parent=r, bevel=0.01)
    return m


def accounts(K):
    """After-tax dollars (gold coins) hop into a traditional IRA (blue safe), then across into a Roth IRA
    (green safe). An illustration of the two steps, not a chart."""
    s3.floor()
    s3.studio(target=(0, 0, 1.0), s=1.55)
    xs = (-4.0, 0.0, 4.0)
    for x in xs:
        s3.pedestal((x, 0.1, 0), 1.5, 0.22)
    _safe(xs[1], "blue", "trad")
    roth = _safe(xs[2], "green", "roth")
    coins = s3.root("coins", (xs[0], 0.1, 0.22))
    gold = s3.mat("gold", 1.0, 0.3, 0.16)
    for i in range(6):
        s3.cyl(0.52, 0.1, gold, loc=(0.03 * math.sin(i * 2.1), 0.03 * math.cos(i * 1.7), i * 0.112), parent=coins, bevel=0.02)
    top = 0.22 + 1.6
    A, B, C = (xs[0], 0.1, 0.22), (xs[1], 0.2, top), (xs[2], 0.2, top)

    def hop(t0, a, b, arc=1.7, dur=0.85):
        def fn(p):
            q = s3.ease_io(p)
            coins.location = (a[0] + (b[0] - a[0]) * q, a[1] + (b[1] - a[1]) * q,
                              a[2] + (b[2] - a[2]) * q + arc * math.sin(math.pi * q))
        K.anim.add(t0, dur, fn)

    def start():
        coins.location = A
    K.anim.add(K.t0, 0.01, lambda p: None, start)
    hop(K.T("12:contribute") - 0.15, A, B)
    t2 = K.T("14:convert") - 0.15
    hop(t2, B, C)
    K.anim.glow(roth, t2 + 0.8, 0.7, 0.1, 0.42, peak=1.5)
    tgt = (0, 0, 1.3)
    cam = s3.camera(s3.cam_pose(tgt, 11.9, 10), tgt, lens=60)
    anchors = {"over_bank": (xs[0], 0.1, 1.25), "over_trad": (xs[1], 0.2, 2.75), "over_roth": (xs[2], 0.2, 2.75),
               "under_bank": (xs[0], -1.75, 0), "under_trad": (xs[1], -1.75, 0), "under_roth": (xs[2], -1.75, 0),
               "gap1": ((xs[0] + xs[1]) / 2, 0.1, 2.9), "gap2": ((xs[1] + xs[2]) / 2, 0.1, 3.6),
               "gap1_low": ((xs[0] + xs[1]) / 2, -1.75, 0), "gap2_low": ((xs[1] + xs[2]) / 2, -1.75, 0)}
    return {"cam": cam, "anchors": anchors}


# ------------------------------------------------------------------ the pro-rata pot
POT_W, POT_FULL, POT_Z = 2.3, 3.9, 0.12


def _pot_parts(x, pre, after, name="pot"):
    """The pot: pre-tax dollars (blue) with the after-tax dollars (gold) on top, heights to scale."""
    total = pre + after
    hp, ha = POT_FULL * pre / total, POT_FULL * after / total
    s3.pedestal((x, 0, 0), 2.0, POT_Z)
    pre_box = s3.box(POT_W, POT_W, hp, s3.mat("blue", 0.1, 0.4, 0.18), loc=(x, 0, POT_Z), bevel=0.05)
    gm = s3.own_mat("gold", 0.3, 0.38, 0.3, name + "_after")
    aft_box = s3.box(POT_W, POT_W, ha, gm, loc=(x, 0, POT_Z + hp), bevel=0.04)
    return pre_box, aft_box, gm, hp, ha


def _conversion(x, taxable, taxfree, scale=1.0):
    """The converted dollars as their own column: taxable part (blue, pre-tax) under the tax-free part (gold)."""
    total = taxable + taxfree
    ht, hf = POT_FULL * taxable / total, POT_FULL * taxfree / total
    r = s3.root("conv", (x, 0, POT_Z), scale)
    tax_box = s3.box(POT_W, POT_W, ht, s3.mat("blue", 0.1, 0.4, 0.18), parent=r, bevel=0.05)
    free_box = s3.box(POT_W, POT_W, hf, s3.mat("gold", 0.3, 0.38, 0.3), loc=(0, 0, ht), parent=r, bevel=0.04)
    return r, tax_box, free_box, ht, hf


def pot(K):
    """The example pot ($67,500 pre-tax + $7,500 after-tax, to scale) and the $7,500 conversion taken out of
    it: first at its true size beside the pot, then enlarged ten times so its 90/10 split can be read."""
    s3.floor(fade=(52.0, 76.0), grid=0)
    s3.studio(target=(0, 0, 2.2), s=1.7)
    v = _rows(K)
    xp, xc = -2.9, 3.5
    pre_box, aft_box, gm, hp, ha = _pot_parts(xp, v["pre_tax"], v["after_tax"])
    K.anim.grow(pre_box, K.T("19:sixty-seven") - 0.12, 0.8, axis=2)
    K.anim.pop(aft_box, K.T("19:add") - 0.1, 0.45)
    K.anim.glow(gm, K.T("20:ten") - 0.08, 0.7, 0.3, 0.55, peak=1.7)
    s3.pedestal((xc, 0, 0), 2.0, POT_Z)
    small = v["converted"] / (v["pre_tax"] + v["after_tax"])  # the conversion's true size next to the pot (0.1)
    xa = xp + POT_W / 2 + 0.75
    conv, tax_box, free_box, ht, hf = _conversion(xa, v["taxable"], v["tax_free"], small)
    K.anim.pop(conv, K.T("21:convert") - 0.12, 0.4)
    for ob in (tax_box, free_box):  # nothing tiny on screen before its cue
        K.anim.add(K.T("21:convert") - 0.12, 0.01, lambda p, ob=ob: setattr(ob, "hide_render", False), lambda ob=ob: setattr(ob, "hide_render", True))
    t_big = K.T("21:only") - 0.15

    def big(p):
        q = s3.ease_io(p)
        s = small + (1.0 - small) * q
        conv.scale = (s, s, s)
        conv.location = (xa + (xc - xa) * q, 0, POT_Z)
    def big_init():
        conv.location = (xa, 0, POT_Z)  # beside the pot until it is enlarged (see shift_init in incomebars)
    K.anim.add(t_big, 1.0, big, big_init)
    tgt = (0.3, 0, 2.1)
    cam = s3.camera(s3.cam_pose(tgt, 60, 9), tgt, ortho=15.6)
    anchors = {"pot_top": (xp, 0, POT_Z + hp + ha), "pot_pre": (xp, -POT_W / 2, POT_Z + hp / 2), "pot_after": (xp, -POT_W / 2, POT_Z + hp + ha / 2),
               "pot_left": (xp - POT_W / 2, -POT_W / 2, POT_Z + hp / 2), "pot_left_after": (xp - POT_W / 2, -POT_W / 2, POT_Z + hp + ha / 2),
               "pot_base": (xp, -POT_W / 2, 0), "small_top": (xa, 0, POT_Z + POT_FULL * small), "small_base": (xa, -0.3, 0),
               "conv_top": (xc, 0, POT_Z + ht + hf), "conv_tax": (xc, -POT_W / 2, POT_Z + ht / 2), "conv_free": (xc, -POT_W / 2, POT_Z + ht + hf / 2),
               "conv_right": (xc + POT_W / 2, -POT_W / 2, POT_Z + ht / 2), "conv_right_free": (xc + POT_W / 2, -POT_W / 2, POT_Z + ht + hf / 2),
               "conv_base": (xc, -POT_W / 2, 0), "mid": (0.3, 0, 2.3)}
    return {"cam": cam, "anchors": anchors}


def fix(K):
    """The pre-tax dollars leave the pot for a workplace plan; what is left is all after-tax, so the
    conversion column turns all gold (tax-free). Heights to scale; the conversion is enlarged ten times."""
    s3.floor(fade=(52.0, 76.0), grid=0)
    s3.studio(target=(0, 0, 2.2), s=1.7)
    v = _rows(K)
    xw, xp, xc = -5.3, -0.5, 4.7
    pre_box, aft_box, gm, hp, ha = _pot_parts(xp, v["pre_tax"], v["after_tax"])
    s3.box(3.3, 3.0, 0.2, s3.mat("#31457F", 0.4, 0.4, 0.05), loc=(xw, 0, 0), bevel=0.04, coll="set")
    s3.pedestal((xc, 0, 0), 2.0, POT_Z)
    conv, tax_box, free_box, ht, hf = _conversion(xc, v["taxable"], v["tax_free"], 1.0)
    t1 = K.T("26:roll") - 0.12

    def slide_init():
        pre_box.location = (xp, 0, POT_Z)
        aft_box.location = (xp, 0, POT_Z + hp)

    def slide(p):
        q = s3.ease_io(p)
        pre_box.location = (xp + (xw - xp) * q, 0, POT_Z + (0.2 - POT_Z) * q)
        aft_box.location = (xp, 0, POT_Z + hp * (1 - s3.ease_io(min(1.0, p * 1.15))))
    K.anim.add(t1, 1.0, slide, slide_init)
    t2 = K.T("26:all") - 0.15
    full_free = (ht + hf) / hf

    def flip_init():
        tax_box.scale = (1, 1, 1)
        free_box.scale = (1, 1, 1)
        free_box.location = (0, 0, ht)

    def flip(p):
        q = s3.ease_io(p)
        tax_box.scale = (1, 1, max(1e-4, 1 - q))
        free_box.location = (0, 0, ht * (1 - q))
        free_box.scale = (1, 1, 1 + (full_free - 1) * q)
    K.anim.add(t2, 0.8, flip, flip_init)
    tgt = (-0.3, 0, 2.1)
    cam = s3.camera(s3.cam_pose(tgt, 60, 9), tgt, ortho=15.6)
    anchors = {"plan_top": (xw, 0, 0.2 + hp), "plan_mid": (xw, -POT_W / 2, 0.2 + hp / 2), "plan_base": (xw, -1.5, 0),
               "pot_top": (xp, 0, POT_Z + hp + ha), "pot_low": (xp, 0, POT_Z + ha), "pot_base": (xp, -POT_W / 2, 0),
               "pot_mid": (xp, -POT_W / 2, POT_Z + hp / 2),
               "conv_top": (xc, 0, POT_Z + ht + hf), "conv_mid": (xc, -POT_W / 2, POT_Z + (ht + hf) / 2), "conv_base": (xc, -POT_W / 2, 0)}
    return {"cam": cam, "anchors": anchors}


def taxbars(K):
    """Share of a $7,500 conversion that is taxable, by how much pre-tax IRA money is in the pot on
    December 31 (orthographic, heights to scale)."""
    s3.floor(grid=0)
    s3.studio(target=(0, 0, 1.7), s=1.35)
    rows = K.sc["rows"]
    n, width, spacing, full = len(rows), 1.3, 2.25, 3.4
    anchors = {}
    t0 = K.t0 + 0.2
    letters = "abcde"
    for i, r in enumerate(rows):
        x = (i - (n - 1) / 2) * spacing
        h = max(0.035, full * r["value"] / 100.0)
        b = s3.box(width, width, h, s3.mat(r["color"], 0.0, 0.4, 0.26), loc=(x, 0, 0), bevel=0.02 if h < 0.1 else 0.04)
        K.anim.grow(b, t0 + 0.15 * i, 0.5, axis=2)
        anchors["top_" + letters[i]] = (x, 0, h)
        anchors["base_" + letters[i]] = (x, -width / 2, 0)
    tgt = (0.45, 0, 2.05)
    cam = s3.camera(s3.cam_pose(tgt, 30, 22, 18), tgt, ortho=14.2)
    return {"cam": cam, "anchors": anchors}


THUMB = thumb  # render3d.py --thumb draws this once (1280x720 for long-form) into build/thumb_plate.png

PLATES = {"doors": doors, "doors_legal": doors_legal, "incomebars": incomebars, "accounts": accounts,
          "pot": pot, "fix": fix, "taxbars": taxbars}
