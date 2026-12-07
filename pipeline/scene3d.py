"""Real 3D scene kit for MoneyScope (Blender `bpy` module 4.2+/5.x, Cycles on CPU).

Used by render3d.py and by an episode's plates.py. Everything is procedural:
no keyframes. An Anim object sets object states for a given time, so the
renderer can draw only the frames in which something moves and hold the rest.

Look: dark navy studio floor that fades into the background, soft area lights,
bevelled solid props (houses, shops, eggs, towers, bars, rings).
"""
import math

import bpy  # isort: skip  (must come before bmesh/mathutils in the pip module)
import bmesh
from bpy_extras.object_utils import world_to_camera_view
from mathutils import Vector

PAL = {"bg": "#0A1630", "bg2": "#10214A", "grid": "#1B3270", "green": "#2BD67B", "gold": "#F5B700",
       "red": "#FF4D4D", "white": "#FFFFFF", "dim": "#9FB0D0", "pill": "#050B1A", "floor": "#0C1B3D",
       "slate": "#34487A", "cream": "#F3EBDD", "brown": "#8A5A2B", "teal": "#19B6A4", "blue": "#3D7BFF",
       "ped": "#1D3168", "pad": "#16275A", "glass": "#22356E", "warm": "#FFD98A", "ink": "#22304F",
       "steel": "#5C77B8"}

_MATS = {}
_COLL = {}


def lin(hexc):
    h = PAL.get(hexc, hexc).lstrip("#")
    o = []
    for i in (0, 2, 4):
        c = int(h[i:i + 2], 16) / 255
        o.append(c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4)
    return (*o, 1.0)


# ------------------------------------------------------------------ scene
def reset(w=720, h=1280, spp=12, threads=4, seed=7):
    """Empty scene with the render settings used for every plate."""
    bpy.ops.wm.read_factory_settings(use_empty=True)
    _MATS.clear()
    _COLL.clear()
    scn = bpy.context.scene
    scn.render.engine = "CYCLES"
    c = scn.cycles
    c.device = "CPU"
    c.samples = spp
    c.use_adaptive_sampling = False
    c.use_denoising = True
    c.denoiser = "OPENIMAGEDENOISE"
    c.seed = seed
    c.max_bounces = 4
    c.diffuse_bounces = 2
    c.glossy_bounces = 3
    c.transmission_bounces = 0
    c.transparent_max_bounces = 4
    c.caustics_reflective = False
    c.caustics_refractive = False
    c.sample_clamp_indirect = 4.0
    r = scn.render
    r.resolution_x, r.resolution_y, r.resolution_percentage = w, h, 100
    r.threads_mode = "FIXED"
    r.threads = threads
    r.use_persistent_data = False  # True made the denoiser black out objects after they were rescaled
    r.image_settings.file_format = "PNG"
    r.image_settings.color_mode = "RGB"
    r.image_settings.compression = 20
    scn.view_settings.view_transform = "Standard"
    world = bpy.data.worlds.new("world")
    scn.world = world
    world.use_nodes = True
    bg = world.node_tree.nodes["Background"]
    bg.inputs[0].default_value = lin("bg")
    bg.inputs[1].default_value = 1.0
    for name in ("set", "props"):
        col = bpy.data.collections.new(name)
        scn.collection.children.link(col)
        _COLL[name] = col
    return scn


def link(obj, coll="props"):
    _COLL[coll].objects.link(obj)
    return obj


def mat(color, metallic=0.0, rough=0.45, emit=0.0, name=None):
    key = (color, metallic, rough, emit)
    if key in _MATS:
        return _MATS[key]
    m = bpy.data.materials.new(name or f"m_{color}_{len(_MATS)}")
    m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = lin(color)
    b.inputs["Metallic"].default_value = metallic
    b.inputs["Roughness"].default_value = rough
    b.inputs["Emission Color"].default_value = lin(color)
    b.inputs["Emission Strength"].default_value = emit
    _MATS[key] = m
    return m


def own_mat(color, metallic=0.0, rough=0.45, emit=0.0, name="own"):
    """A material that is not shared, for objects whose glow is animated."""
    m = mat(color, metallic, rough, emit).copy()
    m.name = name
    return m


def set_emit(m, strength, color=None):
    b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Emission Strength"].default_value = strength
    if color:
        b.inputs["Emission Color"].default_value = lin(color)


