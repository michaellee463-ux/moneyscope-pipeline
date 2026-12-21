# 2026-12-21 POSTED (scheduled): Stocks vs Bonds Since 1928: $100 Became $1.16M or $7,753

- Monday Short. Topic from Michael's queue (`/mnt/project-files/topics/moneyscope.md`, first line under "## Shorts"): "Choosing stocks or bonds? Show their growth sided by side over the last 100 years". After both posts were scheduled, the line was moved to "## Used" as "- 2026-12-21 Short: Choosing stocks or bonds? Show their growth sided by side over the last 100 years" (the file was read again 11 seconds after the write to confirm), and the matching doc in the tracker inbox (`mxqrc0x80lvem`) was set to status "made" (madeDate 2026-12-21, madeKind Short; version 1 to 2, read back). Left in the queue: 0 Shorts, 1 long-form ("Where do you stand with the average/median salary of someone of YOUR age. Do every age group."). The next Short day, Saturday Dec 26, has no MoneyScope topic until Michael adds one.
- Angle: $100 in U.S. stocks at the start of 1928 became $1.16 million by the end of 2025; in 10-year Treasury bonds, $7,753 (NYU Stern data, 98 years). So why does anyone own bonds? The ride year by year on a log chart (stocks down 65% by the end of 1932, down 37% in 2008 while bonds gained 20%); one reason to hold bonds (they rose in 21 of the 26 years stocks fell); the bond risk (after inflation, bonds bought at the end of 1940 took 51 years to break even; over all 98 years bonds grew about 4 times in buying power, stocks about 618 times); a similar gap in a new 100-year study (1926 to 2025: $1 became $14,751 or $117); and the caveat that this is history before fees and taxes, not a promise (the same book says the 1800s looked like a horse race).
- Episode: `episodes/2026-12-21-stocks-vs-bonds-since-1928` (70.32 s, 1080x1920, 30 fps, 3D look, 13 sentences, 180 words; `pipeline/verify.py` ok, 605 numbers; all QC passed, see `qc.md` there).
- Publish: Monday 2026-12-21 16:00 America/New_York, auto-publish, Metricool brand 8429668 (MoneyScope). Scheduled at 05:57 ET.
- Metricool: YouTube 478297733 (https://app.metricool.com/planner/calendar?blogId=8429668&openWithPostUuid=-732951361239891279), TikTok 478298257 (https://app.metricool.com/planner/calendar?blogId=8429668&openWithPostUuid=-3168621221034767115). Both PENDING when read back at 05:58 ET, and they are the only two posts on the brand for Dec 21 and 22. The texts read back from Metricool were compared in code with `spec.json` and `copy.md` and are identical (description 4,180 characters / 4,196 bytes, title, 13 tags; TikTok caption 1,257 characters, TikTok title = the caption).
- Media (commit da807be; both HTTP 200 before posting; sha256 identical to the build files: video 5b5ebc3118637258..., thumbnail d6d54199faf71b1c...; the video and the thumbnail are unchanged since the build commit 6eb8117):
  https://raw.githubusercontent.com/michaellee463-ux/moneyscope-pipeline/da807be6de09885969e5dde2b519ca3cae322588/episodes/2026-12-21-stocks-vs-bonds-since-1928/video.mp4
  https://raw.githubusercontent.com/michaellee463-ux/moneyscope-pipeline/da807be6de09885969e5dde2b519ca3cae322588/episodes/2026-12-21-stocks-vs-bonds-since-1928/thumbnail.jpg
- YouTube: title as above (56 characters), type short, public, category EDUCATION, not made for kids, isAiGeneratedContent false (`config/publish.json`). The vertical cover (1080x1920) was sent and Metricool accepted it (no warning when scheduling). YouTube may still refuse it at publish time: earlier Shorts show "Could not upload video thumbnail" in Metricool because the channel needs phone verification for custom thumbnails (YouTube Studio, Settings, Channel, Feature eligibility). If that happens again the Short still publishes with a frame of the video; frame 1 already carries both totals.
- TikTok: settings from `config/publish.json` (PUBLIC_TO_EVERYONE, comments, duet and stitch on, no commercial content, no auto music, isAigc true), title = the caption, the same mp4. The cover was sent too; TikTok only uses a custom cover on Business accounts.
- Checks before posting: getBrandSettings showed brand 8429668 "MoneyScope" with YouTube UCBFUkbS5HzFmqqbdLAbw3Qw and TikTok moneyscope.sr4 (timezone America/New_York). getScheduledPosts for Dec 21 and 22: nothing scheduled, so 16:00 was free on both networks. It was 05:57 ET, well before the 15:30 cut-off, so the posts are for today.
- Independent fact-check: it PASSED the video and the cover (no re-render; `video.mp4` and `thumbnail.jpg` are the files as built). It asked for one required and two optional copy fixes; all three are applied in `scenes.py`, `spec.json` and `copy.md` (what changed and why: the episode's `research.md`, "After the independent fact-check"):
  1. Required, description: "The video shows the printed value, and every rounded figure here holds either way." was too broad, because the description also prints 4.14 (bonds after inflation), which would be 4.12 with the bond value the printed 2025 return implies. Now: "The video shows the printed value; the round figures (under $8,000, about 4.5% a year, about 150 times, about 4 times after inflation) hold either way, and 4.14 would be 4.12."
  2. Optional, description, the 1930s bullet: after "were not back until the end of 1936", added "(and were below their end-of-1928 value again at every year-end from 1937 through 1943)". Checked against the NYU values first: $143.81 at the end of 1928, $145.38 at the end of 1936, then $94.00, $121.53, $120.20, $107.37, $93.66, $111.61 and $139.59 at the ends of 1937 to 1943, and $166.15 at the end of 1944.
  3. Optional, TikTok caption: "the same study says" is now "the same book says" (the horse-race line is from McQuarrie's chapter of the same book, not from the 100-year chapter).
  The new numbers are in code: `research/analysis.py` section 9 and five new `spec.json` checks.
- Using vidIQ: 0 of 150 credits (resets 2026-12-22), so no paid lookups; Metricool analytics for brand 8429668 (read-only) and web research were used instead. Metricool, last five weeks: the Short with the best average view time by far (72 s) was a side-by-side investing comparison built on one example number, and the most-viewed Shorts opened on a single surprising number. Choices made from that: a "vs" comparison with both totals on frame 1 and in the title, a why-question as the cliffhanger, real charts, and a one-word comment prompt.
- Test (one): a "vs" title that carries both end totals, with both on frame 1 to scale, and a one-word comment prompt ("stocks, bonds, or both"). Compare at 3+ days with the 1% fee Short and the Dec 19 Short; success = more than 0 comments and an average view above 38 s on YouTube (`learnings.md`).
- Models: Claude Fable 5.2 at max effort for the build, the independent fact-check, the fixes and the posting, each as its own agent; the session that started them only routed.
- Pinned comment (for Michael to post and pin by hand after 16:00; no tool in this setup can pin a comment): Which do you hold: stocks, bonds, or both? One word below. The data: $100 from the start of 1928 to the end of 2025 became about $1.16 million in the S&P 500 with dividends and $7,753 in 10-year Treasury bonds, before fees, taxes and inflation. Sources are in the description. Not financial advice.

## YouTube title
Stocks vs Bonds Since 1928: $100 Became $1.16M or $7,753

## YouTube tags
stocks vs bonds, stocks or bonds, stock market history, 100 years of stock market returns, S&P 500 historical returns, treasury bonds, bonds vs stocks returns, inflation and bonds, long term investing, investing for beginners, personal finance, money math, MoneyScope

## YouTube description (as scheduled)
```
$100 in U.S. stocks at the start of 1928 grew to about $1.16 million by the end of 2025. The same $100 in 10-year U.S. Treasury bonds grew to $7,753. So why does anyone own bonds? Both lines, side by side, with the crashes left in.

• Stocks: $100 became $1,157,598.95, about 10.0% a year (S&P 500 with dividends reinvested; NYU Stern data, 98 calendar years)
• Bonds: $100 became $7,752.88, about 4.5% a year (10-year U.S. Treasury bonds). Stocks ended with about 150 times as much
• The ride: on year-end values, stocks fell 65% from 1928 to 1932 and were not back until the end of 1936 (and were below their end-of-1928 value again at every year-end from 1937 through 1943). In 2008 they lost 37% while bonds gained 20%. Stocks lost money in 26 of the 98 years; the worst was 1931, down 44%
• One reason people hold bonds: in 21 of those 26 years, bonds rose. In the other 5 they fell too: 1931, 1941, 1969, 2018 and 2022 (in 2022 both lost about 18%)
• Bonds have their own risk, inflation. Consumer prices rose 18.7 times from December 1927 to December 2025. In buying power, bonds bought at the end of 1940 were down 55% by the end of 1981 and took 51 years, until the end of 1991, to break even
• After inflation, over all 98 years: bonds grew about 4 times (4.14), stocks about 618 times
• Shorter stretches are far less one-sided: bonds beat stocks in 13 of the 89 ten-year periods and in 1 of the 79 twenty-year periods (1929 to 1948)
• The last 100 years, from a second source: $1 at the start of 1926 grew to $14,751 in large U.S. stocks and $117 in long-term Treasury bonds by the end of 2025 (Ibbotson and co-authors, CFA Institute Research Foundation, September 2026)

What this does and does not show: these are index returns before fees, taxes and trading costs, so no real investor earned exactly these numbers. Values are year-end; falls inside a year were deeper (the Ibbotson chapter puts the fall around 2008 at almost 50% from peak to trough on month-end data). The bond series is a 10-year Treasury bond rolled over every year, not one bond held to maturity. The NYU table prints a 2025 bond return of 7.80% and a 2025 bond value of $7,752.88; that return applied to the 2024 value gives $7,717.89. The video shows the printed value; the round figures (under $8,000, about 4.5% a year, about 150 times, about 4 times after inflation) hold either way, and 4.14 would be 4.12. The past is not a forecast: in the same 2026 book, Edward McQuarrie writes that stocks and bonds in the 1800s "resembled a horse race" and that the pattern since 1926 may be unusual rather than typical, and Dimson, Marsh and Staunton caution against generalizing from the United States (1900 to 2025, after inflation: U.S. stocks 6.6% a year, U.S. bonds 1.6%, stocks outside the U.S. 4.5%). The data ends in 2025. No stock, bond or fund is recommended here. The cube and tile scenes are counts; the charts are drawn to scale (the long chart uses a log scale).

#StocksVsBonds #Investing #StockMarket #Bonds #PersonalFinance #MoneyMath #Shorts

Sources:
NYU Stern School of Business, Aswath Damodaran, Historical Returns on Stocks, Bonds and Bills (data of January 2026): https://pages.stern.nyu.edu/~adamodar/New_Home_Page/datafile/histretSP.html
U.S. Bureau of Labor Statistics, Consumer Price Index for All Urban Consumers (CPIAUCNS), via FRED, Federal Reserve Bank of St. Louis: https://fred.stlouisfed.org/data/cpiaucns
Roger G. Ibbotson (primary editor), Exponential Wealth: Centuries of Stock and Bond Returns, CFA Institute Research Foundation, September 21, 2026: https://rpc.cfainstitute.org/research/foundation/2026/exponential-wealth-centuries-stocks-bond-returns
Chapter 2, Highlights of the Past 100 Years (Ibbotson, Siegel, Idzorek): https://rpc.cfainstitute.org/sites/default/files/docs/research-reports/rf_ibbotson_2026_exponentialwealth_section-1_online.pdf
Chapter 10 (McQuarrie) and chapter 11 (Dimson, Marsh, Staunton): https://rpc.cfainstitute.org/sites/default/files/docs/research-reports/rf_ibbotson_2026_exponentialwealth_section-3_online.pdf
All math is in code: research/analysis.py in the episode folder of the MoneyScope pipeline.

Not financial advice.
```

## TikTok caption (as scheduled)
```
$100 in U.S. stocks in 1928 grew to $1.16 million by 2025. In Treasury bonds: under $8,000. So why does anyone own bonds?

One reason: in 21 of the 26 years stocks lost money, bonds rose (2008: stocks down 37%, bonds up 20%). But bonds have their own risk, inflation: in buying power, bonds bought at the end of 1940 took 51 years to break even. After inflation, over all 98 years, bonds grew about 4 times and stocks about 618 times. A new 100-year study (1926 to 2025) shows a similar gap: $1 became $14,751 in stocks and $117 in bonds. That is history before fees and taxes, not a promise: the same book says that in the 1800s the two ran like a horse race.

Which do YOU hold: stocks, bonds, or both?

▶ More money math on YouTube: search "MoneyScope" 💸

#moneytok #personalfinance #moneyscope #investing #stocks #bonds

Source: NYU Stern (Aswath Damodaran), Historical Returns on Stocks, Bonds and Bills, January 2026 data: S&P 500 with dividends and 10-year U.S. Treasury bonds, start of 1928 to end of 2025, year-end values. U.S. Bureau of Labor Statistics consumer prices via FRED. Exponential Wealth (Roger G. Ibbotson, primary editor), CFA Institute Research Foundation, September 2026. Index returns, before fees and taxes.

Not financial advice.
```
