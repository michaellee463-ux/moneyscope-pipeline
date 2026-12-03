"""Headless Blender renderer for MONEYSCOPE Shorts (1080x1920, 30 fps).

Run either way:
  blender -b --factory-startup -P pipeline/render.py -- <episode_dir> [--preview]
  python pipeline/render.py <episode_dir> [--preview]        (with `pip install bpy`)

Reads  spec.json, build/timings.json, build/audio_qc.json
Writes build/frames/####.png   (--preview: build/preview/####.png, 1 frame/sec)

Everything is flat emission shading in Cycles so it renders the same on a
CPU-only cloud box and on a laptop.
"""
import json
import math
import os
import sys
from pathlib import Path

import bpy
import bmesh

ROOT = Path(__file__).resolve().parent.parent
FONT = ROOT / "assets" / "fonts" / "ArchivoBlack-Regular.ttf"
FPS = 30
W, H = 1080, 1920
HALF_W, HALF_H = 4.5, 8.0  # scene units (ortho scale 16)
# Wednesday long-form (spec "format": "long"): 1920x1080. Scenes keep their
# 9x16-unit portrait design; every x position / width is stretched by XS so the
# graphics fill the wide frame, while text sizes and y positions stay the same.
XS = 1.0
FULL_HW = HALF_W

PALETTE = {
    "bg": "#0A1630", "bg2": "#10214A", "grid": "#16295A",
    "green": "#2BD67B", "gold": "#F5B700", "red": "#FF4D4D",
    "white": "#FFFFFF", "dim": "#9FB0D0", "pill": "#050B1A",
}


def lin(hexc):
    hexc = hexc.lstrip("#")
    out = []
    for i in (0, 2, 4):
        c = int(hexc[i:i + 2], 16) / 255
        out.append(c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4)
    return (*out, 1.0)


def col(name):
    return lin(PALETTE.get(name, name))


# ------------------------------------------------------------------ args
argv = sys.argv
argv = argv[argv.index("--") + 1:] if "--" in argv else argv[1:]
EP = Path(argv[0]).resolve()
PREVIEW = "--preview" in argv
spec = json.loads((EP / "spec.json").read_text())
LONG = spec.get("format") == "long"
if LONG:
    W, H = 1920, 1080
    XS = 2.2
    FULL_HW = HALF_H * W / H  # 14.22 units of real half-width
tim = json.loads((EP / "build" / "timings.json").read_text())
qc = json.loads((EP / "build" / "audio_qc.json").read_text())
DURATION = qc["duration"]
NFRAMES = int(math.ceil(DURATION * FPS))
S = tim["sentences"]


def fr(t):
    return int(round(t * FPS)) + 1


# ------------------------------------------------------------------ scene
bpy.ops.wm.read_factory_settings(use_empty=True)
scn = bpy.context.scene
scn.render.engine = "CYCLES"
scn.cycles.samples = int(os.environ.get("MS_SAMPLES", "12"))
scn.cycles.use_adaptive_sampling = False
scn.cycles.use_denoising = False
scn.cycles.max_bounces = 0
scn.cycles.transparent_max_bounces = 32
scn.render.use_persistent_data = True   # don't rebuild the scene for every frame
# Several renderer processes can share one frames folder (each skips frames
# another has claimed), which is how run.sh parallelises on multi-core boxes.
scn.render.use_overwrite = False
scn.render.use_placeholder = True
scn.render.film_transparent = False
scn.render.resolution_x, scn.render.resolution_y = W, H
scn.render.resolution_percentage = 100
scn.render.fps = FPS
scn.frame_start, scn.frame_end = 1, NFRAMES
scn.view_settings.view_transform = "Standard"
scn.view_settings.look = "None"
scn.render.image_settings.file_format = "PNG"
scn.render.image_settings.color_mode = "RGB"
scn.render.image_settings.compression = 15
try:  # use the GPU when there is one (Metal on a Mac); CPU in the cloud
    prefs = bpy.context.preferences.addons["cycles"].preferences
    for backend in ("METAL", "OPTIX", "CUDA", "HIP"):
        try:
            prefs.compute_device_type = backend
            prefs.get_devices()
            if any(d.type != "CPU" for d in prefs.devices):
                for d in prefs.devices:
                    d.use = True
                scn.cycles.device = "GPU"
                break
        except Exception:
            continue
except Exception:
    pass
print("cycles device:", scn.cycles.device)

world = bpy.data.worlds.new("w")
scn.world = world
world.color = (0, 0, 0)

cam_data = bpy.data.cameras.new("cam")
cam_data.type = "ORTHO"
cam_data.ortho_scale = 2 * HALF_H if not LONG else 2 * FULL_HW
cam = bpy.data.objects.new("cam", cam_data)
cam.location = (0, 0, 10)
scn.collection.objects.link(cam)
scn.camera = cam

font = bpy.data.fonts.load(str(FONT))

