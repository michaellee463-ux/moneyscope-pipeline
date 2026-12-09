# Backdoor Roth IRA 2026 & 2027: Who Needs It + the Dec 31 Tax Trap

**Built on Wednesday Dec 9, 2026 (long-form day) from the first line under "## Long-form" in Michael's topic queue: "How to
accurately and legally do a backdoor Roth IRA for high earners over the income threshold, and who needs to do it".**
This folder is the build step only: the independent fact-check and the posting step come after it (see `runs/` and `posted.md`
once they are done).

**Finishing session (Dec 9, 17:03 ET).** The morning build stopped at 07:55 ET when the Claude Fable usage limit was reached, in the
middle of fix round 1. Michael approved finishing MoneyScope on Claude Opus 5.5 at max effort (Dec 9, 5:02 PM ET). Because it was
past 15:30 ET, the posting step schedules this video for **Thursday, Dec 10, 2026, 4:00 PM ET** (not Dec 9).

- `video.mp4`: long-form, 1920x1080, 30 fps, H.264 + AAC (numbers in `qc.md`). `thumbnail.jpg`: 1280x720, headline
  "BACKDOOR ROTH IRA / THE DEC 31 TAX TRAP" over a 3D still of the open back door.
- Upload copy: `copy.md` (the same text as `spec.json` under `metadata`: `youtube_title`, `description` with chapters,
  `youtube_tags`, `hashtags`, `tiktok_caption`, `pinned_comment`).
- Research, sources with the exact quoted words, the math table and the "check first" list: `research.md`.
- Script as recorded, with the phonemes Kokoro produced: `script.md`. Measured QC: `qc.md`.
- Sources of the build: `make_spec.py` (script and chapters), `scenes.py` (on-screen text, facts, checks, copy), `plates.py`
  (the 3D scenes). Math: `pro_rata()` and `tax_at()` in `pipeline/moneymath.py`, recomputed by `pipeline/verify.py`.

## Angle
One number, locked in on December 31 (Form 8606 line 6: the value of all your traditional, SEP and SIMPLE IRAs), decides
whether a backdoor Roth IRA is tax-free or, in our example, 90% taxable.

## What it says (every number is in `spec.json` facts and checks)
1. **Who needs it.** Roth IRA contributions phase out between $153,000 and $168,000 of modified adjusted gross income for a
   single filer in 2026 and between $242,000 and $252,000 for a married couple filing jointly (IRS, IR-2025-111). For 2027 the
   ranges move up to $158,000 to $173,000 and $250,000 to $260,000 (IRS, IR-2026-136, Nov. 12, 2026). Below the range nobody
   needs a backdoor, and a Roth 401(k) at work has no income limit.
