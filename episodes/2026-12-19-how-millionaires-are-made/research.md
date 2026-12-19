# Research 2026-12-19 (Saturday Short)

Using vidIQ: 0 credits (`vidiq_balance` checked first: totalCredits 0, 0 of 150 renewable; resets 2026-12-22T16:53:32Z), so no
paid vidIQ lookups ran. Used instead: Metricool analytics for brand 8429668 (read-only, Nov 15 to Dec 19, 2026) and web trends.
- YouTube (views / average view / likes / comments / shares): "The 'Average' American Income Is a Lie (Where Do You Rank?)"
  1,043 / 38 s / 14 / 3 / 3; "I'll Catch Up Later Is a Lie" 174 / 23 s / 1 / 0 / 3; "What 29 Million Millionaire Households
  Have in Common (Not a Business)" (Dec 7) 97 / 27 s / 4 / 0 / 0; "$451,100 Average Retirement Savings Is Misleading" 91 / 35 s;
  "A 1% Fee Is Small Is a Lie" 87 / 72 s; "What Income Is Middle Class?" 85 / 28 s; HSA 66 / 20 s; car loan 51 / 15 s;
  "How Long to Become a Millionaire?" 44 / 18 s; net worth by age 38 / 18 s; 401(k) max 25 / 27 s.
- TikTok (views / likes / comments / shares): middle class 1,020 / 93 / 0 / 5; Roth catch-up 954 / 57 / 0 / 4; millionaire
  households (Dec 7) 858 / 90 / 0 / 4; Backdoor Roth 400 / 26 / 0 / 2; millionaire-faster 324 / 13 / 1 / 3; 1% fee 313 / 12;
  car loan 310 / 8 / 1 / 0; 401(k) 297 / 5; retirement savings 293 / 11 / 0 / 1; net worth 264 / 13 / 0 / 1; HSA 202 / 4.
- Web trends: UBS's "over 1,200 new millionaires per day" (Global Wealth Report 2026, June 30, 2026) was covered by Fortune,
  Entrepreneur, Financial Planning and others; "79% of American millionaires are self-made" pieces keep circulating
  (for example 24/7 Wall St., May 12, 2026), as do pieces built on Ramsey Solutions' "79% inherited nothing".
- What I chose because of it: the Dec 7 millionaire Short is the third most-viewed video on both platforms in this window and
  has the best TikTok like rate (90 likes on 858 views), so the audience wants this subject; myth and "where do you rank"
  frames lead on YouTube. So today: the news number on the first frame (1,200+ new millionaires a day), a two-option question
  in the title and on the cover (self-made or inherited?), and a comment prompt that takes one number (what percent of your
  pay do you invest?).

## Topic and angle
- Topic: first line under "## Shorts" in Michael's queue (`/mnt/project-files/topics/moneyscope.md`): "based on data how are
  most millionairs made in the USA".
- Not a repeat. `posted.md` has two millionaire rows: Nov 30 ("How long to become a millionaire, faster than you think", compound-growth math) and
  Dec 7 ("What 29 Million Millionaire Households Have in Common (Not a Business)", what millionaire households own). Today's
  video is about where the wealth came from: what millionaires say, what the Fed's survey shows about inheritances and gifts,
  how much of their wealth those transfers explain, where economists disagree, and the role of time.
- An earlier fact-check (Dec 6) found that the Fed's Survey of Consumer Finances is a snapshot of what households own and
  cannot by itself support "path to a million" claims. So this script only uses that survey for what it does measure (whether
  a household ever received an inheritance or a substantial gift) and uses other sources for the rest, each named on screen.