def _fade_to_bg(m, d0, d1):
    """Blend a material into the background colour with distance from the camera."""
    nt = m.node_tree
    out = nt.nodes["Material Output"]
    src = out.inputs["Surface"].links[0].from_socket
    em = nt.nodes.new("ShaderNodeEmission")
    em.inputs["Color"].default_value = lin("bg")
    em.inputs["Strength"].default_value = 1.0
    cam = nt.nodes.new("ShaderNodeCameraData")
    mr = nt.nodes.new("ShaderNodeMapRange")
    mr.interpolation_type = "SMOOTHSTEP"
    mr.inputs["From Min"].default_value = d0
    mr.inputs["From Max"].default_value = d1
    mix = nt.nodes.new("ShaderNodeMixShader")
    nt.links.new(cam.outputs["View Distance"], mr.inputs["Value"])
    nt.links.new(mr.outputs["Result"], mix.inputs["Fac"])
    nt.links.new(src, mix.inputs[1])
    nt.links.new(em.outputs["Emission"], mix.inputs[2])
    nt.links.new(mix.outputs["Shader"], out.inputs["Surface"])


def floor(fade=(22.0, 46.0), grid=2.0, rough=0.3, extent=70.0):
    """Glossy navy floor that dissolves into the background, with faint grid lines."""
    s = extent
    fm = mat("floor", 0.0, rough, 0.0).copy()
    _fade_to_bg(fm, *fade)
    o = mesh_obj("floor", [(-s, -s, 0), (s, -s, 0), (s, s, 0), (-s, s, 0)], [(0, 1, 2, 3)], fm, bevel=0, smooth=False, coll="set")
    if grid:
        gm = bpy.data.materials.new("gridlines")
        gm.use_nodes = True
        nt = gm.node_tree
        b = nt.nodes["Principled BSDF"]
        b.inputs["Base Color"].default_value = lin("grid")
        b.inputs["Emission Color"].default_value = lin("grid")
        b.inputs["Emission Strength"].default_value = 1.0
        b.inputs["Roughness"].default_value = 0.6
        _fade_to_bg(gm, fade[0] * 0.8, fade[1] * 0.8)
        verts, faces = [], []
        w = 0.022
        n = int(s // grid)
        for i in range(-n, n + 1):
            p = i * grid
            for a in ((p - w, -s), (p + w, -s), (p + w, s), (p - w, s)):
                verts.append((a[0], a[1], 0.004))
            faces.append(tuple(range(len(verts) - 4, len(verts))))
            for a in ((-s, p - w), (s, p - w), (s, p + w), (-s, p + w)):
                verts.append((a[0], a[1], 0.004))
            faces.append(tuple(range(len(verts) - 4, len(verts))))
        mesh_obj("grid", verts, faces, gm, bevel=0, smooth=False, coll="set", fix_normals=False)
    return o


def aim(obj, target):
    d = Vector(target) - obj.location
    obj.rotation_euler = d.to_track_quat("-Z", "Y").to_euler()


def area(loc, target, size, power, color=(1, 1, 1), only_props=False):
    l = bpy.data.lights.new("area", "AREA")
    l.size = size
    l.energy = power
    l.color = color
    o = bpy.data.objects.new("area", l)
    _COLL["set"].objects.link(o)
    o.location = loc
    aim(o, target)
    if only_props:
        o.light_linking.receiver_collection = _COLL["props"]
    return o


def studio(target=(0, 0, 0), s=1.0, key=1.0, rim=1.0):
    """Key (warm white, top left), fill (cool, right) and a green rim from behind that lights props only."""
    t = Vector(target)
    area(t + Vector((-6, -7, 10)) * s, t, 9 * s, 2600 * s * s * key)
    area(t + Vector((8, -5, 5)) * s, t, 7 * s, 800 * s * s * key, (0.62, 0.78, 1.0))
    area(t + Vector((2, 9, 7)) * s, t, 9 * s, 1500 * s * s * rim, (0.35, 1.0, 0.65), only_props=True)


def camera(loc, target, lens=40.0, ortho=None):
    scn = bpy.context.scene
    cam = bpy.data.cameras.new("cam")
    if ortho:
        cam.type = "ORTHO"
        cam.ortho_scale = ortho
        cam.sensor_fit = "HORIZONTAL"
    else:
        cam.lens = lens
        cam.sensor_fit = "VERTICAL"
        cam.sensor_height = 36
    cam.clip_start, cam.clip_end = 0.1, 400
    o = bpy.data.objects.new("cam", cam)
    _COLL["set"].objects.link(o)
    scn.camera = o
    o.location = loc
    aim(o, target)
    return o


def cam_pose(target, dist, pitch, yaw=0.0):
    """Camera position that looks at `target` from `dist` away, pitched down by `pitch` degrees."""
    p, y = math.radians(pitch), math.radians(yaw)
    f = Vector((math.sin(y) * math.cos(p), math.cos(y) * math.cos(p), -math.sin(p)))
    return Vector(target) - f * dist


def project(cam, point):
    """World point -> (u, v) in the frame, v measured from the top."""
    scn = bpy.context.scene
    bpy.context.view_layer.update()
    c = world_to_camera_view(scn, cam, Vector(point))
    return [round(c.x, 5), round(1.0 - c.y, 5)]


# ------------------------------------------------------------------ meshes
def mesh_obj(name, verts, faces, material, loc=(0, 0, 0), parent=None, bevel=0.03, rot=(0, 0, 0),
             smooth=True, coll="props", fix_normals=True):
    me = bpy.data.meshes.new(name)
    me.from_pydata(verts, [], faces)
    me.update()
    if fix_normals:
        bm = bmesh.new()
        bm.from_mesh(me)
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
        bm.to_mesh(me)
        bm.free()
    o = bpy.data.objects.new(name, me)
    link(o, coll)
    o.location = loc
    o.rotation_euler = rot
    if parent is not None:
        o.parent = parent
    if material is not None:
        me.materials.append(material)
    if smooth:
        for p in me.polygons:
            p.use_smooth = True
    if bevel:
        bv = o.modifiers.new("bevel", "BEVEL")
        bv.width = bevel
        bv.segments = 3
        bv.limit_method = "ANGLE"
        bv.angle_limit = math.radians(35)
        wn = o.modifiers.new("wn", "WEIGHTED_NORMAL")
        wn.keep_sharp = False
    return o


def root(name="root", loc=(0, 0, 0), scale=1.0, rot_z=0.0, parent=None):
    e = bpy.data.objects.new(name, None)
    link(e, "props")
    e.location = loc
    e.scale = (scale, scale, scale)
    e.rotation_euler = (0, 0, rot_z)
    if parent is not None:
        e.parent = parent
    return e


def box(w, d, h, material, loc=(0, 0, 0), parent=None, bevel=0.03, rot=(0, 0, 0), name="box", coll="props"):
    """Box with its base centred on the local origin."""
    x, y = w / 2, d / 2
    verts = [(-x, -y, 0), (x, -y, 0), (x, y, 0), (-x, y, 0), (-x, -y, h), (x, -y, h), (x, y, h), (-x, y, h)]
    faces = [(0, 3, 2, 1), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)]
    return mesh_obj(name, verts, faces, material, loc, parent, bevel, rot, coll=coll)


