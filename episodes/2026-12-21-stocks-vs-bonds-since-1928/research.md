# Research 2026-12-21 (Monday Short)

Using vidIQ: 0 credits (`vidiq_balance` checked first: totalCredits 0, 0 of 150 renewable; resets 2026-12-22T16:53:32Z), so no
paid vidIQ lookups ran. Used instead: Metricool analytics for brand 8429668 (read-only, Nov 15 to Dec 21, 2026) and web research.
- YouTube (views / average view): "The 'Average' American Income Is a Lie (Where Do You Rank?)" 1,043 / 38 s; "I'll Catch Up
  Later Is a Lie" 174 / 23 s; millionaire households (Dec 7) 97 / 27 s; middle class 91 / 27 s; average retirement savings
  91 / 35 s; "A 1% Fee Is Small Is a Lie" 87 / 72 s (the best average view time on the channel by far); HSA 67 / 21 s; car
  loan 51 / 15 s; "How Long to Become a Millionaire?" 44 / 18 s; net worth by age 38 / 18 s; 401(k) 25 / 27 s; long-forms:
  backdoor Roth 16 / 23 s, Social Security 8 / 104 s. The Dec 19 Short is not in YouTube analytics yet.
- TikTok (views / likes): middle class 1,021 / 93; Roth catch-up 954 / 57; millionaire households 858 / 90; backdoor Roth
  400 / 26; the Dec 19 Short (how millionaires are made) 236 / 9 after two days; the others 202 to 324.
- Web research: two long-run return studies are new this year, and both end in 2025: the CFA Institute Research Foundation's
  *Exponential Wealth* (Roger G. Ibbotson, primary editor; published September 21, 2026), which carries the Ibbotson
  "stocks, bonds, bills and inflation" record to a full 100 years (1926 to 2025), and the UBS Global Investment Returns
  Yearbook 2026 (Dimson, Marsh and Staunton; March 2026).
- What I chose because of it: the one Short that holds viewers (72 s average on the 1% fee video) is a side-by-side investing
  comparison with one big example number, and the most-viewed Shorts open on a single surprising number. So today: both
  totals on the first frame and in the title ($1.16 million or $7,753), a why-question as the cliffhanger (why does anyone
  still own bonds?), real charts drawn year by year, and a one-word comment prompt (stocks, bonds or both).

## Topic and angle
- Topic: first line under "## Shorts" in Michael's queue (`/mnt/project-files/topics/moneyscope.md`): "Choosing stocks or
  bonds? Show their growth sided by side over the last 100 years". No notes.
- Not a repeat: `posted.md` has no stocks-or-bonds video.
- Angle: $100 in U.S. stocks at the start of 1928 became $1.16 million by the end of 2025; in 10-year Treasury bonds, $7,753.
  So why does anyone own bonds? The ride year by year (the 1929 to 1932 crash, 2008), one reason to hold bonds (they rose in
  21 of the 26 years stocks fell), the bond risk (inflation: 51 years under water after 1940), what is left after inflation
  (about 4 times vs 618 times), a similar gap in this year's 100-year study, and the caveat (history before fees and taxes;
  the 1800s looked different). No picks, no forecast, no "buy".
- Two data sets, each named on screen: the year-by-year chart and every main number come from NYU Stern (98 calendar years,
  1928 to 2025). "The last 100 years" is the Ibbotson study (1926 to 2025), used for its own two totals only. The narration
  never calls the NYU numbers "100 years".

## Sources opened in this run, with the exact words
Opened with WebFetch on Dec 21, 2026. The workspace proxy refuses `curl` to pages.stern.nyu.edu, www.stern.nyu.edu and
rpc.cfainstitute.org (403, host not allowed); the pages open through WebFetch, which returns at most 100,000 characters per
call and 120,000 per document.

