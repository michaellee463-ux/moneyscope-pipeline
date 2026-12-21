# Stocks vs Bonds Since 1928: $100 Became $1.16M or $7,753

**Built on Monday Dec 21, 2026 from the first Shorts line in Michael's topic queue: "Choosing stocks or bonds? Show their
growth sided by side over the last 100 years". Build step only: the independent fact-check and the posting step come next.
Nothing is posted or scheduled, the topic is still in the queue and `posted.md` is unchanged.**

**Update, Dec 21 after the independent fact-check:** it passed the video (`video.mp4` and `thumbnail.jpg` are unchanged, no
re-render) and asked for one required and two optional fixes to the upload copy. All three are applied in `scenes.py`,
`spec.json` and `copy.md` (see `research.md`, "After the independent fact-check").

**Scheduled on Dec 21 at 05:57 ET:** YouTube Short and TikTok through Metricool brand 8429668 for Monday Dec 21, 2026 at
4:00 PM ET, auto-publish (YouTube 478297733, TikTok 478298257). The topic line is now under "Used" in the queue. Details:
`runs/2026-12-21-POSTED-stocks-vs-bonds-since-1928.md` and `posted.md`.

- `video.mp4`: vertical Short, 1080x1920, 30 fps, H.264 + AAC (length and QC results in `qc.md`). `thumbnail.jpg`: vertical
  1080x1920 cover, headline "Stocks or bonds?" with the kicker "$100 since 1928" over the finished chart.
- Upload copy: `copy.md` (the same text as `spec.json` under `metadata`: `youtube_title`, `description`, `youtube_tags`,
  `hashtags`, `tiktok_caption`, `pinned_comment`).
- Research, sources with the exact quoted words, what each source does and does not show, and the math: `research.md`.
  Data and code: `research/damodaran_histretSP.csv`, `research/cpi_december.csv`, `research/analysis.py`,
  `research/analysis_results.json`. Script as recorded, with phonemes and word timings: `script.md`.

## What it says (all numbers in `spec.json` facts and checks)
- $100 in U.S. stocks at the start of 1928 grew to $1.16 million by the end of 2025 ($1,157,598.95; S&P 500 with dividends).
  In 10-year U.S. Treasury bonds: $7,753. Source: NYU Stern (Aswath Damodaran), data of January 2026, 98 calendar years.
- The ride, year by year on a log chart: stocks fell 65% from the end of 1928 to the end of 1932 and were back at the end of
  1936; in 2008 they lost 37% while bonds gained 20%; stocks still ended with about 150 times as much.
- One reason people hold bonds: in 21 of the 26 years stocks lost money, bonds rose (both fell in 1931, 1941, 1969, 2018, 2022).
- The bond risk is inflation: in buying power, bonds bought at the end of 1940 were down 55% by 1981 and took 51 years to
  break even (NYU returns divided by the BLS consumer price index).
- After inflation, over all 98 years: bonds about 4 times the starting buying power, stocks 618 times.
- The last 100 years from a second source: $1 at the start of 1926 became $14,751 in large U.S. stocks and $117 in long-term
  Treasury bonds by the end of 2025 (Ibbotson and co-authors, CFA Institute Research Foundation, September 2026).
- The caveat: history before fees and taxes, not a promise; the same book says stocks and bonds in the 1800s "resembled a
  horse race" (McQuarrie).
- Comment prompt: "Which do you hold: stocks, bonds, or both?" (one word).

## For the fact-check
- The NYU table could not be downloaded (the proxy refuses `curl` to the NYU and CFA Institute hosts), so it was read through
  WebFetch in four parts and typed into `research/damodaran_histretSP.csv`. `research/analysis.py` proves the typing: each
  printed year-end value follows from the one before it and the printed return. Spot-check any row against the page.
- One cell pair in the source does not agree with itself: 2025 T-bond return 7.80% and value $7,752.88 (7.80% on the 2024
  value gives $7,717.89). The video uses the printed value; the round figures (under $8,000, about 4.5% a year, about 150
  times, about 4 times after inflation) hold with either, and the description's 4.14 would be 4.12 (see `research.md`).
- "The last 100 years" is satisfied by the Ibbotson figures (1926 to 2025). The NYU numbers cover 98 years and are never
  called 100 years; the screen says "start of 1928 to end of 2025" and "98 years".
- "Crashed 65%" is year-end 1928 to year-end 1932 with dividends, and the screen says so. Falls inside those years were deeper.
- "Took 51 years to break even" is about buying power (after inflation), for the rolled-over 10-year Treasury series, from
  the end of 1940 to the end of 1991, using December CPI-U values.
- The narration says "the same study" for the horse-race line. It is the same book; that chapter is by Edward McQuarrie, and
  the screen names him. Only the three words "resembled a horse race" were confirmed word for word (in two separate reads).
- The bond figures are for U.S. Treasury bonds only (no corporate bonds, no bond funds). No stock, bond or fund is named.
- The data ends in 2025; nothing is said about 2026.

## Changes to the pipeline in this commit
- `pipeline/compose.py`: a counter overlay can run in steps tied to narration words (`keys`), and can print a year without a
  thousands separator (`group: false`).
- `pipeline/verify.py`: every stop of such a counter must be an allowed number.
- `pipeline/moneymath.py`: `compound`, `cagr_pct`, `count_down`, `count_down_up`, `count_both_down`, `real_value`,
  `years_under_water`, `windows_behind`, `lowest`.

## Rebuild
`python3 make_spec.py` writes `spec.json`; `bash ../../pipeline/run.sh episodes/2026-12-21-stocks-vs-bonds-since-1928`
builds everything (9 scenes, 7 of them with their own 3D plate, then compose and encode). See "3D episodes" in the
repository README.

This build drew its 435 3D frames at 540x960 (`render3d.py --res 540`, two jobs side by side with `--only`), because the
build machine needed 12.5 s a frame at 720 px; `compose.py` scales the plates to 1080x1920 and draws all text at full size.
`run.sh` uses the default plate size, so a rebuild with it gives slightly sharper 3D and the same text, timing and numbers.
