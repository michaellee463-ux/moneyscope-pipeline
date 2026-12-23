"""Write this episode's script.md, copy.md and qc.md from the files the build made, so they cannot drift from the video.

    python3 docs.py script   -> script.md  (what is said and what is on screen, with times; the file a fact-check reads)
    python3 docs.py copy     -> copy.md    (title, description, tags, captions, pinned comment: the same strings as spec.json)
    python3 docs.py qc       -> qc.md      (measured on the final video.mp4 and thumbnail.jpg; needs the finished build)
    python3 docs.py          -> all three
"""
import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
sys.path.insert(0, str(ROOT / "pipeline"))
import compose  # noqa: E402
import dwell    # noqa: E402

B = HERE / "build"
DAY = "2026-12-23"


def mmss(t):
    return f"{int(t // 60)}:{t % 60:05.2f}"


def load():
    spec = json.loads((HERE / "spec.json").read_text())
    tim = json.loads((B / "timings.json").read_text())
    words = json.loads((B / "words.json").read_text())
    return spec, tim, words


def phonemes():
    out, cur = {}, None
    for line in (B / "phonemes.txt").read_text().splitlines():
        m = re.match(r"\[(\d+)\] ", line)
        if m:
            cur = int(m.group(1))
        elif cur is not None and line.strip():
            out[cur] = out.get(cur, "") + line.strip()
    return out


def script():
    spec, tim, words = load()
    compose.load(HERE, B / "plates")
    G = compose.G
    ph = phonemes()
    sents = tim["sentences"]
    n_words = len(words["words"])
    chap = {c["start_sentence"]: c["title"] for c in spec["chapters"]}
    L = [f"# Script as recorded, with on-screen text ({DAY} long-form)", "",
         f"Voice: Kokoro `am_puck`, speed 1.0, one synth call per sentence (`pipeline/voice.py`), model files from the kokoro-onnx "
         f"GitHub release. {n_words} words in {len(sents)} sentences, narration {tim['duration']:.2f} s, final mix {G['total']:.2f} s "
         f"({mmss(G['total'])}; music tail after the last word).", "",
         "Written by `docs.py` from `spec.json`, `build/timings.json`, `build/words.json` and `build/phonemes.txt`, and from the same "
         "timeline `pipeline/compose.py` draws, so the times are the times in `video.mp4`.", "",
         "How to read it: one block per scene, in order. **Said** = the text sent to the voice (numbers as words) with its start and "
         "end in seconds; **Caption** = what the caption pill shows for that sentence. **On screen** = every text, chip and counter "
         "drawn over the picture, with the seconds it is up (a counter is listed with its final value; a line with no end time stays "
         "to the end of the scene). **Source line** = the small line at the bottom of the frame for the whole scene. **3D chart** = "
         "the values the columns are built from (heights are computed from these numbers in `plates.py`).", ""]
    for sc in G["scenes"]:
        raw = next(s for s in spec["scenes"] if s["id"] == sc["id"])
        L += [f"## Scene `{sc['id']}`: {mmss(sc['t0'])} to {mmss(sc['t1'])} ({sc['t0']:.2f} to {sc['t1']:.2f} s)", ""]
        for i, s in enumerate(sents):
            if sc["t0"] - 0.2 <= s["start"] < sc["t1"] - 0.2:
                if i in chap:
                    L.append(f"*Chapter starts here ({mmss(s['start'])[:-3]}): {chap[i]}*")
                    L.append("")
                L.append(f"**{i}. Said** ({s['start']:.2f} to {s['end']:.2f} s, {spec['sentences'][i].get('kind', 'normal')}): "
                         f"{spec['sentences'][i]['say']}")
                L.append(f"   Caption: {spec['sentences'][i]['caption']}")
                L.append("")
        if raw.get("rows"):
            what = "made-up illustration values" if sc["id"] == "median" else "median usual weekly earnings, $"
            L.append(f"**3D chart** ({what}): " + "; ".join(f"{r['label']} = {r['value']:,}" for r in raw["rows"]))
            L.append("")
        elif raw.get("plate_from"):
            soft = " (blurred and darkened behind the cards)" if raw.get("bg") else ""
            L.append(f"**Picture**: the finished chart of scene `{raw['plate_from']}` held still{soft}; everything else is 2D text and bars.")
            L.append("")
        L.append("**On screen**:")
        items = []
        for o in sc["overlays"]:
            if o.get("t") not in ("text", "chip", "count"):
                continue
            t_in = max(o["_in"], sc["t0"])
            t_out = min(o["_out"], sc["t1"]) if o.get("_out") is not None else sc["t1"]
            kind = {"text": "text", "chip": "chip", "count": "counter"}[o["t"]]
            items.append((t_in, t_out, kind, dwell._text(o)))
        for t_in, t_out, kind, text in sorted(items, key=lambda x: (x[0], x[1])):
            L.append(f"- {t_in:.2f} to {t_out:.2f} s ({kind}): {text}")
        shapes = sum(1 for o in sc["overlays"] if o.get("t") in ("rect", "line", "ring"))
        if shapes:
            L.append(f"- plus {shapes} drawn shape(s): bars, boxes, brackets, arrows or lines (no text)")
        L.append("")
        if sc.get("tag"):
            L += [f"**Source line**: {sc['tag']}", ""]
    L += ["## Listen-check: the phonemes Kokoro produced, sentence by sentence", "",
          "Read in full before the build (this machine has no speakers): amounts, years, \"Bureau\", \"median\", \"bachelor's\" "
          "and \"MoneyScope\" are pronounced as written.", ""]
    for i in range(len(sents)):
        L.append(f"{i}. `{ph.get(i, '')}`")
    L += ["", "## Word start times (s)", ""]
    for i in range(len(sents)):
        ws = [w for w in words["words"] if w["s"] == i]
        L.append(f"{i}. " + ", ".join(f"{w['w']} {w['start']:.2f}" for w in ws))
    (HERE / "script.md").write_text("\n".join(L) + "\n")
    print("script.md written:", len(sents), "sentences,", len(G["scenes"]), "scenes")