def prism(w, d, h, material, loc=(0, 0, 0), parent=None, bevel=0.025, name="prism"):
    """Gable roof: triangle faces the camera (ridge runs front to back)."""
    x, y = w / 2, d / 2
    verts = [(-x, -y, 0), (x, -y, 0), (0, -y, h), (-x, y, 0), (x, y, 0), (0, y, h)]
    faces = [(0, 1, 2), (3, 5, 4), (0, 3, 4, 1), (0, 2, 5, 3), (1, 4, 5, 2)]
    return mesh_obj(name, verts, faces, material, loc, parent, bevel)


def _bm_obj(name, bm, material, loc, parent, bevel, rot=(0, 0, 0), coll="props"):
    me = bpy.data.meshes.new(name)
    bm.to_mesh(me)
    bm.free()
    o = bpy.data.objects.new(name, me)
    link(o, coll)
    o.location = loc
    o.rotation_euler = rot
    if parent is not None:
        o.parent = parent
    me.materials.append(material)
    for p in me.polygons:
        p.use_smooth = True
    if bevel:
        bv = o.modifiers.new("bevel", "BEVEL")
        bv.width = bevel
        bv.segments = 3
        bv.limit_method = "ANGLE"
        bv.angle_limit = math.radians(35)
    wn = o.modifiers.new("wn", "WEIGHTED_NORMAL")
    wn.keep_sharp = False
    return o


def cyl(r, h, material, loc=(0, 0, 0), parent=None, bevel=0.02, segs=48, r2=None, rot=(0, 0, 0), name="cyl", coll="props"):
    """Cylinder (or cone frustum) with its base on the local origin."""
    bm = bmesh.new()
    bmesh.ops.create_cone(bm, cap_ends=True, cap_tris=False, segments=segs, radius1=r, radius2=r if r2 is None else r2, depth=h)
    bmesh.ops.translate(bm, verts=bm.verts, vec=(0, 0, h / 2))
    return _bm_obj(name, bm, material, loc, parent, bevel, rot, coll)


