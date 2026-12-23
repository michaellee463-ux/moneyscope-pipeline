"""Render the 3D plates of an episode with Cycles (Blender `bpy` module).

Usage: python3 render3d.py <episode_dir> [--preview] [--only id,id] [--res 720] [--spp 12] [--part k/n] [--fast-denoise]
       python3 render3d.py <episode_dir> --thumb      (one 1080x1920 still for the thumbnail, from plates.THUMB;
                                                       1280x720 for a long-form episode)

A long-form episode ("format": "long" in spec.json) gets landscape plates: 1280x720 instead of 720x1280.

For every scene in spec.json that names a "plate", this builds the scene from the
episode's plates.py and renders ONLY the frames in which something moves (plus the
first frame). compose.py holds the last rendered frame in between, so a 70 s video
needs a few hundred 3D frames, not two thousand.

Writes build/plates/<scene id>/f<frame>.png and meta.json (rendered frames + the
on-screen position of every anchor point). --preview renders two small stills per
scene into build/plates_preview for layout checks. Re-running skips finished frames.
Each scene is rendered in its own process (see main), so scenes cannot leak render state into each other.
"""
import importlib.util
import json
import math
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import scene3d as s3  # noqa: E402
import wordtimes  # noqa: E402

FPS = 30
TAIL_S = 2.8  # same as audio.py


def load_episode(ep):
    spec = json.loads((ep / "spec.json").read_text())
    tim = json.loads((ep / "build" / "timings.json").read_text())
    words = json.loads((ep / "build" / "words.json").read_text())["words"]
    total = tim["duration"] + TAIL_S
    T = lambda ref: wordtimes.resolve(ref, tim, words)  # noqa: E731
    starts = [T(sc["at"]["start"]) for sc in spec["scenes"]]
    wins = []
    for i, sc in enumerate(spec["scenes"]):
        wins.append((starts[i], starts[i + 1] if i + 1 < len(starts) else total))
    return spec, T, wins, total


def frame_of(t):
    return int(math.floor(t * FPS + 1e-6)) + 1


class Ctx:
    pass