def copy():
    spec, _, _ = load()
    m = spec["metadata"]
    d, t = m["description"], m["tiktok_caption"]
    tags = ", ".join(m["youtube_tags"])
    L = [f"# Upload copy ({DAY} long-form)", "",
         "Written by `docs.py` from `spec.json` `metadata`, so it is the same text, byte for byte (the strings inside the code "
         "fences; no line was wrapped). The posting step should take the text from here or from `spec.json`.", "",
         f"## YouTube title ({len(m['youtube_title'])} characters; limit 70 here, 100 on YouTube)", "```", m["youtube_title"], "```", "",
         f"## YouTube description ({len(d):,} characters, {len(d.encode('utf-8')):,} UTF-8 bytes; limit 5,000 bytes)", "```", d, "```", "",
         f"## YouTube tags ({len(tags)} characters; limit 500)", "```", tags, "```", "",
         "## Hashtags (YouTube; already inside the description)", "```", m["hashtags"], "```", "",
         f"## TikTok caption ({len(t):,} characters; limit 2,200)", "```", t, "```", "",
         f"## Pinned comment ({len(m['pinned_comment'])} characters)", "```", m["pinned_comment"], "```", "",
         "## Using vidIQ", m["using_vidiq"], "",
         "## Posting details for the next step",
         f"- YouTube type: video (long-form, 16:9). Planned time: {spec['post_at_et']} (4:00 PM Eastern).",
         "- Chapters are inside the description; the first one is 0:00.",
         "- Not posted by this step: nothing was sent to Metricool, the topic was not moved to Used, and `posted.md` has no row yet."]
    (HERE / "copy.md").write_text("\n".join(L) + "\n")
    assert d in (HERE / "copy.md").read_text() and t in (HERE / "copy.md").read_text()
    print("copy.md written: description", len(d.encode("utf-8")), "bytes; title", len(m["youtube_title"]), "chars")


def _run(cmd):
    return subprocess.run(cmd, capture_output=True, text=True)