- Newest-release checks: UBS 2026 is the newest Global Wealth Report. Northwestern Mutual's 2026 Planning & Progress hub
  (https://news.northwesternmutual.com/planning-and-progress-study-2026) has no millionaire or self-made release as of today
  (its newest release, Dec 7, 2026, is about inheritance expectations among all adults), so the 2025 high-net-worth result is
  the latest. Fidelity's Q3 2026 release (Nov 23, 2026) is newer than Q2, but the "saving for 25 years" figure comes from the
  Q2 report; the Q3 count (755,000) is given in the source line on screen and in the description.

## Sources opened in this run, with the exact words
Opened with WebFetch on Dec 19, 2026 (the workspace proxy blocks `curl` to federalreserve.gov and to the Business Wire file
host; pages open through WebFetch).

1. UBS, "Global Wealth Report 2026", published June 30, 2026.
   https://www.ubs.com/content/dam/assets/wm/static/gwr/global-wealth-report-en-2026.pdf
   and the press release https://www.ubs.com/global/en/media/display-page-ndp/en-20260630-gwr-2026.html
   - Page 21: "the United States stands out by virtue of having created over 440,000 new millionaires in 2025"
   - Page 21: "an increase of 1.9% over 2024, or over 1,200 new millionaires per day."
   - Page 21: "over 40% of the world's USD millionaires live in the United States", "amounting to more than 23.6 million people
     out of the roughly 57.5 million millionaires in our sample."
   - Page 38: "Net worth or "wealth" is defined as the value of financial assets and real assets (principally housing) owned by
     private individuals, less their debts."
   - Page 34 (a global statement, not used in the video): "rising property valuations propel many people into millionaire
     status without any actual increase in their disposable income."
   - Press release: "The United States accounted for almost half of newly created millionaires in 2025, adding more than
     440,000 individuals".
   - Does show: the net change in the number of adults with a net worth of $1 million or more. Does not show: how any of them
     got there. A net gain is not the same people as "new" millionaires (some leave the group, some enter).
2. Northwestern Mutual, "2025 Planning & Progress Study", conducted by The Harris Poll; news release of November 4, 2025.
   https://news.northwesternmutual.com/2025-11-04-Only-half-of-American-millionaires-plan-to-leave-an-inheritance-and-just-one-third-consider-themselves-wealthy,-according-to-Northwestern-Mutual-Planning-Progress-Study
   and the results deck https://filecache.mediaroom.com/mr5mr_nwmutual/179153/2025%20PP%20Wave%209%20-%20HNW%2010-30-2025.pdf
   - "Nearly eight in 10 (79%) American millionaires say their net worth was "self-made," while just 12% inherited their
     wealth, and 5% came into it through a windfall event like winning the lottery."
   - Deck: Self-Made 79%, Inherited 12%, windfall 5%, Other 2%, Not sure 2%. Question: "Would you say your net worth is
     predominantly the result of being 'self-made' ... 'inherited' ... or something you 'came into' through a windfall event".
   - Base: 969 high-net-worth adults, "those with total household investable assets, excluding pensions, retirement plans and
     property, greater than $1,000,000". Online survey of 4,626 U.S. adults, January 2 to 19, 2025, weighted.
   - Does show: what wealthy people say about their own wealth. Does not show: where the money came from. The group is
     narrower than "millionaire by net worth" (investable assets only, no home, no retirement plans). The sponsor sells
     financial planning.
3. Federal Reserve Board, 2025 Survey of Consumer Finances (public data files released October 9, 2026).
   https://www.federalreserve.gov/econres/scfindex.htm
   - MoneyScope's analysis of December 6, 2026 (scripts and stored output in
     `episodes/2026-12-06-millionaire-billionaire-paths/research/`: `scf_inheritance.js`, `scf_results.json`).
   - Question X5801: "Have you (or your spouse/partner) ever received an inheritance, or been given substantial assets in a
     trust or in some other form?" Households with a net worth of $1,000,000 or more (29,064,321 households, 21.53% of all
     households): yes 48.55%, no 51.45%. All households: yes 26.16%. By implicate, the "no" share among millionaire
     households runs from 50.89% to 52.03%.
   - Could not be re-run today: the workspace proxy returns 403 for federalreserve.gov file downloads, so the microdata cannot
     be fetched from the cloud. The figure is the stored output of the Dec 6 run, which that day's independent fact-check
     reproduced from the raw data. It is checked here against a published study (source 4): 38.4% to 48.2% of the same wealth
     class reported a transfer in the 1989 to 2007 surveys, 47.3% in 2007. The narration says "about half"; the screen shows
     49% and 51% and names the analysis as MoneyScope's.
   - Does show: whether a household has ever received an inheritance, a trust or a substantial gift. Does not show: how large
     it was relative to the household's wealth (the amounts are as received, not adjusted for inflation or growth), or how the
     rest of the wealth was built. The same stored output has un-reproduced extras (median amount received, share that
     received $1 million or more); they are not used.