# ------------------------------------------------------------------ helpers
def material(color, name="m"):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    em = nt.nodes.new("ShaderNodeEmission")
    em.inputs["Color"].default_value = color
    em.inputs["Strength"].default_value = 1.0
    tr = nt.nodes.new("ShaderNodeBsdfTransparent")
    mix = nt.nodes.new("ShaderNodeMixShader")
    mix.inputs["Fac"].default_value = 1.0
    nt.links.new(tr.outputs[0], mix.inputs[1])
    nt.links.new(em.outputs[0], mix.inputs[2])
    nt.links.new(mix.outputs[0], out.inputs[0])
    try:
        m.surface_render_method = "BLENDED"
    except Exception:
        pass
    return m, mix.inputs["Fac"]


def link(obj):
    scn.collection.objects.link(obj)
    return obj


def text(body, size, color, x=0.0, y=0.0, z=0.0, align="CENTER", max_w=None, valign="CENTER", raw=False):
    if not raw:
        x *= XS
        max_w = max_w * XS if max_w else max_w
        size *= 1.15 if LONG else 1.0  # 1080-px-tall frame: text a bit larger
    cu = bpy.data.curves.new("t", "FONT")
    cu.body = body
    cu.font = font
    cu.size = size
    cu.align_x = align
    cu.align_y = valign
    ob = link(bpy.data.objects.new("t", cu))
    ob.location = (x, y, z)
    m, a = material(col(color) if isinstance(color, str) else color)
    cu.materials.append(m)
    if max_w:
        bpy.context.view_layer.update()
        w = ob.dimensions.x
        if w > max_w:
            f = max_w / w
            ob.scale = (f, f, 1)
    return ob


def rect(w, h, color, x=0.0, y=0.0, z=-0.01, anchor="center", raw=False):
    if not raw:
        x *= XS
        w *= XS
    me = bpy.data.meshes.new("r")
    bm = bmesh.new()
    x0 = 0.0 if anchor == "left" else -0.5
    y0 = 0.0 if anchor == "bottom" else -0.5
    vs = [bm.verts.new((x0, y0, 0)), bm.verts.new((x0 + 1, y0, 0)),
          bm.verts.new((x0 + 1, y0 + 1, 0)), bm.verts.new((x0, y0 + 1, 0))]
    bm.faces.new(vs)
    bm.to_mesh(me)
    bm.free()
    ob = link(bpy.data.objects.new("r", me))
    ob.location = (x, y, z)
    ob.scale = (w, h, 1)
    m, a = material(col(color) if isinstance(color, str) else color)
    me.materials.append(m)
    return ob


def alpha_key(ob, f, v):
    # key every material on the object (multi-face 3D graphics have several)
    for m in ob.data.materials:
        base = m.get("ms_alpha", 1.0)
        for n in m.node_tree.nodes:
            if n.type == "MIX_SHADER":
                n.inputs["Fac"].default_value = v * base
                n.inputs["Fac"].keyframe_insert("default_value", frame=f)


def render_window(ob, f_in, f_out=None):
    """Keep an object out of the render outside its time window, so stacks
    of invisible layers never eat Cycles' transparency bounces."""
    if f_in > 2:
        ob.hide_render = True
        ob.keyframe_insert("hide_render", frame=1)
    ob.hide_render = False
    ob.keyframe_insert("hide_render", frame=max(1, f_in - 2))
    if f_out is not None:
        ob.hide_render = True
        ob.keyframe_insert("hide_render", frame=f_out + 1)


def visible(ob, t_in, t_out=None, fade=0.18, pop=True):
    """Fade (and pop) an object in at t_in, out at t_out."""
    f_in = fr(t_in)
    render_window(ob, f_in, fr(t_out) if t_out is not None else None)
    if t_in <= 0.1:  # frame 1 must already show the hook at full strength
        alpha_key(ob, 1, 1.0)
        if t_out is not None:
            f_out = fr(t_out)
            alpha_key(ob, f_out - int(fade * FPS), 1.0)
            alpha_key(ob, f_out, 0.0)
        return
    alpha_key(ob, max(1, f_in - 1), 0.0)
    alpha_key(ob, f_in + int(fade * FPS), 1.0)
    if pop:
        s = tuple(ob.scale)
        ob.scale = (s[0] * 0.82, s[1] * 0.82, 1)
        ob.keyframe_insert("scale", frame=max(1, f_in - 1))
        ob.scale = (s[0] * 1.04, s[1] * 1.04, 1)
        ob.keyframe_insert("scale", frame=f_in + int(0.16 * FPS))
        ob.scale = s
        ob.keyframe_insert("scale", frame=f_in + int(0.28 * FPS))
    if t_out is not None:
        f_out = fr(t_out)
        alpha_key(ob, f_out - int(fade * FPS), 1.0)
        alpha_key(ob, f_out, 0.0)


def grow_x(ob, t_in, dur=0.6):
    w = ob.scale.x
    ob.scale.x = 0.0001
    ob.keyframe_insert("scale", index=0, frame=fr(t_in))
    ob.scale.x = w
    ob.keyframe_insert("scale", index=0, frame=fr(t_in + dur))


def grow_y(ob, t_in, dur=0.7):
    h = ob.scale.y
    ob.scale.y = 0.0001
    ob.keyframe_insert("scale", index=1, frame=fr(t_in))
    ob.scale.y = h
    ob.keyframe_insert("scale", index=1, frame=fr(t_in + dur))


