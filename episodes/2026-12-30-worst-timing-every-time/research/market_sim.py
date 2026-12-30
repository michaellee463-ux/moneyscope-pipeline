#!/usr/bin/env python3
"""Every number in the video, computed here. Usage: python3 market_sim.py  (writes results.json and results.txt)

Data: sp500_monthly_1927_2026.csv = Robert Shiller's monthly S&P data (monthly averages of daily closes, dividends; via github.com/datasets/s-and-p-500);
      tbill_yearly_nyu.csv = 3-month T-bill and S&P 500 yearly returns, Aswath Damodaran, NYU Stern (January 2026 file);
      2026 T-bill rates: FRED TB3MS, January-November 2026 (December = November).
Setup: $200 in every month, January 1987 to December 2026 (480 months). Dividends reinvested, no fees, no taxes. Uninvested money earns the T-bill rate."""
import csv, json, os
H = os.path.dirname(os.path.abspath(__file__)); out = []
def say(*a): s = ' '.join(str(x) for x in a); out.append(s); print(s)
R = list(csv.DictReader(open(f'{H}/sp500_monthly_1927_2026.csv'))); D = [r['month'] for r in R]; P = [float(r['sp500_avg_close']) for r in R]; DV = [float(r['dividend_12m']) if r['dividend_12m'] else None for r in R]
CPI = [float(r['cpi']) if r['cpi'] else None for r in R]; ix = {d: i for i, d in enumerate(D)}
P[ix['2026-12']] = 7393.40                                   # S&P 500 close on Tuesday, December 29, 2026 (AP)
last = max(i for i, v in enumerate(DV) if v)
for i in range(last + 1, len(DV)): DV[i] = DV[last]          # October-December 2026 dividends: same as September 2026
TR = [1.0]
for i in range(1, len(P)): TR.append(TR[-1] * (P[i] + DV[i] / 12) / P[i - 1])
TB = {int(r['year']): float(r['tbill_return_pct']) / 100 for r in csv.DictReader(open(f'{H}/tbill_yearly_nyu.csv'))}
SP = {int(r['year']): float(r['sp500_return_pct']) / 100 for r in csv.DictReader(open(f'{H}/tbill_yearly_nyu.csv'))}
TB26 = dict(zip(range(1, 13), (3.57, 3.60, 3.61, 3.61, 3.60, 3.66, 3.73, 3.72, 3.94, 4.05, 4.12, 4.12)))
def cashg(d): y, m = int(d[:4]), int(d[5:]); return (1 + TB26[m] / 100) ** (1 / 12) if y == 2026 else (1 + TB[y]) ** (1 / 12)
A, B, M = '1987-01', '2026-12', 200
PEAKS = ['1987-08', '2000-08', '2007-10', '2020-01', '2021-12']; LOWS = ['1987-12', '2003-02', '2009-03', '2020-03', '2022-10']
def sim(buy, a=A, b=B, sell=None, start=0):
    cash = units = put = 0; buys = []; hist = []; sold = False
    for i in range(ix[a], ix[b] + 1):
        cash *= cashg(D[i]); cash += M; put += M
        if buy(D[i]) and not sold: buys.append((D[i], round(cash))); units += cash / TR[i]; cash = 0
        if sell == D[i]: cash += units * TR[i]; units = 0; sold = True
        hist.append((D[i], put, units * TR[i], cash))
    return hist, buys
S = {'otto': sim(lambda d: True), 'walt': sim(lambda d: d in PEAKS), 'penny': sim(lambda d: d in LOWS), 'cass': sim(lambda d: False)}
val = lambda k, d: (lambda h: h[2] + h[3])(S[k][0][ix[d] - ix[A]]); put = lambda d: S['otto'][0][ix[d] - ix[A]][1]
F = {k: round(val(k, B)) for k in S}; say('final values, December 29, 2026 close:', F, '| put in', put(B), '| months', len(S['otto'][0]))
say('Walt buys', S['walt'][1]); say('Penny buys', S['penny'][1])
# the peaks and lows really are the highest / lowest monthly averages around each crash
W = [('1987-01', '1988-12'), ('1996-01', '2005-12'), ('2005-01', '2011-12'), ('2019-01', '2020-06'), ('2021-01', '2023-06')]
for (a, b), pk, lo in zip(W, PEAKS, LOWS):
    r = range(ix[a], ix[lo] + 1); top = max(r, key=lambda i: P[i]); r2 = range(top, ix[b] + 1); bot = min(r2, key=lambda i: P[i]); assert D[top] == pk and D[bot] == lo, (D[top], D[bot]); say(f'crash: monthly-average peak {pk} {P[top]:.2f} -> low {lo} {P[bot]:.2f} = {100 * (P[bot] / P[top] - 1):.1f}%')