4. Edward N. Wolff (New York University) and Maury Gittleman (U.S. Bureau of Labor Statistics), "Inheritances and the
   Distribution of Wealth, Or Whatever Happened to the Great Inheritance Boom?", BLS Working Paper 445, January 2011
   (published in the Journal of Economic Inequality, 2014). https://www.bls.gov/osmr/research-papers/2011/pdf/ec110030.pdf
   - Table 8, present value of wealth transfers as a percent of net worth, wealth class "$1,000,000 or over" (1998 dollars):
     1989 23.6, 1992 26.4, 1995 21.4, 1998 16.5, 2001 8.9, 2004 17.8, 2007 16.1; "Unweighted Average 1989-2007" 18.7;
     change 1989-2007: -7.5. All households: 28.8, 26.0, 31.2, 19.1, 15.2, 23.5, 18.7; average 23.2.
   - Table 4, percent of households receiving wealth transfers, same class: 47.9, 46.1, 48.2, 44.9, 40.4, 38.4, 47.3;
     average 44.7. All households: 23.5, 20.7, 21.4, 20.4, 17.9, 20.3, 21.1; average 20.7.
   - Transfers are valued by "accumulating them at a real interest rate of 3.0 percent."
   - The survey asks whether respondents "have received any inheritances, gifts, or other types of wealth transfers such as
     trust funds." The recall method "is likely to have serious under-reporting problems".
   - Abstract: "wealth transfers as a proportion of current net worth fell sharply over this period from 29 to 19 percent."
   - Does show: for households worth $1 million or more, reported inheritances and gifts (grown at 3% a year after inflation)
     equal under a fifth of net worth on average. Does not show: anything after 2007; the result moves with the growth rate
     assumed; under-reporting pushes it down. In three of the seven surveys (1989, 1992, 1995) the share was above a fifth.
5. Laura Feiveson and John Sabelhaus, "How Does Intergenerational Wealth Transmission Affect Wealth Concentration?", FEDS
   Notes, Board of Governors of the Federal Reserve System, June 1, 2018 (DOI 10.17016/2380-7172.2209).
   https://www.federalreserve.gov/econres/notes/feds-notes/how-does-intergenerational-wealth-transmission-affect-wealth-concentration-20180601.htm
   - "we estimate that 26 percent of total wealth can be accounted for by intergenerational transfers." (3 percent real return)
   - "Using a real interest rate of 5 percent, the estimated share of wealth accounted for by intergenerational transfers
     jumps to 51 percent."
   - The choice of interest rate "clearly matters" and "is one of the main points of contention in the older literature."
   - "more than half of all intergenerational transfers go to the top 10 percent of the wealth distribution"; inheritances and
     gifts "averaged about $350 billion (2016 dollars) per year in the period 1995 to 2016" (not used in the video).
   - Not captured: "The inheritance measure in the SCF excludes transfers to surviving spouses"; the survey does not try to
     capture in-kind transfers such as tuition.
   - Does show: for all U.S. household wealth, the share traceable to reported inheritances and gifts under two growth
     assumptions. Does not show: a figure for millionaires only.
