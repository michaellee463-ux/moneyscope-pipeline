"""3D scenes for this episode: real geometry, a perspective camera and sun shadows (headless Blender 4.0, Cycles).

Every animation time comes from timeline.py (spoken-word cues), so the 3D motion and the 2D text overlay
(overlay.py) stay in sync. All numbers that appear as text are drawn by overlay.py from spec.json.

Usage (run from anywhere):
  blender -b -P scene3d.py -- <episode_dir> preview 1,60,200     # small stills -> build/preview3d/
  blender -b -P scene3d.py -- <episode_dir> render <k> <n>       # frames with (f-1) % n == k -> build/frames3d/
  blender -b -P scene3d.py -- <episode_dir> anchors              # label anchor points -> build/anchors.json
"""
import json
import math
import os
import random
import sys
import time
from pathlib import Path

import bmesh
import bpy
from bpy_extras.object_utils import world_to_camera_view
from mathutils import Vector

argv = sys.argv[sys.argv.index("--") + 1:]
EP = Path(argv[0]).resolve()
MODE = argv[1]
sys.path.insert(0, str(EP / "tools"))
from timeline import FPS, Timeline, ease_out, ease_out_inv, smooth  # noqa: E402

TL = Timeline(EP)
P = TL.plan()
SC = TL.SCENES
NF = TL.nframes
W, H = 1080, 1920
R3D = (720, 1280)        # the 3D layer is rendered at 720x1280 and upscaled under the full-resolution text overlay
SPP = 4
AMB = 0.30               # flat ambient term (noise-free: emission, not sky light)
SUN_E = 2.6
SUN_L = Vector((-0.60, -0.35, 0.72)).normalized()   # direction towards the sun
FOG0, FOG1 = 30.0, 120.0
SHIFT_Y = -0.06          # subject sits a little above the middle (captions live in the lower third)


def lin(h, a=1.0):
    h = h.lstrip("#")
    c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return tuple((x / 12.92) if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in c) + (a,)


BG, HORIZON = lin("0A1630"), lin("10214A")
FLOOR, GRIDC = lin("16295C"), lin("243E80")
GREEN, GREEN2, GOLD, RED, WHITE, DIM = lin("2BD67B"), lin("17995A"), lin("F5B700"), lin("FF4D4D"), lin("FFFFFF"), lin("9FB0D0")
SLATE, SLATE2, DARK = lin("3F5FA8"), lin("7F9BD8"), lin("0C1838")
GLASS = lin("7FB2FF")

ORG = {"W1": (0, 0), "W2": (400, 0), "W3": (-400, 0), "W4": (0, 400), "W5": (0, -400), "W6": (400, 400)}

# ---- W1: staircase (25 equal steps = 25 years), one $1M cube, 1,000 cubes = $1B ----
ST_X, ST_W, ST_D, ST_R, NST, PLAT = -2.0, 2.0, 0.34, 0.16, 25, 1.9
CUBE, PITCH = 0.5, 0.56
MX0, MY0 = -0.15, 3.20
MEGA_C = (MX0 + 4.5 * PITCH, MY0 + 4.5 * PITCH)
MEGA_H = 9 * PITCH + CUBE
GOLD1 = (ST_X, 9.55, ST_R * NST + 0.30)
BIZ = (2.4, 1.25)
# ---- W2: 755 gold bars, 1 bar = 1,000 accounts ----
NBAR, BCOLS, BX, BY = 755, 15, 0.60, 0.34
# ---- W4: bleachers ----
TREAD = 0.7
# ---- W5: two columns (heights in proportion to the counts) ----
COL_H = 5.0
# ---- W6: stacked column ----
STK = [38.0, 34.5, 25.8, 1.7]
STK_K = 0.06

# ------------------------------------------------------------------ scene, materials
bpy.ops.wm.read_factory_settings(use_empty=True)
scn = bpy.context.scene
scn.render.fps = FPS
scn.frame_start, scn.frame_end = 1, NF
scn.render.resolution_x, scn.render.resolution_y = W, H


def fog_factor(nt):
    cam = nt.nodes.new("ShaderNodeCameraData")
    mr = nt.nodes.new("ShaderNodeMapRange")
    mr.interpolation_type = "SMOOTHSTEP"
    mr.inputs[1].default_value, mr.inputs[2].default_value = FOG0, FOG1
    mr.inputs[3].default_value, mr.inputs[4].default_value = 0.0, 1.0
    nt.links.new(cam.outputs["View Distance"], mr.inputs[0])
    return cam, mr.outputs[0]


def finish(nt, lit_shader):
    """lit shader -> distance fog towards the horizon colour -> output"""
    N, L = nt.nodes.new, nt.links.new
    _, fog = fog_factor(nt)
    fe = N("ShaderNodeEmission")
    fe.inputs["Color"].default_value = HORIZON
    mix = N("ShaderNodeMixShader")
    L(fog, mix.inputs[0]); L(lit_shader, mix.inputs[1]); L(fe.outputs[0], mix.inputs[2])
    out = N("ShaderNodeOutputMaterial")
    L(mix.outputs[0], out.inputs["Surface"])


