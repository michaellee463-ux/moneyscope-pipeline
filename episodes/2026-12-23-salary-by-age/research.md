# Research 2026-12-23 (Wednesday long-form)

Using vidIQ: vidIQ had 140 credits and 20 were used (keyword research, outliers, two title scores). Keyword research: 'average salary by age', 'median salary by age' and 'income by age' each show under 750 U.S. searches a month, while 'net worth by age' shows about 71,800, so search demand is small and the video has to earn its clicks from browse. Outliers: the salary-by-age 'how do you compare' format is breaking out in the UK right now (one video at 537K views in three weeks, small channels at 21x to 43x their usual views) with almost no U.S. version. Title scores: 95 for the chosen title, 89 for an 'Average' variant. Metricool (brand 8429668, read-only): the channel's best YouTube video is the income-rank Short (1,044 views) and its best TikTok is the middle-class Short (1,028 views). Chosen because of that: the 'Salary by Age ... How Do You Compare?' title in a U.S. frame, 'where do you stand' on the cover, and every age group on frame 1.

Detail behind that line:
- vidIQ balance was checked first (140 credits). Four paid lookups, 20 credits: keyword research (5), outliers (5), title score x 2 (10). About 120 credits are left.
- Keyword research (U.S.): "average salary by age", "median salary by age" and "income by age" are each under 750 searches a month, competition 45 to 63. "Net worth by age" is about 71,800 a month (up 121%). The channel already has a net-worth-by-age Short, so that stays a different video.
- Outliers: UK "salary by age: how do you compare" videos are the breakout pattern (one at 537K views in three weeks; small channels at 21 to 43 times their usual views). No U.S. video in the result set used BLS's every-age table.
- Title scores: "Salary by Age in America: How Do You Compare? (2026 Data, Every Age)" 95; "'Average' Salary by Age 2026: Where Do You Stand? (Every Age Group)" 89. The first one is used.
- Metricool (read-only analytics, brand 8429668): best YouTube video is still the income-rank Short (1,044 views, 38 s average view); best TikTok is the middle-class Short (1,028 views). Long-forms so far: Dec 2 (8 YouTube views, 104 s average view) and Dec 10 (16 YouTube views, 23 s; 402 TikTok views).
- Open tests read today: the Dec 19 test (success = more than 0 comments and an average view above 27 s on YouTube) was not met: 158 views, 10 s, 0 comments. The Dec 21 test (success = more than 0 comments and an average view above 38 s) is not met at two days: 183 views, 10 s, 0 comments.

## Topic and angle
- Topic: the first line under "## Long-form" in Michael's queue (`/mnt/project-files/topics/moneyscope.md`): "Where do you stand with the average/median salary of someone of YOUR age. Do every age group." The queue file was not changed by this step.
- Not a repeat: `posted.md` has net worth by age (Dec 1), the lower/middle/upper-class income Short (Dec 7) and other income videos for all ages together, but no pay-by-age video.
- Angle: find your age group. The median full-time pay for every age group on the first frame; what the numbers are (source, weekly pay x 52, full-time only, median and not average); each age group in turn with its weekly and yearly figure; the shape of the chart and the caution that it is a snapshot; education as a bigger divider than age; men and women by age; then the whole workforce ranked (bottom 10%, bottom quarter, middle, top quarter, top 10%); pay against prices over the past year; a recap and one question (above or below the median for your age?).
- "Average" in the topic line: the Bureau of Labor Statistics publishes medians by age in this release, not averages, and a median is the right yardstick for "where do you stand". The video says so and shows why with Social Security's wage data (average about $69,900, median about $46,800 in 2025). No average-by-age figure is used.

## What each number is (year, median or mean, weekly or yearly, who is counted)

| Numbers in the video | Period | Median or mean | Weekly or yearly | Who is counted |
|---|---|---|---|---|
| Pay by age group; men and women by age; education; the 10% / 25% / 50% / 75% / 90% lines | July to September 2026 (third quarter), not seasonally adjusted | Median (deciles and quartiles for the lines) | Usual weekly earnings as published; the yearly figures are weekly x 52, our math, rounded to $100 (age groups) or $1,000 (the lines) | Full-time wage and salary workers (usually 35 or more hours a week at the main job). Not counted: part-time workers and all self-employed people |
| "Grew 1.5% while consumer prices rose 3.5%" | Third quarter 2025 to third quarter 2026 | Median weekly earnings; CPI-U | Weekly | The same workers; the sentence is BLS's own |
| Average about $69,900, median about $46,800 | Calendar 2025 | Both (that is the point of the scene) | Yearly net compensation | Everyone with wages reported to Social Security in the year, part-time and part-year workers included |
| $66,620 (description only, as a cross-check) | Calendar 2025 | Median | Yearly earnings | Full-time, year-round workers (Census Bureau) |

