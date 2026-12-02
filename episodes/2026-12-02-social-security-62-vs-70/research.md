# Research: Social Security at 62 vs 67 vs 70 (long-form, Wed 2026-12-02)

Using vidIQ: balance 0 credits (renews 2026-12-22), so no paid lookups; Metricool has no MoneyScope analytics rows to judge. Web trend search: SSA's 2027 COLA (3.6%, Oct 14 2026, "largest in 5 years") is still widely covered, and "when to claim Social Security / 62 vs 70" is an evergreen high-search retirement-timing question in the core lane (PRODUCTION_STANDARDS §1). Long-form Wednesday suits a step-by-step break-even explainer. Not a repeat of anything in posted.md.

## Verified primary-source facts (opened in this run)
| Fact | Value | Source |
|---|---|---|
| 2027 COLA | 3.6% (benefits from Jan 2027); avg increase $75/mo; ~72 million beneficiaries | SSA press release, Oct 14 2026 https://www.ssa.gov/news/en/press/releases/2026-10-14.html |
| Avg monthly benefit, all retired workers | $2,095 before COLA → $2,170 after (Jan 2027) | SSA 2027 COLA fact sheet https://www.ssa.gov/news/en/cola/factsheets/2027.html |
| Max benefit, worker retiring at full retirement age | $4,188/mo (2027); $4,152 (2026) | same fact sheet |
| Earnings test exempt amount, under FRA | $25,560/yr ($2,130/mo) in 2027; $24,480 in 2026 | same fact sheet |
| Earnings test rule | "$1 from your benefit payments for every $2 you earn above the annual limit"; benefit recalculated at FRA to credit withheld months | https://www.ssa.gov/benefits/retirement/planner/whileworking.html |
| Full retirement age | 67 if born 1960 or later | https://www.ssa.gov/benefits/retirement/planner/1960.html |
| Claiming at 62 (born 1960+) | 70% of full amount (30% cut); 63 75%, 64 80%, 65 86.7%, 66 93.3%, 67 100% | same page |
| Claiming at 70 (born 1960+) | 124% of full amount; delayed retirement credit 8% per year after FRA | SSA OACT https://www.ssa.gov/oact/ProgData/ar_drc.html |
| Period life expectancy (2023 period life table, used in 2026 Trustees Report) | at exact 62: male 20.29 more years, female 23.08; at 65: male 18.12, female 20.66 | https://www.ssa.gov/oact/STATS/table4c6.html |

## Example math (pipeline/moneymath.py, today's dollars, no COLA since it raises all ages by the same %)
Example full-retirement-age benefit: $2,000/mo (EXAMPLE, not anyone's real benefit).
- Monthly check: 62 → $1,400 · 67 → $2,000 · 70 → $2,480. 70 vs 62: +$1,080/mo, +77%.
- Running totals: by 70: 62-claimer has collected $134,400; 67-claimer $72,000; 70-claimer $0.
  by 75: $218,400 / $192,000 / $148,800 · by 80: $302,400 / $312,000 / $297,600 · by 85: $386,400 / $432,000 / $446,400 · by 90: $470,400 / $552,000 / $595,200
- Break-even ages (later claim's running total catches up): 62 vs 67 → 78 yr 8 mo; 62 vs 70 → 80 yr 5 mo; 67 vs 70 → 82 yr 6 mo.
- Life expectancy at 62 (averages): men about 82.3, women about 85.1.
- If every check were invested at an EXAMPLE return above inflation (not guaranteed), 62 vs 70 break-even moves to: 3% → 84 yr 6 mo; 5% → 90 yr 4 mo.