def mat_obj():
    """Sun-lit diffuse + flat ambient. Colour = object colour (animatable); alpha < 1 adds glow."""
    m = bpy.data.materials.new("obj"); m.use_nodes = True
    nt = m.node_tree; nt.nodes.clear()
    N, L = nt.nodes.new, nt.links.new
    info = N("ShaderNodeObjectInfo")
    diff = N("ShaderNodeBsdfDiffuse"); L(info.outputs["Color"], diff.inputs["Color"])
    em = N("ShaderNodeEmission"); L(info.outputs["Color"], em.inputs["Color"])
    inv = N("ShaderNodeMath"); inv.operation = "SUBTRACT"; inv.inputs[0].default_value = 1.0
    L(info.outputs["Alpha"], inv.inputs[1])
    mad = N("ShaderNodeMath"); mad.operation = "MULTIPLY_ADD"
    L(inv.outputs[0], mad.inputs[0]); mad.inputs[1].default_value = 1.2; mad.inputs[2].default_value = AMB
    L(mad.outputs[0], em.inputs["Strength"])
    add = N("ShaderNodeAddShader"); L(diff.outputs[0], add.inputs[0]); L(em.outputs[0], add.inputs[1])
    finish(nt, add.outputs[0])
    return m


def mat_floor():
    m = bpy.data.materials.new("floor"); m.use_nodes = True
    nt = m.node_tree; nt.nodes.clear()
    N, L = nt.nodes.new, nt.links.new
    geo = N("ShaderNodeNewGeometry")
    sep = N("ShaderNodeSeparateXYZ"); L(geo.outputs["Position"], sep.inputs[0])
    cam = N("ShaderNodeCameraData")

    def line(sock):
        pp = N("ShaderNodeMath"); pp.operation = "PINGPONG"; L(sock, pp.inputs[0]); pp.inputs[1].default_value = 0.5
        mr = N("ShaderNodeMapRange"); mr.interpolation_type = "SMOOTHSTEP"
        mr.inputs[1].default_value, mr.inputs[2].default_value = 0.012, 0.035
        mr.inputs[3].default_value, mr.inputs[4].default_value = 1.0, 0.0
        L(pp.outputs[0], mr.inputs[0])
        return mr.outputs[0]
    mx = N("ShaderNodeMath"); mx.operation = "MAXIMUM"
    L(line(sep.outputs["X"]), mx.inputs[0]); L(line(sep.outputs["Y"]), mx.inputs[1])
    far = N("ShaderNodeMapRange"); far.interpolation_type = "SMOOTHSTEP"       # lines fade out before they can shimmer
    far.inputs[1].default_value, far.inputs[2].default_value = 10.0, 42.0
    far.inputs[3].default_value, far.inputs[4].default_value = 1.0, 0.0
    L(cam.outputs["View Distance"], far.inputs[0])
    mul = N("ShaderNodeMath"); mul.operation = "MULTIPLY"; L(mx.outputs[0], mul.inputs[0]); L(far.outputs[0], mul.inputs[1])
    col = N("ShaderNodeMixRGB"); col.inputs[1].default_value = FLOOR; col.inputs[2].default_value = GRIDC
    L(mul.outputs[0], col.inputs[0])
    diff = N("ShaderNodeBsdfDiffuse"); L(col.outputs[0], diff.inputs["Color"])
    em = N("ShaderNodeEmission"); L(col.outputs[0], em.inputs["Color"]); em.inputs["Strength"].default_value = AMB
    add = N("ShaderNodeAddShader"); L(diff.outputs[0], add.inputs[0]); L(em.outputs[0], add.inputs[1])
    finish(nt, add.outputs[0])
    return m


M_OBJ, M_FLOOR = mat_obj(), mat_floor()

# world: only the camera sees it (navy gradient); it adds no light
w = bpy.data.worlds.new("w"); scn.world = w; w.use_nodes = True
nt = w.node_tree; nt.nodes.clear()
tc = nt.nodes.new("ShaderNodeTexCoord"); sp = nt.nodes.new("ShaderNodeSeparateXYZ")
nt.links.new(tc.outputs["Generated"], sp.inputs[0])
mr = nt.nodes.new("ShaderNodeMapRange"); mr.interpolation_type = "SMOOTHSTEP"
mr.inputs[1].default_value, mr.inputs[2].default_value = 0.0, 0.55
nt.links.new(sp.outputs["Z"], mr.inputs[0])
wc = nt.nodes.new("ShaderNodeMixRGB"); wc.inputs[1].default_value = HORIZON; wc.inputs[2].default_value = BG
nt.links.new(mr.outputs[0], wc.inputs[0])
lp = nt.nodes.new("ShaderNodeLightPath")
bgn = nt.nodes.new("ShaderNodeBackground"); nt.links.new(wc.outputs[0], bgn.inputs["Color"])
nt.links.new(lp.outputs["Is Camera Ray"], bgn.inputs["Strength"])
wo = nt.nodes.new("ShaderNodeOutputWorld"); nt.links.new(bgn.outputs[0], wo.inputs["Surface"])
w.cycles_visibility.diffuse = False
w.cycles_visibility.glossy = False
w.cycles.sampling_method = "NONE"      # never pick the (unlit) sky as a light: every light sample goes to the sun, so flat faces render without grain

sun_d = bpy.data.lights.new("sun", "SUN"); sun_d.energy = SUN_E; sun_d.angle = math.radians(2.0)
sun = bpy.data.objects.new("sun", sun_d); scn.collection.objects.link(sun)
sun.rotation_euler = (-SUN_L).to_track_quat("-Z", "Y").to_euler()

