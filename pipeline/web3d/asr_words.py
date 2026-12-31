#!/usr/bin/env python3
"""Listen check + measured word times: python3 pipeline/web3d/asr_words.py <episode_dir>   (after voice.py and wordtimes.py)

NVIDIA Parakeet TDT 0.6b v2 (int8, k2-fsa GitHub release, folder in ASR_DIR) hears every sentence of build/narration_raw.wav.
What it heard is lined up with the script: (1) words it did not hear are listed (a misread word shows up here), (2) every script
word it did hear gets its measured start time in build/words.json (the phoneme estimate from wordtimes.py stays for the rest).
Speech recognition does not catch a wrong reading of a word it can guess: still read build/phonemes.txt by hand."""
import difflib, json, os, re, sys
from pathlib import Path
import numpy as np, sherpa_onnx, soundfile as sf
from scipy.signal import resample_poly
EP = Path(sys.argv[1]); B = EP / 'build'; D = os.environ.get('ASR_DIR', '/tmp/asr/sherpa-onnx-nemo-parakeet-tdt-0.6b-v2-int8')
S = json.loads((EP / 'spec.json').read_text())['sentences']; T = json.loads((B / 'timings.json').read_text())['sentences']; W = json.loads((B / 'words.json').read_text())
rec = sherpa_onnx.OfflineRecognizer.from_transducer(encoder=f'{D}/encoder.int8.onnx', decoder=f'{D}/decoder.int8.onnx', joiner=f'{D}/joiner.int8.onnx', tokens=f'{D}/tokens.txt', num_threads=4, model_type='nemo_transducer')
U = 'zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen'.split(); Z = 'x x twenty thirty forty fifty sixty seventy eighty ninety'.split()
def spell(n):
    if n < 20: return [U[n]]
    if n < 100: return [Z[n // 10]] + ([U[n % 10]] if n % 10 else [])
    if n < 1000: return [U[n // 100], 'hundred'] + (spell(n % 100) if n % 100 else [])
    if n >= 10 ** 6: return spell(n // 10 ** 6) + ['million'] + (spell(n % 10 ** 6) if n % 10 ** 6 else [])
    return spell(n // 1000) + ['thousand'] + (spell(n % 1000) if n % 1000 else [])
def tokens(w):
    """the words a written token is spoken as: '$20,500' -> twenty thousand five hundred dollars, '2027' -> twenty twenty seven"""
    w = w.lower().strip('.,:;?!"\u201c\u201d()'); out = []
    if re.fullmatch(r'401\(?k\)?s?', w): return ['four', 'oh', 'one', 'k']
    m = re.fullmatch(r'(\d{4})-?([a-z])', w)   # a form number, read digit by digit: 8880-A
    if m: return [U[int(c)] for c in m[1]] + ['eh' if m[2] == 'a' else m[2]]
    m = re.fullmatch(r'(\$?)([\d,]+)(?:\.(\d+))?(%?)', w)
    if m:
        n = int(m[2].replace(',', '')); year = not m[1] and ',' not in m[2] and 1900 <= n < 2100 and n % 100
        out = (spell(n // 100) + spell(n % 100)) if year else spell(n)
        if m[3]: out += ['point'] + [U[int(c)] for c in m[3]]
        return out + (['dollars'] if m[1] else []) + (['percent'] if m[4] else [])
    return [x for x in re.split(r"[^a-z']+", w) if x]
y, sr = sf.read(B / 'narration_raw.wav', dtype='float32'); rep, missed, moved = [], 0, []
for i, (s, t) in enumerate(zip(S, T)):
    x = resample_poly(y[int(t['start'] * sr):int(t['end'] * sr)], 2, 3).astype(np.float32); st = rec.create_stream(); st.accept_waveform(16000, np.concatenate([x, np.zeros(8000, np.float32)])); rec.decode_stream(st)
    heard = []
    for tk, a in zip(st.result.tokens, st.result.timestamps):
        if tk.startswith((' ', '\u2581')) or not heard: heard.append([tk.strip(' \u2581'), a])
        else: heard[-1][0] += tk
    hyp = [(q, a) for w, a in heard for q in tokens(w)]; ws = [w for w in W['words'] if w['s'] == i]; ref = [(q, k) for k, w in enumerate(ws) for q in tokens(w['w'])]
    al = {}; sm = difflib.SequenceMatcher(None, [q for q, _ in ref], [q for q, _ in hyp], autojunk=False)
    for op, a, b, c, d in sm.get_opcodes():
        if op == 'equal':
            for n in range(b - a): al.setdefault(ref[a + n][1], t['start'] + hyp[c + n][1])
        else: missed += b - a; rep.append(f"[{i}] {op}: script '{' '.join(q for q, _ in ref[a:b])}' heard '{' '.join(q for q, _ in hyp[c:d])}'")
    last = t['start']
    for k, w in enumerate(ws):
        if k in al and al[k] >= last - 1e-6 and abs(al[k] - w['start']) < 1.2: moved.append(abs(al[k] - w['start'])); w['start'] = round(float(al[k]), 3)
        w['start'] = max(w['start'], round(last, 3)); last = w['start'] + .02
    for k in range(len(ws) - 1): ws[k]['end'] = ws[k + 1]['start']
    rep.append(f"[{i}] {st.result.text}")
W['asr'] = {'words_not_heard': missed, 'mean_shift_s': round(float(np.mean(moved)), 3), 'max_shift_s': round(float(np.max(moved)), 3)}
(B / 'words.json').write_text(json.dumps(W, indent=0)); (EP / 'listen_check.txt').write_text('Speech recognition (Parakeet TDT 0.6b v2) of every sentence, and every difference from the script:\n' + '\n'.join(rep) + '\n'); print('\n'.join(rep)); print(W['asr'])
