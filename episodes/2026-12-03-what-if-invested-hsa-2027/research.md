# 2026-12-03 research — What If You Invested… your HSA (2027 limits)

Using vidIQ: vidIQ balance is 0 credits (free plan resets 2026-12-22), so no paid lookups ran; Metricool has no MoneyScope analytics rows to judge yet. Web trend search: the IRS 2027 HSA limits (Rev. Proc. 2026-24) are widely covered (EY, KPMG, Journal of Accountancy, Bloomberg Tax, Mercer, PlanSponsor), and early December is open-enrollment / year-end contribution season when people pick a high-deductible plan for 2027. HSAs are a core lane not yet covered (posted.md), and the 401(k)-limit "What If You Invested…" episode (Nov 30) is our strongest search-style format, so today is the HSA equivalent with the payoff number on frame 1 and "HSA" + "2027" in the title.

## Primary sources (opened this run)
1. IRS Rev. Proc. 2026-24 (HSA inflation-adjusted amounts for 2027), https://www.irs.gov/pub/irs-drop/rp-26-24.pdf
   - Sec. 3.01(1): 2027 HSA annual limit $4,500 self-only, $9,000 family
   - Sec. 3.01(3): 2027 HDHP minimum deductible $1,750 self-only / $3,500 family; out-of-pocket max $8,700 / $17,400
2. IRS Publication 969 (2025), https://www.irs.gov/publications/p969
   - Benefits: contributions deductible; "interest or other earnings on the assets in the account are tax free"; "Distributions may be tax free if you pay qualified medical expenses"; "contributions remain in your account until you use them"
   - Age 55+: "your contribution limit is increased by $1,000"
   - 2026 limits (Tip box): $4,400 self-only, $8,750 family
   - Non-qualified distributions: taxable income plus "an additional 20% tax"; "There is no additional tax on distributions made after the date you are disabled, reach age 65, or die."

## Computed (pipeline/moneymath.py fv_monthly: limit/12 at end of each month, monthly compounding, EXAMPLE rates, limit held flat, no fees/taxes/inflation)
- Self-only $4,500/yr = $375/mo; 30 yrs put in $135,000 → 5% $312,097; 7% $457,489; 9% $686,529
- Family $9,000/yr = $750/mo; 30 yrs put in $270,000 → 5% $624,194; 7% $914,978; 9% $1,373,058
- Increases: +$100 self-only, +$250 family