## Sources opened in this run, with what was read
Opened with WebFetch on Dec 23, 2026. The workspace proxy refuses `curl` to bls.gov, download.bls.gov, api.bls.gov, fred.stlouisfed.org and the census.gov hosts (403), so no data file could be downloaded; every figure below was read on the page and typed, then read a second time (Tables 3 and 5 two to three times).

1. U.S. Bureau of Labor Statistics, "Usual Weekly Earnings of Wage and Salary Workers, Third Quarter 2026", news release USDL-26-1604, October 21, 2026 (text, Tables 3 and 5, technical note).
   https://www.bls.gov/news.release/archives/wkyeng_10212026.htm
   - Text: median weekly earnings of "the nation's 122.2 million full-time wage and salary workers" were $1,232 in the third quarter of 2026 (not seasonally adjusted), "1.5 percent higher than a year earlier, compared with a gain of 3.5 percent in the Consumer Price Index for All Urban Consumers (CPI-U)" over the same period. Women $1,127, or 83.4 percent of the $1,352 median for men. By education, full-time workers age 25 and over: $819 without a high school diploma, $993 for high school graduates (no college), $1,752 for those with at least a bachelor's degree.
   - Table 3, median usual weekly earnings by age, both sexes (number of workers in thousands): 16 to 19 $682 (1,842); 20 to 24 $802 (9,454); 25 to 34 $1,173 (30,075); 35 to 44 $1,414 (29,874); 45 to 54 $1,407 (25,113); 55 to 64 $1,376 (20,013); 65 and over $1,165 (5,818); all, 16 and over $1,232 (122,190). The seven age groups add to 122,189 thousand against a printed total of 122,190 (rounding).
   - Table 3, men: $704, $843, $1,228, $1,536, $1,563, $1,545, $1,278 (all men $1,352). Women: $621, $740, $1,103, $1,263, $1,230, $1,177, $1,042 (all women $1,127).
   - Table 5, all full-time workers 16 and over: first decile $634, first quartile $849, median $1,232, third quartile $1,908, ninth decile $2,919.
   - Technical note: usual weekly earnings are "before taxes and other deductions" and include "any overtime pay, commissions, or tips usually received" (at the main job for people with more than one job); full-time workers are those who usually work 35 hours or more per week; wage and salary workers exclude all self-employed people, whether or not their businesses are incorporated.
   - Latest: this is the newest release. The fourth-quarter 2026 release is due in January 2027.
   - Cross-check: the St. Louis Fed's FRED copies of two of these BLS series show the same third-quarter 2026 values (ages 35 to 44: $1,414; ninth decile: $2,919).
2. U.S. Bureau of Labor Statistics, the same release one year earlier: "Usual Weekly Earnings of Wage and Salary Workers, Third Quarter 2025", USDL-25-1529, December 4, 2025.
   https://www.bls.gov/news.release/archives/wkyeng_12042025.htm
   - Median weekly earnings, third quarter 2025: $1,214. In code: 1,232 / 1,214 = +1.5%, the figure BLS prints.
3. Social Security Administration, Office of the Chief Actuary, "Measures of central tendency for wage data".
   https://www.ssa.gov/oact/cola/central.html
   - 2025 row: average net compensation $69,861.77, median net compensation $46,797.90. In the page's words the median wage (or net compensation) is the wage "in the middle", and a footnote says "Median net compensation is estimated."
   - Who is in it: these are Social Security's wage statistics for everyone with wages reported for the year. There is no hours or weeks filter, so part-time and part-year workers are included; that is why this median is far below the full-time figures from BLS, and why it is used only to show average against median.
4. U.S. Census Bureau, "Income in the United States: 2025", report P60-289, September 15, 2026.
   https://www.census.gov/library/publications/2026/demo/p60-289.html
   - Median earnings in 2025: $66,620 for full-time, year-round workers and $52,770 for all workers. Used only as a cross-check in the description: BLS's $1,232 a week x 52 is $64,064, which is 4.0% under the Census figure. The two are different measures (usual weekly pay in one quarter of 2026 x 52, against yearly earnings of people who worked full-time all of 2025), so they are not expected to match.

