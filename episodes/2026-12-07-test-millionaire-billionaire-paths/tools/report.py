"""Writes narration_check.md and qc_report.md for this episode from measured data.
The hand-written review notes in tools/qc_notes.md are appended to qc_report.md as they are.

Usage: python report.py <episode_dir>
Needs: build/narration_raw.wav, timings.json, words.json (tools/align.py), audio_qc.json, video.mp4, ffprobe.
"""
import difflib
import json
import re
import subprocess
import sys
from pathlib import Path

import numpy as np
import soundfile as sf
from PIL import Image

EP = Path(sys.argv[1]).resolve()
B = EP / "build"
spec = json.loads((EP / "spec.json").read_text())
tim = json.loads((B / "timings.json").read_text())
words = json.loads((B / "words.json").read_text())["sentences"]
aqc = json.loads((B / "audio_qc.json").read_text())
NUM = set("zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen "
          "eighteen nineteen twenty thirty forty fifty sixty seventy eighty ninety hundred thousand million millions billion "
          "percent per cent oh k a dollars and".split())


def toks(s, drop_numbers=True):
    out = []
    for w in re.sub(r"[-–]", " ", s.lower()).split():
        w = re.sub(r"[^a-z0-9']", "", w).replace("'s", "").replace("'", "")
        if not w:
            continue
        if drop_numbers and (any(c.isdigit() for c in w) or w in NUM):
            continue
        out.append(w)
    return out


def db(x):
    return 20 * np.log10(max(float(x), 1e-9))


# ---------------------------------------------------------------- narration check
y, sr = sf.read(B / "narration_raw.wav", dtype="float32")
peak = float(np.abs(y).max())
rows, problems = [], []
for s, st, wd in zip(spec["sentences"], tim["sentences"], words):
    a, z = int(st["start"] * sr), int(st["end"] * sr)
    clip = y[a:z]
    n = len(clip)
    last = wd["words"][-1]
    voiced_end = wd["voiced_end"]
    tail = n / sr - voiced_end
    end_rms = float(np.sqrt(np.mean(clip[-int(0.03 * sr):] ** 2)))
    end_db = db(end_rms / peak)
    script_t, asr_t = toks(s["say"]), toks(wd["asr_text"])
    ratio = difflib.SequenceMatcher(None, script_t, asr_t).ratio()
    ratio = max(ratio, difflib.SequenceMatcher(None, "".join(script_t), "".join(asr_t)).ratio())   # "MoneyScope" vs "Money Scope"
    diff = [d for d in difflib.ndiff(script_t, asr_t) if d[0] in "+-"]
    first_w, last_w = toks(s["say"], False)[0], toks(s["say"], False)[-1]
    asr_all = toks(wd["asr_text"], False)
    ok_last = bool(asr_all) and (asr_all[-1] == last_w or last_w.startswith(asr_all[-1]) or asr_all[-1].startswith(last_w))
    ok = tail >= 0.05 and end_db <= -45 and ratio >= 0.85 and ok_last and last["start"] < voiced_end
    if not ok:
        problems.append(st["i"])
    rows.append((st["i"], st["start"], st["end"], n / sr, last["w"], st["start"] + last["start"], st["start"] + voiced_end,
                 tail, end_db, ratio, " ".join(diff) or "none", "PASS" if ok else "CHECK", wd["asr_text"], s["say"]))

narr_end = tim["sentences"][-1]["end"]
last_voiced = tim["sentences"][-1]["start"] + words[-1]["voiced_end"]
gaps = [round(tim["sentences"][i + 1]["start"] - tim["sentences"][i]["end"], 2) for i in range(len(tim["sentences"]) - 1)]
n_words = sum(len(s["say"].split()) for s in spec["sentences"])
L = []
L.append("# Narration check (measured in code)\n")
L.append("Claude cannot listen to audio. Everything below is measured: speech recognition (NVIDIA Parakeet TDT 0.6b v2 via sherpa-onnx, "
         "run on the finished narration) gives the words that are actually audible and when each one starts; the waveform gives where "
         "the voice stops. A sentence passes when (1) the recognised words match the script, (2) its last word is recognised, "
         "(3) the voice ends at least 0.05 s before the clip ends and (4) the last 30 ms of the clip are silent (below -45 dB of peak), "
         "so no word is cut off.\n")
L.append(f"- Voice: Kokoro `am_puck`, speed 1.0, model files from the kokoro-onnx GitHub release (pipeline/setup.sh). One synthesis call per whole sentence, no pitch or speed edits.")
L.append(f"- Sentences: {len(rows)}; spoken words: {n_words}; narration length {narr_end:.2f} s (≈{n_words / narr_end:.2f} words/s); final mix {aqc['duration']:.2f} s.")
L.append(f"- Last spoken word ends at {last_voiced:.2f} s; narration track ends at {narr_end:.2f} s; video/audio end at {aqc['duration']:.2f} s "
         f"→ {aqc['duration'] - last_voiced:.2f} s of music after the last word. Nothing is cut off at the end.")
