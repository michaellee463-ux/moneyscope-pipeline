# What Income Is Middle Class? $58K–$175K (Where Do You Rank?)

**Built on Monday Dec 7, 2026 from the first Shorts line in Michael's topic queue: "Where people fall in lower, middle and
upper class based on US Census data | Include any additional class/income levels the Census data shows". This folder is the
build step only: the independent fact-check and the posting are separate steps, and nothing here has been posted or scheduled.**

- `video.mp4`: 72.8 s, 1080x1920, 30 fps, H.264 + AAC, all QC passed (see `qc.md`). `thumbnail.jpg`: vertical 1080x1920 cover,
  headline "Lower, middle or upper class?" with the kicker "New Census data".
- Upload copy: `copy.md` (the same text as `spec.json` under `metadata`: `youtube_title`, `description`, `youtube_tags`,
  `hashtags`, `tiktok_caption`, `pinned_comment`).
- Research, sources with the exact quoted words, and the math output: `research.md`. Script as recorded, with phonemes: `script.md`.

## What it says (all numbers in `spec.json` facts and checks)
- The Census Bureau draws no class lines. It reports that the median household made $87,460 in 2025 (Income in the United
  States: 2025, released Sept. 15, 2026).
- The yardstick is Pew Research Center's: middle income is two-thirds to double the median. On the 2025 median that is $58,307
  to $174,920 (said as "about $58,000 to $175,000"), for all household sizes together.
- By Pew's own count (2024 data, adjusted for household size): 30% of adults are lower income, 52% middle income, 18% upper income.
- Household size moves the lines: middle income starts near $37,000 for one person and near $73,000 for a family of four
  (MoneyScope's math from Pew's three-person range of $63,500 to $190,500, with Pew's square-root size adjustment).
- More levels in Census data: about 1 in 10 people (10.2%, 34.5 million) below the official poverty line; the top tenth of
  households makes over $261,300 (the bottom tenth under $20,010); the top fifth of households collects 52.4% of all household
  income and the bottom fifth 3.0%; the top 5% alone 23.5%.

## What is whose
- Census Bureau figures: the median, the 10th and 90th percentiles, the income shares, the poverty rate and count.
- Pew figures: the rule, the 30 / 52 / 18 split, the three-person range, the size method.
- MoneyScope's math (said on screen and in the description): the rule applied to the 2025 median without a size adjustment, and
  the one-, two-, four- and five-person lines.
- Not in the video because the tables could not be opened from the cloud workspace (xlsx only): the Census Bureau's dollar cutoffs
  for each fifth and for the top 5%, and the poverty thresholds in dollars. See `research.md`.

## Rebuild
`python3 make_spec.py` writes `spec.json`; `bash ../../pipeline/run.sh episodes/2026-12-07-lower-middle-upper-class-income`
builds everything (9 scenes, 545 3D frames, about 39 minutes of rendering on 4 cores, then about 4 minutes to compose and encode).
See "3D episodes" in the repository README.