2. **Why it is legal.** Anyone with earned income can contribute to a traditional IRA (high earners with a workplace plan just
   can't deduct it), and since 2010 there is no income limit on converting a traditional IRA to a Roth IRA. The conference
   report on the 2017 tax law says so in a footnote, and an IRS official said in 2018, informally, "it's allowed under the law".
3. **The 3 steps.** Contribute to a traditional IRA with no deduction ($7,500 for 2026 and for 2027, $8,600 at age 50 and
   over); convert it to a Roth IRA (growth in between is taxable); report it on Form 8606 ($50 penalty for not filing).
4. **The trap: the pro-rata rule.** All traditional, SEP and SIMPLE IRAs count as one pot, measured on December 31 of the
   conversion year. Example: $67,500 pre-tax + $7,500 after-tax = $75,000, 10% already taxed. Convert $7,500: $750 is tax-free
   and $6,750 is taxable; at an example 24% federal rate that is $1,620. With only $7,500 of pre-tax IRA money, half is taxable.
   Not in the pot: money still inside a 401(k), and a spouse's IRAs.
5. **How people keep it clean.** Some roll pre-tax IRA money into a workplace plan first, if the plan accepts it; only pre-tax
   dollars can make that move.
6. **Three more rules.** A conversion can't be undone (since 2018); each conversion starts its own five-year clock for the 10%
   penalty on the part that was taxable (before age 59½); earnings generally come out tax-free only after five years and age 59½.
7. **Recap.** Check for pre-tax IRA money first, contribute after-tax, convert, file Form 8606 every year, and talk to a tax
   professional before converting if there is a rollover, SEP or SIMPLE IRA or any doubt about what counts.

The video explains the rules and works one example. It gives no individual advice and names no product, fund or provider.

## Graphics (all animated; the bars and blocks are drawn to scale)
- 3D (Cycles, `plates.py`): the locked front door and the back door that opens; the two income bars with the gold phase-out
  range and the red "no direct contribution" block, shifting to the 2027 ranges; a coin stack hopping from after-tax money to
  the traditional IRA safe to the Roth IRA safe; the $75,000 pot (blue = pre-tax, gold = after-tax) and the conversion that is
  a blend of it (shown 10x larger, labelled); five bars for the taxable share at five pre-tax balances; the roll-in to a
  workplace plan.
- 2D, drawn by `pipeline/compose.py` over the plates: count-up numbers, the December 31 calendar page, rule cards, the quote
  cards, a mock of Form 8606 with the four lines that matter, the January-to-December timeline, the checklist with ticks, the
  five-year ring, word-timed captions, the chapter name and a progress bar with a notch at every chapter.

## Viral-critic review (strict)
Scored against the playbook in `learnings.md` (payoff number on frame 1, searchable phrase in the title, one question, one
share trigger, no advice).

| Check | Verdict | What was done |
|---|---|---|
| Frame 1 | PASS | "BACKDOOR ROTH IRA", "TAX-FREE, OR 90% TAXABLE?" with an EXAMPLE label, and the December 31 calendar page are on the first frame, before any narration. |
| Hook (first 10 s) | PASS | One sentence with the date, the stake and the most extreme true number of the example. The second sentence is the question the video answers (how it works, who needs it, what keeps it tax-free). |
| Title | PASS | "Backdoor Roth IRA" first (the phrase people search), both years, then the curiosity gap ("the Dec 31 Tax Trap"). 65 characters. |
| Thumbnail | PASS | Eight short words in four lines, readable at phone size, one object (the open back door). The only number is the date. |
| Middle (retention) | RISK, accepted | The "who needs it" block reads four income limits in a row (about 28 s). Kept because that is the searched answer; each number lands on a bar that grows as it is said, and the 2027 shift is new (Nov. 12, 2026). |
| Payoff timing | RISK, accepted | The hook's promise (the December 31 number) is paid off at 2:30 to 3:40, which is late. The trap comes straight after the three steps (it cannot be explained before them), the question sentence at 0:10 tells the viewer it is coming, and the chapter list lets a viewer jump to it. |
| Length | PASS | About 5 minutes; every sentence carries a rule, a number or a step. Left out on purpose (list in `research.md`): the history of the step-transaction worry, the "mega backdoor", state taxes, any waiting period between the steps. |
| Comment trigger | PASS | One-word answer: FRONT, BACK or DECIDING. Same question in the pinned comment. |
| Share trigger | PASS | "Send this to anyone who just rolled a 401(k) into an IRA": the exact person the December 31 rule catches. |
| Trust | PASS | Source line on every data scene; the 2018 quote is labelled informal; the example rate is labelled; "talk to a tax professional before you convert" is on screen and spoken. |
| Re-read in the finishing session | PASS | Script re-read against the sources and the playbook: narration kept as recorded. Frame review of the full build led to fix round 2 (2D only): the two quote cards now show their attribution and the "informal remarks" caveat as they open (they were empty for 4-5 s, and the caveat was on screen only 1.7 s), and three labels that were on screen under 1.6 s were moved earlier. |
| Biggest remaining weakness | Noted | No face and no real-world footage; the channel's one earlier long-form reached very few viewers, so this one leans on search ("backdoor Roth IRA 2026 / 2027") and on year-end timing. |

## Using vidIQ
vidIQ had 0 of 150 credits (resets 2026-12-22), so there were no paid lookups. Metricool analytics for brand 8429668
(read-only) and web searches were used instead; details and what was chosen because of them are at the top of `research.md`.
