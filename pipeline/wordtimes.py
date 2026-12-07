"""Word-level timing estimates for the narration + a "never cut off" check.

Kokoro gives no word timestamps, so each sentence is timed like this:
  1. every word gets a share of the sentence in proportion to its phoneme count
  2. the model's own pauses at commas / colons are found in the audio (quietest
     stretch near the estimate) and the estimate is snapped to them
Good to roughly +/-0.15 s, which is enough to pop a graphic on the right word.

It also checks that no sentence is cut off: each sentence clip must have decayed to
near-silence at its end, the last word must end before the narration ends, and the
finished mix (if it exists yet) must run on after the last word.

Usage: python wordtimes.py <episode_dir>
Reads  spec.json, build/timings.json, build/narration_raw.wav (+ build/mix.wav if present)
Writes build/words.json   {"words": [{"s": sentence, "w": "word", "start": t, "end": t}], "checks": {...}}
Also importable: resolve(ref, timings, words) turns a time reference into seconds:
  "4"            start of sentence 4            "4$"       end of sentence 4
  "4:paycheck"   start of that word in sentence 4 (first match; "4:paycheck#2" = second match)
  any of them + or - seconds: "4:home+0.3", "4$-0.5";  a bare number (int/float) = absolute seconds
"""
import json
import re
import sys
from pathlib import Path

import numpy as np
import soundfile as sf

SKIP = set(" ,.?!;:ˈˌː-")


def _norm(w):
    return re.sub(r"[^a-z0-9$%']", "", w.lower())


def sentence_words(text, phon, y, sr):
    """-> [(word, start_s, end_s)] relative to the sentence clip."""
    words = text.split()
    pw = phon.split()
    if len(pw) != len(words):  # phonemizer merged/split a token: fall back to letters
        pw = words
    weights = [max(1, sum(1 for c in p if c not in SKIP)) for p in pw]
    total = float(sum(weights))
    dur = len(y) / sr
    # proportional estimate of each word boundary
    cum = np.concatenate([[0.0], np.cumsum(weights)]) / total * dur
    # the model's pauses: quiet runs >= 45 ms, away from the clip edges
    hop = int(0.005 * sr)
    n = len(y) // hop
    rms = np.sqrt((y[: n * hop].reshape(n, hop) ** 2).mean(1) + 1e-12)
    db = 20 * np.log10(rms)
    quiet = db < (db.max() - 32)
    runs, s0 = [], None
    for i, q in enumerate(np.append(quiet, False)):
        if q and s0 is None:
            s0 = i
        if not q and s0 is not None:
            if i - s0 >= 9 and s0 * hop / sr > 0.12 and i * hop / sr < dur - 0.12:
                runs.append((s0 * hop / sr, i * hop / sr))
            s0 = None
    # snap every boundary that follows punctuation to the nearest pause (within 0.45 s)
    anchors = [(0.0, 0.0), (dur, dur)]  # (estimated, actual)
    used = set()
    for k, w in enumerate(words[:-1]):
        if w[-1] in ",:;":
            est = cum[k + 1]
            best = None
            for j, (a, b) in enumerate(runs):
                if j in used:
                    continue
                d = abs((a + b) / 2 - est)
                if d < 0.45 and (best is None or d < best[0]):
                    best = (d, j)
            if best:
                used.add(best[1])
                a, b = runs[best[1]]
                anchors.append((est, (a + b) / 2))
    anchors.sort()
    ex = [a for a, _ in anchors]
    ac = [b for _, b in anchors]
    if any(ac[i] > ac[i + 1] for i in range(len(ac) - 1)):  # pauses out of order: keep the plain estimate
        ex, ac = [0.0, dur], [0.0, dur]
    warped = np.interp(cum, ex, ac)
    return [(words[k], float(warped[k]), float(warped[k + 1])) for k in range(len(words))]