cam_d = bpy.data.cameras.new("cam"); cam = bpy.data.objects.new("cam", cam_d); scn.collection.objects.link(cam)
scn.camera = cam
cam_d.clip_start, cam_d.clip_end = 0.1, 160.0
cam_d.shift_y = SHIFT_Y
tgt = bpy.data.objects.new("tgt", None); scn.collection.objects.link(tgt)
con = cam.constraints.new("TRACK_TO"); con.target = tgt; con.track_axis = "TRACK_NEGATIVE_Z"; con.up_axis = "UP_Y"

# ------------------------------------------------------------------ meshes


def mesh_box(name, sx=1.0, sy=1.0, sz=1.0, bevel=0.0, top=1.0):
    """box with its base at z=0; top<1 narrows the top face (gold-bar shape)"""
    me = bpy.data.meshes.new(name); bm = bmesh.new()
    bmesh.ops.create_cube(bm, size=1.0)
    for v in bm.verts:
        k = top if v.co.z > 0 else 1.0
        v.co.x *= sx * k; v.co.y *= sy * k; v.co.z = (v.co.z + 0.5) * sz
    if bevel:
        bmesh.ops.bevel(bm, geom=bm.edges[:], offset=bevel, segments=1, profile=0.5, affect="EDGES")
    bm.to_mesh(me); bm.free()
    me.materials.append(M_OBJ)
    return me


def mesh_pawn():
    me = bpy.data.meshes.new("pawn"); bm = bmesh.new()
    bmesh.ops.create_cone(bm, cap_ends=True, cap_tris=False, segments=24, radius1=0.22, radius2=0.09, depth=0.56)
    bmesh.ops.translate(bm, verts=bm.verts[:], vec=(0, 0, 0.28))
    s = bmesh.ops.create_uvsphere(bm, u_segments=24, v_segments=12, radius=0.17)
    bmesh.ops.translate(bm, verts=s["verts"], vec=(0, 0, 0.70))
    for f in bm.faces:
        f.smooth = True
    bm.to_mesh(me); bm.free()
    me.use_auto_smooth = True; me.auto_smooth_angle = math.radians(50)
    me.materials.append(M_OBJ)
    return me


def mesh_cyl(name, r, h):
    me = bpy.data.meshes.new(name); bm = bmesh.new()
    bmesh.ops.create_cone(bm, cap_ends=True, cap_tris=False, segments=40, radius1=r, radius2=r, depth=h)
    bmesh.ops.translate(bm, verts=bm.verts[:], vec=(0, 0, h / 2))
    for f in bm.faces:
        f.smooth = len(f.verts) == 4
    bm.to_mesh(me); bm.free()
    me.use_auto_smooth = True; me.auto_smooth_angle = math.radians(50)
    me.materials.append(M_OBJ)
    return me


UNIT = mesh_box("unit")
CUBE_M = mesh_box("cube", CUBE, CUBE, CUBE, bevel=0.03)
BAR_M = mesh_box("bar", 0.50, 0.24, 0.12, bevel=0.012, top=0.78)
PAWN_M = mesh_pawn()

OBJ, FS, CUR, KEYS = {}, {}, {}, {}
TINY = 0.0005


def add(name, mesh, loc, color, scale=(1, 1, 1), org="W1"):
    o = bpy.data.objects.new(name, mesh)
    ox, oy = ORG[org]
    o.location = (loc[0] + ox, loc[1] + oy, loc[2])
    o.scale = scale; o.color = color
    scn.collection.objects.link(o)
    OBJ[name] = o; FS[name] = tuple(scale); CUR[name] = tuple(color)
    return o


def wp(org, p):
    ox, oy = ORG[org]
    return Vector((p[0] + ox, p[1] + oy, p[2]))


def F(t):
    return TL.fr(t)


def key(o, path, f, val, interp="BEZIER"):
    vals = val if hasattr(val, "__len__") else [val]
    for i, v in enumerate(vals):
        KEYS.setdefault((o.name, path, i), []).append((float(f), float(v), interp))


def bake():
    for (name, path, i), ks in KEYS.items():
        o = OBJ[name]
        if o.animation_data is None:
            o.animation_data_create()
        if o.animation_data.action is None:
            o.animation_data.action = bpy.data.actions.new(name + "_a")
        d = {}
        for k in ks:
            d[k[0]] = k
        ks = [d[f] for f in sorted(d)]
        fc = o.animation_data.action.fcurves.new(path, index=i)
        fc.keyframe_points.add(len(ks))
        for kp, (f, v, ip) in zip(fc.keyframe_points, ks):
            kp.co = (f, v)
            if ip == "QUAD_IN":
                kp.interpolation, kp.easing = "QUAD", "EASE_IN"
            elif ip == "BACK":
                kp.interpolation, kp.easing = "BACK", "EASE_OUT"
            elif ip == "BOUNCE":
                kp.interpolation, kp.easing = "BOUNCE", "EASE_OUT"
            elif ip == "CUBIC_OUT":
                kp.interpolation, kp.easing = "CUBIC", "EASE_OUT"
            else:
                kp.interpolation = ip
            kp.handle_left_type = kp.handle_right_type = "AUTO_CLAMPED"
        fc.update()


def hidden_from_start(o):
    key(o, "scale", 1, [TINY] * 3, "CONSTANT")


def show_at(o, t):
    key(o, "scale", F(t), FS[o.name], "CONSTANT")


def hide_at(o, t):
    key(o, "scale", F(t), [TINY] * 3, "CONSTANT")