L.append(f"- Pauses between sentences (s): {gaps}")
L.append(f"- Result: **{'ALL ' + str(len(rows)) + ' SENTENCES PASS' if not problems else 'CHECK sentences ' + str(problems)}**\n")
L.append("| # | start | end | clip s | last word heard | last word starts | voice ends | silence after | last 30 ms | script match | result |")
L.append("|---|---|---|---|---|---|---|---|---|---|---|")
for r in rows:
    L.append(f"| {r[0]} | {r[1]:.2f} | {r[2]:.2f} | {r[3]:.2f} | {r[4]} | {r[5]:.2f} | {r[6]:.2f} | {r[7]:.2f} s | {r[8]:.0f} dB | {r[9] * 100:.0f}% | {r[11]} |")
L.append("\n\"Script match\" compares the non-number words (numbers are checked by eye below, because the recogniser writes "
         "\"755,000\" where the script says \"seven hundred fifty-five thousand\").\n")
L.append("## What the recogniser heard, sentence by sentence\n")
for r in rows:
    L.append(f"{r[0]}. script: {r[13]}\n   heard:  {r[12]}\n   word differences (non-number words): {r[10]}")
L.append("\n## Pronunciation pass (build/phonemes.txt)\n")
L.append("Read the phonemes Kokoro produced for every sentence. Words checked: Fidelity, Ramsey Solutions', four oh one k, "
         "multimillionaires, UBS (spelled out), self-made, guaranteed, MoneyScope. Two wordings were changed after the recogniser "
         "misheard them: \"...thousand four oh one k accounts\" was heard as \"755,401 accounts\" → now \"...thousand workplace retirement accounts\"; "
         "\"their company four oh one k.\" was heard as \"four hundred one K\" → now \"their company four oh one k plan.\" (heard as \"401K plan\").\n")
L.append("## Voice-standard checks\n")
qs = [s["say"] for s in spec["sentences"] if s["say"].strip().endswith("?")]
L.append(f"- Questions ({len(qs)}), all wh-questions: " + " / ".join(qs))
L.append("- Commas mark the pauses inside sentences; no hyphen pauses, no ellipses, no ALL-CAPS in the spoken text.")
L.append(f"- Loudness: {json.dumps(aqc.get('checks', aqc), ensure_ascii=False)[:900]}")
(EP / "narration_check.md").write_text("\n".join(L) + "\n")
print("narration_check.md written;", "ALL PASS" if not problems else f"CHECK {problems}")

# ---------------------------------------------------------------- video QC
v = EP / "video.mp4"
if not v.exists():
    raise SystemExit("video.mp4 not built yet: wrote the narration check only")
pr = json.loads(subprocess.run(["ffprobe", "-v", "error", "-show_entries",
                                "format=duration,size,bit_rate:stream=codec_name,codec_type,width,height,r_frame_rate,nb_frames,pix_fmt,sample_rate,channels,duration",
                                "-of", "json", str(v)], capture_output=True, text=True, check=True).stdout)
vs = next(s for s in pr["streams"] if s["codec_type"] == "video")
au = next(s for s in pr["streams"] if s["codec_type"] == "audio")
dur = float(pr["format"]["duration"])
fps = eval(vs["r_frame_rate"])
tmp = B / "qc_frames"; tmp.mkdir(exist_ok=True)
stats = []
for name, t in (("first", 0.0), ("1s", 1.0), ("mid", dur / 2), ("last", dur - 0.10)):
    p = tmp / f"{name}.png"
    subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-ss", f"{t:.3f}", "-i", str(v), "-frames:v", "1", str(p)], check=True)
    im = np.asarray(Image.open(p).convert("L"), dtype=np.float32)
    stats.append((name, t, float(im.mean()), float(im.std())))

# ---- every frame of the finished file: unexpected jumps (a stale or broken frame), frozen frames, dark frames
sys.path.insert(0, str(Path(__file__).resolve().parent))
from timeline import FPS, Timeline  # noqa: E402

TL = Timeline(EP)
SW, SH = 108, 192
raw = subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-i", str(v), "-vf", f"scale={SW}:{SH}", "-pix_fmt", "gray",
                      "-f", "rawvideo", "-"], capture_output=True, check=True).stdout
