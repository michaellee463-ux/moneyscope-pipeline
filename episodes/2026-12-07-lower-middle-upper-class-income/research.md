# Research 2026-12-07 (Monday Short)

Using vidIQ: 0 of 150 renewable credits (`vidiq_balance`; resets 2026-12-22T16:53:32Z), so no paid vidIQ lookups ran.
Used instead: Metricool analytics for brand 8429668 (read-only, last 30 days) and web search.
- YouTube (views / average view / likes / comments / shares): "The 'Average' American Income Is a Lie (Where Do You Rank?)"
  (2026-11-21) 1,029 / 39 s / 14 / 3 / 3. Every other Short: 4 to 48 views, 15 to 27 s average view (car loan 48 / 16 s,
  HSA 45 / 15 s, millionaire 38 / 21 s, net worth by age 37 / 18 s, 401(k) 25 / 27 s, Black Friday 4 / 15 s).
- TikTok (views / likes / comments / shares): Roth IRA "I'll catch up later" (12-04) 888 / 53 / 0 / 3; millionaire (11-30)
  321 / 13 / 1 / 3; car loan 307 / 8 / 1 / 0; 401(k) 296 / 5 / 0 / 0; 1% fee (12-05) 273 / 9 / 0 / 0; net worth (12-01)
  260 / 13 / 0 / 1; HSA (12-03) 197 / 4 / 0 / 0; retirement savings (12-06) 195 / 4 / 0 / 0.
- Web search: "what income is middle class" has fresh 2026 explainers from several finance sites, and the Census Bureau's
  September 2026 income report is the newest data.
- What I chose because of it: the income-rank video is the channel's only breakout, and today's queue topic is the same
  kind of question. So the title carries the searchable phrase "What Income Is Middle Class?" plus "(Where Do You Rank?)",
  the dollar answer is on the first frame, and the comment prompt is one word (lower, middle or upper).

## Topic and angle
- Topic: first line under "## Shorts" in Michael's queue (`/mnt/project-files/topics/moneyscope.md`): "Where people fall in
  lower, middle and upper class based on US Census data | Include any additional class/income levels the Census data shows".
  Not a repeat (`posted.md` has no row for it). The Nov 21 income video compared the average with the median; this one draws
  the class lines.
- Angle: "What income is middle class?" The Census Bureau does not define classes, so the video names its yardstick: Pew
  Research Center's rule (middle income = two-thirds to double the median), applied by MoneyScope to the Census Bureau's new
  2025 median household income. Then: where adults fall by Pew's own count, how household size moves the lines, and the other
  levels the Census data does show (official poverty line, bottom and top tenth, income fifths, top 5%).
- Newest release check: "Income in the United States: 2025" (P60-289, September 15, 2026) is newer than the 2024 edition
  (published September 2025), so the 2025 figures are used.

## Sources opened in this run (primary), with the exact words
All were opened with WebFetch (server-side stored copies; `curl` to census.gov and pewresearch.org is blocked by the
workspace proxy). Each figure below was read twice in this run (once for the script, once again before the copy was final).

1. U.S. Census Bureau, "Income in the United States: 2025", Current Population Reports P60-289, by Melissa Kollar and
   Zach Scherer, released September 15, 2026.
   https://www.census.gov/library/publications/2026/demo/p60-289.html
   and the report PDF https://www2.census.gov/library/publications/2026/demo/p60-289.pdf
   - "In 2025, median household income was $87,460, an increase of 2.6 percent from the 2024 estimate of $85,210"
   - "Household income in 2025 was the highest on record dating back to 1967 (Table 2)."
   - Income is "money income, which is pretax and does not account for the value of in-kind transfers"
   - "income at the 90th percentile ($261,300) was 13 times higher than income at the 10th percentile ($20,010)."
   - "The ratio of the 90th percentile to 10th percentile was 13.06 in 2025"
   - "The ratio of the 50th to 10th percentiles increased 3.5 percent, from 4.22 in 2024 to 4.37 in 2025"
   - "households in the lowest quintile received 3.0 percent of aggregate household income"
   - "households in the highest quintile received 52.4 percent of aggregate household income"
   - "The top 5 percent of households received 23.5 percent of aggregate household income."
   - "the Gini index was 0.490 in 2025"
