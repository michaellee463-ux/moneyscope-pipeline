#!/usr/bin/env python3
"""What $1,000 became in 2026 (and from the start of 2025) in four places. All inputs were read on Jan 1, 2027; the sources are in ../research.md. Writes results.json."""
import json, os
H = os.path.dirname(os.path.abspath(__file__))
# ---- inputs
SP = {2025: 17.88, 2026: 7.38}                    # S&P 500 total return, dividends reinvested, % (Slickcharts)
SP_PRICE = {2026: 6.14}                           # price only, % (StockTitan, CNN)
AGG = {2025: 7.19, 2026: -1.47}                   # a fund that tracks the Bloomberg U.S. Aggregate Bond Index, interest reinvested, % (TotalRealReturns)
AGG_OTHERS = {'fund B': {2025: 7.08, 2026: -1.38}, 'fund C': {2025: 7.24, 2026: -1.59}}   # two similar total-bond-market funds, cross-check
GOLD_2025_PCT, GOLD_END_2025, GOLD_END_2026 = 64.37, 4341.10, 3596.70                    # Comex nearby future, $ per troy ounce (Yahoo Finance/Barchart; El Fondo)
GOLD_FUNDS = {'fund A': {2025: 63.68, 2026: -17.52}, 'fund B': {2025: 63.95, 2026: -17.37}}
SAV = {2025: [.41, .41, .41, .41, .42, .38, .38, .39, .40, .40, .40, .39], 2026: [.39, .39, .39, .38, .38, .38, .38, .38, .37, .38, .39, .43]}   # FDIC national average savings rate, % a year, month by month (FRED SNDR)
TBILL_FUNDS = {'fund A': {2025: 4.15, 2026: 3.74}, 'fund B': {2025: 4.24, 2026: 3.80}}
CPI_12M_NOV_2026 = 3.7                            # CPI-U, 12 months to November 2026, % (BLS, Dec 2026 release; December is due Jan 13, 2027)
S0 = 1000
g = lambda p: 1 + p / 100
def sav(y):
    v = 1.0
    for r in SAV[y]: v *= 1 + r / 100 / 12
    return v
gold24 = GOLD_END_2025 / g(GOLD_2025_PCT); gold = {2025: GOLD_END_2025 / gold24, 2026: GOLD_END_2026 / GOLD_END_2025}
f = {'stocks': {y: g(SP[y]) for y in (2025, 2026)}, 'gold': gold, 'bonds': {y: g(AGG[y]) for y in (2025, 2026)}, 'savings': {y: sav(y) for y in (2025, 2026)}}
one = {k: S0 * v[2026] for k, v in f.items()}; y25 = {k: S0 * v[2025] for k, v in f.items()}; two = {k: S0 * v[2025] * v[2026] for k, v in f.items()}
mix1 = sum(one.values()) / 4; mix2 = sum(two.values()) / 4
R = dict(start=S0, one_year_2026={k: round(v, 2) for k, v in one.items()}, end_2025={k: round(v, 2) for k, v in y25.items()}, two_years={k: round(v, 2) for k, v in two.items()},
  pct={str(y): {k: round((v[y] - 1) * 100, 2) for k, v in f.items()} for y in (2025, 2026)}, gold_lost=round(S0 - one['gold'], 2), prices_line=round(S0 * g(CPI_12M_NOV_2026), 2), even_mix_2026=round(mix1, 2), even_mix_two_years=round(mix2, 2),
  gold_end_2024=round(gold24, 2), tbills_2026={k: round(S0 * g(v[2026]), 2) for k, v in TBILL_FUNDS.items()}, savings_avg_rate_2026=round(sum(SAV[2026]) / 12, 3), savings_avg_rate_2025=round(sum(SAV[2025]) / 12, 3),
  cross_checks=dict(bond_funds_2026={k: round(S0 * g(v[2026]), 2) for k, v in AGG_OTHERS.items()}, bond_funds_two_years={k: round(S0 * g(v[2025]) * g(v[2026]), 2) for k, v in AGG_OTHERS.items()}, gold_funds_2026={k: round(S0 * g(v[2026]), 2) for k, v in GOLD_FUNDS.items()}, gold_funds_two_years={k: round(S0 * g(v[2025]) * g(v[2026]), 2) for k, v in GOLD_FUNDS.items()}))
R['rank'] = {str(y): sorted(f, key=lambda k: -f[k][y]) for y in (2025, 2026)}; R['rank']['two_years'] = sorted(two, key=lambda k: -two[k])
# ---- the claims the video makes
assert R['rank']['2025'] == ['gold', 'stocks', 'bonds', 'savings'] and R['rank']['2026'] == ['stocks', 'savings', 'bonds', 'gold'] and R['rank']['two_years'] == ['gold', 'stocks', 'bonds', 'savings']
assert [k for k, v in one.items() if v > R['prices_line']] == ['stocks']                       # only stocks cleared the price line
assert round(one['gold']) == 829 and round(S0 - one['gold']) == 171 and round(one['stocks']) == 1074 and round(one['bonds']) == 985 and round(one['savings']) == 1004
assert all(min(v.values()) == v['gold'] for v in [one]) and max(two, key=two.get) == 'gold'
if __name__ == '__main__': json.dump(R, open(f'{H}/results.json', 'w'), indent=1); print(json.dumps(R, indent=1))
