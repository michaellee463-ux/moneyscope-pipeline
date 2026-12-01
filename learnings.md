# MoneyScope learnings (vidIQ-driven)

Updated every run from vidIQ research (step 3 of docs/DAILY_TASK_PROMPT.md). Steers topic, hook, title and thumbnail; never overrides accuracy, voice or no-advice rules.

## Current playbook
1. **Put the payoff/total number on frame 1, not the setup number.** (Tentative.) Our Black Friday card Short opened on $1.37T and held only 29.6% avg viewed (3 views); critic timing showed its payoff arrived ~45 s in, well after the average viewer left (~20 s).
2. **All headline numbers by ~13 s; plant the open question before the sourcing sentence.** (Tentative, from the same video + critic review, 2026-11-29.)
3. **Channel focus changed (owner, 2026-11-29): investing and wealth-building for normal people.** Loans/interest videos at most one in seven; the last two (Nov 22 card, Nov 29 car loan) were both debt, so the next several must be investing/wealth topics. Car-cost and debt-payoff Shorts trend in vidIQ, but they are off-focus now: use them only as a wealth angle (e.g. what a car payment invested could grow into).
4. **Use investing queries in vidIQ research** (compound interest, 401k match, Roth IRA, index funds, net worth by age, retirement savings); no investing-lane data collected yet.
5. **Put a searchable phrase in the title** (e.g. "car loans explained" was low competition, 31); find the investing equivalent each run.
6. **Avoid back-to-back credit-card-APR videos.** The Nov card-interest Short flopped; the channel's best video so far (ZGnwZUSg9Fc) did 1,019 views, 61.5% avg viewed, 3 shares. (Thin evidence: 2 videos.)
7. **vidIQ free plan = 25 credits/cycle (5 lookups).** Budget: channel analytics, outliers, trending, 1 keyword lookup; keep 5 spare. Balance is 0 until 2026-12-22; until then use web trend searches (Metricool YouTube analytics returned no rows on 2026-11-30).
8. **Seasonal official-number news makes an easy investing hook** (2027 401(k) limit 2026-11-30; Fed 2025 SCF net worth by age 2026-12-01) (e.g. new IRS contribution limits): sourced headline number + an example-rate payoff on frame 1. (Tentative, first test 2026-11-30.)
9. **Production notes:** Kokoro am_puck runs ~2.7 spoken words/s, so ~165–240 words fits 61–90 s; a big_number `sub` fades in 0.6 s late, so put any 'EXAMPLE / NOT GUARANTEED' label for frame 1 in `label`; thumbnail footer max ~45 characters.

## Log
- 2026-11-29: credits 25 → 5 left (4 lookups). Analytics: ZGnwZUSg9Fc 1,019 views / 61.5% AVP; N_-RmyytgQM 3 views / 29.6%. Outliers + trending: car-cost and debt-payoff Shorts dominate. Keyword: "car loans explained" low competition. Chose "The Real Cost of… the average new car loan" ($41,705 → $49,577, G.19 finance cos. Q2 2026), payoff on frame 1, "Car Loans Explained" in title.
- 2026-11-29 (later): owner redirected the channel to investing / growing wealth for normal people; standards §1 and the daily prompt updated.

- 2026-11-30: Michael: "the voice is choppy" (millionaire video). Cause: 0.4-0.6 s gaps after every short sentence plus stretched commas = 24% of the track was silence. Fix: natural comma pauses, ~0.12 s sentence gaps (0.25 s after hook/reveal), merge very short sentences. Now ~14% silence. Write ~200-215 words to stay at 61-75 s.
- 2026-11-30: vidIQ balance 0 (no paid lookups); Metricool analytics empty. Web trend search: IRS 2027 401(k) limit ($25,500, IR-2026-136) widely covered. Chose "What If You Invested…" the 2027 401(k) max for 30 years (example 7% → $2.59M on frame 1), plus the $1,000 increase alone (→ $101,664) and catch-up limits by age.
- 2026-12-01: vidIQ balance 0 (resets 2026-12-22), no paid lookups; Metricool showed no scheduled posts and no analytics to judge yet. Web trend search: the Fed's 2025 Survey of Consumer Finances (Oct 9, 2026) still widely covered ("75+ wealthiest", "young households slip"). Chose one-off "Net Worth by Age": under-35 median -23% to $33,000 on frame 1, 6-row age ladder (row_gap 1.7 renders fine), median vs mean (5.75x), $300/mo 25→35 example. Kokoro read 213 words in ~82 s (≈2.6 words/s): for a 61-75 s target write ~170-190 words, not 200-215.