1. Aswath Damodaran, NYU Stern School of Business, "Historical Returns on Stocks, Bonds and Bills" (annual data page; "Date:
   January 2026", "Updated: January 5, 2026"; the page title still says 1928-2024).
   https://pages.stern.nyu.edu/~adamodar/New_Home_Page/datafile/histretSP.html
   - Columns used: "S&P 500 (includes dividends)", "3-month T.Bill", "US T. Bond (10-year)", and the value at each year-end
     of $100 invested at the start of 1928 in each.
   - Last row (2025): S&P 500 +17.78%, T-bill 4.21%, T-bond 7.80%; values $1,157,598.95, $2,578.30 and $7,752.88.
   - The whole table (98 rows, 1928 to 2025, three return columns and three value columns) was read in four parts and typed
     into `research/damodaran_histretSP.csv`. `research/analysis.py` proves the typing: every printed value follows from the
     value above it and the printed return (within 0.06%), with one exception that is in the source itself (next section).
   - What it is: index returns. The stock column is the S&P 500 and the indexes that came before it, with dividends
     reinvested. The bond column is the yearly return on a 10-year U.S. Treasury bond, a new one each year (so it is a
     rolled-over bond position, not one bond held to maturity). No fees, taxes or trading costs.
2. U.S. Bureau of Labor Statistics, Consumer Price Index for All Urban Consumers, not seasonally adjusted (CPIAUCNS,
   1982-84=100), from FRED, Federal Reserve Bank of St. Louis (last updated December 10, 2026).
   https://fred.stlouisfed.org/data/cpiaucns
   - December values typed into `research/cpi_december.csv`: 17.3 (1927), 14.1 (1940), 94.0 (1981), 137.9 (1991),
     324.054 (2025), and every December in between.
3. *Exponential Wealth: Centuries of Stock and Bond Returns*, Roger G. Ibbotson, primary editor, CFA Institute Research
   Foundation, published September 21, 2026.
   https://rpc.cfainstitute.org/research/foundation/2026/exponential-wealth-centuries-stocks-bond-returns
   - Chapter 2, "Highlights of the Past 100 Years" (Ibbotson, Siegel and Idzorek), in the Section 1 PDF:
     https://rpc.cfainstitute.org/sites/default/files/docs/research-reports/rf_ibbotson_2026_exponentialwealth_section-1_online.pdf
     - Exhibit 2.1 (page 21), growth of $1 from the beginning of 1926 through 2025, dividends and income reinvested:
       large-cap stocks $14,751 (10.1% a year), small-cap stocks $32,425 (10.9%), long-term U.S. Treasury bonds $117 (4.9%),
       30-day Treasury bills $25 (3.3%), inflation $18 (2.9%).
     - "$1 invested in 1926 grew to almost $15,000 over the 100-year period"
     - Footnote 4: "This result assumes the investor incurred no costs, such as management fees, transaction fees, or taxes."
     - Page 22: "Thus, in practice, one cannot earn exactly the exponential wealth numbers that we present." Also on page 22,
       on 2008: "a total return of almost –50% from peak to trough on a month-end basis".
     - Exhibit 2.4, after inflation: stocks 6.9% a year, bonds 1.9%, bills 0.3%. Page 25: "After inflation over the last 100
       years, we would have made less than eight times our original investment in long-term US Treasury bonds and less than
       twice our money in Treasury bills." and "We could have made more than 800 times our money even after inflation."
   - Chapter 10, "US Stocks and Bonds Before 1926" (McQuarrie), in the Section 3 PDF:
     https://rpc.cfainstitute.org/sites/default/files/docs/research-reports/rf_ibbotson_2026_exponentialwealth_section-3_online.pdf
     - The nineteenth-century record "resembled a horse race"; "Only after 1900 did stocks move into an apparently permanent
       lead"; page 189: "For long periods, government bonds had higher returns than common stocks."; the patterns that start
       in 1926 "may be unusual rather than typical". (WebFetch limits quotes to about 125 characters, so the full "horse race"
       sentence could not be copied; the three words were confirmed in two separate reads.)
   - Chapter 11 (Dimson, Marsh and Staunton), same PDF: United States, 1900 to 2025, after inflation: equities 6.6% a year,
     bonds 1.6%, bills 0.5%; equities outside the United States 4.5%. "We caution, however, about generalizing from the
     United States."
4. Cross-check only (not used in the video): UBS Global Investment Returns Yearbook 2026, public summary edition (Dimson,
   Marsh and Staunton). https://www.ubs.com/content/dam/assets/wm/static/cio/documents/giry2026-summary-public.pdf
   - U.S. equities since 1900: "USD 1 grew to USD 124,854 in nominal terms by end-2025"; bonds USD 284; "equities and bonds
     have on several occasions lost more than 70% in real terms".

## The math (`research/analysis.py`, results in `research/analysis_results.json`)
- $100 at the start of 1928, value at the end of 2025: stocks $1,157,598.95 (10.02% a year), 10-year Treasury bonds $7,752.88
  (4.54% a year), Treasury bills $2,578.30. Stocks ÷ bonds = 149.3, "about 150 times as much".
- The ride: stocks stood at $143.81 at the end of 1928 and $50.66 at the end of 1932, a fall of 64.8% (bonds +15.5% over the
  same four years). The first year-end back above the 1928 level is 1936 ($145.38; 1935 was $110.18). 2008: stocks −36.55%,
  bonds +20.10%.
- Stocks lost money in 26 of the 98 years (worst: 1931, −43.84%). In 21 of those 26, bonds rose; both fell in 5: 1931, 1941,
  1969, 2018 and 2022 (2022: −18.04% and −17.83%).
- Inflation: the price level rose 18.73 times from December 1927 to December 2025. After inflation, $100 became $61,800 in
  stocks (618 times) and $414 in bonds (4.14 times).
- Bonds after inflation: the buying power of the bond series peaked at the end of 1940, was down 55.5% at the end of 1981 and
  was first back above the 1940 level at the end of 1991 (1990 was still 2% under it): 51 years.
- Not in the narration, in the description: bonds beat stocks in 13 of the 89 ten-year periods and in 1 of the 79
  twenty-year periods (1929 to 1948), and in none of the 69 thirty-year periods.
- Ibbotson, 1926 to 2025: $14,751 ÷ $117 = 126 times.

## One inconsistent cell in the NYU table
For 2025 the page prints a T-bond return of 7.80% and a T-bond value of $7,752.88. 7.80% on the 2024 value ($7,159.45) gives
$7,717.89; the printed values imply a return of 8.29%. Every other cell of the three series is consistent. The video shows the
printed value ($7,753) and says "under eight thousand"; "about 150 times" (149.3 or 150.0) and "about four times" (4.14 or
4.12) hold with either value. The description says so.

## What the sources do and do not show, and where researchers disagree
- These are index returns before fees, taxes and trading costs. Ibbotson's own chapter says no one can earn exactly these
  numbers.
- Year-end values hide falls inside a year. On monthly data the falls were deeper (Ibbotson: almost 50% around 2008). The
  video labels its −65% "year-end 1928 to year-end 1932".
- A log scale is used for the long chart (each gridline is ten times the one below) and is labelled on screen; on a linear
  scale the first 60 years would be a flat line. The two bar scenes are linear and to scale.
- The two data sets differ: NYU's bond is a 10-year Treasury (98 years); Ibbotson's is a long-term Treasury bond and his
  stock index is large-cap stocks (100 years). That is why the totals are not the same per dollar.
- Where researchers disagree: chapter 2 presents the 100-year record, with stocks far ahead ("more than 800 times our money
  even after inflation"). In the same book McQuarrie writes that in the 1800s stocks and bonds "resembled a horse race" and
  that the pattern since 1926 may be unusual rather than typical; Dimson, Marsh and Staunton caution against generalizing
  from the United States. The video ends on that caveat instead of a forecast.
- The data ends in 2025. Nothing in the video describes 2026.

## Viral-critic review (before the build)
- Kept: both totals are on frame 1, to scale; the question lands at 10 s, after the second number; the chart draws itself
  on the narration (1932, 1936, 2008, 2025) with a year counter; every scene has one number to remember; the comment prompt
  takes one word.
- Changed after the review: the bond total gets its own close-up at 8 s (the first 12 s were one static picture); "So here's
  why people hold bonds" became "One reason people hold bonds" (there are other reasons); "bought in 1940" became "bought at
  the end of 1940" and "stayed underwater" became "took 51 years to break even" (exactly what the data shows); "about 600
  times" became "over 600 times" (618).
- Left alone on purpose: the hook sentence is long (7.7 s) because it has to carry the amount, the asset, both dates and the
  result; the numbers are on screen from the first frame.

## After the independent fact-check (Dec 21, 2026)
The independent fact-check passed the video. `video.mp4` and `thumbnail.jpg` were not re-rendered and are the same files as
built. It asked for one required and two optional changes to the upload copy. All three were made in `scenes.py`, which feeds
`spec.json` and `copy.md`:
1. Required, YouTube description, the note on the 2025 bond value. "The video shows the printed value, and every rounded
   figure here holds either way." was too broad: the description also gives the two-decimal figure 4.14 (bonds after
   inflation), and with the value the printed return implies ($7,717.89) that figure is 4.12. Now: "The video shows the
   printed value; the round figures (under $8,000, about 4.5% a year, about 150 times, about 4 times after inflation) hold
   either way, and 4.14 would be 4.12." In code (`research/analysis.py`, section 9a, and new lines in the `spec.json`
   checks), with $7,752.88 and with $7,717.89: both are under $8,000; growth is 4.54% and 4.53% a year, both 4.5%; stocks
   end with 149.3 and 150.0 times as much, both about 150; buying power grows 4.14 and 4.12 times, both about 4.
