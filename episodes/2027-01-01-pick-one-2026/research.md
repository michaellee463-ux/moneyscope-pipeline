# Research 2027-01-01 (Friday Short, Claude's pick: Michael's queue was empty)

## Three candidates, and the choice
1. **What $1,000 became in 2026: stocks, gold, bonds or savings? (chosen).** The year closed yesterday at 4 PM, so the final numbers are hours old; everybody has an opinion about gold and stocks; and it can be played as a game: pick one first, see the answers after. It ends with a real lesson (the winner of 2025 came in last in 2026). Different from the Dec 21 video (stocks against bonds over 98 years): one year, four places, a guess.
2. "401(k) and IRA limits for 2027: what maxing out grows into." The new limits start today, but it would be the third retirement-rules video in three weeks (Roth catch-up, Saver's Match).
3. "The 52-week savings challenge, done every year." Seasonal and simple, but very common, and the growth part repeats earlier compound-growth videos.

Using vidIQ: one lookup, 5 credits, about 70 left. "Best investments for 2027" 18,882 U.S. searches a month (competition 52 of 100), "stock market" 3.96 million (51), "investing for beginners" 567,738 (51), "how to invest money" 167,885 (45). People look for a forecast at New Year; this channel does not forecast, so the video shows what already happened and says nobody knows 2027.

## What the channel's own numbers say, and today's one test
- MoneyScope on YouTube in December (Metricool, views / average seconds watched): stocks against bonds 216 / 10, Roth at 25 or 35 176 / 23, millionaires a day 160 / 10, middle class 139 / 32, 29 million households 99 / 26, 1% fee 89 / 71. Most people leave after about 10 seconds. TikTok: 863 to 1,036 for the best four, 202 to 313 for the rest. Comments are almost always 0.
- **Today's test: pick one first, get the answers later.** The video asks for a choice in the first 11 seconds (with a countdown), then opens the four results one at a time and keeps the loser until second 22. Success = an average view above 23 seconds on YouTube, or at least two comments that name a pick. Check on January 4, 2027.

## Sources opened in this run (all read on January 1, 2027)
| What | Figure | Where |
|---|---|---|
| Stocks, 2026 and 2025 | S&P 500 total return 7.38% and 17.88% (at the December 30 close the page showed price 7.10 + dividends 1.24 = 8.34) | https://www.slickcharts.com/sp500/returns , https://www.slickcharts.com/sp500/returns/details |
| Stocks, cross-check | close 7,265.61, "annual return of 6.1%" (price only); two S&P 500 funds with dividends +7.26% and +7.27% | https://finance.yahoo.com/markets/live/stock-market-today-dow-sp-500-nasdaq-notch-single-digit-gains-in-2026-despite-late-year-slump-210149147.html , https://totalrealreturns.com |
| Gold, end of 2025 | Comex nearby futures "$4,341.10 per ounce on December 31, 2025", "64.37% gain in 2025" | https://finance.yahoo.com/news/precious-metals-q4-2025-prospects-200002623.html |
| Gold, end of 2026 | Comex $3,596.70, down 17.14% | https://www.el-fondo.com/en/news/gold-closes-at-359670-but-ends-2026-down-1714 |
| Gold, cross-check | "lost over 17%"; worst year since 2013; two gold funds -17.52% and -17.37% after fees | https://www.bullionvault.com/gold-news/gold-price-news/gold-silver-price-2026-123120261 , https://www.share-talk.com/gold-prices-plunge-17-in-2026-trigger-worst-year-since-2013/ , https://totalrealreturns.com |
| Bonds | a fund that tracks the Bloomberg U.S. Aggregate Bond Index, interest reinvested: -1.47% in 2026, +7.19% in 2025; two similar funds -1.38% / +7.08% and -1.59% / +7.24% | https://totalrealreturns.com (data through December 31, 2026) |
| Why bonds fell | 10-year Treasury yield 5.21% on December 31, 2026, against 4.18% a year earlier; "up 104 basis points" in 2026; the Federal Reserve raised rates on September 16 and December 9 | https://www.stocktitan.net/articles/stock-market-today-live-december-31-2026 , Yahoo Finance (above), https://tiempocapital.com/insights/articles/2026-in-review-the-year-in-global-markets/ |
| Savings | FDIC national average savings rate by month, 2026: .39 .39 .39 .38 .38 .38 .38 .38 .37 .38 .39 .43; 2025: .41 .41 .41 .41 .42 .38 .38 .39 .40 .40 .40 .39 | https://fred.stlouisfed.org/data/SNDR |
| Prices | CPI-U up 3.7% in the 12 months to November 2026 (released December 10, 2026); December is due January 13, 2027 | https://www.bls.gov/news.release/cpi.nr0.htm |
| Treasury bills (description only) | two bill funds +3.74% and +3.80%; 3-month bill rate 3.57% in January to 4.12% in November 2026 | https://totalrealreturns.com , https://fred.stlouisfed.org/data/TB3MS |
| Why people own more than one kind | "People invest in various asset classes in the hope that if one is losing money, the others make up for those losses." | https://www.investor.gov/index.php/introduction-investing/getting-started/asset-allocation |

## The math (`research/year_math.py`, output `research/results.json`)
| $1,000 in | 2026 only | end of 2025 (from the start of 2025) | both years |
|---|---|---|---|
| Stocks | $1,074 | $1,179 | $1,266 |
| Gold | $829 (lost $171) | $1,644 | $1,362 |
| Bonds | $985 | $1,072 | $1,056 |
| Average savings account | $1,004 | $1,004 | $1,008 |
| To stand still | $1,037 | | |

- The ranking turns over: 2025 gold, stocks, bonds, savings; 2026 stocks, savings, bonds, gold; both years together gold, stocks, bonds, savings.
- Drawing to scale: 1 coin = $20, every stack has its exact height at every moment, also while it moves.

## Where sources disagree, and what was left out
- Gold in 2026: Comex futures -17.1%; the funds -17.4% and -17.5% after fees; one CNN line says "fell 13%", which fits no year-end price and is not used. In 2025: Comex +64.4%, London price +67% (World Gold Council), funds +63.7% to +64.0%. The order of the four does not change with any of them.
- Bonds: no official index figure for the full year was published yet when this was made, so a fund that tracks the index is used and named as such; three funds give $984 to $986.
- Inflation: the 12 months to December 2026 come out on January 13, 2027. The video and the description give the month of the figure used.
- "Savings" is the national average rate. Many online accounts paid far more; the description gives Treasury bills (about $1,037) as the higher cash number.
- No forecast for 2027 anywhere. No fund or stock is named.
