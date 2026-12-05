# Verified numbers (2026-12-05) — "A 1% fee is small" is a lie

## Primary source (opened this run via WebFetch)
SEC Investor.gov, "How Fees and Expenses Affect Your Investment Portfolio – Investor Bulletin", July 23, 2025
https://www.investor.gov/additional-resources/news-alerts/alerts-bulletins/investor-bulletin-how-fees-expenses-affect-your
- Hypothetical $100,000, grows 4% a year, 20 years: 0.25% annual fee → about $208,000; 0.50% → about $198,000; 1.00% → about $179,000
- Quote: "These fees may seem small, but over time they can have a major impact on your investment portfolio."
- Quote: "fees and expenses reduce the amount of money in your investment portfolio earning a return."

## Our math (pipeline/moneymath.py fv_monthly; $500/month EXAMPLE = $6,000/yr, end-of-month, monthly compounding, 40 years age 25→65; fee modeled as subtracted from the EXAMPLE annual rate; no taxes/inflation; rates are EXAMPLES, not guaranteed)
Total put in: $240,000
Example 7% before fees:
- no fee $1,312,407 | 0.25% $1,223,785 (cost $88,621) | 0.5% $1,141,809 (cost $170,597) | 1% $995,745 (cost $316,661 = 24.1% of the no-fee total) | 2% $763,010 (cost $549,397, 41.9%)
- 1% fee cost $316,661 > $240,000 put in
- 2% fee at 7% ends exactly where no-fee 5% ends ($763,010)
Example 5%: 1% fee costs $172,029 (22.5%)
Example 9%: 1% fee costs $595,156 (25.4%)