d = '2009-03'; say(f'March 2009: put in {put(d)}', {k: round(val(k, d)) for k in S}, 'Cass - Walt', round(val('cass', d) - val('walt', d)))
hs = sim(lambda d: d in PEAKS, sell='2009-03')[0][-1]; say('Walt sells everything in March 2009, then only cash:', round(hs[2] + hs[3]))
say('ratios: Walt/Cass %.2f  Otto/Walt %.2f  Otto-Walt %d  Otto-Cass %d  Otto-Penny %d  Walt/put in %.2f' % (F['walt'] / F['cass'], F['otto'] / F['walt'], F['otto'] - F['walt'], F['otto'] - F['cass'], F['otto'] - F['penny'], F['walt'] / put(B)))
say('annual rate equal to each result (monthly deposits):')
def irr(v, n=480):
    lo, hi = 0, .03
    for _ in range(200):
        m = (lo + hi) / 2; b = sum(M * (1 + m) ** (n - 1 - i) for i in range(n)); lo, hi = (m, hi) if b < v else (lo, m)
    return (1 + lo) ** 12 - 1
for k in S: say(f'  {k}: {100 * irr(F[k]):.2f}% a year')
g = TR[ix['2003-02']] / TR[ix['1987-12']]; say(f'December 1987 -> February 2003: {(ix["2003-02"] - ix["1987-12"])} months, market with dividends x{g:.2f}')
o = sum(M * TR[ix['2003-02']] / TR[i] for i in range(ix['1988-01'], ix['2003-02'] + 1)); n = ix['2003-02'] - ix['1988-01'] + 1; say(f'same {n} deposits (${n * M:,}) made January 1988 - February 2003: invested every month {o:,.0f}; waiting in cash {S["penny"][1][1][1]:,}')
def cross(x, y):  # last month in which x is behind y
    l = [D[i] for i in range(ix[A], ix[B] + 1) if val(x, D[i]) < val(y, D[i])]; return l[-1] if l else None
say('Walt is behind Cass for the last time in', cross('walt', 'cass'), '| Walt below his own deposits for the last time in', max(h[0] for h in S['walt'][0] if h[2] + h[3] < h[1])); say('Penny is ahead of Otto for the last time in', cross('otto', 'penny'))
bh = [h[0] for h in S['walt'][0] if h[2] + h[3] < val('cass', h[0])]; say('months in which Walt is behind Cass:', len(bh), 'of 480; first', bh[0], 'last', bh[-1])
# best / worst single month of every year, 40 years in a row
def yearly(pick):
    m = set()
    for y in range(1987, 2027): m.add(pick([f'{y}-{k:02d}' for k in range(1, 13)], key=lambda d: P[ix[d]]))
    h, b = sim(lambda d: d in m); return round(h[-1][2] + h[-1][3]), len(b)
def yearly_opt():  # the best month for each year's money given that money arrives monthly: brute force the month that maximizes the year's result
    m = set()
    for y in range(1987, 2027):
        def worth(d): return sum(M / TR[ix[d]] for k in range(1, 13) if f'{y}-{k:02d}' <= d)
        m.add(min([f'{y}-{k:02d}' for k in range(1, 13)], key=lambda d: P[ix[d]]))
    return m