2. Optional, YouTube description, the 1930s bullet. After "were not back until the end of 1936" it now says "(and were
   below their end-of-1928 value again at every year-end from 1937 through 1943)", because the 1936 recovery did not last.
   NYU's year-end values of the $100: $143.81 (1928), $145.38 (1936), then $94.00 (1937), $121.53, $120.20, $107.37, $93.66,
   $111.61 and $139.59 (1943), and $166.15 at the end of 1944; no later year-end is below the 1928 value
   (`research/analysis.py`, section 9b). The narration's "took until nineteen thirty-six to recover" is unchanged: 1936 is
   the first year-end back above the 1928 level.
3. Optional, TikTok caption. "the same study says that in the 1800s the two ran like a horse race" became "the same book
   says ...". The 100-year figures are from chapter 2 (Ibbotson, Siegel, Idzorek) and the horse-race line is from chapter 10
   (McQuarrie) of the same book, Exponential Wealth. The narration still says "the same study"; the screen names McQuarrie
   and "the same 2026 book", and the fact-check passed it.

Checks after the fixes: in code, the new description equals the built one with exactly the two replacements and the new
TikTok caption equals the built one with exactly the one replacement; title, tags, hashtags, pinned comment, sentences,
scenes, facts and thumbnail are the same as built; description 4,180 characters and 4,196 UTF-8 bytes (YouTube's limit is
5,000 bytes); TikTok caption 1,257 characters (limit 2,200); `pipeline/verify.py` ok (605 numbers checked against 870 sourced
or computed values); `copy.md` written from `spec.json` by code and read back (the same strings).