6. Fidelity Investments, retirement analysis for Q2 2026 (data as of June 30, 2026), as reported by Money on September 9, 2026.
   https://money.com/401k-millionaires-fidelity-retirement-savings/
   - "A record 769,000 savers had at least $1 million in their workplace retirement accounts at the end of June"
   - "The average 401(k) millionaire was 58 years old and had been saving for 25 years."
   - "The average individual savings rate among 401(k) millionaires was 17.3%." "When employer contributions were included,
     the average savings rate rose to 25.8%."
   - "A Fidelity spokesperson confirmed the figures in an email to Money on Thursday."
   - Also: CBS News, September 4, 2026 ("a record 769,000 in the second quarter", up 19% from the first quarter, about 3% of
     Fidelity's 25.8 million 401(k) accounts); Bloomberg, September 3-4, 2026 ("rose 19% to a record 769,000").
   - Fidelity's own Q2 and Q3 pages do not state the millionaire counts; they reach the public through these reports.
   - Does show: who holds a $1 million 401(k) at one large provider. Does not show: households, people with several accounts,
     or millionaires whose wealth is elsewhere. An account is not a household.
7. Fidelity Investments, Q3 2026 (data as of September 30, 2026), as reported by Money on November 23, 2026.
   https://money.com/retirement-savings-401k-millionaires-drop-market-volatility/
   - 755,000 accounts "held at least $1 million, a drop of about 2% from the previous quarter"
   - "The typical 401(k) millionaire is 58 years old and has an average savings rate of about 17%", "or 26% counting employer
     matching" (Fidelity spokesperson).
   - One outlet only for the 755,000 count; it is on screen as a source-line note and in the description, not in the narration.
8. Ramsey Solutions, "The National Study of Millionaires" (description only, with caveats).
   https://www.ramseysolutions.com/retirement/the-national-study-of-millionaires-research
   - "over 10,000 U.S. millionaires"; "The overwhelming majority (79%) of millionaires in the U.S. did not receive any
     inheritance at all"; "one in five millionaires (21%) received some inheritance"; "only 3% received an inheritance of
     $1 million or more"; they "worked, saved and invested for an average of 28 years before hitting the million-dollar mark".
   - "The nationally representative sample was fielded November 17, 2017, to January 31, 2018," "using a third-party research
     panel and our Ramsey Solutions research panel."
   - The study page gives no millionaire definition, weighting or margin of error, and the sponsor is a personal-finance company.
     Its 21% is far below the 38% to 49% in Fed survey data. Not used in the video; the description says why.
9. Banque de France blog post by Garbinti, "the share of inheritance in aggregate wealth", December 21, 2018 (description only).
   https://www.banque-france.fr/en/publications-and-statistics/publications/share-inheritance-aggregate-wealth
   - "Franco Modigliani estimate[d] the share of inherited wealth in the United States at 20-30%," while "Laurence J.
     Kotlikoff and Lawrence H. Summers argued that it was 80%."; such estimates are "by nature, fragile".

Also read, not used: Federal Reserve FEDS paper 2025-097 (Llanes, Thompson and Volz, "Do the Rich Really Save More?", draft
of September 24, 2025; among high lifetime earners aged 48 to 62 "inheritances do not appear to play a measurable role");
Bank of America's 2026 Study of Wealthy Americans (the page would not load its text).

## Where researchers disagree (said in the video and in the description)
- What millionaires say and what surveys record differ: 12% call their wealth inherited (Harris Poll), while about half of
  millionaire households report having received an inheritance or a large gift (Fed survey). Both can be true: receiving
  something is not the same as owing most of your wealth to it.
- How much of wealth comes from inheritances depends on an assumption. Fed researchers get 26% of all U.S. household wealth
  with past transfers grown at 3% a year after inflation and 51% at 5%. Older estimates run from 20-30% (Modigliani) to 80%
  (Kotlikoff and Summers).
- For millionaire households specifically, Wolff and Gittleman's figure (18.7% on average, 3% growth) is one study with one
  assumption, and its authors expect under-reporting.
- Ramsey Solutions' survey (21% received any inheritance) does not match the Fed-based figures (38% to 49%).

## Math (recomputed by `pipeline/verify.py` from `spec.json` checks)
- 440,000 / 365 = 1,205.5 a day, so "over twelve hundred a day" holds for UBS's "over 440,000".
- 79 + 12 + 5 + 2 + 2 = 100 (Harris Poll answers). Other plus not sure = 4.
- 48.55 rounds to 49 and 51.45 to 51; together 100.00. In tenths: 5 and 5 (the ten figures in the scene).
- (23.6 + 26.4 + 21.4 + 16.5 + 8.9 + 17.8 + 16.1) / 7 = 18.67, the paper's printed 18.7; under a fifth (20). Rest: 81.3.
- 25.8 - 17.3 = 8.5 (employer money, percent of pay). 25.8 rounds to 26.
- (769,000 - 755,000) / 769,000 = 1.8%, which matches "about 2%".

## What is not in the video, and why
- Nothing here says how any one person should invest, and no fund, stock or product is named.
- No claim that most millionaires "inherited it" or "did it alone": the sources do not support either.
- The Fed survey's dollar amounts of inheritances (stored on Dec 6, not reproduced by a second run) are left out.
- "New millionaires a day" is UBS's net change in the count. The script asks how most millionaires are made, not how those
  particular people were.

## After the independent fact-check (Dec 19, 2026)
The independent fact-check failed the upload copy only. `video.mp4` and `thumbnail.jpg` were not re-rendered and are the same
files as built. The fixes were made in `scenes.py`, which feeds `spec.json` and `copy.md`:
1. TikTok caption (and the internal `angle` note): "average 58 years old after 25 years of saving about 26% of pay" could be
   read as 25 years of saving 26% of pay. The two figures are separate in the source: the average 401(k) millionaire "had been
   saving for 25 years", and the average savings rate "rose to 25.8%" with employer contributions (Money, Sept. 9, 2026). Now:
   "average 58 years old and have been saving for 25 years; they put away about 26% of pay, employer money included (June 2026)."
2. YouTube description: "Ramsey publishes no millionaire definition or margin of error" became "Ramsey's study page gives no
   millionaire definition or margin of error". Only the study page was read (opened again on Dec 19: no definition, no margin
   of error and no weighting method on it), so that is all the copy claims.