b1, n1 = yearly(min); w1, _ = yearly(max); say(f'lowest month of every year ({n1} purchases): {b1:,} = {100 * (b1 / F["otto"] - 1):+.1f}% vs Otto | highest month of every year: {w1:,} = {100 * (w1 / F["otto"] - 1):+.1f}%')
hw = S['walt'][0][-1]; half = hw[2] / 2 + hw[3]; say(f'stocks fall by half tomorrow: Walt {half:,.0f} ({half / F["cass"]:.2f} x Cass); Otto {S["otto"][0][-1][2] / 2:,.0f}; Penny {S["penny"][0][-1][2] / 2 + S["penny"][0][-1][3]:,.0f}; Walt holds {hw[3]:,.0f} in cash')
# inflation: BLS CPI-U, not seasonally adjusted, January 1987 = 111.2, November 2026 = 336.040 (BLS release of December 10, 2026)
C = 336.040; assert CPI[ix['1987-01']] == 111.2; real = sum(M * C / min(CPI[i], C) for i in range(ix[A], ix[B] + 1)); say(f'prices x{C / 111.2:.2f} since January 1987; all deposits in November 2026 dollars {real:,.0f}; Cass {F["cass"]:,} = {100 * (F["cass"] / real - 1):+.1f}% buying power; Walt {100 * (F["walt"] / real - 1):+.0f}%, Otto {100 * (F["otto"] / real - 1):+.0f}%')
# cross-check of the data against NYU's year-end returns
g1 = g2 = 1
for y in range(1987, 2026): g1 *= TR[ix[f'{y}-12']] / TR[ix[f'{y - 1}-12']]; g2 *= 1 + SP[y]
say(f'cross-check, $1 from end of 1986 to end of 2025: Shiller data {g1:.2f}, NYU Stern {g2:.2f}')
# all 40-year periods since 1928 (January to December)
def bears(a, b, th):
    r = []; pk = tr = ix[a]
    for i in range(ix[a], ix[b] + 1):
        if P[i] >= P[pk]:
            if P[tr] / P[pk] - 1 <= -th: r.append((D[pk], D[tr]))
            pk = tr = i
        elif P[i] < P[tr]: tr = i
    if P[tr] / P[pk] - 1 <= -th: r.append((D[pk], D[tr]))
    return r
allp = {}
for th in (.17, .19, .20, .25):
    wins = beat = n = 0; lst = []
    for y in range(1928, 1988):
        a, b = f'{y}-01', f'{y + 39}-12'; x = bears(a, b, th); pk = {q[0] for q in x}; lo = {q[1] for q in x}; e = lambda f: (lambda h: h[2] + h[3])(sim(f, a, b)[0][-1]); au, wo, pe, ca = e(lambda d: True), e(lambda d: d in pk), e(lambda d: d in lo), e(lambda d: False)
        n += 1; wins += wo > ca; beat += au > pe; lst.append((y, round(wo), round(ca), round(au), round(pe)))
    allp[th] = lst; say(f'{n} forty-year periods (1928-1967 ... 1987-2026), crash = {int(th * 100)}%+ fall of the monthly average: worst timing beats cash in {wins}; every month beats buying only at crash lows in {beat}')
m = min(allp[.19], key=lambda q: q[1] / q[2]); say('closest call for worst timing vs cash (19%):', m, f'{m[1] / m[2]:.2f} x'); mm = max(allp[.19], key=lambda q: q[1] / q[2]); say('best:', mm, f'{mm[1] / mm[2]:.2f} x')
import statistics; say('median worst timing / cash:', round(statistics.median(q[1] / q[2] for q in allp[.19]), 2))
lost = {}
for ny in (20, 30):  # shorter stretches, same 19% rule: how often did the worst timing lose to cash?
    l = []; n = 0
    for y in range(1928, 2028 - ny):
        a, b = f'{y}-01', f'{y + ny - 1}-12'; pk = {q[0] for q in bears(a, b, .19)}; e = lambda f: (lambda h: h[2] + h[3])(sim(f, a, b)[0][-1]); n += 1
        if e(lambda d: d in pk) <= e(lambda d: False): l.append(y)
    lost[ny] = l; say(f'{n} periods of {ny} years: worst timing beats cash in {n - len(l)}; loses in {len(l)}, starting in {l}')
th = .0043 * .0254; say('stacks of $100 bills:', {k: f'{F[k] / 100:.0f} bills, {F[k] / 100 * .0043:.1f} in, {F[k] / 100 * th:.2f} m' for k in S}, f'put in {960 * .0043:.1f} in')
json.dump({'final': F, 'march2009': {k: round(val(k, d)) for k in S}, 'buys': {k: S[k][1] for k in ('walt', 'penny')}, 'sold2009': round(hs[2] + hs[3]), 'months': D[ix[A]:], 'tr': [TR[i] / TR[ix[A]] for i in range(ix[A], ix[B] + 1)], 'price': P[ix[A]:], 'hist': {k: [[h[1], round(h[2], 2), round(h[3], 2)] for h in S[k][0]] for k in S}, 'periods19': allp[.19], 'best_year': b1, 'worst_year': w1, 'half_walt': round(half), 'real_put': round(real), 'lost30': lost[30], 'lost20': lost[20]}, open(f'{H}/results.json', 'w'))
open(f'{H}/results.txt', 'w').write('\n'.join(out) + '\n')
