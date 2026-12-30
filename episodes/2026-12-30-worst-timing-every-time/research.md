# Research 2026-12-30 (Wednesday long-form, Claude's pick: Michael's queue was empty)

## Three candidates, and the choice
1. **"What if you invested at the worst possible time, every time?" (chosen).** The biggest fear of a normal saver ("what if I buy right before a crash?") as a race between four named characters; the answer surprises people, every number can be computed from public data, and it fits the channel's main series "What If You Invested…" (last used Dec 3).
2. "Trump Accounts: $1,000 for every newborn, what it could grow into." In the news (accounts opened in July 2026), but the rules are new, the growth part would need assumed returns, and it speaks to new parents only.
3. "The 2027 money limits in one checklist (401(k), IRA, HSA, Social Security)." Seasonal and useful, but partly a repeat of the Dec 2, 3, 4 and 9 videos.

Using vidIQ: vidIQ had 105 credits and 5 were used (one keyword lookup). "Timing the market" and every market-timing phrase get under 750 U.S. searches a month, while "investing for beginners" gets about 574,000 (competition 51 of 100), "personal finance" about 3.0 million (44), "stock market" about 4.0 million and "investing" about 4.8 million. So the title sells the story and the curiosity, and the big phrases go into the tags, the hashtags and the description.

## What the channel's own numbers say (Metricool, brand 8429668, Nov 28 to Dec 30), and today's one test
- The last three YouTube videos held people for only 10 seconds on average (Dec 19: 160 views; Dec 21: 216 views; Dec 23 long-form: 28 views, 1 comment). The long-forms that held people longest were Social Security on Dec 2 (96 s) and the 1% fee Short of Dec 5 (71 s).
- TikTok: Dec 23 salary by age 896 views, 110 likes, 2 comments, 4 shares (one of the best); Dec 21 stocks vs bonds 273 views.
- Earlier tests judged: Dec 21 (a "vs" title with both totals) failed: 0 comments, 10 s. Dec 23 ("how do you compare" + a comment prompt) met its target: 28 YouTube views (more than 16) and 1 comment, and it did well on TikTok.
- **Today's test (hook and retention): a story with four named characters who race, a guess question at 1:00 and the answer from 2:07 to 2:30**, instead of a chart that shows everything at second 0. Success = more than 10 s average view on YouTube (goal 26 s or more) and at least 2 comments that name a character. Check on January 2, 2027.
- Also new, forced by Michael's rule of December 29 (no Blender): the animation engine is three.js + canvas (`pipeline/web3d`).

## Sources opened in this run
1. Robert Shiller (Yale), monthly S&P 500 price (average of daily closes), dividends, CPI: https://github.com/datasets/s-and-p-500 (saved as `research/sp500_monthly_1927_2026.csv`). The dataset's December 2026 price was the December 3 close, so it was replaced by the close of Tuesday, December 29, 2026: 7,393.40 (Associated Press table, https://www.lanacion.com.ar/agencias/how-major-us-stock-indexes-fared-tuesday-12292026-nid29122026/). Dividends exist up to September 2026; October to December use September's.
2. Aswath Damodaran, NYU Stern, yearly returns on stocks, 3-month T-bills and bonds since 1928 (January 2026 update): https://pages.stern.nyu.edu/~adamodar/New_Home_Page/datafile/histretSP.html (saved as `research/tbill_yearly_nyu.csv`).
3. FRED TB3MS, 3-month T-bill rate by month, 2026 (3.57% in January to 4.12% in November; December = November): https://fred.stlouisfed.org/series/TB3MS
4. BLS, Consumer Price Index, November 2026 (released December 10, 2026): CPI-U 336.040; January 1987: 111.2. https://www.bls.gov/news.release/cpi.nr0.htm
5. Yardeni Research, S&P 500 bear markets, daily closes: 1987 -33.5%, 2000-2002 -49.1%, 2007-2009 -56.8%, 2020 -33.9%, 2022 -25.4%. https://archive.yardeni.com/pub/sp500corrbeartables.pdf
6. Federal Reserve History: Dow -22.6% on October 19, 1987. https://www.federalreservehistory.org/essays/stock-market-crash-of-1987
7. Nippon.com: Nikkei 225 record close 38,915.87 on December 29, 1989; 39,098.68 on February 22, 2024. https://www.nippon.com/en/japan-data/h01927/ Year-end closes between them for the drawing: Wikipedia, "Nikkei 225" annual returns table (`research/nikkei_yearend.json`).
8. Bill thickness 0.0043 inch: Bureau of Engraving and Printing, quoted by The Physics Factbook, https://hypertextbook.com/facts/1999/DeneneWilliams.shtml
9. Cross-check of the idea: Charles Schwab, "Does Market Timing Work?" ($2,000 a year, 2005 to 2024: perfect timing $186,077, invest at once $170,555, monthly $166,591, worst timing $151,343, cash $47,357). Same order for worst timing and cash. https://www.schwab.com/learn/story/does-market-timing-work

