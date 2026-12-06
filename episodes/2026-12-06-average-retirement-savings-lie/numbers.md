# Verified numbers (2026-12-06) — "Average retirement savings is a lie"

## Primary source (opened this run via WebFetch)
Federal Reserve Board, "Changes in U.S. Family Finances from 2022 to 2025: Evidence from the Survey of Consumer Finances," Federal Reserve Board report, October 2026.
https://www.federalreserve.gov/publications/files/scf26.pdf  (press release Oct 9, 2026: https://federalreserve.gov/newsevents/pressreleases/other20261009a.htm)

- Table 3 (Holding and values of assets, 2022 and 2025 surveys; thousands of 2025 dollars), row "Retirement accounts":
  percent of families holding 54.3 (2022) → 54.9 (2025); conditional median 95.2 → 106.0 (+11%); conditional mean 365.7 → 451.1 (+23%).
  Text: "Such accounts were held by 54.9 percent of families in 2025, up 0.6 percentage point since 2022."
  (Medians/means are among families that HAVE retirement accounts. SCF "retirement accounts" = IRAs/Keoghs and account-type employer plans such as 401(k)s; defined-benefit pensions are NOT in this row.)
- Box 2, Table A "Mean retirement savings among those with an individual retirement account or a defined contribution plan, by age group" (thousands of dollars), 2025: less than 35 = 48.4; 35–44 = 182.4; 45–54 = 415.8; 55–64 = 670.2. (Means only; the report does not publish medians by age.)
- Box 2: "Overall plan participation is 65.1 percent in 2025" (includes pensions) — not used on screen.

## Our math (code: pipeline/moneymath.py)
- mean ÷ median = 451.1 / 106.0 = 4.26 ("more than 4 times")
- families without a retirement account = 100 − 54.9 = 45.1% ("about 45%", "almost half")
- families above the median holder = 54.9 / 2 = 27.45% → with $106K+ in retirement accounts you have more than about 72.5% of families ("about 7 in 10")
- EXAMPLE $300/month, end-of-month deposits, monthly compounding, to reach $106,000: 5% → 218 months (18 yr 2 mo); 7% → 193 months (16 yr 1 mo); 9% → 174 months (14 yr 6 mo). Example rates, not guaranteed; no taxes, fees or inflation.

## Second source for the headline figures
Center for Retirement Research at Boston College, "Federal Reserve Has Disappointing News on Retirement Saving" (https://crr.bc.edu/federal-reserve-has-disappointing-news-on-retirement-saving/); Fox Business coverage of the Oct 2026 SCF.
