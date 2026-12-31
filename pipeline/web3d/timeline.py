#!/usr/bin/env python3
"""Builds build/timeline.json for the browser renderer: every spoken word and every caption word with its time.
Usage: python3 pipeline/web3d/timeline.py <episode_dir>   (after voice.py and wordtimes.py; uses build/asr_words.json if present for better word times)"""
import json, re, sys
from pathlib import Path
EP = Path(sys.argv[1]); B = EP / 'build'; S = json.loads((EP / 'spec.json').read_text()); T = json.loads((B / 'timings.json').read_text()); WD = json.loads((B / 'words.json').read_text())['words']
LONG = S.get('format') == 'long'; VW, VH = (1920, 1080) if LONG else (1080, 1920)   # Shorts are vertical
TAIL, FPS, MAXC = 2.8, 30, 50 if LONG else 24
norm = lambda w: re.sub(r"[^a-z0-9']", '', w.lower())
def caption_words(cap, say):
    """caption word -> time: words that are spelled the same are matched in order; numerals take the time of the spoken words between two matches"""
    cw = cap.split(); out = [None] * len(cw); j = 0
    for i, w in enumerate(cw):
        n = norm(w)
        if not n or re.search(r'[\d$&]', w): continue
        for k in range(j, min(len(say), j + 9)):
            if norm(say[k]['w']) == n: out[i] = k; j = k + 1; break
    res = []; prev = 0
    for i, w in enumerate(cw):
        if out[i] is not None: prev = out[i] + 1; res.append(say[out[i]]['start']); continue
        res.append(say[min(prev, len(say) - 1)]['start'])
    for i in range(len(res) - 2, -1, -1): res[i] = min(res[i], res[i + 1])
    return [[w, round(t, 3)] for w, t in zip(cw, res)]
FUNC = set("a an the of in on at to by is was and or for with from has have had could can who he she it its his her their as so if than that this each every one".split())
def chunks(cw, end):
    """splits a caption into pieces of at most MAXC characters, at punctuation where possible, never after a small word or inside a number"""
    n = len(cw); best = [None] * (n + 1); best[0] = (0, -1)
    for j in range(1, n + 1):
        for i in range(j):
            ln = sum(len(cw[k][0]) + 1 for k in range(i, j)) - 1
            if ln > MAXC or best[i] is None: continue
            c = best[i][0] + 1 + max(0, (16 if LONG else 11) - ln) * .25
            if j < n:
                w, nx = cw[j - 1][0], cw[j][0]
                if w[-1] not in ',:;.?': c += 2 + (4 if norm(w) in FUNC else 0) + (6 if re.search(r'\d', w) else 0) + (1 if re.search(r'\d', nx) else 0)
            if best[j] is None or c < best[j][0]: best[j] = (c, i)
    cuts = []; j = n
    while j > 0: cuts.append((best[j][1], j)); j = best[j][1]
    out = [cw[i:j] for i, j in reversed(cuts)]
    return [{'t0': c[0][1], 't1': (out[k + 1][0][1] if k + 1 < len(out) else end), 'w': c} for k, c in enumerate(out)]
L = []
for i, s in enumerate(S['sentences']):
    say = [w for w in WD if w['s'] == i]; t = T['sentences'][i]
    L.append({'i': i, 'start': t['start'], 'end': t['end'], 'words': [[w['w'], w['start'], w['end']] for w in say], 'cap': chunks(caption_words(s['caption'], say), t['end'])})
total = round(T['sentences'][-1]['end'] + TAIL, 3); nf = int(total * FPS)
json.dump({'w': VW, 'h': VH, 'fps': FPS, 'total': nf / FPS, 'frames': nf, 'lines': L, 'chapters': [{'title': c['title'], 't': 0 if c['start_sentence'] == 0 else round(T['sentences'][c['start_sentence']]['start'], 2)} for c in S['chapters']]}, open(B / 'timeline.json', 'w'))
print(f'{total:.2f} s, {nf} frames, {sum(len(l["cap"]) for l in L)} caption chunks'); m = max((len(' '.join(w for w, _ in c['w'])), ' '.join(w for w, _ in c['w'])) for l in L for c in l['cap']); print('longest caption', m)
for c in S['chapters']: t = T['sentences'][c['start_sentence']]['start']; print(f'{int(t // 60)}:{int(t % 60):02d} {c["title"]}')
