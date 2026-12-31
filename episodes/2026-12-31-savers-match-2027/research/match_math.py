#!/usr/bin/env python3
"""All the math of the Saver's Match Short. Writes results.json.
IRS rule (section 6433; Notice 2026-48, Q&A C-1, C-2; IRS.gov "Saver's Match"): match = rate x savings, savings counted up to $2,000,
rate = 50% minus floor(50 x (income - full limit) / phase-out range) percentage points, nothing from the top limit up."""
import json, math, os
H = os.path.dirname(os.path.abspath(__file__))
LIM = {'single': (20500, 15000), 'head of household': (30750, 22500), 'married filing jointly': (41000, 30000)}
def rate(income, status):
    full, rng = LIM[status]
    if income <= full: return 50
    if income >= full + rng: return 0
    return max(0, 50 - math.floor(50 * (income - full) / rng))
def match(income, saved, status): return min(saved, 2000) * rate(income, status) / 100
# the two examples printed in Notice 2026-48 (Q&A C-2) must come out exactly
assert rate(30000, 'single') == 19 and match(30000, 1500, 'single') == 285
assert rate(63000, 'married filing jointly') == 14 and (match(63000, 1000, 'married filing jointly'), match(63000, 2000, 'married filing jointly')) == (140, 280)
fv = lambda r, n: 1000 * (1 + r) ** n
one = {f'{r:.0%}': round(fv(r, 40)) for r in (.05, .07, .09)}                                      # one $1,000 match that lands at 25, value at 65
ten = {f'{r:.0%}': round(sum(fv(r, 65 - a) for a in range(25, 35))) for r in (.05, .07, .09)}      # ten matches that land at 25, 26 ... 34, value at 65
path1 = {a: round(fv(.07, a - 25)) for a in (25, 35, 45, 55, 65)}
path10 = {a: round(sum(fv(.07, a - k) for k in range(25, 35) if k <= a)) for a in (25, 34, 35, 45, 55, 65)}
R = dict(limits={k: dict(full_up_to=a, zero_from=a + b) for k, (a, b) in LIM.items()}, half_way=dict(single=rate(28000, 'single'), match_on_2000=match(28000, 2000, 'single')),
  one_match_at_65=one, ten_matches_at_65=ten, one_match_7pct_by_age=path1, ten_matches_7pct_by_age=path10, ten_matches_7pct_in_todays_money_at_3pct_inflation=round(ten['7%'] / 1.03 ** 40),
  eig=dict(would_qualify_for_full_match_millions=15.1, with_qualifying_account_millions=3.5, share=round(3.5 / 15.1, 3), figures=151, lit=35), coins=dict(value_of_one=100, yours=2000 // 100, match=1000 // 100))
json.dump(R, open(f'{H}/results.json', 'w'), indent=1); print(json.dumps(R, indent=1))