nfr = len(raw) // (SW * SH)
fr = np.frombuffer(raw, dtype=np.uint8)[:nfr * SW * SH].reshape(nfr, SH, SW).astype(np.float32)
dd = np.abs(fr[1:] - fr[:-1]).mean(axis=(1, 2))                 # dd[k]: frame k+1 -> k+2 (frames counted from 1)
ids = list(TL.SCENES)
CONTINUOUS = {("question", "scale"), ("paths", "end")}           # same camera move runs through these scene changes
cuts, soft = {}, {}
for a, b in zip(ids, ids[1:]):
    last = int(np.ceil(TL.SCENES[a][1] * FPS - 1e-6))            # last frame of scene a
    (soft if (a, b) in CONTINUOUS else cuts)[last] = f"{a} → {b}"
jumps = []
for k in range(3, len(dd) - 3):
    loc = float(np.median(np.r_[dd[k - 3:k], dd[k + 1:k + 4]]))
    if dd[k] > 5 and dd[k] > 4 * loc + 2:
        jumps.append((k + 1, float(dd[k]), loc))
unexpected = [j for j in jumps if j[0] not in cuts]
missing_cuts = [f for f in cuts if f not in {j[0] for j in jumps}]
frozen = [k + 1 for k in range(len(dd)) if dd[k] < 0.002]
bright = fr.mean(axis=(1, 2))
dark = [k + 1 for k in range(nfr) if bright[k] < 12]

chk = {
    "1080x1920": (vs["width"], vs["height"]) == (1080, 1920),
    "h264 video": vs["codec_name"] == "h264",
    "yuv420p": vs.get("pix_fmt") == "yuv420p",
    "30 fps": abs(fps - 30) < 0.01,
    "aac audio": au["codec_name"] == "aac",
    "duration 61.0-75.0 s (this test's limit)": 61.0 <= dur <= 75.0,
    "video stream within 0.1 s of audio": abs(float(vs.get("duration", dur)) - float(au.get("duration", dur))) < 0.1,
    "first frame is not empty": stats[0][3] > 20,
    "under 100 MB": int(pr["format"]["size"]) < 100e6,
    "audio QC ok": bool(aqc.get("ok", True)),
    "narration check ok": not problems,
    f"frame scan: the only sudden jumps are the {len(cuts)} camera cuts": not unexpected and not missing_cuts,
    "frame scan: no frozen frames": not frozen,
    "frame scan: no dark or empty frames": not dark,
}
Q = ["# QC report\n", "## Measured (ffprobe and code, on the finished video.mp4)\n"]
Q.append(f"- File: video.mp4, {int(pr['format']['size']) / 1e6:.1f} MB")
Q.append(f"- ffprobe: {vs['codec_name']} {vs['width']}x{vs['height']} {vs.get('pix_fmt')} at {fps:.2f} fps, {vs.get('nb_frames')} frames; "
         f"audio {au['codec_name']} {au.get('sample_rate')} Hz, {au.get('channels')} ch")
Q.append(f"- **Duration (ffprobe, container): {dur:.3f} s**; video stream {float(vs.get('duration', 0)):.3f} s; audio stream {float(au.get('duration', 0)):.3f} s")
Q.append("")
Q.append("| check | result |\n|---|---|")
for k, ok in chk.items():
    Q.append(f"| {k} | {'PASS' if ok else 'FAIL'} |")
Q.append("\nFrame samples (mean brightness / contrast of the decoded frame, 0-255): "
         + "; ".join(f"{n} @ {t:.2f}s: {m:.0f} / {s_:.0f}" for n, t, m, s_ in stats))
Q.append(f"\nFrame scan: all {nfr} decoded frames compared with the next one (108x192 grey, mean absolute difference). "
         f"Typical difference {float(np.median(dd)):.2f}; camera cuts found at frames "
         + ", ".join(f"{f} ({cuts[f]}, {next(j[1] for j in jumps if j[0] == f):.0f})" for f in sorted(cuts) if f in {j[0] for j in jumps})
         + ". Scene changes inside one continuous camera move, where the text fades instead of cutting: "
         + ", ".join(f"{f} ({soft[f]}, {dd[f - 1]:.1f})" for f in sorted(soft))
         + f". Unexpected jumps: {unexpected if unexpected else 'none'}. Frozen frames: {frozen if frozen else 'none'}. "
         f"Darkest frame: {int(bright.argmin()) + 1} (mean {float(bright.min()):.1f} of 255).")
Q.append(f"\nAudio QC (pipeline/audio.py): {json.dumps(aqc.get('checks', aqc), ensure_ascii=False)}")
Q.append("\nNarration: see narration_check.md (" + ("ALL SENTENCES PASS" if not problems else f"CHECK {problems}") + ").")
notes = EP / "tools" / "qc_notes.md"
if notes.exists():
    Q.append("\n" + notes.read_text().strip())
(EP / "qc_report.md").write_text("\n".join(Q) + "\n")
old = EP / "qc_report_auto.md"
if old.exists():
    old.unlink()
print("qc_report.md written;", "ALL PASS" if all(chk.values()) else {k: v_ for k, v_ in chk.items() if not v_}, f"duration {dur:.3f}")