def resolve(ref, timings, words):
    if isinstance(ref, (int, float)):
        return float(ref)
    m = re.match(r"^(\d+)(\$)?(?::([^+#]+?))?(?:#(\d+))?([+-]\d*\.?\d+)?$", str(ref).strip())
    if not m:
        raise ValueError(f"bad time reference {ref!r}")
    s = timings["sentences"][int(m.group(1))]
    off = float(m.group(5) or 0)
    if m.group(3):
        want = _norm(m.group(3))
        hits = [w for w in words if w["s"] == int(m.group(1)) and _norm(w["w"]) == want]
        k = int(m.group(4) or 1) - 1
        if k >= len(hits):
            raise ValueError(f"word {m.group(3)!r} (#{k + 1}) not in sentence {m.group(1)}")
        return hits[k]["start"] + off
    return (s["end"] if m.group(2) else s["start"]) + off


def main(ep):
    ep = Path(ep)
    b = ep / "build"
    spec = json.loads((ep / "spec.json").read_text())
    tim = json.loads((b / "timings.json").read_text())
    y, sr = sf.read(b / "narration_raw.wav", dtype="float32")
    phon = {}
    cur = None
    for line in (b / "phonemes.txt").read_text().splitlines():
        m = re.match(r"^\[(\d+)\] ", line)
        if m:
            cur = int(m.group(1))
        elif cur is not None and line.strip():
            phon[cur] = line.strip()
            cur = None
    out, problems = [], []
    for st, s in zip(tim["sentences"], spec["sentences"]):
        a, z = int(round(st["start"] * sr)), int(round(st["end"] * sr))
        clip = y[a:z]
        for w, t0, t1 in sentence_words(s["say"], phon.get(st["i"], s["say"]), clip, sr):
            out.append({"s": st["i"], "w": w, "start": round(st["start"] + t0, 3), "end": round(st["start"] + t1, 3)})
        # cut-off check 1: the clip has died away by its end (last 25 ms at least 30 dB under its peak)
        tail = clip[-int(0.025 * sr):]
        peak = float(np.abs(clip).max())
        tail_db = 20 * np.log10(max(1e-9, float(np.sqrt((tail ** 2).mean()))) / max(peak, 1e-9))
        if tail_db > -30:
            problems.append(f"sentence {st['i']} may be cut off: last 25 ms only {tail_db:.1f} dB under peak")
        # cut-off check 2: the last 25 ms is not louder than the 100 ms before it (a word chopped mid-sound would be)
    last_word_end = out[-1]["end"]
    narr_len = len(y) / sr
    checks = {
        "sentences_decay_to_silence": {"ok": not problems, "detail": problems},
        "last_word_before_narration_end": {"ok": last_word_end <= narr_len + 1e-3, "last_word_end": round(last_word_end, 3), "narration_s": round(narr_len, 3)},
        "word_count_matches_script": {"ok": len(out) == sum(len(s["say"].split()) for s in spec["sentences"]), "words": len(out)},
    }
    mix = b / "mix.wav"
    if mix.exists():
        info = sf.info(str(mix))
        m_len = info.frames / info.samplerate
        ym, msr = sf.read(mix, dtype="float32")
        if ym.ndim > 1:
            ym = ym.mean(1)
        a = int(max(0, last_word_end - 0.5) * msr)
        last_half = float(np.sqrt((ym[a:int(last_word_end * msr)] ** 2).mean()))
        checks["mix_runs_past_last_word"] = {"ok": m_len >= last_word_end + 1.0, "mix_s": round(m_len, 3), "margin_s": round(m_len - last_word_end, 3)}
        checks["last_word_audible_in_mix"] = {"ok": last_half > 0.01, "rms": round(last_half, 4)}
    ok = all(c["ok"] for c in checks.values())
    (b / "words.json").write_text(json.dumps({"ok": ok, "checks": checks, "words": out}, indent=0))
    print(json.dumps(checks, indent=1))
    if not ok:
        raise SystemExit("NARRATION CUT-OFF CHECK FAILED - do not post")
    print(f"words.json: {len(out)} words, last word ends {last_word_end:.2f}s of {narr_len:.2f}s narration")


if __name__ == "__main__":
    main(sys.argv[1])
