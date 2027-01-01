"""Reading-time, overlap and frame-edge check for the three.js engine (same rules as pipeline/dwell.py).

Usage: python3 pipeline/web3d/textcheck.py <episode_dir>      (after `node pipeline/web3d/render.js <ep> audit`)

build/text_audit.json holds every text on screen 10 times a second, with its opacity and box. Rules:
  * a NOTE (3 or more words the narrator is not saying while it is up, or 1 s either side) must be readable (opacity 60% or more) for 3 s and 0.3 s a word;
  * every other text at least 1.5 s; numbers that count up are one item (digits are ignored when following a text through time);
  * no two texts of different groups may overlap for more than 0.3 s; nothing may leave the frame or sit under the caption box.
Exit code 1 if anything is broken. Writes build/textcheck.json.
"""
import json
import re
import sys
from pathlib import Path

ep = Path(sys.argv[1]); rows = json.load(open(ep / "build/text_audit.json")); tl = json.load(open(ep / "build/timeline.json")); step = .1
W, H = tl.get('w', 1920), tl.get('h', 1080); TALL = H > W; CAP = (1365, 1475) if TALL else (943, 1013); norm = lambda w: re.sub(r"[^a-z0-9%$]", "", w.lower())
words = [(norm(c[0]), a) for l in tl["lines"] for cap in l["cap"] for c in cap["w"] for a in [c[1]]]
caps = [(cap["t0"], cap["t1"]) for l in tl["lines"] for cap in l["cap"]]
items, live = [], {}
for r in rows:
    t = r["t"]; now = {}
    for it in r["items"]:
        if it["g"] in ("chrome", "cap"): continue
        k = (it["g"], re.sub(r"[\d,.]+", "#", it["s"]))
        if it["a"] >= .6: now.setdefault(k, it)
    for k in list(live):
        if k not in now and t - live[k]["last"] > .25: live.pop(k)
    for k, it in now.items():
        if k not in live: live[k] = dict(text=it["s"], g=k[0], t0=t, last=t); items.append(live[k])
        live[k]["last"] = t; live[k]["text"] = it["s"]
bad = []
for i in items:
    d = i["last"] - i["t0"] + step; ws = [norm(w) for w in re.split(r"[\s:]+|,(?!\d)", i["text"]) if norm(w)]; said = {w for w, a in words if i["t0"] - 1 <= a <= i["last"] + 1}
    un = [w for w in ws if w not in said]; note = len(ws) >= 3 and len(un) >= 3; need = max(3, .3 * len(ws)) if note else 1.5; i.update(dur=round(d, 2), note=note, need=round(need, 2))
    if d + 1e-6 < need: bad.append(f"SHORT {i['t0']:.1f}s '{i['text']}' readable {d:.1f}s, needs {need:.1f}s ({'note' if note else 'label'})")
ov = {}
for r in rows:
    vis = [x for x in r["items"] if x["a"] >= .35 and x["s"].strip() not in ("?",)]
    for a in range(len(vis)):
        A = vis[a]["b"]
        if A[0] < 4 or A[1] < 4 or A[2] > W - 4 or A[3] > (1480 if TALL else 1070): ov.setdefault(("EDGE", vis[a]["s"]), []).append(r["t"])
        if vis[a]["g"] not in ("src", "chrome", "cap") and A[3] > CAP[0] and A[1] < CAP[1] and any(p <= r["t"] < q for p, q in caps): ov.setdefault(("UNDER CAPTION", vis[a]["s"]), []).append(r["t"])
        if TALL and A[2] > 955 and A[3] > 1000 and A[1] < 1650: ov.setdefault(("UNDER THE BUTTONS (x > 955)", vis[a]["s"]), []).append(r["t"])
        for b in range(a + 1, len(vis)):
            B = vis[b]["b"]
            if min(A[2], B[2]) - max(A[0], B[0]) > 3 and min(A[3], B[3]) - max(A[1], B[1]) > 3: ov.setdefault(("OVERLAP", re.sub(r"[\d,.]+", "#", vis[a]["s"]) + " / " + re.sub(r"[\d,.]+", "#", vis[b]["s"])), []).append(r["t"])
for (k, s), ts in ov.items():
    if len(ts) * step > .35: bad.append(f"{k} {ts[0]:.1f}-{ts[-1]:.1f}s ({len(ts) * step:.1f}s): {s}")
json.dump(dict(items=sorted(items, key=lambda x: x["dur"]), problems=bad), open(ep / "build/textcheck.json", "w"), indent=1)
print(f"{len(items)} texts, {sum(i['note'] for i in items)} notes; shortest note {min([i['dur'] for i in items if i['note']] or [0])} s, shortest label {min([i['dur'] for i in items if not i['note']] or [0])} s"); print("\n".join(bad) or "OK: nothing flashes by, no overlaps, nothing outside the frame"); sys.exit(bool(bad))