COUNTERS = []


def counter(ob, t0, dur, to, decimals, prefix, suffix):
    COUNTERS.append((ob, fr(t0), fr(t0 + dur), to, decimals, prefix, suffix))


def fmt_num(v, decimals):
    return f"{v:,.{decimals}f}"


def on_frame(scene, *_):
    f = scene.frame_current
    for ob, f0, f1, to, dec, pre, suf in COUNTERS:
        u = min(1.0, max(0.0, (f - f0) / max(1, f1 - f0)))
        u = 1 - (1 - u) ** 3
        ob.data.body = f"{pre}{fmt_num(to * u, dec)}{suf}"


# ------------------------------------------------------------------ persistent layer
bg = rect(2 * FULL_HW + 0.2, 2 * HALF_H + 0.2, "bg", z=-2, raw=True)
glow = rect(14 if not LONG else 30, 7, "bg2", y=1.0, z=-1.9, raw=True)
glow.rotation_euler[2] = 0.35 if not LONG else 0.2
GX = int(math.ceil(FULL_HW)) + 1
for i in range(-GX, GX + 1):
    g = rect(0.025, 40, "grid", x=i * 1.0, z=-1.8, raw=True)
    if not LONG:  # long-form keeps a still grid so still frames can be reused
        g.keyframe_insert("location", frame=1)
        g.location.y = 1.0
        g.keyframe_insert("location", frame=NFRAMES)
for i in range(-12, 13):
    g = rect(2 * FULL_HW + 2, 0.025, "grid", y=i * 1.0, z=-1.8, raw=True)
    if not LONG:
        g.keyframe_insert("location", frame=1)
        g.location.y = i * 1.0 + 1.0
        g.keyframe_insert("location", frame=NFRAMES)
for fc_ob in bpy.data.objects:
    if fc_ob.animation_data and fc_ob.animation_data.action:
        try:
            for fc in fc_ob.animation_data.action.fcurves:
                for kp in fc.keyframe_points:
                    kp.interpolation = "LINEAR"
        except Exception:
            pass

brand = text("MONEYSCOPE", 0.42, "gold", y=7.15, z=0.1)
BK = 1.15 if LONG else 1.0
dot = rect(0.16 * BK, 0.16 * BK, "green", x=-1.95 * BK, y=7.17, z=0.1, raw=True)
if not LONG:  # Shorts progress bar (long-form has YouTube's own scrubber)
    prog_bg = rect(2 * HALF_W, 0.07, "grid", x=-HALF_W, y=7.72, z=0.1, anchor="left")
    prog = rect(2 * HALF_W, 0.07, "green", x=-HALF_W, y=7.72, z=0.11, anchor="left")
    prog.scale.x = 0.0001
    prog.keyframe_insert("scale", index=0, frame=1)
    prog.scale.x = 2 * HALF_W
    prog.keyframe_insert("scale", index=0, frame=NFRAMES)
    for fc in prog.animation_data.action.fcurves if hasattr(prog.animation_data.action, "fcurves") else []:
        for kp in fc.keyframe_points:
            kp.interpolation = "LINEAR"

# ------------------------------------------------------------------ captions
CAP_Y = -5.55


def caption_chunks(caption, t0, t1, max_chars=24):
    words = caption.split()
    chunks, cur = [], []
    for w in words:
        if cur and len(" ".join(cur + [w])) > max_chars:
            chunks.append(cur)
            cur = []
        cur.append(w)
    if cur:
        chunks.append(cur)
    # never leave a lonely short chunk at the end ("card")
    if len(chunks) > 1 and len(" ".join(chunks[-1])) < 9:
        last = chunks.pop()
        chunks[-1] += last
    total =sum(len(" ".join(c)) + 2 for c in chunks)
    out, t = [], t0
    for c in chunks:
        d = (t1 - t0) * (len(" ".join(c)) + 2) / total
        out.append((" ".join(c), t, t + d))
        t += d
    return out


for i, s in enumerate(spec["sentences"]):
    st = S[i]
    for body, a, z in caption_chunks(s["caption"], st["start"], st["end"], max_chars=24 if not LONG else 56):
        tob = text(body, 0.56, "white", y=CAP_Y, z=0.3, max_w=8.2)
        bpy.context.view_layer.update()
        pw, ph = tob.dimensions.x + 0.55, tob.dimensions.y + 0.42
        pill = rect(pw, ph, "pill", y=CAP_Y, z=0.25, raw=True)
        for ob in (tob, pill):
            render_window(ob, fr(a), fr(z))
            alpha_key(ob, 1, 0.0)
            alpha_key(ob, max(1, fr(a) - 1), 0.0)
            alpha_key(ob, fr(a), 1.0 if ob is tob else 0.82)
            alpha_key(ob, fr(z) - 1, 1.0 if ob is tob else 0.82)
            alpha_key(ob, fr(z), 0.0)
        for ob in (tob,):
            ob.scale = (ob.scale[0] * 0.92, ob.scale[1] * 0.92, 1)
            ob.keyframe_insert("scale", frame=fr(a))
            ob.scale = (ob.scale[0] / 0.92, ob.scale[1] / 0.92, 1)
            ob.keyframe_insert("scale", frame=fr(a) + 3)

