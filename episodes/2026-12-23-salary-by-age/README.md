# Salary by Age in America: How Do You Compare? (2026, Every Age Group)

**Built on Wednesday Dec 23, 2026 (the Wednesday long-form) from the first long-form line in Michael's topic queue: "Where do you stand with the average/median salary of someone of YOUR age. Do every age group." Build step only: the independent fact-check and the posting step come next. Nothing is posted or scheduled, the topic is still in the queue and `posted.md` is unchanged.**

**Posting step, same day: the independent fact-check returned PASS (no required fixes; the title's ending was polished to "(2026, Every Age Group)"), and the video is scheduled through Metricool for Wednesday Dec 23, 2026, 4:00 PM Eastern: YouTube 482444532 and TikTok 482445250. The topic is in "Used" and `posted.md` has its row; details are in `runs/2026-12-23-POSTED.md`.**

- `video.mp4`: long-form, 16:9, 1920x1080, 30 fps, H.264 + AAC, 5:11 (length and QC results in `qc.md`). `thumbnail.jpg`: 1280x720, headline "SALARY BY AGE / WHERE DO YOU STAND?", kicker "2026 DATA · EVERY AGE GROUP", the seven age columns in 3D with the tallest one green and its figure ($73,500, ages 35–44) above it.
- Upload copy: `copy.md` (the same text as `spec.json` under `metadata`: `youtube_title`, `description` with chapters and sources, `youtube_tags`, `hashtags`, `tiktok_caption`, `pinned_comment`).
- For the fact-check: `script.md` (every sentence with its times, every text on screen with its times, the source line of every scene, the values each 3D chart is built from) and `research.md` (sources with what was read, what each number is, the math, what the data does not show, what was left out).
- Math: `research/numbers.py` (output `research/numbers_output.txt`, `research/numbers.json`) and the 39 checks in `spec.json`.
- Source files: `make_spec.py` (sentences, chapters), `scenes.py` (scenes, facts, checks, copy), `plates.py` (the Blender scenes), `docs.py` (writes `script.md`, `copy.md`, `qc.md` from the build).

## What it says (all numbers in `spec.json` facts and checks)
- Frame 1: the median full-time pay per year for all seven age groups, from the Bureau of Labor Statistics for July to September 2026 (weekly pay x 52): 16–19 $35,500, 20–24 $41,700, 25–34 $61,000, 35–44 $73,500 (the highest), 45–54 $73,200, 55–64 $71,600, 65+ $60,600.
- What the numbers are: 122 million full-time wage and salary workers; usual weekly pay before taxes with usual overtime, tips and commissions; full-time = 35+ hours; part-time workers and the self-employed are not included; every figure is a median. Why not an average: Social Security's 2025 wage data, average about $69,900 against a median of about $46,800.
- Each age group in turn, weekly and yearly; the biggest step is 20–24 to 25–34 (+46%); 35–44 and 45–54 are $7 a week apart.
- The shape (steep climb, almost flat, lower) and the caution: a snapshot of different people, not a forecast.
- Age is not the biggest divider: bachelor's degree or more $1,752 a week against $993 with a high school diploma only; that $759 gap is about 3 times the widest gap between two age groups over 25 ($249).
- Men and women by age: men's median is highest at 45–54 ($1,563 a week), women's at 35–44 ($1,263); women's median is about 90% of men's at 25–34 and about 76% at 55–64 (raw medians, not adjusted).
- All 122 million full-time workers ranked: 10% earn less than $634 a week (about $33,000 a year), 25% less than $849 (about $44,000), the middle is $1,232 (about $64,000), the top quarter starts at $1,908 (about $99,000), the top 10% at $2,919 (about $152,000).
- Pay against prices: the median rose 1.5% in a year while consumer prices rose 3.5%.
- Recap and question: "Where do you stand: above or below the median for your age?" Comment prompt: age group + ABOVE or BELOW.

## Graphics
- Five Blender (Cycles) scenes, 518 rendered frames: the seven-column age chart (heights computed from the weekly medians, zero baseline, the tallest column green); the same chart built column by column on the narration; five made-up paychecks with a median line and an average line that rises when the top paycheck jumps; men/women column pairs for every age group (blue and teal, with a legend and direct labels); the five-step pay ladder (10%, 25%, 50%, 75%, 90%), last step green.
- 2D on top (`pipeline/compose.py`): count-up numbers timed to the spoken words, a line tracing the shape of the chart, the education and pay-vs-prices bars (drawn to scale from zero), source cards, word-timed captions, a source line on every scene, chapter name and progress bar.
- Colour by job: gold = a data column, green = the one to look at (the peak, the median, the top 10%), blue/teal = men/women (checked with the dataviz palette validator on the dark background), red only for "prices rose more" with its label.

## Viral-critic review
Done on the recorded script and the preview frames, before the full render. The narration was already recorded, so the changes it led to are on screen and in the copy, not in the spoken words.

Scores out of 10: hook 8, clarity 9, retention 6.5, payoff 8, comment pull 8, share pull 6.
- What works: the whole answer is on frame 1 (a viewer can find their age group in the first five seconds, at full value, no count-up), the question is personal ("where do you stand for your age?"), and there is an open loop that only pays off at 4:25 (the top 10% line). Every later section adds a number the first frame did not have: weekly pay, the size of each step, education, men and women, the percentile ladder, pay against prices.
- Biggest risk: a viewer who got their number at 0:05 has no reason to stay. What the script has against it: the top-10% tease at 0:17, the "one caution" and "age is not the biggest divider" turns in the middle, and the ladder that ranks the viewer against everyone, not just their age group.
- Second risk: 53 seconds of "what these numbers are" before the walk through the ages. The definitions decide whether the comparison is fair (full-time only, before taxes, median), and the block is three cards and one animation with its own payoff (average $69,862 against median $46,798), but it is long.
- Third risk: the hook sentence takes 15 seconds. It carries the two extremes and the surprise (no older group earns more than 35–44), and all seven numbers are readable while it is spoken.
- Changed because of the review (on screen): the question "WHERE DO YOU STAND?" now stays up from 0:15 to the end of the hook instead of 1.6 seconds; the median illustration went from nine made-up paychecks to five, so the jump of the top paycheck and "4 of 5 earn less than the average" read at a glance; the end card's "FOLLOW MONEYSCOPE" is larger and on the title row, with the send-this line on its own chip; the comment prompt on the end card is two easy words (age group + ABOVE or BELOW), the same as in the pinned comment.
- Not changed, because it would have meant re-recording and re-rendering: the 15-second hook sentence and the 53-second definitions block. For the next long-form: one number and the question inside the first 8 seconds, and definitions spread through the video instead of one block.
- Kept out on purpose: no "you are behind" framing, no "you should earn X by Y", no advice on jobs or raises, no stock, fund or crypto names.

## Today's one test (labelled)
"How do you compare" title + a self-ranking comment prompt (age group + ABOVE or BELOW) on a long-form. Compare at 3+ days with the Dec 10 long-form (16 YouTube views). Success = more than 16 YouTube views and at least 1 comment.

## Pipeline changes that came with this episode
- `pipeline/compose.py`: a caption bug is fixed. When a sentence's last caption chunk was shorter than 8 characters it was meant to be joined to the chunk before it; the old line stored the joined chunk one slot too early, so with two chunks the build stopped with an IndexError and with three or more one chunk was lost and the joined one was shown twice. Colour "teal" added.
- `pipeline/dwell.py` (new): the on-screen dwell check. Every unspoken note must stay readable for 3 s or longer (and 0.3 s per word), every label or number 1.5 s or longer. Result in `build/dwell.json` and `qc.md`.
- `pipeline/render3d.py --fast-denoise` and `RENDER3D_ARGS` in `pipeline/run.sh`: a faster denoiser setting for long-form builds.
- `pipeline/moneymath.py`: `annualize`, `pct_more`, `pct_of`, `mean`, `median`, `count_below`, `spread` for use in `spec.json` checks.
