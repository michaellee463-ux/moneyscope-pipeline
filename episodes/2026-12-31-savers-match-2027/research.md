# Research 2026-12-31 (Thursday Short, Claude's pick: Michael's queue was empty)

## Three candidates, and the choice
1. **The federal Saver's Match: who gets the new $1,000 a year? (chosen).** It starts the night this Short is posted (January 1, 2027), it is about money for normal earners (single up to $35,499, married up to $70,999), most people have not heard of it, and it lets every viewer place themselves in one word. "Where do you rank" is this channel's best format on TikTok. The search phrase has 24,154 U.S. searches a month and almost no competition.
2. "What $1,000 in stocks, bonds, savings or cash on January 1, 2026 is worth now." Good on New Year's Eve, but the year's final prices are only known after 4 PM today, so it would go out with unfinished numbers.
3. "The 52-week savings challenge ($1,378 a year), done every year and invested." Seasonal and simple, but a very common topic, and the growth part is a repeat of earlier compound-growth videos.

Using vidIQ: vidIQ had 90 credits before this video's one keyword lookup and 85 after it. "Saver's match" 24,154 U.S. searches a month (competition 19 of 100, overall 71), "saver's match 2027" 15,772 (competition 15), "savers match 2027" 4,722, "401k match" 40,628 (up 70.5%), "tax changes 2027" 83,082, "retirement planning" 660,990, "roth ira" 387,594, "401k" 594,963.

## What the channel's own numbers say, and today's one test
- TikTok's best videos are the "where do you rank / how do you compare" ones (863 to 1,035 views each, against about 270 for the others). Comments are almost always 0.
- YouTube Shorts hold people for about 10 seconds on average.
- **Today's test: place yourself in one word (FULL / PART / ZERO).** To-scale income gauges from second 21, a table at the end, and a comment that costs one word. Success = at least 2 comments with one of the three words, or a TikTok result above 860 views. Check on January 3, 2027.

## Sources opened in this run (all read on December 31, 2026)
1. **IRS, "Saver's Match"**, https://www.irs.gov/credits-deductions/savers-match
   - 50% of up to $2,000 of contributions a year, so at most $1,000 per person per year. No minimum contribution.
   - 2027 modified AGI: single and married filing separately: full up to $20,500, partial to $35,499, none from $35,500. Head of household: full up to $30,750, none from $53,250. Married filing jointly and surviving spouse: full up to $41,000, none from $71,000. Each spouse can get it on their own savings.
   - Out: under 18 at the end of the year, students (full-time, section 152(f)(2)), dependents, nonresident aliens.
   - Possible with little or no tax owed. Claimed with the 2027 return (filed in 2028) on Form 8880-A. Paid into a retirement plan or IRA. Replaces the Saver's Credit. Limits rise with inflation after 2027.
2. **IRS Notice 2026-48** (Internal Revenue Bulletin 2026-35), https://www.irs.gov/irb/2026-35_IRB
   - The phase-out formula, rounded down to whole percentage points; two worked examples ($30,000 single, $1,500 saved: 19%, $285; $63,000 married filing jointly: 14%, $140 and $280). `research/match_math.py` reproduces both exactly.
   - A match under $100 can be taken as a refundable credit. The match cannot be paid directly into a Roth IRA. Plans must agree (be amended) to accept it and may refuse; only the account that receives the match has to accept it, not the account the savings went into (Q&A B-2 and D-1). Withdrawals can reduce it.
3. **IRS news release IR-2026-148** (December 3, 2026), https://www.irs.gov/newsroom/irs-reminder-savers-match-begins-in-2027 and **Tax Tip 2026-90** (December 17, 2026), https://www.irs.gov/newsroom/planning-to-save-for-retirement-in-2027-what-to-know-about-the-savers-match : contributions to a traditional or Roth IRA, 401(k), 403(b) or governmental 457(b) count; 2026 contributions do not.
4. **Economic Innovation Group**, Benjamin Glasner, April 30, 2026, https://agglomerations.eig.org/p/fixing-the-us-retirement-system-a : "we estimate that 15.1 million workers would qualify for the full 50 percent match", "But only 3.5 million of these workers currently have a qualifying retirement account" (401(k), 403(b), Thrift Savings Plan, traditional IRA, Keogh). Census survey SIPP 2024 (it covers January to December 2023), workers 18 and older, without dependents and full-time students; those incomes are tested against the 2027 limits without inflation adjustment. Footnote 7 gives reasons both ways: likely high (incomes not adjusted to 2027) and lower bounds (deductions that lower AGI were left out).

## The math (`research/match_math.py`, output `research/results.json`)
| | 5% a year | 7% a year | 9% a year |
|---|---|---|---|
| One $1,000 match at 25, value at 65 | $7,040 | $14,974 | $31,409 |
| Ten matches at 25 to 34, value at 65 | $57,079 | $112,537 | $219,717 |

- 7% by age: one match $1,000 (25), $1,967 (35), $3,870 (45), $7,612 (55), $14,974 (65). Ten matches $14,784 (35), $29,082 (45), $57,208 (55), $112,537 (65).
- $112,537 forty years from now is $34,499 in today's money with 3% inflation (said in the description).
- Drawings to scale: gauges 0 to $80,000 with the real limits; 1 coin = $100 in the match scene (20 and 10 coins); 1 coin = $1,000 in the growth scene (heights exact, the last coin is a part of a coin); 151 figures = 15.1 million workers, 35 lit = 3.5 million.

## Where sources disagree, and what was left out
- How many people could qualify: the Employee Benefit Research Institute (March 4, 2024) says 21.9 million for any size of match; EIG's 15.1 million is only for the full match. Different questions, so only one is used and it is named.
- The match is a rule for a tax year, so "starts January 1" means savings made from that day; the money itself arrives only after the 2027 return is filed in 2028. The video says so (step 2).
- 7% is an example. Every growth number is labelled "example, not guaranteed", with 5% and 9% next to it.
- Not used: any claim about which plan or IRA company will accept the match (no official list exists yet).