# ------------------------------------------------------------------ 3D money graphics (Dec 2026)
# Flat-shaded 3D look in the orthographic camera: every solid is drawn as a
# front face + a lighter top face + a darker side face (depth goes up-right),
# so bars, cash bricks and stacks read as 3D objects, not flat boxes.
sys.path.insert(0, str(ROOT / "pipeline"))
import moneymath  # noqa: E402

DX, DY = 0.34, 0.24  # depth offset of a solid (up and to the right)


def shade(hexname, k):
    c = col(hexname) if isinstance(hexname, str) else hexname
    return tuple(min(1.0, max(0.0, v * k)) for v in c[:3]) + (1.0,)


def solid(w, h, color, x=0.0, y=0.0, z=0.0, depth=1.0, alpha=1.0, band=None):
    """A 3D-looking box with its bottom-left front corner at (x, y).
    Origin sits on the bottom edge so scale.y grows it upward."""
    dx, dy = DX * depth, DY * depth
    x *= XS
    w *= XS
    me = bpy.data.meshes.new("solid")
    bm = bmesh.new()
    V = lambda a, b: bm.verts.new((a, b, 0))
    f = bm.faces.new([V(0, 0), V(w, 0), V(w, h), V(0, h)])            # front
    t = bm.faces.new([V(0, h), V(w, h), V(w + dx, h + dy), V(dx, h + dy)])  # top
    sd = bm.faces.new([V(w, 0), V(w + dx, dy), V(w + dx, h + dy), V(w, h)])  # side
    f.material_index, t.material_index, sd.material_index = 0, 1, 2
    faces = 3
    if band:  # paper strap across a cash brick
        bh = h * 0.22
        b = bm.faces.new([V(w * 0.38, 0), V(w * 0.62, 0), V(w * 0.62, h), V(w * 0.38, h)])
        b.material_index = 3
        faces = 4
    bm.to_mesh(me)
    bm.free()
    ob = link(bpy.data.objects.new("solid", me))
    ob.location = (x, y, z)
    for i, k in enumerate((1.0, 1.45, 0.62)[:3]):
        m, _ = material(shade(color, k), "sf")
        m["ms_alpha"] = alpha
        me.materials.append(m)
    if band:
        m, _ = material(col(band), "band")
        m["ms_alpha"] = alpha
        me.materials.append(m)
    for m in me.materials:
        for n in m.node_tree.nodes:
            if n.type == "MIX_SHADER":
                n.inputs["Fac"].default_value = alpha
    return ob


def poly(points, color, z=0.0, alpha=1.0):
    me = bpy.data.meshes.new("poly")
    bm = bmesh.new()
    bm.faces.new([bm.verts.new((a * XS, b, 0)) for a, b in points])
    bm.to_mesh(me)
    bm.free()
    ob = link(bpy.data.objects.new("poly", me))
    ob.location.z = z
    m, _ = material(col(color) if isinstance(color, str) else color)
    m["ms_alpha"] = alpha
    me.materials.append(m)
    return ob


def disc(r, color, x=0.0, y=0.0, z=0.2):
    me = bpy.data.meshes.new("disc")
    bm = bmesh.new()
    bmesh.ops.create_circle(bm, cap_ends=True, radius=r, segments=32)
    bm.to_mesh(me)
    bm.free()
    ob = link(bpy.data.objects.new("disc", me))
    ob.location = (x * XS, y, z)
    m, _ = material(col(color))
    me.materials.append(m)
    return ob


def seg(p, q, thick, color, z=0.1, alpha=1.0):
    (x0, y0), (x1, y1) = p, q
    x0, x1 = x0 * XS, x1 * XS
    L = math.hypot(x1 - x0, y1 - y0)
    ob = rect(L + thick * 0.6, thick, color, x=(x0 + x1) / 2, y=(y0 + y1) / 2, z=z, raw=True)
    ob.rotation_euler[2] = math.atan2(y1 - y0, x1 - x0)
    if alpha != 1.0:
        ob.data.materials[0]["ms_alpha"] = alpha
    return ob


def show_at(ob, t_in, t_out, alpha=None):
    """Hard cut in (no pop) — used for progressively drawn lines."""
    render_window(ob, fr(t_in), fr(t_out) if t_out is not None else None)
    alpha_key(ob, max(1, fr(t_in) - 1), 0.0)
    alpha_key(ob, fr(t_in), 1.0)
    if t_out is not None:
        alpha_key(ob, fr(t_out) - 4, 1.0)
        alpha_key(ob, fr(t_out), 0.0)


def dashed(x0, x1, y, color, t_in, t_out, z=0.05):
    x = x0
    while x < x1:
        d = rect(min(0.22, x1 - x), 0.05, color, x=x, y=y, z=z, anchor="left")
        visible(d, t_in, t_out, pop=False)
        x += 0.36


