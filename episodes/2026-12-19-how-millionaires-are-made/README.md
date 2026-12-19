# America Added 1,200+ Millionaires a Day: Self-Made or Inherited?

**Built on Saturday Dec 19, 2026 from the first Shorts line in Michael's topic queue: "based on data how are most millionairs
made in the USA". Build step only: the independent fact-check and the posting step come next. Nothing is posted or scheduled,
the topic is still in the queue and `posted.md` is unchanged.**

**Update, Dec 19 after the independent fact-check:** it failed the upload copy only. Its three copy fixes are applied in
`scenes.py`, `spec.json` and `copy.md` (see `research.md`, "After the independent fact-check"); `video.mp4` and `thumbnail.jpg`
are unchanged.

**Update, Dec 19 after the re-check of the fixed copy:** two more wording fixes in the YouTube description (the Fidelity
bullet and the Fidelity scope note; see `research.md`, "Re-check of the fixed copy"); with them the copy passes.
`video.mp4` and `thumbnail.jpg` are unchanged.

**Scheduled on Dec 19 at 08:53 ET:** YouTube Short and TikTok through Metricool brand 8429668 for Saturday Dec 19, 2026 at
4:00 PM ET, auto-publish (YouTube 475893019, TikTok 475893295). The topic line is now under "Used" in the queue. Details:
`runs/2026-12-19-POSTED.md` and `posted.md`.

- `video.mp4`: 67.4 s, 1080x1920, 30 fps, H.264 + AAC, all QC passed (see `qc.md`). `thumbnail.jpg`: vertical 1080x1920 cover,
  headline "Self-made or inherited?" with the kicker "1,200 new millionaires a day".
- Upload copy: `copy.md` (the same text as `spec.json` under `metadata`: `youtube_title`, `description`, `youtube_tags`,
  `hashtags`, `tiktok_caption`, `pinned_comment`).
- Research, sources with the exact quoted words, what each source does and does not show, and the math: `research.md`.
  Script as recorded, with phonemes and word timings: `script.md`.

## What it says (all numbers in `spec.json` facts and checks)
- The U.S. gained over 440,000 millionaires in 2025, over 1,200 a day (UBS Global Wealth Report 2026; adults with a net worth
  of $1 million or more).
- What millionaires say: 79% call their wealth self-made, 12% inherited, 5% a windfall (The Harris Poll for Northwestern
  Mutual, 2025; 969 adults with $1 million or more in investable assets).
- What Federal Reserve survey data shows: about half of households worth $1 million or more have received an inheritance, a
  trust or a large gift (49%) and about half never have (51%) (2025 Survey of Consumer Finances, MoneyScope's Dec 6 analysis
  of the public data).
- How much of their wealth that explains: under a fifth, 18.7% on average in the Fed's 1989 to 2007 surveys (Wolff and
  Gittleman, with past transfers grown at 3% a year after inflation).
- Where economists disagree: Fed researchers trace 26% of all U.S. household wealth to inheritances and gifts at 3% growth
  and 51% at 5% (Feiveson and Sabelhaus, 2018).
- What does show up is time: Fidelity's 401(k) millionaires (a record 769,000 accounts on June 30, 2026) average 58 years old,
  have been saving for 25 years, and put away 25.8% of pay counting employer money (17.3% on their own).
- Comment prompt: "What percent of your pay do you invest?"

## How it differs from the Dec 7 millionaire Short
The Dec 7 Short ("What 29 Million Millionaire Households Have in Common (Not a Business)") was about what millionaire
households own. This one is about where the wealth came from. The Fed survey is used only for what it measures (whether a
household ever received an inheritance or a substantial gift); the share of wealth, the disagreement and the role of time each
come from a source that measures them, and each source is named on screen.

## For the fact-check
- The 49% / 51% split is the stored output of the Dec 6 analysis of the Fed's public 2025 files
  (`episodes/2026-12-06-millionaire-billionaire-paths/research/scf_results.json`: 48.55% yes, 51.45% no). It could not be run
  again in the cloud workspace (the proxy blocks federalreserve.gov file downloads). A published study of the 1989 to 2007
  surveys gives 38% to 48% for the same wealth class. The narration says "about half".
- The Harris Poll's "millionaires" are adults with $1 million or more in investable assets, not counting retirement plans,
  pensions or property (source line on screen).
- Fidelity's counts reach the public through press reports that quote Fidelity (Money, CBS News, Bloomberg). The 755,000 figure
  for September 30 comes from one outlet (Money, Nov. 23, 2026) and appears only in the source line and the description.
- Wolff and Gittleman's wealth class is "$1,000,000 or over" in 1998 dollars; the 18.7% is the paper's printed unweighted
  average of seven surveys (8.9% to 26.4% by year).
- "Decades of steady investing" rests on Fidelity's 401(k) data (average 25 years of saving), not on the Fed survey.

## Viral-critic review (before the build)
- Kept: the number is on frame 1 with the three answers people give (inherited, self-made, windfall); the question lands at
  4 s, before any sourcing; the first twist comes at 15 s ("But in Federal Reserve survey data..."), the second at 29 s
  (economists disagree), the payoff at 40 s (time); the comment prompt takes one number.
- Changed after the review: the question now asks about millionaires in general, not about the people UBS counted ("How are
  most millionaires actually made?"); "economists still argue" became "economists disagree" (what the sources show); the
  closing line says "an inheritance or a large gift", the thing the survey measured, instead of "family help"; the poll chart
  is complete within a second and each bar lights up on its number, so no label is on screen for under 2 s.
- Left alone on purpose: the 26% or 51% sentence is the densest part of the video, and it stays because it is where
  researchers disagree.

## Rebuild
`python3 make_spec.py` writes `spec.json`; `bash ../../pipeline/run.sh episodes/2026-12-19-how-millionaires-are-made`
builds everything (9 scenes, 7 of them with their own 3D plate: 513 3D frames, about 35 minutes of rendering on 4 cores,
then about 4 minutes to compose and encode). See "3D episodes" in the repository README.