def main():
    args = sys.argv[1:]
    grand_t0 = time.time()
    ep = Path(args[0]).resolve()
    preview = "--preview" in args
    opt = lambda k, d: args[args.index(k) + 1] if k in args else d  # noqa: E731
    only = set(opt("--only", "").split(",")) - {""}
    res = int(opt("--res", 360 if preview else 720))
    spp = int(opt("--spp", 8 if preview else 12))
    part = opt("--part", "1/1")
    pk, pn = (int(x) for x in part.split("/"))
    spec, T, wins, total = load_episode(ep)
    long_form = spec.get("format") == "long"  # Wednesday long-form: landscape plates (res = the short side)

    def size(r):
        return (r * 16 // 9, r) if long_form else (r, r * 16 // 9)
    mod_spec = importlib.util.spec_from_file_location("plates", ep / "plates.py")
    plates = importlib.util.module_from_spec(mod_spec)
    mod_spec.loader.exec_module(plates)
    if "--thumb" in args:
        # One still for the thumbnail: plates.THUMB(K) -> build/thumb_plate.png (1080x1920 unless --res is given).
        # thumbnail.py puts the headline on top of it. Drawn again only when plates.py or scene3d.py changed.
        import hashlib
        fn = getattr(plates, "THUMB", None)
        out = ep / "build" / "thumb_plate.png"
        if fn is None:
            print("THUMB: plates.py has no THUMB scene, thumbnail.py will use its plain background", flush=True)
            return
        tw = int(opt("--res", 720 if long_form else 1080))
        tspp = int(opt("--spp", 64))
        sig = hashlib.sha256((ep / "plates.py").read_bytes() + (HERE / "scene3d.py").read_bytes()
                             + f"{tw}/{tspp}".encode()).hexdigest()
        stamp = ep / "build" / "thumb_plate.sig"
        if out.exists() and out.stat().st_size > 1000 and stamp.exists() and stamp.read_text() == sig:
            print("THUMB: build/thumb_plate.png is up to date", flush=True)
            return
        s3.reset(*size(tw), tspp)
        import bpy
        K = Ctx()
        K.sc, K.T, K.t0, K.t1, K.anim = {}, T, 0.0, total, s3.Anim()
        fn(K)
        K.anim.apply(total)  # everything in its final state
        bpy.context.scene.render.filepath = str(out)
        bpy.ops.render.render(write_still=True)
        stamp.write_text(sig)
        print(f"THUMB: build/thumb_plate.png drawn in {time.time() - grand_t0:.0f}s", flush=True)
        return
    out_root = ep / "build" / ("plates_preview" if preview else "plates")
    if "--out" in args:  # debugging: write somewhere else, optionally only a frame range (--frames a-b)
        out_root = Path(opt("--out", ""))
    fr_lo, fr_hi = (int(x) for x in opt("--frames", "0-999999").split("-"))
    # Persistent render data is OFF by default: with it on, the denoiser blacked out chart bars after their
    # size changed (Blender 5.3 bpy module, OpenImageDenoise). --persistent turns it back on for experiments.
    persistent = "--persistent" in args
    denoise = "--no-denoise" not in args
    # --fast-denoise: denoiser prefilter FAST + quality BALANCED instead of Blender's defaults (ACCURATE + HIGH).
    # Measured on a 4-core machine at 960x540, 8 samples: 2.0 s a frame instead of 4.3 s, with the same picture
    # apart from very slightly rougher edges. For long-form episodes, which draw hundreds of frames.
    fast_dn = "--fast-denoise" in args
    todo = [(i, sc) for i, sc in enumerate(spec["scenes"]) if sc.get("plate") and (not only or sc["id"] in only)]
    todo = [x for j, x in enumerate(todo) if j % pn == pk - 1]
    grand = time.time()
    if len(todo) > 1 and "--child" not in args:
        # One fresh Blender process per scene. With persistent render data, a scene built after another
        # one in the same process can pick up stale shaders from it (seen once as pure black chart bars).
        import subprocess
        base = [sys.executable, str(Path(__file__).resolve()), str(ep), "--res", str(res), "--spp", str(spp), "--child"]
        for flag in ("--preview", "--persistent", "--no-denoise", "--fast-denoise"):
            if flag in args:
                base.append(flag)
        for key in ("--out", "--frames"):
            if key in args:
                base += [key, opt(key, "")]
        for _, sc in todo:
            r = subprocess.run(base + ["--only", sc["id"]])
            if r.returncode != 0:
                raise SystemExit(f"RENDER3D FAILED in scene {sc['id']} (exit {r.returncode})")
        print(f"RENDER3D DONE part {part} in {time.time() - grand:.0f}s ({len(todo)} scenes, one process each)", flush=True)
        return
    for i, sc in todo:
        t0, t1 = wins[i]
        f0, f1 = frame_of(t0), frame_of(t1) - 1
        s3.reset(*size(res), spp)
        import bpy
        bpy.context.scene.render.use_persistent_data = persistent
        bpy.context.scene.cycles.use_denoising = denoise
        if fast_dn:
            bpy.context.scene.cycles.denoising_prefilter = "FAST"
            bpy.context.scene.cycles.denoising_quality = "BALANCED"
        K = Ctx()
        K.sc, K.T, K.t0, K.t1, K.anim = sc, T, t0, t1, s3.Anim()
        got = plates.PLATES[sc["plate"]](K)
        cam = got["cam"]
        frames = {f0}
        for a, b in K.anim.intervals():
            for f in range(frame_of(a) - 1, frame_of(b) + 2):
                if f0 <= f <= f1:
                    frames.add(f)
        frames = sorted(f for f in frames if fr_lo <= f <= fr_hi)
        if preview:
            mids = sorted({frame_of((a + b) / 2) for a, b in K.anim.intervals() if f0 <= frame_of((a + b) / 2) <= f1})
            frames = sorted({f0, f1} | set(mids[len(mids) // 2:len(mids) // 2 + 1]))
        d = out_root / sc["id"]
        d.mkdir(parents=True, exist_ok=True)
        # anchors are measured with everything in its final state (camera at rest)
        K.anim.apply(t1)
        anchors = {k: s3.project(cam, v) for k, v in got.get("anchors", {}).items()}
        meta = {"id": sc["id"], "f0": f0, "f1": f1, "frames": frames, "anchors": anchors, "w": size(res)[0], "h": size(res)[1], "spp": spp}
        (d / "meta.json").write_text(json.dumps(meta))
        scn = bpy.context.scene
        t_sc = time.time()
        done = 0
        for f in frames:
            p = d / f"f{f:05d}.png"
            if p.exists() and p.stat().st_size > 1000:
                continue
            K.anim.apply((f - 1) / FPS)
            scn.render.filepath = str(p)
            bpy.ops.render.render(write_still=True)
            done += 1
        print(f"PLATE {sc['id']}: frames {f0}-{f1}, {len(frames)} to draw, {done} drawn in {time.time() - t_sc:.0f}s", flush=True)
    print(f"RENDER3D DONE part {part} in {time.time() - grand:.0f}s", flush=True)


if __name__ == "__main__":
    main()