## Math (all in code)
- `research/numbers.py` (output in `research/numbers_output.txt` and `research/numbers.json`) and the 39 `checks` in `spec.json`, which `pipeline/verify.py` runs before every build.
- Yearly figures: weekly x 52. Ages: 35,464 / 41,704 / 60,996 / 73,528 / 73,164 / 71,552 / 60,580, shown to the nearest $100 as "about $35,500 / $41,700 / $61,000 / $73,500 / $73,200 / $71,600 / $60,600". The lines: 32,968 / 44,148 / 64,064 / 99,216 / 151,788, shown to the nearest $1,000 as "about $33,000 / $44,000 / $64,000 / $99,000 / $152,000". Men 45 to 54: 81,276 (about $81,300). Women 35 to 44: 65,676 (about $65,700).
- Steps between neighbouring age groups: +17.6%, +46.3% (20 to 24 → 25 to 34, the biggest in dollars and in percent), +20.5%, -0.5% ($7 a week), -2.2%, -15.3%.
- Women's median as a percent of men's, by age: 88.2, 87.8, 89.8, 82.2, 78.7, 76.2, 81.5 (shown as 88, 88, 90, 82, 79, 76, 82).
- Education gap $1,752 - $993 = $759 a week; widest gap between two age groups over 25 is $1,414 - $1,165 = $249; 759 / 249 = 3.05 ("about 3 times").
- Workers: 122,190 thousand ("122 million"); 1,842 thousand aged 16 to 19 ("fewer than 2 million"); 5,818 thousand aged 65 and over ("nearly 6 million").
- The median-vs-average animation uses 5 made-up paychecks ($30,000 to $70,000; then the top one becomes $170,000): the average moves from $50,000 to $70,000, the median stays $50,000, and 4 of the 5 are then below the average. It is labelled "illustration: 5 made-up paychecks" on screen and in the description; it is not data.

## What the data does and does not show
- It is a snapshot of different people in the same three months, not anyone's career path. The video says so (2:35) and does not say pay "falls" after 45: it says the people who are 45 to 54 today earn about the same as the group ten years younger.
- The men/women figures are raw medians, not adjusted for occupation, hours or experience. The video and the source line say so.
- Yearly = weekly x 52 assumes 52 paid weeks at the usual weekly pay. It is labelled as MoneyScope math on every scene that shows it.
- Full-time wage and salary workers only. A part-time worker or a self-employed person is not in any of these numbers, and the video says so before the first age group.
- The 65 and over group is the 5.8 million people still working full-time, not all people of that age.
- "Lost ground to prices" is about the median over one year (1.5% against 3.5%), as BLS states it; it says nothing about any one person's pay.

## Left out, and why
- Average (mean) pay by age: not in the BLS release. The Census CPS ASEC detailed tables (PINC series) have means and medians by age, but they are .xlsx files only (WebFetch returns "[binary data]") and the figure PDF lost the pairing of labels and values, so no Census by-age figure is used.
- Race and ethnicity, occupation and state breakdowns: each needs its own caveats and would have doubled the length.
- Part-time workers, household income, net worth by age: different populations or different measures (net worth by age is a separate video on the channel).
- Any "you should earn X by age Y" rule, and any advice on asking for a raise: not what the data measures. The one general line at the end ("a bigger paycheck only builds wealth when part of it gets saved and invested") is education, not a recommendation of any product.

## After the independent fact-check (Dec 23, 2026)
The independent fact-check (an agent that had not seen the build) returned PASS with no required fixes. `video.mp4` and `thumbnail.jpg` were not re-rendered and are the same files as built.
- Applied, optional: the title. "Salary by Age in America: How Do You Compare? (2026 Data, Every Age)" is now "Salary by Age in America: How Do You Compare? (2026, Every Age Group)" (69 characters; limit 70 here). Changed in `scenes.py`, which feeds `spec.json` and `copy.md`; `python3 make_spec.py` and `python3 docs.py copy` were run again and the only lines that differ are the title lines; `pipeline/verify.py` is still ok (578 numbers). Nothing else in the upload copy changed. The vidIQ title score of 95 above was for the earlier wording; the new wording was not scored.
- Not applied, polish for the next build (the first two would need a re-render): the in-between values the count-up numbers pass through, the offsets at the tops of the 3D columns, and "over 25" where the source's wording is "25 and older".