def stack(x, base, n_bricks, color, t_in, t_out, bw=1.9, bh=0.5, alpha=1.0, step=0.05, band="gold"):
    """Cash stack: n_bricks (may be fractional) 3D bricks piling up from base."""
    full = int(n_bricks)
    part = n_bricks - full
    tops = []
    for i in range(full + (1 if part > 0.02 else 0)):
        h = bh if i < full else bh * part
        y = base + i * bh
        b = solid(bw, h * 0.92, color, x=x, y=y, z=0.02 + i * 0.001, depth=1.6, alpha=alpha,
                  band=band if h > bh * 0.5 else None)
        ta = t_in + i * step
        if t_in <= 0.1:
            render_window(b, 1, fr(t_out) if t_out else None)
            alpha_key(b, 1, 1.0)
            if t_out:
                alpha_key(b, fr(t_out) - 5, 1.0)
                alpha_key(b, fr(t_out), 0.0)
        else:
            visible(b, ta, t_out, pop=False)
            # drop in from above
            b.location.y = y + 0.9
            b.keyframe_insert("location", index=1, frame=max(1, fr(ta) - 1))
            b.location.y = y
            b.keyframe_insert("location", index=1, frame=fr(ta) + 5)
        tops.append(y + h)
    return base + n_bricks * bh


def sent_t(idx, frac=0.0):
    st = S[idx]
    return st["start"] + frac * (st["end"] - st["start"])

# ------------------------------------------------------------------ scenes
scenes = spec["scenes"]


def scene_window(k):
    t0 = max(0.0, S[scenes[k]["at"]]["start"] - 0.08)
    t1 = S[scenes[k + 1]["at"]]["start"] - 0.08 if k + 1 < len(scenes) else None
    return t0, t1


def tag(body, t0, t1):
    if body:
        ob = text(body, 0.25 if not LONG else 0.3, "dim", y=-7.25, z=0.2, max_w=8.4)
        visible(ob, t0, t1, pop=False)


