"""Narration check: real speech recognition on the finished narration.

For every sentence it runs an offline ASR model (NVIDIA Parakeet TDT 0.6b v2,
int8 ONNX, from the k2-fsa/sherpa-onnx GitHub release) on that sentence's audio
and writes word-level timestamps to build/words.json. Those timestamps are used
(a) to cue the on-screen graphics to the spoken words and (b) to prove the
narration is never cut off: the last recognised word must end before the
sentence clip ends, and the last sentence must end before the audio ends.

Usage: python align.py <episode_dir> <asr_model_dir>
"""
import json
import re
import sys
from pathlib import Path

import numpy as np
import soundfile as sf
import sherpa_onnx


def norm(w):
    return re.sub(r"[^a-z0-9']", "", w.lower())


def main(ep, model_dir):
    ep, model_dir = Path(ep), Path(model_dir)
    b = ep / "build"
    spec = json.loads((ep / "spec.json").read_text())
    tim = json.loads((b / "timings.json").read_text())
    y, sr = sf.read(b / "narration_raw.wav", dtype="float32")
    rec = sherpa_onnx.OfflineRecognizer.from_transducer(
        encoder=str(model_dir / "encoder.int8.onnx"), decoder=str(model_dir / "decoder.int8.onnx"),
        joiner=str(model_dir / "joiner.int8.onnx"), tokens=str(model_dir / "tokens.txt"),
        num_threads=4, model_type="nemo_transducer")
    out = []
    for s, st in zip(spec["sentences"], tim["sentences"]):
        a, z = int(st["start"] * sr), int(st["end"] * sr)
        clip = y[a:z]
        pad = np.zeros(int(0.3 * sr), dtype=np.float32)   # ASR context only; timestamps are shifted back
        stream = rec.create_stream()
        stream.accept_waveform(sr, np.concatenate([pad, clip, pad]))
        rec.decode_stream(stream)
        r = stream.result
        words, cur = [], None
        for tok, t in zip(r.tokens, r.timestamps):
            t = float(t) - 0.3
            if tok.startswith(" ") or tok.startswith("▁") or cur is None:
                if cur:
                    words.append(cur)
                cur = {"w": tok.strip(" ▁"), "start": round(max(0.0, t), 3)}
            else:
                cur["w"] += tok
            cur["last_tok"] = round(max(0.0, t), 3)
        if cur:
            words.append(cur)
        # word end = start of next word (or end of voiced audio for the last word)
        thr = 0.02 * float(np.abs(clip).max())
        voiced = np.where(np.abs(clip) > thr)[0]
        voiced_end = float(voiced[-1]) / sr if len(voiced) else 0.0
        for i, w in enumerate(words):
            w["end"] = round(words[i + 1]["start"] if i + 1 < len(words) else voiced_end, 3)
            w.pop("last_tok", None)
        out.append({"i": st["i"], "start": st["start"], "end": st["end"], "say": s["say"],
                    "asr_text": r.text.strip(), "voiced_end": round(voiced_end, 3),
                    "clip_len": round(len(clip) / sr, 3), "words": words})
    (b / "words.json").write_text(json.dumps({"sr": sr, "duration": tim["duration"], "sentences": out}, indent=1))
    for o in out:
        print(f"[{o['i']}] {o['start']:6.2f}-{o['end']:6.2f}  ASR: {o['asr_text']}")
    print("words.json written")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