def pop(o, t, dur=0.30):
    f0 = F(t); n = max(4, round(dur * FPS))
    key(o, "scale", f0, [TINY] * 3, "BACK")
    key(o, "scale", f0 + n, FS[o.name], "CONSTANT")


def color_at(o, t, col):
    key(o, "color", F(t), col, "CONSTANT"); CUR[o.name] = tuple(col)


def color_to(o, t, col, dur=0.2):
    f0 = F(t); n = max(1, round(dur * FPS))
    key(o, "color", f0, CUR[o.name], "LINEAR"); key(o, "color", f0 + n, col, "CONSTANT")
    CUR[o.name] = tuple(col)


def floor(org):
    me = bpy.data.meshes.new("floor_" + org); bm = bmesh.new()
    bmesh.ops.create_grid(bm, x_segments=1, y_segments=1, size=180.0)
    bm.to_mesh(me); bm.free(); me.materials.append(M_FLOOR)
    o = bpy.data.objects.new("floor_" + org, me); o.location = (ORG[org][0], ORG[org][1], 0)
    scn.collection.objects.link(o)


for g in ORG:
    floor(g)

ANCH = {}      # name -> ("pt", Vector) or ("obj", object name, local Vector)
rng = random.Random(7)

# ------------------------------------------------------------------ W1


def step_pos(i):
    """where the climber stands after hop i (0 = on the ground in front of the stairs)"""
    if i <= 0:
        return (ST_X, -0.5, 0.0)
    i = min(i, NST)
    return (ST_X, (i - 0.5) * ST_D, i * ST_R)


def stairs_point(s):
    i = int(math.floor(s)); u = s - i
    a, b = step_pos(i), step_pos(i + 1)
    return Vector((a[0], a[1] + (b[1] - a[1]) * u, a[2] + (b[2] - a[2]) * u))


def hop_pos(s, lift=0.20):
    p = stairs_point(s); u = s - math.floor(s)
    p.z += lift * 4 * u * (1 - u)
    return p