for k, sc in enumerate(scenes):
    t0, t1 = scene_window(k)
    typ = sc["type"]
    c = sc.get("color", "white")
    if typ == "big_number":
        lab = text(sc["label"], 0.46, "white", y=3.3, max_w=8.2)
        final = f"{sc.get('prefix','')}{fmt_num(sc['count_to'], sc['decimals'])}{sc.get('suffix','')}"
        num = text(final, 2.3, c, y=1.2, max_w=8.4)
        if t0 > 0.1 and not LONG and not sc.get("static"):  # spec "static": true shows official rates without a count-up; frame-1 hook shows its true number; long-form never shows partial official figures
            counter(num, t0 + 0.1, 1.1, sc["count_to"], sc["decimals"], sc.get("prefix", ""), sc.get("suffix", ""))
        bar = rect(5.5, 0.09, c, y=-0.2)
        sub = text(sc.get("sub", ""), 0.5, "dim", y=-0.95, max_w=8.2)
        visible(lab, t0, t1)
        visible(num, t0 + 0.05, t1)
        visible(bar, t0 + 0.2, t1, pop=False)
        grow_x(bar, t0 + 0.2, 0.5)
        visible(sub, t0 + 0.6, t1)
    elif typ in ("statement", "title"):
        lines = sc["lines"]
        size = 1.05 if typ == "statement" else 1.15
        y0 = 1.4 + (len(lines) - 1) * size * 0.62
        if typ == "title":
            badge_t = text(sc["badge"], 0.42, "bg", y=y0 + 1.75, z=0.2, max_w=7.5)
            bpy.context.view_layer.update()
            badge = rect(badge_t.dimensions.x + 0.6, 0.85, c, y=y0 + 1.75, z=0.1, raw=True)
            visible(badge, t0, t1)
            visible(badge_t, t0, t1)
        for j, ln in enumerate(lines):
            colr = c if (typ == "statement" or j == len(lines) - 1) else "white"
            ob = text(ln, size, colr, y=y0 - j * size * 1.24, max_w=8.4)
            visible(ob, t0 + 0.12 * j + (0.25 if typ == "title" else 0), t1)
    elif typ == "ladder":
        ttl = text(sc["title"], 0.4, "white", y=5.55, max_w=8.4)
        visible(ttl, t0, t1, pop=False)
        maxv = max(r["value"] for r in sc["rows"])
        for j, r in enumerate(sc["rows"]):
            gap = sc.get("row_gap", 2.2)
            compact = gap < 2.0  # many rows: bar right under the label, detail under the bar
            y = (4.6 if compact else 4.0) - j * gap
            ta = sent_t(r["reveal_at"], r.get("reveal_frac", 0.0)) - 0.05
            lab = text(r["label"], 0.5 if compact else 0.55, r["color"], x=-4.1, y=y, align="LEFT", max_w=4.5)
            det = text(r["detail"], 0.3 if compact else 0.34, "dim", x=-4.1,
                       y=y - (1.0 if compact else 0.62), align="LEFT", max_w=8.2)
            bar = rect(7.0 * r["value"] / maxv, 0.3 if compact else 0.42, r["color"], x=-4.1,
                       y=y - (0.62 if compact else 1.3), anchor="left")
            val = text(r["value_text"], 0.55 if compact else 0.6, "white", x=4.1, y=y, align="RIGHT", max_w=3.6)
            visible(lab, ta, t1)
            visible(det, ta + 0.1, t1, pop=False)
            visible(bar, ta + 0.05, t1, pop=False)
            grow_x(bar, ta + 0.05, 0.7)
            visible(val, ta + 0.5, t1)
    elif typ == "compare":
        L, R = sc["left"], sc["right"]
        vals = []
        for side, x in ((L, -2.2), (R, 2.2)):
            v = float(side["value"].replace("$", "").replace(",", ""))
            vals.append((side, x, v))
        maxv = max(v for _, _, v in vals)
        for j, (side, x, v) in enumerate(vals):
            ta = t0 + j * 0.9
            h = 5.2 * v / maxv
            bar = rect(2.6, h, side["color"], x=x, y=-3.9, anchor="bottom")
            bar.location.x = x * XS
            valt = text(side["value"], 1.0, side["color"], x=x, y=-3.9 + h + 0.75, max_w=4.0)
            lab = text(side["label"], 0.42, "white", x=x, y=-4.45, max_w=4.0)
            visible(bar, ta, t1, pop=False)
            grow_y(bar, ta, 0.7)
            visible(valt, ta + 0.55, t1)
            visible(lab, ta, t1, pop=False)
    elif typ == "end_card":
        lines = sc["lines"]
        a = text(lines[0], 0.8, "white", y=2.6, max_w=8.0)
        b = text(lines[1], 1.45, "gold", y=1.1, max_w=8.6)
        sub = text(sc.get("sub", ""), 0.45, "dim", y=-0.2, max_w=8.0)
        visible(a, t0, None)
        visible(b, t0 + 0.12, None)
        visible(sub, t0 + 0.3, None)
    elif typ == "drop":
        # hook: 2022 ghost stack vs 2025 red stack, big % drop, all on screen at frame 1
        lab = text(sc["label"], 0.42, "white", y=6.25, max_w=8.4)
        pct = text(sc["pct_text"], 2.1, "red", x=1.0, y=4.25, max_w=5.6)
        arr = poly([(-3.5, 5.1), (-2.5, 5.1), (-2.5, 4.35), (-1.95, 4.35), (-3.0, 3.1), (-4.05, 4.35), (-3.5, 4.35)], "red", z=0.1)
        base = -4.25
        unit = sc["brick_value"]
        hl = stack(-3.6, base, sc["from"] / unit, "dim", t0, t1, bw=2.6, bh=0.5, alpha=0.35, band=None)
        hr = stack(0.9, base, sc["to"] / unit, "green", t0, t1, bw=2.6, bh=0.5, band="gold")
        a = text(sc["from_text"], 0.5, "dim", x=-2.15, y=hl + 0.75, max_w=3.6)
        b = text(sc["to_text"], 0.62, "white", x=2.35, y=hr + 0.75, max_w=3.8)
        for ob in (lab, pct, arr, a, b):
            render_window(ob, 1, fr(t1) if t1 else None)
            alpha_key(ob, 1, 1.0)
            if t1:
                alpha_key(ob, fr(t1) - 5, 1.0)
                alpha_key(ob, fr(t1), 0.0)
        # arrow bob
        for i, f in enumerate(range(1, fr(t1 or 3), 12)):
            arr.location.y = -0.12 if i % 2 else 0.0
            arr.keyframe_insert("location", index=1, frame=f)
    elif typ == "bar_chart":
        ttl = text(sc["title"], 0.4, "white", y=6.3, max_w=8.4)
        visible(ttl, t0, t1, pop=False)
        rows = sc["rows"]
        n = len(rows)
        left, right, base, top = -4.25, 3.55, -3.85, 4.1
        slot = (right - left) / n
        bw = slot * 0.62
        maxv = max(r["value"] for r in rows)
        axis = rect(right - left + 0.5, 0.06, "dim", x=left - 0.1, y=base - 0.03, z=0.05, anchor="left")
        visible(axis, t0, t1, pop=False)
        for j, r in enumerate(rows):
            ta = sent_t(r["reveal_at"], r.get("reveal_frac", 0.0)) - 0.05
            x = left + j * slot + (slot - bw) / 2
            h = (top - base) * r["value"] / maxv
            if "ghost" in r:  # earlier-year bar behind, outlined
                gh = (top - base) * r["ghost"] / maxv
                g = solid(bw, gh, "dim", x=x, y=base, z=0.01, depth=0.9, alpha=0.28)
                visible(g, sent_t(r.get("ghost_at", r["reveal_at"]), r.get("ghost_frac", 0.0)), t1, pop=False)
            bar = solid(bw, h, r["color"], x=x, y=base, z=0.03, depth=0.9)
            visible(bar, ta, t1, pop=False)
            grow_y(bar, ta, 0.65)
            lab = text(r["label"], 0.36, "white", x=x + bw / 2, y=base - 0.42, max_w=slot * 0.98)
            visible(lab, ta, t1, pop=False)
            val = text(r["value_text"], 0.38, r["color"], x=x + bw / 2 + 0.12, y=base + h + 0.55, max_w=slot * 1.05)
            visible(val, ta + 0.68, t1)
            if "badge" in r:
                tb = sent_t(r.get("badge_at", r["reveal_at"]), r.get("badge_frac", 0.3))
                bt = text(r["badge"], 0.34, "bg", x=x + bw / 2, y=base + max(h, r.get("ghost", 0) / maxv * (top - base)) + 1.15, z=0.3, max_w=2.2)
                bpy.context.view_layer.update()
                bx = rect(bt.dimensions.x + 0.3, 0.5, r.get("badge_color", "gold"), x=bt.location.x, y=bt.location.y, z=0.25, raw=True)
                visible(bx, tb, t1)
                visible(bt, tb, t1)
        if sc.get("note"):
            nt = text(sc["note"], 0.3, "dim", y=5.8, max_w=8.4)
            visible(nt, t0 + 0.3, t1, pop=False)
    elif typ == "stacks":
        ttl = text(sc["title"], 0.42, "white", y=6.3, max_w=8.4)
        visible(ttl, t0, t1, pop=False)
        base = -4.2
        unit = sc["brick_value"]
        for j, side in enumerate((sc["left"], sc["right"])):
            x = -3.9 if j == 0 else 0.9
            ta = t0 + 0.25 + j * sc.get("right_delay", 1.6)
            nb = side["value"] / unit
            topy = stack(x, base, nb, side["color"], ta, t1, bw=2.5, bh=sc.get("brick_h", 0.62),
                         step=min(0.06, 1.2 / max(1, nb)), band="#FFE58A" if side["color"] == "gold" else "gold")
            v = text(side["value_text"], 0.95, side["color"], x=x + 1.35, y=topy + 0.85, max_w=3.9)
            l = text(side["label"], 0.42, "white", x=x + 1.35, y=topy + 1.75 if False else base - 0.45, max_w=3.9)
            visible(v, ta + min(1.2, nb * 0.06) + 0.1, t1)
            visible(l, ta, t1, pop=False)
        if sc.get("note"):
            nt = text(sc["note"], 0.3, "dim", y=5.6, max_w=8.4)
            visible(nt, t0 + 0.4, t1, pop=False)
    elif typ == "growth":
        ttl = text(sc["title"], 0.4, "white", y=6.3, max_w=8.4)
        visible(ttl, t0, t1, pop=False)
        sub = text(sc.get("subtitle", ""), 0.3, "gold", y=5.7, max_w=8.4)
        visible(sub, t0 + 0.2, t1, pop=False)
        L, R, B, T = -3.9, 2.0, -3.7, 4.6
        ymax = sc["ymax"]
        yrs = sc["years"]
        axis = rect(R - L + 0.2, 0.06, "dim", x=L, y=B, z=0.05, anchor="left")
        yax = rect(0.06, T - B, "dim", x=L, y=B, z=0.05, anchor="bottom")
        yax.location.x = L * XS
        for ob in (axis, yax):
            visible(ob, t0, t1, pop=False)
        for xv, xt in sc["x_labels"]:
            ob = text(xt, 0.34, "white", x=L + (R - L) * xv / yrs, y=B - 0.42)
            visible(ob, t0, t1, pop=False)
        d0 = sent_t(sc["draw_at"], 0.0) + 0.2
        dur = sc["draw_dur"]
        if "ref" in sc:
            ry = B + (T - B) * sc["ref"]["value"] / ymax
            dashed(L, R, ry, sc["ref"].get("color", "red"), sent_t(sc["ref"]["at"], sc["ref"].get("frac", 0.0)), t1)
            rt = text(sc["ref"]["label"], 0.3, sc["ref"].get("color", "red"), x=L + 0.15, y=ry + 0.3, align="LEFT", max_w=5.6)
            visible(rt, sent_t(sc["ref"]["at"], sc["ref"].get("frac", 0.0)), t1, pop=False)
        N = 48
        for ci, line in enumerate(sc["lines"]):
            if "ss" in line:  # Social Security running total: [monthly, claim_age], x axis = age from x0
                vals = [moneymath.ss_total(line["ss"][0], line["ss"][1], sc["x0"] + yrs * i / N) for i in range(N + 1)]
            else:
                vals = [moneymath.fv_monthly(sc["monthly"] * 12, line["rate"], yrs * i / N) if i else 0.0 for i in range(N + 1)]
            pts = [(L + (R - L) * i / N, B + (T - B) * min(v, ymax * 1.08) / ymax) for i, v in enumerate(vals)]
            for i in range(N):
                ti = d0 + dur * i / N
                s_ = seg(pts[i], pts[i + 1], 0.09 if line.get("main") else 0.065, line["color"], z=0.12 + ci * 0.01)
                show_at(s_, ti, t1)
                if line.get("main"):  # glowing area under the main curve
                    x_a, x_b = pts[i][0], pts[i + 1][0]
                    sl = poly([(x_a, B), (x_b + 0.01, B), (x_b + 0.01, pts[i + 1][1]), (x_a, pts[i][1])], line["color"], z=0.02, alpha=0.16)
                    show_at(sl, ti, t1)
            et = text(line["end_text"], 0.38, line["color"], x=R + 0.18, y=pts[-1][1], align="LEFT", max_w=2.4)
            visible(et, d0 + dur + 0.05 + ci * 0.15, t1)
            if line.get("main"):
                dot = disc(0.17, "white", z=0.3)
                visible(dot, d0, t1, pop=False)
                for i, (px, py) in enumerate(pts):
                    dot.location = (px * XS, py, 0.3)
                    dot.keyframe_insert("location", frame=fr(d0 + dur * i / N))
        for vm in sc.get("vmarks", []):
            vx = L + (R - L) * vm["x"] / yrs
            ta = sent_t(vm["at"], vm.get("frac", 0.0))
            yy = B
            while yy < T:
                d_ = rect(0.05, min(0.22, T - yy), vm.get("color", "gold"), x=vx, y=yy, z=0.06, anchor="bottom")
                d_.location.x = vx * XS
                visible(d_, ta, t1, pop=False)
                yy += 0.36
            vt = text(vm["label"], 0.32, vm.get("color", "gold"), x=vx + 0.06, y=T - 0.25 - 0.5 * sc["vmarks"].index(vm), z=0.3, align="LEFT", max_w=1.6)
            bpy.context.view_layer.update()
            vp = rect(vt.dimensions.x + 0.2, vt.dimensions.y + 0.18, "pill", x=vt.location.x + vt.dimensions.x / 2, y=vt.location.y, z=0.25, raw=True)
            visible(vt, ta, t1)
            visible(vp, ta, t1)
        for c_ in sc.get("callouts", []):
            ct = text(c_["text"], 0.42, c_.get("color", "white"), y=c_.get("y", 2.0), x=c_.get("x", -1.2), max_w=5.8)
            visible(ct, sent_t(c_["at"], c_.get("frac", 0.4)), t1)
        if sc.get("callout"):
            c_ = sc["callout"]
            ct = text(c_["text"], 0.5, c_.get("color", "green"), y=c_.get("y", 2.0), x=c_.get("x", -1.2), max_w=5.8)
            visible(ct, sent_t(c_["at"], c_.get("frac", 0.4)), t1)
    tag(sc.get("tag"), t0, t1)