def sphere(r, material, loc=(0, 0, 0), parent=None, sz=1.0, egg=0.0, name="sphere"):
    """Sphere centred on the origin; egg>0 narrows the top and widens the bottom."""
    bm = bmesh.new()
    bmesh.ops.create_uvsphere(bm, u_segments=40, v_segments=20, radius=r)
    for v in bm.verts:
        k = 1.0 - egg * (v.co.z / r)
        v.co.x *= k
        v.co.y *= k
        v.co.z *= sz
    return _bm_obj(name, bm, material, loc, parent, 0)


def torus(R, r, material, loc=(0, 0, 0), parent=None, sz=1.0, segs=48, tube=14, name="torus"):
    verts, faces = [], []
    for i in range(segs):
        a = 2 * math.pi * i / segs
        for j in range(tube):
            b = 2 * math.pi * j / tube
            rr = R + r * math.cos(b)
            verts.append((rr * math.cos(a), rr * math.sin(a), r * math.sin(b) * sz))
    for i in range(segs):
        for j in range(tube):
            a, b = i * tube + j, i * tube + (j + 1) % tube
            c, d = ((i + 1) % segs) * tube + (j + 1) % tube, ((i + 1) % segs) * tube + j
            faces.append((a, d, c, b))
    return mesh_obj(name, verts, faces, material, loc, parent, bevel=0)


def _arc_data(r0, r1, h, a0, a1, per_turn=144):
    n = max(1, int(math.ceil(abs(a1 - a0) / (2 * math.pi) * per_turn)))
    verts, faces = [], []
    for i in range(n + 1):
        a = a0 + (a1 - a0) * i / n
        c, s = math.cos(a), math.sin(a)
        verts += [(r0 * c, r0 * s, 0), (r1 * c, r1 * s, 0), (r1 * c, r1 * s, h), (r0 * c, r0 * s, h)]
    for i in range(n):
        b, m = 4 * i, 4 * (i + 1)
        faces += [(b, b + 1, m + 1, m), (b + 1, b + 2, m + 2, m + 1), (b + 2, b + 3, m + 3, m + 2), (b + 3, b, m, m + 3)]
    faces += [(0, 1, 2, 3), (4 * n + 3, 4 * n + 2, 4 * n + 1, 4 * n)]
    return verts, faces


def arc(r0, r1, h, a0, a1, material, loc=(0, 0, 0), parent=None, name="arc", coll="props"):
    """Ring sector lying on the floor, from angle a0 to a1 (radians, counter-clockwise from +X)."""
    v, f = _arc_data(r0, r1, h, a0, a1)
    o = mesh_obj(name, v, f, material, loc, parent, bevel=0.025, smooth=True, coll=coll)
    o["arc"] = (r0, r1, h)
    return o


def set_arc(o, a0, a1):
    r0, r1, h = o["arc"]
    if abs(a1 - a0) < 1e-3:
        o.scale = (1e-4, 1e-4, 1e-4)
        return
    o.scale = (1, 1, 1)
    v, f = _arc_data(r0, r1, h, a0, a1)
    me = o.data
    me.clear_geometry()
    me.from_pydata(v, [], f)
    me.update()
    bm = bmesh.new()
    bm.from_mesh(me)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    bm.to_mesh(me)
    bm.free()
    for p in me.polygons:
        p.use_smooth = True
    o.update_tag()


# ------------------------------------------------------------------ props
def house(loc=(0, 0, 0), s=1.0, body="cream", roof="red", parent=None, detail=True, body_mat=None, roof_mat=None):
    r = root("house", loc, s, parent=parent)
    bm_ = body_mat or mat(body, 0.0, 0.5)
    rm_ = roof_mat or mat(roof, 0.0, 0.45)
    box(1.0, 0.9, 0.62, bm_, parent=r)
    prism(1.2, 1.04, 0.48, rm_, loc=(0, 0, 0.6), parent=r)
    if detail:
        box(0.2, 0.05, 0.34, mat("ink", 0.0, 0.5), loc=(0, -0.45, 0), parent=r, bevel=0.01)
        wm = mat("warm", 0.0, 0.4, 2.2)
        box(0.19, 0.05, 0.18, wm, loc=(-0.3, -0.45, 0.28), parent=r, bevel=0.01)
        box(0.19, 0.05, 0.18, wm, loc=(0.3, -0.45, 0.28), parent=r, bevel=0.01)
        box(0.15, 0.15, 0.3, rm_, loc=(0.32, 0.18, 0.72), parent=r, bevel=0.015)
    return r