def build_w1():
    t_hook_end = SC["hook"][1]
    t_st0 = SC["stairs"][0]
    steps = []
    for k in range(NST):
        sy = ST_D if k < NST - 1 else ST_D + PLAT
        o = add(f"step{k}", UNIT, (ST_X, k * ST_D + sy / 2, 0), GREEN, (ST_W, sy, (k + 1) * ST_R))
        steps.append(o)
        color_at(o, 0, GREEN)
        tw = TL.cue(0, "millionaires") + 0.028 * k
        color_to(o, tw, GREEN[:3] + (0.45,), 0.07)
        color_to(o, tw + 0.10, GREEN, 0.25)
        color_at(o, t_st0, SLATE2 if (k + 1) % 5 == 0 else SLATE)
    h = (P["climb_t1"] - P["climb_t0"]) / NST
    for k, o in enumerate(steps):
        color_to(o, P["climb_t0"] + (k + 1) * h - 0.02, GREEN, 0.12)

    # the single $1M cube, hovering and turning slowly
    g = add("gold1", CUBE_M, GOLD1, GOLD[:3] + (0.72,))
    key(g, "rotation_euler", 1, (0, 0, 0), "LINEAR")
    key(g, "rotation_euler", NF, (0, 0, 2 * math.pi * (NF / FPS) / 8.0), "LINEAR")
    for f in range(1, NF + 1, 15):
        key(g, "location", f, (GOLD1[0], GOLD1[1], GOLD1[2] + 0.06 * math.sin(f / FPS * 2.2)), "BEZIER")

    # 1,000 cubes = $1B: fully built in the opening shot, hidden, then assembled layer by layer
    order = []
    for iz in range(10):
        layer = [(ix, iy, iz) for ix in range(10) for iy in range(10)]
        rng.shuffle(layer)
        order += layer
    f_hide = math.ceil(t_hook_end * FPS - 1e-6) + 1      # first frame of the next scene: the block stays for the whole opening shot
    for n, (ix, iy, iz) in enumerate(order):
        v = 0.90 + 0.18 * rng.random()
        col = (GOLD[0] * v, GOLD[1] * v, GOLD[2] * v, 1.0)
        x, y, z = MX0 + ix * PITCH, MY0 + iy * PITCH, iz * PITCH
        o = add(f"m{n}", CUBE_M, (x, y, z), col)
        for tp in (TL.cue(0, "billionaires"), P["ubs_num"]):
            tw = tp + 0.045 * iz + 0.02 * rng.random()
            color_to(o, tw, col[:3] + (0.5,), 0.07)
            color_to(o, tw + 0.10, col, 0.28)
        key(o, "scale", 1, FS[o.name], "CONSTANT")
        key(o, "scale", f_hide, [TINY] * 3, "CONSTANT")
        t_land = P["mega_t0"] + (P["mega_t1"] - P["mega_t0"]) * (n + 1) / 1000.0
        fl = F(t_land)
        key(o, "scale", fl - 6, FS[o.name], "CONSTANT")
        key(o, "location", 1, (x, y, z), "CONSTANT")
        key(o, "location", fl - 6, (x, y, z + 3.2), "QUAD_IN")
        key(o, "location", fl, (x, y, z), "CONSTANT")

    # hero pawn: waits at the bottom, climbs 25 steps (one per year), stays at the top
    hero = add("hero", PAWN_M, step_pos(0), WHITE, (1.25, 1.25, 1.25))
    key(hero, "location", 1, step_pos(0), "CONSTANT")
    f0, f1 = F(P["climb_t0"]), F(P["climb_t1"])
    for f in range(f0, f1 + 1):
        s = min(NST, max(0.0, ((f - 1) / FPS - P["climb_t0"]) / h))
        key(hero, "location", f, hop_pos(s) if s < NST else stairs_point(NST), "LINEAR")
    key(hero, "location", f1 + 1, step_pos(NST), "CONSTANT")

    # steady climbers for the closing shots
    t_pa = SC["paths"][0]
    for j in range(4):
        o = add(f"climber{j}", PAWN_M, step_pos(0), [WHITE, GOLD, WHITE, GOLD][j], (1.1, 1.1, 1.1))
        hidden_from_start(o); show_at(o, t_pa)
        per, s0 = 0.9, 3 * j + 1
        for f in range(F(t_pa), NF + 1):
            tt = (f - 1) / FPS - t_pa + 0.22 * j
            n_h = int(tt // per); u = min(1.0, (tt % per) / 0.34)
            s = min(NST - 1.0, s0 + n_h + smooth(u))
            p = stairs_point(s) if u >= 1.0 else hop_pos(s)
            p.x += (-0.55, 0.5, -0.2, 0.6)[j]
            key(o, "location", f, p, "LINEAR")

    # a small storefront: "owning a business"
    bx, by = BIZ
    parts = [add("biz_body", UNIT, (bx, by, 0), WHITE, (2.0, 1.4, 1.25)),
             add("biz_roof", UNIT, (bx, by, 1.25), DIM, (2.2, 1.6, 0.14)),
             add("biz_awn", UNIT, (bx, by - 0.92, 0.92), RED, (2.0, 0.62, 0.07)),
             add("biz_door", UNIT, (bx - 0.5, by - 0.71, 0), DARK, (0.44, 0.05, 0.82)),
             add("biz_win", UNIT, (bx + 0.38, by - 0.71, 0.36), GLASS, (0.85, 0.05, 0.46))]
    OBJ["biz_awn"].rotation_euler = (0.40, 0, 0)
    for o in parts:
        hidden_from_start(o); pop(o, P["pa_right2"], 0.35)

    ANCH["gold1"] = ("pt", wp("W1", (GOLD1[0], GOLD1[1], GOLD1[2] + CUBE + 0.18)))
    ANCH["gold1_c"] = ("pt", wp("W1", (GOLD1[0], GOLD1[1], GOLD1[2] + CUBE / 2)))
    ANCH["hero"] = ("obj", "hero", Vector((0, 0, 0.95)))
    ANCH["mega_top"] = ("pt", wp("W1", (MEGA_C[0], MEGA_C[1], MEGA_H + 0.15)))
    ANCH["mega_front"] = ("pt", wp("W1", (MEGA_C[0], MY0 - CUBE / 2, MEGA_H / 2)))
    ANCH["mega_base"] = ("pt", wp("W1", (MEGA_C[0], MY0 - CUBE / 2, 0)))
    ANCH["stairs_mid"] = ("pt", wp("W1", (ST_X, 12.5 * ST_D, 12.5 * ST_R + 0.2)))
    ANCH["stairs_base"] = ("pt", wp("W1", (ST_X, -0.5, 0)))
    ANCH["stairs_top"] = ("pt", wp("W1", (ST_X, NST * ST_D, NST * ST_R)))
    ANCH["biz"] = ("pt", wp("W1", (bx, by, 1.6)))


# ------------------------------------------------------------------ W2: 755 bars


def build_w2():
    t0, t1 = P["acc_t0"], P["acc_t1"]
    t_shim = TL.cue(1, "hold")
    for i in range(NBAR):
        r, c = divmod(i, BCOLS)
        v = 0.92 + 0.14 * rng.random()
        o = add(f"bar{i}", BAR_M, ((c - (BCOLS - 1) / 2) * BX, r * BY, 0), (GOLD[0] * v, GOLD[1] * v, GOLD[2] * v, 1.0), org="W2")
        hidden_from_start(o)
        pop(o, t0 + (t1 - t0) * ease_out_inv((i + 1) / NBAR), 0.20)
        # one shimmer wave from front to back
        ts = t_shim + 0.9 * r / (NBAR // BCOLS)
        c0 = CUR[o.name]
        color_to(o, ts, c0[:3] + (0.45,), 0.12)
        color_to(o, ts + 0.14, c0[:3] + (1.0,), 0.25)
    ANCH["w2_c"] = ("pt", wp("W2", (0, 8.0, 0)))


# ------------------------------------------------------------------ W3: 100 pawns = 100% of those surveyed


def build_w3():
    pw = []
    for n in range(100):
        j, i = divmod(n, 10)
        o = add(f"sv{n}", PAWN_M, (i - 4.5, j - 4.5, 0), DIM, (1.15, 1.15, 1.15), org="W3")
        hidden_from_start(o)
        pop(o, P["sv_pop"] + 0.10 * j + 0.03 * i, 0.26)
        x, y = o.location.x, o.location.y
        fr_ = F(TL.cue(3, "10000") + 0.05 * j + 0.03 * i)
        key(o, "location", 1, (x, y, 0), "CONSTANT")
        key(o, "location", fr_, (x, y, 0), "CUBIC_OUT")
        key(o, "location", fr_ + 4, (x, y, 0.38), "QUAD_IN")
        key(o, "location", fr_ + 8, (x, y, 0), "CONSTANT")
        pw.append(o)
    for n, o in enumerate(pw):                      # 79 of 100: inherited nothing
        if n < 79:
            color_to(o, P["sv_79"] + 0.010 * n, GREEN, 0.15)
    for n, o in enumerate(pw):                      # back to neutral, then 8 in 10: company 401(k)
        color_to(o, P["sv_reset"], DIM, 0.12)
        if n < 80:
            color_to(o, P["sv_8in10"] + 0.009 * n, GOLD, 0.15)
    t_ca = SC["caution"][0]
    for n, o in enumerate(pw):                      # caution scene: neutral, then the Bank of America split 25 / 43 / 32
        color_to(o, P["ca_stamp"] + 0.05 + 0.004 * n, DIM, 0.35)
        col = GREEN if n < 25 else (GOLD if n < 68 else RED)
        color_to(o, P["ca_groups"] + 0.009 * n, col, 0.15)
        if n < 25:
            x, y, z = o.location
            fh = F(P["ca_hop"] + 0.012 * n)
            key(o, "location", fh, (x, y, 0), "CUBIC_OUT")
            key(o, "location", fh + 5, (x, y, 0.55), "QUAD_IN")
            key(o, "location", fh + 10, (x, y, 0), "CONSTANT")
    ANCH["grid_c"] = ("pt", wp("W3", (0, 0, 0.5)))
    ANCH["grid_front"] = ("pt", wp("W3", (0, -4.5, 0)))
    ANCH["grid_back"] = ("pt", wp("W3", (0, 4.5, 1.0)))


# ------------------------------------------------------------------ W4: five careers, equal rows


def build_w4():
    cols = [GREEN, GOLD, WHITE, GREEN, GOLD]
    for b in range(1, 6):
        add(f"bl{b}", UNIT, (0, (TREAD * b + TREAD * 5 + 0.4) / 2, b - 1), SLATE, (5.8, TREAD * 5 + 0.4 - TREAD * b, 1.0), org="W4")
    for idx in range(5):
        s = 4 - idx                                 # first career in the source's list = top row
        o = add(f"car{idx}", PAWN_M, (-2.15, TREAD * s + 0.36, s), cols[idx], (1.05, 1.05, 1.05), org="W4")
        hidden_from_start(o); pop(o, P["car_t"][idx] - 0.03, 0.26)
        wall = OBJ[f"bl{s + 1}"]
        color_at(wall, 0, DARK if False else SLATE)
        color_to(wall, P["car_t"][idx] - 0.03, SLATE2, 0.10)
        color_to(wall, P["car_t"][idx] + 0.22, SLATE, 0.35)
        ANCH[f"car{idx}"] = ("pt", wp("W4", (-1.45, TREAD * (s + 1) - 0.03, s + 0.5)))


# ------------------------------------------------------------------ W5: 2,301 vs 1,001


def build_w5():
    hl, hr = COL_H, COL_H * 1001 / 2301
    for name, x, hh, col, a, b in (("colL", -1.55, hl, GREEN, P["ubs_l0"], P["ubs_l1"]), ("colR", 1.55, hr, GOLD, P["ubs_r0"], P["ubs_r1"])):
        o = add(name, UNIT, (x, 0, 0), col, (2.3, 2.3, hh), org="W5")
        key(o, "scale", 1, (TINY, TINY, TINY), "CONSTANT")
        fa, fb = F(a), F(b)
        for f in range(fa, fb + 1):
            key(o, "scale", f, (2.3, 2.3, max(TINY, hh * ease_out((f - fa) / (fb - fa)))), "LINEAR")
        key(o, "scale", fb + 1, (2.3, 2.3, hh), "CONSTANT")
        ANCH[name + "_top"] = ("obj", name, Vector((0, -0.5, 1.0)))
        ANCH[name + "_base"] = ("pt", wp("W5", (x, -1.15, 0)))
    for i in range(10):
        o = add(f"ub{i}", PAWN_M, ((i - 4.5) * 0.68, -2.5, 0), GREEN if i < 7 else GOLD, (1.1, 1.1, 1.1), org="W5")
        hidden_from_start(o)
        pop(o, (TL.cue(8, "7") + 0.07 * i) if i < 7 else (P["ubs_r0"] + 0.05 + 0.09 * (i - 7)), 0.26)
    ANCH["ub_left"] = ("pt", wp("W5", ((3 - 4.5) * 0.68, -2.5, 1.15)))
    ANCH["ub_right"] = ("pt", wp("W5", ((8 - 4.5) * 0.68, -2.5, 1.15)))


# ------------------------------------------------------------------ W6: what the average billionaire's wealth is made of


def build_w6():
    cols = [GREEN, GREEN2, GOLD, WHITE]
    z = 0.0
    for i, pct in enumerate(STK):
        hh = pct * STK_K
        o = add(f"seg{i}", UNIT, (0, 0, z), cols[i], (2.6, 2.6, hh - 0.03), org="W6")
        hidden_from_start(o)
        f0 = F(P["stk_seg"][i])
        x, y = o.location.x, o.location.y
        key(o, "scale", f0, FS[o.name], "CONSTANT")
        key(o, "location", 1, (x, y, z), "CONSTANT")
        key(o, "location", f0, (x, y, z + 4.5), "BOUNCE")
        key(o, "location", f0 + 13, (x, y, z), "CONSTANT")
        if i < 2:
            color_to(o, P["stk_lab"], cols[i][:3] + (0.55,), 0.10)
            color_to(o, P["stk_lab"] + 0.14, cols[i], 0.45)
        ANCH[f"seg{i}_r"] = ("pt", wp("W6", (1.3, -1.3, z + hh / 2)))
        ANCH[f"seg{i}_l"] = ("pt", wp("W6", (-1.3, -1.3, z + hh / 2)))
        ANCH[f"seg{i}_lt"] = ("pt", wp("W6", (-1.3, -1.3, z + hh - 0.03)))
        ANCH[f"seg{i}_lb"] = ("pt", wp("W6", (-1.3, -1.3, z)))
        z += hh
    ANCH["stack_top"] = ("pt", wp("W6", (0, 0, z + 0.1)))


build_w1(); build_w2(); build_w3(); build_w4(); build_w5(); build_w6()

# ------------------------------------------------------------------ camera


def orbit(org, c, dist, az, el, lens):
    az, el = math.radians(az), math.radians(el)
    c = wp(org, c)
    pos = c + dist * Vector((math.sin(az) * math.cos(el), -math.cos(az) * math.cos(el), math.sin(el)))
    return (pos, c, lens)


def free(org, pos, target, lens):
    return (wp(org, pos), wp(org, target), lens)


def mixpose(a, b, u):
    return (a[0].lerp(b[0], u), a[1].lerp(b[1], u), a[2] + (b[2] - a[2]) * u)


SEGS = []


def seg(t0, t1, a, b, ease="lin"):
    e = {"lin": lambda u: u, "io": smooth, "out": ease_out}[ease]
    SEGS.append((t0, t1, lambda t: mixpose(a, b, e((t - t0) / max(1e-6, t1 - t0)))))


def chase(t0, t1):
    h = (P["climb_t1"] - P["climb_t0"]) / NST

    def f(t):
        u = (t - P["climb_t0"]) / (P["climb_t1"] - P["climb_t0"])
        q = stairs_point(min(NST - 1e-4, NST * smooth(u)))
        g = smooth((t - t0) / (t1 - t0))
        off = Vector((-1.9, -4.6, 2.5)).lerp(Vector((-3.3, -3.4, 1.8)), g)
        g2 = smooth((t - P["climb_t1"] + 0.9) / 1.6)          # at the top: settle on the pawn and the $1M cube
        toff = Vector((0, 2.2, 1.15)).lerp(Vector((0, 0.65, 0.75)), g2)
        return (q + off, q + toff, 28)
    SEGS.append((t0, t1, f))


a, b = SC["hook"]
seg(a, b, orbit("W1", (0.9, 4.6, 1.87), 15.0, -24, 11, 24), orbit("W1", (0.9, 4.6, 1.87), 13.9, -15, 13, 24))
a, b = SC["accounts"]
tm = P["acc_t1"] + 0.35
p0 = free("W2", (-1.0, -4.0, 1.3), (0, 6.0, 0.2), 24)
p1 = free("W2", (0, -7.5, 12.0), (0, 5.6, 0), 26)
p2 = free("W2", (1.3, -8.3, 12.8), (0, 5.6, 0), 26)
seg(a, tm, p0, p1, "io"); seg(tm, b, p1, p2)
a, b = SC["stairs"]
chase(a, b)
a, b = SC["survey"]
seg(a, b, orbit("W3", (0, 0, 0.4), 25.5, -24, 36, 35), orbit("W3", (0, 0, 0.4), 22.5, 6, 34, 35))
a, b = SC["careers"]
seg(a, b, orbit("W4", (0.1, 1.9, 2.2), 18.8, -12, 9, 50), orbit("W4", (0.1, 1.9, 2.2), 18.2, -5, 10, 50))
a, b = SC["caution"]
seg(a, b, orbit("W3", (0, -2.6, 0), 28, 28, 50, 35), orbit("W3", (0, -2.6, 0), 27, 14, 50, 35))
a, b = SC["question"]
q0 = orbit("W1", (ST_X, 9.2, 4.6), 5.2, -32, 6, 35)
q1 = orbit("W1", (ST_X, 9.2, 4.6), 6.4, -28, 8, 35)
seg(a, b, q0, q1)
a, b = SC["scale"]
s1 = orbit("W1", (1.2, 5.8, 1.0), 17.5, -26, 15, 28)
s2 = orbit("W1", (1.2, 5.8, 1.0), 16.5, -14, 17, 28)
tm = P["mega_t1"] - 0.1
seg(a, tm, q1, s1, "io"); seg(tm, b, s1, s2)
a, b = SC["ubs"]
seg(a, b, orbit("W5", (0, -0.4, 1.9), 12.8, -16, 9, 30), orbit("W5", (0, -0.4, 1.9), 12.3, 8, 10, 30))
a, b = SC["stakes"]
seg(a, b, orbit("W6", (2.1, 0, 2.9), 15.5, 18, 8, 35), orbit("W6", (2.1, 0, 2.9), 15.0, 5, 9, 35))
a, b = SC["paths"]
e0 = orbit("W1", (0.8, 5.0, 1.9), 17.5, -22, 15, 28)
e1 = orbit("W1", (0.8, 5.0, 1.9), 19.0, -10, 19, 28)
e2 = orbit("W1", (0.8, 5.0, 1.9), 21.0, 0, 23, 28)
seg(a, b, e0, e1)
a, b = SC["end"]
seg(a, b + 0.1, e1, e2)


def cam_pose(t):
    for t0, t1, f in SEGS:
        if t0 <= t < t1:
            return f(t)
    return SEGS[-1][2](min(t, SEGS[-1][1]))


OBJ["cam"], OBJ["tgt"], OBJ["cam_d"] = cam, tgt, cam_d
for f in range(1, NF + 1):
    pos, tg, lens = cam_pose((f - 1) / FPS)
    key(cam, "location", f, pos, "LINEAR"); key(tgt, "location", f, tg, "LINEAR")
    KEYS.setdefault(("cam_d", "lens", 0), []).append((float(f), float(lens), "LINEAR"))
bake()

# ------------------------------------------------------------------ render settings
scn.render.engine = "CYCLES"
c = scn.cycles
c.device = "CPU"; c.samples = SPP; c.use_adaptive_sampling = False; c.use_denoising = False
c.max_bounces = 0; c.diffuse_bounces = 0; c.glossy_bounces = 0; c.transmission_bounces = 0; c.volume_bounces = 0
c.transparent_max_bounces = 2; c.caustics_reflective = False; c.caustics_refractive = False
c.use_auto_tile = False
scn.render.use_persistent_data = True
scn.render.use_motion_blur = False
scn.view_settings.view_transform = "Standard"; scn.view_settings.look = "None"
scn.render.image_settings.file_format = "PNG"; scn.render.image_settings.color_mode = "RGB"
scn.render.image_settings.compression = 15
scn.render.film_transparent = False

b = EP / "build"


def render_frame(f, path):
    scn.frame_set(f)
    scn.render.filepath = str(path)
    bpy.ops.render.render(write_still=True)


if MODE == "preview":
    scn.render.resolution_percentage = int(argv[3]) if len(argv) > 3 else 40
    scn.render.threads_mode = "FIXED"; scn.render.threads = 4
    out = b / "preview3d"; out.mkdir(parents=True, exist_ok=True)
    for f in [int(x) for x in argv[2].split(",")]:
        t = time.time()
        render_frame(f, out / f"{f:04d}.png")
        dg = bpy.context.evaluated_depsgraph_get()
        co = world_to_camera_view(scn, cam.evaluated_get(dg), tgt.evaluated_get(dg).matrix_world.translation)
        print(f"PREVIEW frame {f} t={(f - 1) / FPS:.2f}s {time.time() - t:.2f}s target at y={1 - co.y:.3f} of height")
elif MODE == "render":
    k, n = int(argv[2]), int(argv[3])
    scn.render.resolution_x, scn.render.resolution_y = R3D
    scn.render.resolution_percentage = 100
    scn.render.threads_mode = "FIXED"; scn.render.threads = 1      # run several of these side by side, each with `blender -t 1`
    out = b / "frames3d"; out.mkdir(parents=True, exist_ok=True)
    only = None
    if len(argv) > 4:
        lo, hi = [int(x) for x in argv[4].split("-")]
        only = range(lo, hi + 1)
    t_all = time.time(); done = 0
    for f in range(1, NF + 1):
        if (f - 1) % n != k or (only is not None and f not in only):
            continue
        dst = out / f"{f:04d}.png"
        if dst.exists() and dst.stat().st_size > 0:
            continue
        tmp = out / f"tmp{k}_{f:04d}.png"
        render_frame(f, tmp)
        os.replace(tmp, dst)
        done += 1
        if done % 25 == 0:
            print(f"RENDER part {k}/{n}: {done} frames, {(time.time() - t_all) / done:.2f}s per frame", flush=True)
    print(f"RENDER part {k}/{n} finished: {done} frames in {time.time() - t_all:.0f}s", flush=True)
elif MODE == "thumb":
    # one clean still for the thumbnail: same set as the opening shot, more samples, text room at the top
    scn.render.resolution_percentage = 100
    scn.render.threads_mode = "FIXED"; scn.render.threads = int(argv[2]) if len(argv) > 2 else 4
    c.samples = 48
    f = F(TL.cue(0, "billionaires") + 0.30)
    for ob in (cam, tgt, cam_d):
        ob.animation_data_clear()
    pos, tg, lens = orbit("W1", (0.9, 4.6, 2.2), 15.2, -20, 11, 24)
    cam.location, tgt.location, cam_d.lens = pos, tg, lens
    cam_d.shift_y = 0.045
    render_frame(f, b / "thumb3d.png")
    dg = bpy.context.evaluated_depsgraph_get()
    ce = cam.evaluated_get(dg)
    res = {}
    for name in ("gold1", "mega_top", "stairs_base", "mega_base"):
        co = world_to_camera_view(scn, ce, ANCH[name][1])
        res[name] = [round(co.x * W, 1), round((1 - co.y) * H, 1)]
    (b / "thumb_anchors.json").write_text(json.dumps(res))
    print("thumb3d.png written", res)
elif MODE == "anchors":
    res = {name: [] for name in ANCH}
    for f in range(1, NF + 1):
        scn.frame_set(f)
        dg = bpy.context.evaluated_depsgraph_get()
        ce = cam.evaluated_get(dg)
        for name, a in ANCH.items():
            pt = a[1] if a[0] == "pt" else OBJ[a[1]].evaluated_get(dg).matrix_world @ a[2]
            co = world_to_camera_view(scn, ce, pt)
            res[name].append([round(co.x * W, 1), round((1 - co.y) * H, 1), round(co.z, 2)])
    (b / "anchors.json").write_text(json.dumps(res))
    print("anchors.json written:", len(res), "anchors x", NF, "frames")