# fix the x-centred bars of compare (anchor bottom is x-centred already)

bpy.app.handlers.frame_change_pre.clear()
bpy.app.handlers.frame_change_pre.append(on_frame)

# ------------------------------------------------------------------ render
out_dir = EP / "build" / ("preview" if PREVIEW else "frames")
out_dir.mkdir(parents=True, exist_ok=True)
def all_fcurves():
    owners = list(bpy.data.objects) + [m.node_tree for m in bpy.data.materials if m.node_tree]
    for o in owners:
        ad = o.animation_data
        if ad and ad.action:
            for fc in ad.action.fcurves:
                yield fc


def changed_frames():
    """Frames whose picture can differ from the frame before (from keyframes and counters)."""
    ch = set([1])
    for fc in all_fcurves():
        kps = sorted((kp.co[0], kp.co[1], kp.interpolation) for kp in fc.keyframe_points)
        step = fc.data_path == "hide_render"
        for (k0, v0, i0), (k1, v1, _) in zip(kps, kps[1:]):
            if abs(v0 - v1) > 1e-9:
                if step or i0 == "CONSTANT":  # value jumps at k1 only
                    ch.update(range(int(math.floor(k1)), int(math.ceil(k1)) + 2))
                else:
                    ch.update(range(int(math.floor(k0)), int(math.ceil(k1)) + 2))
    for _ob, f0, f1, *_ in COUNTERS:
        ch.update(range(f0, f1 + 2))
    return sorted(f for f in ch if 1 <= f <= NFRAMES)