def shop(loc=(0, 0, 0), s=1.0, parent=None, body="teal"):
    r = root("shop", loc, s, parent=parent)
    box(1.25, 0.85, 0.62, mat(body, 0.0, 0.45, 0.05), parent=r)
    box(0.56, 0.05, 0.34, mat("warm", 0.0, 0.4, 2.4), loc=(-0.24, -0.425, 0.1), parent=r, bevel=0.01)
    box(0.24, 0.05, 0.42, mat("ink", 0.0, 0.5), loc=(0.36, -0.425, 0), parent=r, bevel=0.01)
    # striped awning: red and white slats leaning out over the window
    for i in range(6):
        c = "red" if i % 2 == 0 else "white"
        box(0.215, 0.44, 0.04, mat(c, 0.0, 0.5, 0.08), loc=(-0.54 + i * 0.216, -0.6, 0.56), parent=r, bevel=0.008,
            rot=(math.radians(-22), 0, 0))
    box(0.78, 0.07, 0.24, mat("white", 0.0, 0.4, 0.5), loc=(0, -0.3, 0.62), parent=r, bevel=0.015)
    return r


def gift(loc=(0, 0, 0), s=1.0, parent=None):
    r = root("gift", loc, s, parent=parent)
    g = mat("gold", 0.6, 0.35, 0.15)
    box(0.5, 0.5, 0.42, mat("red", 0.0, 0.45, 0.08), parent=r)
    box(0.52, 0.11, 0.43, g, parent=r, bevel=0.01)
    box(0.11, 0.52, 0.43, g, parent=r, bevel=0.01)
    sphere(0.1, g, loc=(-0.1, 0, 0.5), parent=r, sz=0.7)
    sphere(0.1, g, loc=(0.1, 0, 0.5), parent=r, sz=0.7)
    return r


def egg(loc=(0, 0, 0), r_=0.42, material=None, parent=None):
    r = root("egg", loc, parent=parent)
    sphere(r_, material or mat("gold", 1.0, 0.3, 0.12), loc=(0, 0, r_ * 1.25), parent=r, sz=1.3, egg=0.16)
    return r


def nest(loc=(0, 0, 0), s=1.0, parent=None):
    r = root("nest", loc, s, parent=parent)
    b = mat("brown", 0.0, 0.85)
    cyl(0.6, 0.1, b, parent=r, bevel=0.02)
    torus(0.6, 0.17, b, loc=(0, 0, 0.17), parent=r, sz=0.9)
    torus(0.5, 0.11, mat("#A9743A", 0.0, 0.85), loc=(0, 0, 0.3), parent=r, sz=0.9)
    return r


def paycheck(loc=(0, 0, 0), s=1.0, parent=None):
    r = root("paycheck", loc, s, parent=parent)
    for k, (dx, dy, rz) in enumerate(((0.12, 0.2, 0.1), (0, 0, 0))):
        c = root("card", (dx, dy, 0.0), parent=r)
        c.rotation_euler = (math.radians(-16), 0, rz)
        box(1.3, 0.035, 0.66, mat("cream", 0.0, 0.5, 0.05), parent=c, bevel=0.012)
        if k == 1:
            box(1.3, 0.02, 0.15, mat("green", 0.0, 0.45, 0.15), loc=(0, -0.022, 0.51), parent=c, bevel=0.006)
            box(0.56, 0.02, 0.05, mat("slate", 0.0, 0.5), loc=(-0.28, -0.022, 0.33), parent=c, bevel=0.004)
            box(0.4, 0.02, 0.05, mat("slate", 0.0, 0.5), loc=(-0.36, -0.022, 0.2), parent=c, bevel=0.004)
            cyl(0.13, 0.03, mat("gold", 1.0, 0.3, 0.15), loc=(0.38, -0.02, 0.25), parent=c, bevel=0.008, rot=(math.radians(90), 0, 0))
    return r