3. YouTube description: after "Fidelity counts accounts in the workplace plans it runs", added "(about 3% hold $1 million; its
   25 years describes only them)". Source for the 3%: CBS News, September 4, 2026, "Sturdy stock market mints a record number
   of 401(k) millionaires" (https://cbsnews.com/news/401k-millionaires-record-fidelity-retirement-savings, opened on Dec 19):
   "About 3% of Fidelity's 25.8 million 401(k) accounts have balances of at least $1 million." In code: 769,000 / 25,800,000 =
   2.98% (a new line in the `spec.json` checks, plus a new fact with the CBS link). The average of 25 years of saving describes
   that 3%, not all of Fidelity's savers.
4. Length. With fixes 2 and 3 the description was 4,994 characters but 5,007 UTF-8 bytes, and YouTube's limit for a description
   is 5,000 bytes (YouTube Data API reference, `snippet.description`; each "•" takes 3 bytes and "÷" takes 2). So the month
   names in the Sources block are abbreviated (Nov. 4, 2025; Dec. 6, 2026; Sept. 9, 2026; Nov. 23, 2026; Dec. 21, 2018):
   4,974 characters, 4,987 bytes. No other wording changed, and the dates are the same dates.

Where two sets of figures come from:
- The Fidelity 401(k)-millionaire figures (769,000 and 755,000 accounts, average age 58, 25 years of saving, 17.3% and 25.8% of
  pay) come from press reports of Fidelity's data: Money, September 9 and November 23, 2026 (and CBS News, September 4, 2026,
  for the 3% share). They are not from a Fidelity document (see source 6 above: Fidelity's own quarterly pages do not state
  the millionaire counts). The description and the on-screen source lines say "via Money" and "reported by Money".
- The Federal Reserve 49% / 51% split is MoneyScope's own tabulation of the 2025 Survey of Consumer Finances public data
  (48.55% yes, 51.45% no), not a figure the Federal Reserve publishes. The independent fact-check's own bracket for the "yes"
  share is about 47% to 49%, which fits "about half" in the narration. The description and the on-screen source line name
  the analysis as MoneyScope's.

Checks after the fixes: `pipeline/verify.py` ok (237 numbers checked against 87 sourced or computed values); title 64
characters; TikTok caption 1,440 characters (limit 2,200); `copy.md` regenerated from `spec.json` by the same code as before.

## Re-check of the fixed copy (Dec 19, 2026)
A second independent check of the fixed copy asked for two more wording changes in the YouTube description; with them it
passes. `video.mp4` and `thumbnail.jpg` are still the files as built.
5. Fidelity bullet: "The average 401(k) millionaire was 58 and had been saving for 25 years, putting away 17.3% of pay, or
   25.8% with employer money" could be read as 25 years of saving at that rate (the same join as fix 1). Now: "The average
   401(k) millionaire was 58, had been saving for 25 years and was putting away 17.3% of pay, or 25.8% with employer money".
   Three separate figures, as in the source (Money, Sept. 9, 2026).
6. Scope note: "Fidelity counts accounts in the workplace plans it runs (about 3% hold $1 million; its 25 years describes only
   them)" became "Fidelity counts 401(k) accounts in the plans it runs (about 3% hold $1 million or more; its 25 years
   describes only them)". The 3% is a share of Fidelity's 401(k) accounts, and the threshold is at least $1 million (CBS News,
   Sept. 4, 2026: "About 3% of Fidelity's 25.8 million 401(k) accounts have balances of at least $1 million.").

Checks after the re-check fixes: in code, the new description equals the earlier one with exactly these two replacements
(title, tags, hashtags, TikTok caption and pinned comment are the same strings as before); description 4,983 characters and
4,996 UTF-8 bytes (limit 5,000 bytes); `pipeline/verify.py` ok (238 numbers checked against 87 sourced or computed values);
`copy.md` regenerated from `spec.json` by the same code.