if PREVIEW:
    only = os.environ.get("MS_ONLY")  # e.g. MS_ONLY=1,300,900 for a quick layout check
    for f in ([int(x) for x in only.split(",")] if only else list(range(1, NFRAMES + 1, FPS)) + [NFRAMES]):
        scn.frame_set(f)
        on_frame(scn)
        scn.render.filepath = str(out_dir / f"{f:04d}.png")
        bpy.ops.render.render(write_still=True)
elif LONG:
    # Long-form: render only frames that change; still frames are copied from
    # the last rendered frame afterwards (run.sh -> build/frame_map.json).
    uniq = changed_frames()
    src, j = {}, 0
    for f in range(1, NFRAMES + 1):
        while j + 1 < len(uniq) and uniq[j + 1] <= f:
            j += 1
        if uniq[j] != f:
            src[f] = uniq[j]
    (EP / "build" / "frame_map.json").write_text(json.dumps({"nframes": NFRAMES, "copy": src}))
    print(f"long-form: {len(uniq)} unique of {NFRAMES} frames")
    for f in uniq:
        path = out_dir / f"{f:04d}.png"
        try:  # claim the frame (several renderer processes share the folder)
            os.close(os.open(str(path), os.O_CREAT | os.O_EXCL | os.O_WRONLY))
        except FileExistsError:
            continue
        scn.frame_set(f)
        on_frame(scn)
        scn.render.filepath = str(path)
        bpy.ops.render.render(write_still=True)
else:
    scn.render.filepath = str(out_dir) + "/"
    bpy.ops.render.render(animation=True)
print("RENDER DONE", NFRAMES, "frames")