## The rules of the four savers (`research/market_sim.py`, output `research/results.txt`)
- $200 every month at that month's average price, January 1987 to December 2026: 480 deposits, $96,000. Dividends reinvested. No fees, no taxes. Money that waits earns the 3-month T-bill rate.
- A crash = a fall of 19% or more in the monthly averages. In 1987-2026 that gives exactly five: August to December 1987, August 2000 to February 2003, October 2007 to March 2009, January to March 2020, December 2021 to October 2022. (With daily closes all five fell 25% or more. The 2020 fall is 19.1% in monthly averages, which is why the cut-off is 19% and not 20%.) Smaller falls (1990, 1998, 2011, 2018, 2025) do not count.
- Walt buys with everything he has saved in the month of the highest monthly average before each crash; Penny in the month of the lowest; Otto every month; Cass never.

| | Cass | Walt | Penny | Otto |
|---|---|---|---|---|
| December 29, 2026 | $159,615 | $660,291 | $1,191,371 | $1,389,073 |
| March 2009 ($53,400 put in) | $82,388 | $45,303 | $80,626 | $90,779 |
| Equal to a yearly rate of | 2.39% | 8.09% | 10.26% | 10.81% |

- Walt sells all in March 2009 and stays in cash: $111,360.
- December 1987 to February 2003: market with dividends x4.95; the same $36,400 of deposits: $51,481 waiting, $69,287 invested monthly.
- Lowest month of every year for 40 years: $1,439,472 (+3.6% against Otto). Highest month of every year: $1,282,922 (-7.6%).
- Otto minus Walt $728,782; Otto minus Cass $1,229,458.
- Prices x3.02 since January 1987; all deposits in November 2026 dollars: $169,530; Cass has 5.8% less buying power than she put in.
- Data cross-check: $1 from the end of 1986 to the end of 2025 becomes $61.86 (Shiller) or $62.96 (NYU Stern), 1.8% apart (monthly averages against year-end closes).

## Is it cherry-picked? (tested, and said in the video)
- All 60 forty-year periods since 1928: the worst timing beat cash in 60. Closest: 1930-1969, 1.25 times. Median 3.11 times.
- All 70 thirty-year periods: cash won 5 (starting 1945, 1948, 1949, 1950, 1952). All 80 twenty-year periods: cash won 18 (starting 1954 to 1965 and 1988 to 1993).
- Every month against only-at-the-bottom: every month won 34 of 60 with the 19% rule (42 with 20%, 47 with 25%, 30 with 17%). So "autopilot beats perfect crash timing" is true for 1987-2026 and most, not all, periods. The video says who won in these 40 years; the description gives the 26 of 60.
- If stocks halved tomorrow, Walt would still have 2.1 times as much as Cass.
- Another country: Japan's Nikkei needed 34 years (prices only; dividends would shorten it).

## Where experts disagree
- Penny's rule (wait for a 19%+ crash) is only one kind of "perfect timing". Someone who also sold at every top would beat everyone. Studies such as Schwab's define perfect timing as the lowest point of every year, and there the perfect timer wins by a little; the video shows that case too (+3.6%).
- Some economists argue the U.S. record is unusually good and should not be projected forward. The video says it: one country, a very good forty years, "history, not a promise".

## Not used, because it could not be checked or would mislead
- Any forecast, any assumed future return, any named fund. Taxes and fees (they lower every result and depend on the person).
