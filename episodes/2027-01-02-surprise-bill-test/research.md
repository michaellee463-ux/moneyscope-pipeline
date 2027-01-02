# Research 2027-01-02 (Saturday Short, Claude's pick: Michael's queue was empty)

## Three candidates, and the choice
1. **Surprise bill test: how many of 100 Americans could pay $100, $500, $1,000, $2,000 or $5,000 from savings alone? (chosen).** "Where do you stand" topics lead this channel on TikTok (863 to 1,036 views against 200 to 400 for the rest); January is when people look at their savings; the Federal Reserve survey has exact brackets; and it plays as a knock-out game. Not covered before (Dec 6 was retirement savings).
2. "The new 2027 tax brackets: what rate do you really pay?" Strong search every January, but a third money-rules video in a week.
3. "How much income puts you in the top 10% at your age?" Too close to the Dec 7 and Dec 23 videos.

Using vidIQ: one lookup, 5 credits, about 43 left. "Emergency fund" 344,567 searches a month (68,425 in the U.S., competition 64), up 114% from one day to the next on December 31; "how much emergency fund" 41,210 (competition 37); "build emergency fund" 72,033 (43).

## What the channel's own numbers say, and today's one test
- YouTube viewers leave most MoneyScope Shorts after about 10 seconds (Metricool, December: 29 / 10 s salary by age, 216 / 10 s stocks against bonds); comments are near zero.
- **Today's test: a knock-out game with a live counter.** The bills drop at 0:08, 0:12, 0:16, 0:18 and 0:23, a counter of people still standing is on screen the whole time, and five tiles on top stay "?" until their bill has dropped. Success = an average view above 23 seconds on YouTube, or at least two comments with a dollar amount. Check on January 5, 2027.
- The Dec 30 test (made-up savers with a guess at 1:00) has no per-video YouTube numbers in Metricool yet; TikTok: 244 views. The Dec 31 test (FULL / PART / ZERO): TikTok 784 views, 67 likes, 1 comment, 6 shares after two days.

## Sources opened in this run (read January 2, 2027)
| What | Figure | Where |
|---|---|---|
| Largest emergency expense adults could handle right now using only savings (Table 26; question EF7A, 6,481 respondents) | under $100: 18%; $100 to $499: 12%; $500 to $999: 9%; $1,000 to $1,999: 11%; $2,000 to $4,999: 12%; $5,000 or more: 38% | https://www.federalreserve.gov/publications/2026-economic-well-being-of-us-households-in-2025-savings-investments.htm and the supplement https://www.federalreserve.gov/publications/files/2025-supplement-economic-well-being-us-households-202605.pdf |
| Cross-check, the older version of the question asked to the other half (EF7, 6,453 respondents) | 18 / 13 / 9 / 10 / 49% ($2,000 or more) | same supplement |
| The report's own words | "Seventy percent of adults said they could pay an expense of at least $500 using only their current savings"; half could cover $2,000 or more (footnote 39) | same page |
| At least one major unexpected expense in the prior 12 months | 59%; major vehicle repair or replacement 30%, house or appliance repair 22%, medical 21% | https://www.federalreserve.gov/publications/files/2025-report-economic-well-being-us-households-202605.pdf |
| When | October 17 to 28, 2025; published May 13, 2026 | same report |
| $400 expense | 63% would use cash or its equivalent; 12% could not pay by any means | same page |
| Three months of expenses set aside | 55% of adults; 37% at ages 18 to 29, 71% at 60 and over | same page |

## The math (`research/bill_math.py`)
- 100 - 18 = 82; - 12 = 70; - 9 = 61; - 11 = 50; - 12 = 38. 100 game pieces, one per percent of adults.
- $25 a week, no interest: $500 in 20 weeks, $1,000 in 40, $2,000 in 80 weeks (about a year and a half).

## Where the numbers need care
- It is a survey: people say what they could handle, nobody checks their account. Savings only: many of them could still pay with a credit card or help, which the video says at the start ("savings only").
- 55% say they have three months of expenses set aside, but only 50% say $2,000 "right now" from savings. The report suggests the words "right now" explain it. Left out of the video, named in the description.
- The Fed asks about "expenses", not "bills".
