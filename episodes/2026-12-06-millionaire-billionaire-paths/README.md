# What 29 Million Millionaire Households Have in Common (Not a Business)

**Built as a test on Dec 6, 2026 (Michael's topic: which path made the most millionaires, then billionaires). Michael passed
it that evening, and it was posted on Monday Dec 7, 2026 at 5:00 PM ET on YouTube and TikTok**
(https://www.youtube.com/shorts/oQcMRtt3l5Q and https://www.tiktok.com/@moneyscope.sr4/video/7716686541661162766;
Metricool posts 458468517 and 458468533, see `runs/2026-12-07-POSTED-millionaire-households.md` and `posted.md`).

- `video.mp4`: 74.2 s, 1080x1920, 30 fps, H.264 + AAC, all QC passed. `thumbnail.jpg`: vertical 1080x1920 cover,
  headline "How do millionaires make their money?" (Michael's wording, Dec 6, 2026; he asked for a vertical cover).
- Upload copy is in `spec.json` under `metadata`: `youtube_title`, `description`, `youtube_tags`, `tiktok_caption`,
  `pinned_comment`.
- Posted from the commit-pinned raw URLs of `video.mp4` and `thumbnail.jpg` at commit 1f201c5, Metricool brand 8429668 only.

## What it says (all numbers in `spec.json` facts and checks)
- 29 million US households (about 1 in 5) have a net worth of $1 million or more (Fed, 2025 Survey of Consumer Finances).
- 2 in 3 own no private business; a business is the biggest asset for 1 in 10.
- About half received an inheritance or a large gift; about half say they never did.
- 96% own their home, 87% have retirement accounts, 84% have both; for nearly 6 in 10 one of those is the biggest asset.
- Nearly 1 in 3 has $1 million or more in retirement accounts alone. Median age 63.
- Above $25 million, almost 9 in 10 own a stake in a private business.
- Forbes 2026: 3,428 billionaires worldwide, 2 in 3 self-made.

## How the numbers were made
- `research/scf_millionaires.js` and `research/scf_inheritance.js`: weighted analysis of the Fed's 2025 SCF public data files
  (summary extract + full public data set), results in `research/scf_results.json`. They were run in a browser tab on
  federalreserve.gov on Michael's Mac, because the cloud workspace cannot download the Fed's data files.
- Billionaire figures: Forbes "World's Billionaires List: Facts And Figures" (Mar 10, 2026) and UBS Billionaire Ambitions
  Report 2026 (Dec 3, 2026), opened in the run.

## Fact-checks (two independent Fable 5.2 max checkers)
- Round 1: every number reproduced from the raw data. Failed the wording: the survey is a snapshot of what households own
  today, so "the path they took", "paycheck" and "held for decades" were not supported. Script rewritten around "what they
  have in common", narration re-recorded.
- Round 2: PASS WITH FIXES, no wrong number. Applied: "DO THESE HOUSEHOLDS OWN A BUSINESS?" on screen, both halves of the
  inheritance split in the TikTok caption, "the catch is time" changed to "the catch is age", "owned today" in the business
  note, "the rest inherited some or all of their fortune" in the description.
- Left as is (optional notes from round 2): the closing question "Which one are you building?" and "About half received"
  (the on-screen note says the answers are reported by the household).
- Known small limit: the 32% "has $1 million or more in retirement accounts" share was computed with a numerator that was not
  restricted to millionaire households (see `research/scf_results.json` `_notes`); any difference can only be tiny.

## Rebuild
`python3 make_spec.py` writes `spec.json`; `bash ../../pipeline/run.sh episodes/2026-12-06-millionaire-billionaire-paths`
builds everything (about 55 minutes of 3D rendering on 4 cores). See "3D episodes" in the repository README.