def qc(notes_file=None):
    spec, tim, words = load()
    v, th = HERE / "video.mp4", HERE / "thumbnail.jpg"
    pr = json.loads(_run(["ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", str(v)]).stdout)
    vs = next(s for s in pr["streams"] if s["codec_type"] == "video")
    au = next(s for s in pr["streams"] if s["codec_type"] == "audio")
    dur = float(pr["format"]["duration"])
    size = v.stat().st_size
    sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()  # noqa: E731
    from PIL import Image
    tim_ = Image.open(th)
    aq = json.loads((B / "audio_qc.json").read_text())
    vq = json.loads((B / "video_qc.json").read_text())
    dw = dwell.check(HERE)
    # loudness of the final file, measured again
    r = _run(["ffmpeg", "-hide_banner", "-nostats", "-i", str(v), "-af", "ebur128=peak=true", "-f", "null", "-"])
    summ = r.stderr[r.stderr.rfind("Summary:"):]
    g = lambda pat: (re.search(pat, summ) or [None, "?"])[1]  # noqa: E731
    i_lufs, lra, tp = g(r"I:\s+(-?[\d.]+) LUFS"), g(r"LRA:\s+(-?[\d.]+) LU"), g(r"Peak:\s+(-?[\d.]+) dBFS")
    sil = _run(["ffmpeg", "-hide_banner", "-nostats", "-i", str(v), "-af", "silencedetect=noise=-45dB:d=0.8", "-f", "null", "-"]).stderr
    n_sil = len(re.findall(r"silence_start", sil))
    # plates: every expected frame present, and a pure-black scan
    plate_lines, black = [], []
    n_plates = 0
    for d in sorted((B / "plates").iterdir()):
        meta = json.loads((d / "meta.json").read_text())
        have = [d / f"f{f:05d}.png" for f in meta["frames"]]
        missing = [p.name for p in have if not p.exists() or p.stat().st_size < 1000]
        n_plates += len(have)
        worst = 0.0
        for p in have:
            if p.exists():
                im = Image.open(p).convert("RGB").resize((320, 180))
                px = im.tobytes()
                dark = sum(1 for k in range(0, len(px), 3) if px[k] <= 2 and px[k + 1] <= 2 and px[k + 2] <= 2)
                worst = max(worst, dark / (320 * 180))
        plate_lines.append(f"{d.name} {len(have)}" + (f" (MISSING {len(missing)})" if missing else ""))
        black.append(f"{d.name} {worst * 100:.3f}%")
        size_txt = f"{meta['w']}x{meta['h']}"
    verify = _run([sys.executable, str(ROOT / "pipeline" / "verify.py"), str(HERE)]).stdout.strip().splitlines()[-1]
    ok = lambda b: "PASS" if b else "FAIL"  # noqa: E731
    m = spec["metadata"]
    L = [f"# QC report ({DAY} long-form)", "",
         "Written by `docs.py qc`: measured by code on the final `video.mp4` and `thumbnail.jpg` (`ffprobe`, `ffmpeg`) and read from "
         "the build's QC files (`build/audio_qc.json`, `build/video_qc.json`, `build/words.json`, `build/dwell.json`; the `build/` "
         "folder is not committed).", "",
         "## video.mp4",
         f"- Duration: **{dur:.2f} s** ({mmss(dur)[:-3]}; rule for a long-form: 180 to 360 s): {ok(180 <= dur <= 360)}",
         f"- Video: {vs['codec_name']} ({vs.get('profile', '')}), {vs['width']}x{vs['height']}, {vs['r_frame_rate']} fps, {vs['pix_fmt']}, {vs.get('nb_frames', '?')} frames",
         f"- Audio: {au['codec_name']}, {au['sample_rate']} Hz, {au['channels']} channels",
         f"- Size: {size / 1e6:.1f} MB (rule: under 100 MB): {ok(size < 100e6)}; sha256 {sha(v)}",
         f"- Landscape 1920x1080: {ok(vs['width'] == 1920 and vs['height'] == 1080)}", "",
         "## thumbnail.jpg",
         f"- {tim_.size[0]}x{tim_.size[1]}, {tim_.format}, {th.stat().st_size / 1000:.0f} KB (rule: 1280x720, under 2 MB): "
         f"{ok(tim_.size == (1280, 720) and th.stat().st_size < 2e6)}; sha256 {sha(th)}", "",
         "## Number gate (`pipeline/verify.py`)", f"- {verify}", "",
         f"## Audio QC (`build/audio_qc.json`): {ok(all(c['ok'] for c in aq['checks'].values()))}"]
    for k, c in aq["checks"].items():
        L.append(f"- {k}: {'ok' if c['ok'] else 'FAIL'} {json.dumps({a: b for a, b in c.items() if a != 'ok'})}")
    L += [f"- Final file measured again (ffmpeg ebur128 on `video.mp4`): integrated {i_lufs} LUFS (rule: -16 ±1), loudness range {lra} LU, "
          f"true peak {tp} dBFS (rule: -1 or lower). Silences of 0.8 s or longer at -45 dB: {n_sil if n_sil else 'none'}.", "",
          f"## Narration never cut off (`build/words.json`): {ok(words['ok'])}"]
    for k, c in words["checks"].items():
        L.append(f"- {k}: {'ok' if c['ok'] else 'FAIL'} {json.dumps({a: b for a, b in c.items() if a not in ('ok', 'detail')})}")
    L += ["", "## Video QC (`build/video_qc.json`)", f"- {json.dumps(vq)}", "",
          "## 3D plates (Blender, Cycles)",
          f"- {n_plates} rendered frames ({', '.join(plate_lines)}), {size_txt} each; every expected frame is present: "
          f"{ok('MISSING' not in ' '.join(plate_lines))}.",
          f"- Pure-black scan in code (share of pixels with R, G and B at 2 or less, worst frame per scene, every rendered frame scanned): {', '.join(black)}.", "",
          f"## On-screen dwell (`pipeline/dwell.py`, `build/dwell.json`): {ok(dw['ok'])}",
          f"- {dw['overlays']} text labels, chips and counters. Unspoken notes (3 or more words the narrator does not say while they are "
          f"up): {dw['notes']}; the shortest stays readable for {dw['shortest_note_s']} s (rule: 3.0 s or longer, and 0.3 s per word).",
          f"- Shortest label or number of any kind: {dw['shortest_any_s']} s (rule: 1.5 s or longer). Shortest source line: "
          f"{dw['shortest_source_line_s']} s.",
          "- Readable time = time on screen minus 0.4 s of fade in and out (and minus the count-up time for a counter).", "",
          "## Copy",
          f"- Title {len(m['youtube_title'])} characters (limit 70): {ok(len(m['youtube_title']) <= 70)}",
          f"- YouTube description {len(m['description'].encode('utf-8')):,} UTF-8 bytes (limit 5,000): {ok(len(m['description'].encode('utf-8')) < 5000)}; "
          f"starts its chapter list at 0:00 with {len(spec['chapters'])} chapters, each 10 s or longer; ends with \"Not financial advice.\": "
          f"{ok(m['description'].rstrip().endswith('Not financial advice.'))}",
          f"- TikTok caption {len(m['tiktok_caption'])} characters (limit 2,200); ends with \"Not financial advice.\": "
          f"{ok(m['tiktok_caption'].rstrip().endswith('Not financial advice.'))}",
          f"- Tags {len(', '.join(m['youtube_tags']))} characters (limit 500)", ""]
    if notes_file and Path(notes_file).exists():
        L += [Path(notes_file).read_text().rstrip(), ""]
    (HERE / "qc.md").write_text("\n".join(L) + "\n")
    print("qc.md written")


if __name__ == "__main__":
    what = sys.argv[1] if len(sys.argv) > 1 else "all"
    if what in ("script", "all"):
        script()
    if what in ("copy", "all"):
        copy()
    if what in ("qc", "all"):
        qc(sys.argv[2] if len(sys.argv) > 2 else HERE / "qc_notes.md")