def tower(loc=(0, 0, 0), w=0.9, d=0.9, h=4.0, parent=None, body="glass", win="warm", band=0.34):
    r = root("tower", loc, parent=parent)
    box(w, d, h, mat(body, 0.7, 0.28), parent=r)
    wm = mat(win, 0.0, 0.4, 2.0)
    z = 0.22
    while z < h - 0.2:
        box(w + 0.012, d + 0.012, 0.085, wm, loc=(0, 0, z), parent=r, bevel=0)
        z += band
    box(w * 0.55, d * 0.55, 0.16, mat(body, 0.7, 0.28), loc=(0, 0, h), parent=r, bevel=0.02)
    return r


def pedestal(loc=(0, 0, 0), r_=0.95, h=0.22, parent=None, color="ped"):
    return cyl(r_, h, mat(color, 0.0, 0.5), loc=loc, parent=parent, bevel=0.03, segs=64, coll="set")


def pad(loc=(0, 0, 0), w=1.5, d=1.2, parent=None, color="pad"):
    return box(w, d, 0.06, mat(color, 0.0, 0.5), loc=loc, parent=parent, bevel=0.02, coll="set")


# ------------------------------------------------------------------ animation
def ease_out_back(p):
    c1 = 1.70158
    return 1 + (c1 + 1) * (p - 1) ** 3 + c1 * (p - 1) ** 2


def ease_out(p):
    return 1 - (1 - p) ** 3


def ease_io(p):
    return 4 * p ** 3 if p < 0.5 else 1 - (-2 * p + 2) ** 3 / 2


class Anim:
    """Procedural animation: events set object states from a progress value 0..1."""

    def __init__(self):
        self.ev = []

    def add(self, t0, dur, fn, init=None):
        self.ev.append((float(t0), float(dur), fn, init))

    def pop(self, obj, t0, dur=0.42):
        base = tuple(obj.scale)

        def init():
            obj.scale = (1e-4, 1e-4, 1e-4)

        def fn(p):
            k = max(1e-4, ease_out_back(p))
            obj.scale = tuple(b * k for b in base)
        self.add(t0, dur, fn, init)

    def unpop(self, obj, t0, dur=0.25):
        base = tuple(obj.scale)

        def fn(p):
            k = max(1e-4, 1 - ease_out(p))
            obj.scale = tuple(b * k for b in base)
        self.add(t0, dur, fn)

    def grow(self, obj, t0, dur=0.6, axis=2):
        base = tuple(obj.scale)

        def init():
            obj.scale = (1e-4, 1e-4, 1e-4)

        def fn(p):
            s = list(base)
            s[axis] = base[axis] * max(0.003, ease_out(p))
            obj.scale = s
        self.add(t0, dur, fn, init)

    def bump(self, obj, t0, dur=0.4, amount=0.14):
        base = tuple(obj.scale)

        def fn(p):
            k = 1 + amount * math.sin(math.pi * p)
            obj.scale = tuple(b * k for b in base)
        self.add(t0, dur, fn)

    def glow(self, material, t0, dur, e0, e1, peak=None):
        def init():
            set_emit(material, e0)

        def fn(p):
            if peak is None:
                set_emit(material, e0 + (e1 - e0) * ease_out(p))
            else:  # flash up to `peak`, settle at e1
                set_emit(material, e0 + (peak - e0) * p / 0.4 if p < 0.4 else peak + (e1 - peak) * (p - 0.4) / 0.6)
        self.add(t0, dur, fn, init)

    def sweep(self, arc_obj, t0, dur, a_start, a_end):
        def init():
            set_arc(arc_obj, a_start, a_start)

        def fn(p):
            set_arc(arc_obj, a_start, a_start + (a_end - a_start) * ease_io(p))
        self.add(t0, dur, fn, init)

    def cam(self, cam_obj, t0, dur, loc0, tgt0, loc1, tgt1):
        loc0, tgt0, loc1, tgt1 = (Vector(v) for v in (loc0, tgt0, loc1, tgt1))

        def init():
            cam_obj.location = loc0
            aim(cam_obj, tgt0)

        def fn(p):
            k = ease_out(p)
            cam_obj.location = loc0.lerp(loc1, k)
            aim(cam_obj, tgt0.lerp(tgt1, k))
        self.add(t0, dur, fn, init)

    def apply(self, t):
        for _, _, _, init in self.ev:
            if init:
                init()
        for t0, dur, fn, _ in sorted(self.ev, key=lambda e: e[0]):
            if t >= t0:
                fn(min(1.0, max(0.0, (t - t0) / dur)))

    def intervals(self):
        return [(t0, t0 + dur) for t0, dur, _, _ in self.ev]
