# 2026-12-01 research: Net worth by age (Fed 2025 Survey of Consumer Finances)

Using vidIQ: credits are 0 until the free plan resets Dec 22, 2026, so no paid lookups ran (balance checked, free). Metricool analytics has had no MoneyScope rows; web trend searches show the Fed's 2025 Survey of Consumer Finances (released Oct 9, 2026) is still widely covered ("Americans 75+ are the wealthiest age group", "young households slip"). "Net worth by age" is a high-search evergreen phrase in the channel's core lane, the last two videos were 401(k)/investing series episodes, so today is a one-off on net worth by age with the most extreme true number (under-35 median fell 23% to $33,000) on frame 1 and "Net Worth by Age" in the title.

## Primary source (read this run)
Federal Reserve Board, "Changes in U.S. Family Finances from 2022 to 2025: Evidence from the Survey of Consumer Finances", October 2026 (press release Oct 9, 2026).
- Bulletin: https://www.federalreserve.gov/publications/files/scf26.pdf
- Press release: https://www.federalreserve.gov/newsevents/pressreleases/other20261009a.htm
All dollar amounts are in 2025 dollars (bulletin p.1 fn 4); 2022 values are restated in 2025 dollars.

Table 2 (p.12), median / mean net worth, thousands of 2025 dollars, 2022 -> 2025:
| Age of reference person | Median 2022 | Median 2025 | Mean 2022 | Mean 2025 |
|---|---|---|---|---|
| All families | 211.1 | 215.9 (+2%) | 1,164.1 | 1,241.5 (+7%) |
| Less than 35 | 42.7 | 33.0 (-23%) | 200.8 | 135.4 (-33%) |
| 35-44 | 148.4 | 155.6 (+5%) | 601.5 | 681.9 |
| 45-54 | 270.6 | 253.7 (-6%) | 1,067.9 | 1,244.5 |
| 55-64 | 398.9 | 411.9 (+3%) | 1,714.7 | 1,878.0 |
| 65-74 | 448.6 | 431.3 (-4%) | 1,963.9 | 1,897.6 |
| 75 or more | 367.3 | 504.9 (+37%) | 1,777.4 | 1,962.2 |
p.13: "Families younger than 35 saw median net worth decrease 23 percent to $33,000 ... These declines ... are primarily driven by the unwinding of business equity gains between 2019 and 2022."
Table 3 (p.15): 54.9% of families held retirement accounts in 2025.

## Our math (pipeline/moneymath.py fv_monthly: end-of-month deposits, monthly compounding; EXAMPLE rates, not guaranteed)
- Mean / median, all families: 1,241,500 / 215,900 = 5.75x
- 75+ median / under-35 median: 504,900 / 33,000 = 15.3x
- $300/month for 10 years (age 25 to 35): $36,000 put in; example 5% $46,585, 7% $51,925, 9% $58,054 (all above the $33,000 under-35 median)