2. U.S. Census Bureau, Figure 3 of the same report, "Selected Income Inequality Measures Using Money Income: 1967 to 2025".
   https://www.census.gov/content/dam/Census/library/visualizations/2026/demo/p60-289/figure3.pdf
   - Shares of aggregate household income, 2025: highest quintile 52.4, fourth 22.5, third 13.9, second 8.2, lowest 3.0.
   - Ratios: 90th/10th 13.06, 50th/10th 4.37, 90th/50th 2.99.
   - Source line: "U.S. Census Bureau, Current Population Survey, 1968 to 2026 Annual Social and Economic Supplements".
   - The second, third and fourth shares (8.2, 13.9, 22.5) are chart labels; the report text states only the lowest (3.0) and
     highest (52.4) in sentences. The five add up to 100.0, and the lowest and highest match the text.
3. U.S. Census Bureau, "Poverty in the United States: 2025", P60-290, by Christina Bijou and Emily A. Shrider, released
   September 15, 2026. https://www.census.gov/library/publications/2026/demo/p60-290.html
   - "In 2025, the official poverty rate fell 0.5 percentage points to 10.2 percent."
   - "There were 34.5 million people in poverty in 2025 (Figure 2 and Tables 1 and 2)."
   - "The SPM rate in 2025 was 13.1 percent, not statistically different from 2024" (not used in the video).
4. Pew Research Center, "The United States at 250: How the Country Has Changed in the Past 50 Years", March 25, 2026.
   Report: https://www.pewresearch.org/social-trends/2026/03/25/the-united-states-at-250-how-the-country-has-changed-in-the-past-50-years/
   Chart "Income class, % of adults in each income tier": https://www.pewresearch.org/chart/st_26-03-02_america250_incomeclass_all/
   - 2024: lower income 30%, middle income 52%, upper income 18%. (1970: 26%, 59%, 14%.)
   - Source line: "Pew Research Center analysis of 1970, 1980, 1990 and 2000 decennial census, and 2010, 2019 and 2024
     American Community Survey (IPUMS)."
   Methodology: https://www.pewresearch.org/wp-content/uploads/sites/20/2026/03/ST_2026.3.24_America250_Methodology.pdf
   - "Income classes are set as a proportion of the national median: Middle-income households are those with incomes of
     two-thirds to double the median; lower-income households have less than two-thirds of the national median; upper-income
     households have more than double the national median."
   - "Household incomes are adjusted for household size."
   - "In 2024, the national middle-income range was about $63,500 to $190,500 annually for a household of three."
5. Pew Research Center, "The State of the American Middle Class", May 31, 2024.
   https://www.pewresearch.org/race-and-ethnicity/2024/05/31/the-state-of-the-american-middle-class/
   Report PDF: https://pewresearch.org/wp-content/uploads/sites/20/2024/05/RE_2024.05.31_American-Middle-Class_FINAL.pdf
   - Terminology (page 4): "Middle-income households are defined as those with an income that is two-thirds to double that of
     the U.S. median household income, after incomes have been adjusted for household size." "Lower-income households have
     incomes less than two-thirds of the median" and "upper-income households have incomes that are more than double the median."
   - Methodology, "Adjusting income for household size" (page 24): "Adjusted household income = Household income /
     (Household size)^N", "Following other researchers, this study uses N=0.5.", "In practical terms, this means that
     household income is divided by the square root of household size", "Three-person household income = Adjusted household
     income * [(3)^0.5]".
   - For context only (not in the video): in that report the three-person middle-income range was "about $61,000 to
     $183,000 annually" in 2023 dollars (Current Population Survey), with 30% / 51% / 19% of Americans in the three tiers in 2023.
