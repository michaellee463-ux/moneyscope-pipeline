"""On-screen dwell check: nothing a viewer has to READ may flash by.

Usage: python3 dwell.py <episode_dir> [--min-note 3.0] [--min-any 1.5]

Reads the same timeline compose.py draws (spec.json + build/timings.json + build/words.json) and lists, for
every text, chip and counter overlay, how long it can actually be read:

    readable = (time it leaves the screen) - (time it appears) - (its own fade-in/out or count-up time)

An overlay that carries on unchanged into the next scene (same text, same place) counts as one.

Rules (exit code 1 if any is broken):
  * a NOTE - on-screen text of 3 or more words that the narrator does not say while it is up -
    must be readable for at least --min-note seconds (default 3.0) and at least 0.3 s per word;
  * everything else (a label, a number, words the narrator is saying) at least --min-any seconds (default 1.5);
  * a scene's source line ("tag") is up for the whole scene, so a scene with a tag must last --min-note seconds.

Writes build/dwell.json (every overlay, shortest first) so the numbers can go into qc.md.
Why: a fact-check on another channel flagged notes that were on screen for under one second.
"""
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import compose  # noqa: E402

FADE = 0.4      # fade/pop in + fade out, taken off the visible time
PER_WORD = 0.3  # a note needs at least this long per word


def _norm(w):
    return re.sub(r"[^a-z0-9]", "", w.lower())


def _text(o):
    if o.get("t") == "count":
        keys = o.get("keys")
        val = keys[-1]["to"] if keys else o.get("count_to", 0)
        dec = int(o.get("decimals", 0))
        num = f"{val:,.{dec}f}" if o.get("group", True) else f"{val:.{dec}f}"
        return f"{o.get('prefix', '$')}{num}{o.get('suffix', '')}"
    return re.sub(r"[\[\]]", "", o.get("text", "")).replace("\n", " ")


def _key(o):
    return (o.get("t"), _text(o), o.get("x"), o.get("y"), o.get("anchor"), o.get("dx"), o.get("dy"))


def check(ep, min_note=3.0, min_any=1.5):
    compose.load(ep, Path(ep) / "build" / "plates")
    G = compose.G
    words = G["words"]
    rows, open_items = [], {}
    for sc in G["scenes"]:
        still_open = {}
        for o in sc["overlays"]:
            if o.get("t") not in ("text", "chip", "count"):
                continue
            t_in = max(o["_in"], sc["t0"])
            t_out = min(o["_out"], sc["t1"]) if o.get("_out") is not None else sc["t1"]
            k = _key(o)
            prev = open_items.get(k)
            if prev is not None and t_in <= sc["t0"] + 0.05:  # the same thing, carried over from the scene before
                prev["out"] = t_out
                prev["scenes"].append(sc["id"])
                item = prev
            else:
                lost = FADE + (float(o.get("dur", 0.6)) if o.get("t") == "count" else 0.0)
                if o.get("keys"):
                    lost = FADE + (o["keys"][-1]["_t"] - t_in) + float(o["keys"][-1].get("dur", 0.6))
                item = {"scene": sc["id"], "scenes": [sc["id"]], "type": o.get("t"), "text": _text(o), "in": t_in, "out": t_out, "lost": lost}
                rows.append(item)
            if o.get("_out") is None or o["_out"] >= sc["t1"] - 1e-6:
                still_open[k] = item
        open_items = still_open
    problems = []
    for r in rows:
        r["readable"] = round(r["out"] - r["in"] - r["lost"], 2)
        toks = [_norm(w) for w in r["text"].split()]
        toks = [w for w in toks if w]
        said = {_norm(w["w"]) for w in words if r["in"] - 1.0 <= w["start"] <= r["out"]}
        r["words"] = len(toks)
        r["spoken"] = bool(toks) and sum(1 for w in toks if w in said) / len(toks) >= 0.8
        r["note"] = r["words"] >= 3 and not r["spoken"]
        need = max(min_note, PER_WORD * r["words"]) if r["note"] else min_any
        r["need"] = round(need, 2)
        r["in"], r["out"] = round(r["in"], 2), round(r["out"], 2)
        del r["lost"]
        if r["readable"] + 1e-6 < need:
            problems.append(f"{r['scene']}: \"{r['text']}\" readable {r['readable']} s, needs {r['need']} s ({'note' if r['note'] else 'label'})")
    tags = []
    for sc in G["scenes"]:
        if sc.get("tag"):
            d = round(sc["t1"] - sc["t0"], 2)
            tags.append({"scene": sc["id"], "tag": sc["tag"], "seconds": d})
            if d < min_note:
                problems.append(f"{sc['id']}: source line is up for {d} s, needs {min_note} s")
    rows.sort(key=lambda r: r["readable"])
    notes = [r for r in rows if r["note"]]
    out = {"ok": not problems, "min_note_s": min_note, "min_any_s": min_any, "overlays": len(rows), "notes": len(notes),
           "shortest_note_s": min((r["readable"] for r in notes), default=None),
           "shortest_any_s": rows[0]["readable"] if rows else None,
           "shortest_source_line_s": min((t["seconds"] for t in tags), default=None),
           "problems": problems, "items": rows, "source_lines": tags}
    (Path(ep) / "build" / "dwell.json").write_text(json.dumps(out, indent=1, ensure_ascii=False))
    return out


def main():
    args = sys.argv[1:]
    opt = lambda k, d: float(args[args.index(k) + 1]) if k in args else d  # noqa: E731
    out = check(Path(args[0]).resolve(), opt("--min-note", 3.0), opt("--min-any", 1.5))
    print(f"dwell: {out['overlays']} overlays, {out['notes']} unspoken notes; shortest note {out['shortest_note_s']} s, "
          f"shortest label/number {out['shortest_any_s']} s, shortest source line {out['shortest_source_line_s']} s")
    for p in out["problems"]:
        print("  TOO SHORT:", p)
    if out["problems"]:
        raise SystemExit(f"DWELL FAILED: {len(out['problems'])} overlay(s) cannot be read in time")
    print("dwell ok")


if __name__ == "__main__":
    main()
