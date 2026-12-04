# Verified numbers for 2026-12-04 (all opened/computed this run)

## Sourced (IRS IR-2026-136, Nov 12, 2026, https://irs.gov/newsroom/401k-limit-increases-to-25500-for-2027-ira-limit-remains-7500)
- 2027 IRA contribution limit (Roth + traditional combined): $7,500 ("remains $7,500", same as 2026)
- 2027 IRA catch-up age 50+: $1,100 ("remains $1,100")
- 2027 Roth IRA income phase-out: $158,000-$173,000 single/head of household; $250,000-$260,000 married filing jointly (2026: $153,000-$168,000 / $242,000-$252,000)

## Computed with pipeline/moneymath.py fv_monthly ($7,500/yr = $625 at the end of each month, example annual rate /12 compounded monthly, limit held flat, no catch-up, no fees/taxes/inflation). Example rates, NOT guaranteed.
| example rate | start 25 → 65 (40 yrs, $300,000 in) | start 35 → 65 (30 yrs, $225,000 in) | cost of waiting |
|---|---|---|---|
| 5% | $953,763 | $520,162 | $433,601 |
| 7% | $1,640,508 | $762,482 | $878,027 |
| 9% | $2,925,825 | $1,144,215 | $1,781,610 |
- Only $75,000 less is put in (10 x $7,500); at example 7% that first decade's $75,000 grows to $878,027 by 65.
- To match the 25-starter's $1,640,508 by 65 starting at 35 at example 7%: about $1,345/month (~$16,137/yr), more than double the $7,500 IRA limit, so it can't be done in an IRA alone.