6. Added after the independent fact-check (it found this report; the build's research had missed it). Opened again by the
   posting step on Dec 7, 2026, before the copy was changed. Pew Research Center, "Americans' Views of Economic Inequality,
   Its Causes and Who Should Fix It", October 14, 2026. Used in the description and the TikTok caption only, not in the video.
   Methodology: https://www.pewresearch.org/social-trends/2026/10/14/economic-attitudes-methodology/
   - "'Middle-income' households are defined as those with an annual household income that is two-thirds to double the
     national median, after incomes have been adjusted for household size."
   - "In the 2025 ASEC, a middle income household with three people has an income between $66,700 and $200,000 (in 2024 dollars)."
   - "The data for the analysis of national median household incomes is derived from the Annual Social and Economic
     Supplements (ASEC) of the Current Population Survey (CPS), which are conducted in March of every year." The same page says
     the ASEC is the source of the annual income and poverty estimates reported by the Census Bureau.
   Report chapter "Trends in Income and Wealth Inequality" (text version):
   https://www.pewresearch.org/social-trends/2026/10/14/trends-in-income-and-wealth-inequality-2026/markdown
   - "In 2024, a family of three would be 'middle income' with an income between $66,700 and $200,000."
   - This report gives no new 30 / 52 / 18 split, so Pew's March 2026 count is still its newest tier shares (fact-check finding).
   - So Pew has two three-person ranges for 2024: about $63,500 to $190,500 (March 2026, American Community Survey) and
     $66,700 to $200,000 (October 2026, Current Population Survey). The video's household-size scene quotes the March one and
     says so on screen; the description now gives both.

## What is whose
- Census Bureau (official): the median, the 10th and 90th percentiles, the income shares of each fifth and of the top 5%, the
  official poverty rate and count. The Census Bureau publishes no "lower / middle / upper class" definition.
- Pew Research Center: the two-thirds-to-double rule, the 30 / 52 / 18 split of adults (2024), the three-person range
  $63,500 to $190,500 (2024, March 2026 analysis of the American Community Survey), the newer three-person range $66,700 to
  $200,000 (2024 income, October 2026 analysis of the Current Population Survey; description only), the square-root size adjustment.
- MoneyScope's math (labelled as such on screen and in the description):
  - $58,307 and $174,920: Pew's rule applied to the Census Bureau's 2025 median for all households, not adjusted for household
    size or local cost of living. Pew's own ranges are higher because they are size-adjusted and scaled to a household of three,
    not because of the survey or the year (corrected after the fact-check, see `check_report.md` Fix 2: an earlier year would
    make a range lower, and in the same survey and year two-thirds of the Census Bureau's published 2024 median of $83,730 is
    $55,820, while Pew's three-person line is $66,700).
    They are for 2024, so they are not directly comparable with the all-sizes 2025 range.
  - The one-, two-, four- and five-person lines: Pew's three-person range (March 2026) scaled with Pew's square-root method.
    The $38,500 and $77,000 in the description are the same math on Pew's October 2026 range.

## Math (all in code)
Every number in the narration, on screen, on the cover and in the upload copy is either a quoted source value (`facts` in
`spec.json`) or the result of an expression in `checks`, which `pipeline/verify.py` re-computes on every build.
The output of the checks is in the block below (written by code, see "Checks output").

## Checks output
Written by code from `spec.json` (each expression evaluated in Python; `verify.py` runs the same expressions on every build).

```
round(87460 * 2 / 3) = 58307   [ok]   two-thirds of the 2025 median household income
87460 * 2 = 174920   [ok]   double the 2025 median household income
round(87460 * 2 / 3, -3) = 58000.0   [ok]   about fifty-eight thousand
round(87460 * 2, -3) = 175000   [ok]   about one hundred seventy-five thousand
round(87460 * 2 / 3 / 1000) = 58   [ok]   $58K in the title
round(87460 * 2 / 1000) = 175   [ok]   $175K in the title
round(100 * (87460 - 85210) / 85210, 1) = 2.6   [ok]   rise in the median from 2024 to 2025, % (matches the Census Bureau's 2.6%)
30 + 52 + 18 = 100   [ok]   Pew's three income tiers add up to all adults
round(52 / 10) = 5   [ok]   about half (5 in 10) of adults are middle income
round(30 / 10) = 3   [ok]   3 in 10 adults are lower income
round(18 / 10) = 2   [ok]   about 2 in 10 adults are upper income
round(63500 * (1 / 3) ** 0.5) = 36662   [ok]   middle income starts here for one person (Pew's 3-person $63,500 scaled by the square root of size)
round(63500 * (1 / 3) ** 0.5, -3) = 37000.0   [ok]   same, rounded: about $37,000
round(190500 * (1 / 3) ** 0.5, -3) = 110000.0   [ok]   upper income starts here for one person, rounded
round(63500 * (2 / 3) ** 0.5, -3) = 52000.0   [ok]   middle income starts here for two people, rounded
round(190500 * (2 / 3) ** 0.5, -3) = 156000.0   [ok]   upper income starts here for two people, rounded
round(63500 * (4 / 3) ** 0.5) = 73323   [ok]   middle income starts here for four people
round(63500 * (4 / 3) ** 0.5, -3) = 73000.0   [ok]   same, rounded: about $73,000
round(190500 * (4 / 3) ** 0.5, -3) = 220000.0   [ok]   upper income starts here for four people, rounded
round(63500 * (5 / 3) ** 0.5, -3) = 82000.0   [ok]   middle income starts here for five people, rounded
round(190500 * (5 / 3) ** 0.5, -3) = 246000.0   [ok]   upper income starts here for five people, rounded
round(66700 * (1 / 3) ** 0.5) = 38509   [ok]   middle income would start here for one person on Pew's October 2026 range (3-person $66,700 scaled by the square root of size)
round(66700 * (1 / 3) ** 0.5, -2) = 38500.0   [ok]   same, rounded to the nearest hundred: near $38,500 (description only)
round(66700 * (4 / 3) ** 0.5) = 77019   [ok]   middle income would start here for four people on Pew's October 2026 range
round(66700 * (4 / 3) ** 0.5, -2) = 77000.0   [ok]   same, rounded to the nearest hundred: near $77,000 (description only)
round(100 * (66700 - 63500) / 63500) = 5   [ok]   Pew's October 2026 lower line is about 5% above its March 2026 line (TikTok caption)
round(100 * (200000 - 190500) / 190500) = 5   [ok]   and the upper line is about 5% higher too
round(261300, -3) = 261000   [ok]   over two hundred sixty-one thousand (90th percentile $261,300)
round(261300 / 20010, 2) = 13.06   [ok]   90th/10th percentile ratio (matches the Census Bureau's 13.06)
round(261300 / 20010) = 13   [ok]   about 13 times
round(10.2 / 10) = 1   [ok]   about 1 in 10 people below the official poverty line
round(52.4) = 52   [ok]   top fifth's share of income, rounded
round(3.0) = 3   [ok]   bottom fifth's share of income, rounded
round(3.0 + 8.2 + 13.9 + 22.5 + 52.4, 1) = 100.0   [ok]   the five shares add up
round(3.0 + 8.2 + 13.9 + 22.5, 1) = 47.6   [ok]   the other four fifths together, less than the top fifth's 52.4
```

Size lines, all from Pew's three-person range ($63,500 to $190,500, 2024 data) times the square root of (size / 3):

```
1 person(s): middle income from 36,662 to 109,985  (rounded to the nearest thousand: 37,000 to 110,000)
2 person(s): middle income from 51,848 to 155,543  (rounded to the nearest thousand: 52,000 to 156,000)
3 person(s): middle income from 63,500 to 190,500  (Pew's published range, used as is)
4 person(s): middle income from 73,323 to 219,970  (rounded to the nearest thousand: 73,000 to 220,000)
5 person(s): middle income from 81,978 to 245,934  (rounded to the nearest thousand: 82,000 to 246,000)
```

Only the one-person and four-person lower lines are in the video; the two- and five-person lines and the upper lines are in the description.

The same math on Pew's October 2026 three-person range ($66,700 to $200,000, 2024 income), added after the fact-check and used
in the description and the TikTok caption only (written by code from the `checks` above):

```
1 person(s): middle income would start at 38,509  (rounded to the nearest hundred: 38,500)
4 person(s): middle income would start at 77,019  (rounded to the nearest hundred: 77,000)
October line vs March line: 66,700 / 63,500 = +5.0%; 200,000 / 190,500 = +5.0%  (the TikTok caption's "about 5% higher")
```

## Could not be opened, so it was cut
- The Census Bureau's dollar cutoffs for each fifth and the lower limit of the top 5% (Historical Income Table H-1, and Tables
  5 and 6 of P60-289), the poverty thresholds in dollars (P60-290 Table 10) and the number of households (Table 2) exist only
  as .xlsx downloads. WebFetch returns "[binary data]" for them, `curl` to census.gov is blocked by the workspace proxy, and
  the Census API asks for a key. None of these numbers is in the video. The description says the cutoffs exist and are not shown.
- No secondary site was used for any number.

## Honesty notes for the fact-check
- "Middle class" in the hook is the everyday phrase; the yardstick is named two sentences later ("Pew Research Center's") and
  the on-screen line says "by one widely used yardstick" from the first frame. Pew calls its tiers "income tiers"; its 2024
  report says (Terminology, page 4): "The terms middle class and middle income are used interchangeably in this report."
  Pew does not use the words "lower class" or "upper class"; the video says "lower income" and "upper" for those tiers.
- Pew's 2024 report also says: "When using American Community Survey (ACS) data, incomes are also adjusted for cost of
  living in the areas in which households are located." The 2026 methodology does not say whether that was done for the
  2024 tiers, so the copy claims nothing about cost-of-living adjustment in Pew's figures.
- Pew's 30 / 52 / 18 split is of adults, in size-adjusted 2024 income; the $58,307 to $174,920 lines are 2025 dollars for all
  household sizes together. The video does not claim that 52% of households fall between $58,307 and $174,920.
- "The top tenth of households makes over $261,000": the 90th percentile is $261,300. "About one in ten Americans falls below
  the official poverty line": 10.2% of people. "The top fifth collects 52 percent of all income": 52.4% of aggregate household
  money income.
- The opening podium (three houses on steps) is an illustration and is not to scale; the rule bars, the ring, the towers and the
  fifths chart are drawn from `scenes[].rows`.
