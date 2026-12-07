"""Writes the reading copies for this episode from spec.json + measured timings: script.md, research.md, copy.md.
(numbers.md, TEST_NOTE.md and qc_report.md are written by hand / by tools/report.py.)

Usage: python make_docs.py <episode_dir>
"""
import json
import sys
from pathlib import Path

EP = Path(sys.argv[1]).resolve()
sys.path.insert(0, str(EP / "tools"))
from timeline import Timeline  # noqa: E402

TL = Timeline(EP)
spec = TL.spec
m = spec["metadata"]
S = TL.S
n_words = sum(len(s["say"].split()) for s in spec["sentences"])

# ------------------------------------------------------------------ script.md
L = [f"# Script — {m['youtube_title']}\n",
     "**UNPOSTED TEST (Dec 7, 2026), waiting for Michael's approval.** Topic given by Michael: which path made the most "
     "millionaires according to real data, then the same for billionaires.\n",
     f"- {len(S)} sentences, {n_words} spoken words, narration {S[-1]['end']:.2f} s, video {TL.duration:.2f} s (limit for this test: 61.0–75.0 s).",
     "- Voice: Kokoro am_puck, speed 1.0. Spoken text writes every number as words; captions use numerals.",
     "- Questions are wh-questions only (which / how / which). No advice, no picks, no promises: \"Neither is guaranteed.\"\n",
     "## Narration (what is said) and captions (what is burned in)\n",
     "| # | time | kind | spoken | caption |", "|---|---|---|---|---|"]
for s, st in zip(spec["sentences"], S):
    L.append(f"| {st['i']} | {st['start']:.2f}–{st['end']:.2f} | {s['kind']} | {s['say']} | {s['caption']} |")
L.append("\n## Storyboard (3D scene + on-screen text)\n")
SB = {
 "hook": "3D: green 25-step staircase rising to one small gold cube ($1M); beside it a block of 1,000 gold cubes ($1B); a small figure at the foot of the stairs; slow camera orbit. Light wave runs up the stairs on \"millionaires\", the big block glows on \"billionaires\". Text on frame 1: WHICH PATH? + 755,000 / 3,302 with labels and leader lines.",
 "accounts": "3D: 755 gold bars pop up row by row while a low camera rises over the field (1 bar = 1,000 accounts). Counter builds 0 → 755,000 and lands as the number is spoken.",
 "stairs": "3D: chase camera follows the figure up 25 equal steps (one hop per year, steps turn green behind it) to the $1M cube. YEAR 1…25 counter rides above the figure; AGE 58, 25 YEARS OF SAVING, PUTS IN ~17% OF PAY appear on their spoken words. Steps are equal on purpose: no balance curve is implied.",
 "survey": "3D: 100 figures = 100% of those surveyed; orbiting camera. 79 turn green on \"seventy-nine percent\" (inherited nothing); reset; 80 turn gold on \"eight in ten\" (company 401(k)).",
 "careers": "3D: five equal rows of a stand; one figure pops in per spoken career, in the source's order (no ranking implied). Labels sit on the 3D rows.",
 "caution": "3D: same 100 figures from above; colours drain on \"Caution\". Red CAUTION stamp + SELF-REPORTED SURVEY + who sells what. Then the Bank of America split: 25 green / 43 gold / 32 red, legend with definitions, ONLY 1 IN 4; the 25 hop.",
 "question": "3D: close-up of the $1M cube and the figure at the top of the stairs; camera starts to pull back. Text: HOW DO BILLIONAIRES GET THERE?",
 "scale": "3D: camera swings out while 1,000 cubes rain down layer by layer into one block (counter 1 → 1,000: $1 BILLION = 1,000 × $1 MILLION), next to the staircase and the single $1M cube for scale. Then 3,302 counts up (UBS).",
 "ubs": "3D: two columns grow from the floor, heights in proportion: 2,301 self-made (green) vs 1,001 family fortunes (gold); ten figures in front, 7 green and 3 gold. Note line shows the three sources side by side (62% / 70% / 71%).",
 "stakes": "3D: a stacked column drops in block by block: 38.0% public company stakes, 34.5% private company stakes, 25.8% liquid assets, 1.7% real estate & luxury. Bracket + ABOUT 73% on the two company-stake blocks.",
 "paths": "3D: wide crane shot of both paths; figures keep climbing the stairs; a small storefront pops up in front of the $1B block on \"owning a business\". Text: MILLIONAIRE PATH / BILLIONAIRE PATH, the labelled example ($500 a month for 40 years at 5 / 7 / 9%), then the red banner NEITHER IS GUARANTEED.",
 "end": "3D: camera keeps rising. Text: WHICH PATH ARE YOU ON? + FOLLOW MONEYSCOPE. Tag: Not financial advice. About 3 s of music after the last word (measured: 3.08 s).",
}
L.append("| scene | time | what happens | source tag on screen |")
L.append("|---|---|---|---|")
for sc in spec["scenes"]:
    a, b = TL.SCENES[sc["id"]]
    L.append(f"| {sc['id']} | {a:.2f}–{b:.2f} | {SB[sc['id']]} | {sc.get('tag', '') or '—'} |")
L.append("""
## Viral-critic review (done on the script and storyboard before any rendering)

Verdict: PASS after the changes below. Strict notes that were acted on:

1. **Hook.** One compound wh-question plants both loops (millionaires now, billionaires later) in 4 s; frame 1 already shows the title, both headline numbers and the 3D scene, so nothing waits for a fade-in. Both headline numbers (755,000 and 3,302) are on screen from frame 1; 755,000 is spoken from 5.5 s to 7.3 s.
2. **No dead air.** Every scene has motion tied to a spoken word (bars, hops, colour sweeps, falling cubes, growing columns). The 755,000 counter starts on "At Fidelity alone" so the screen is never empty.
3. **Honesty beat kept in.** The Ramsey survey is the most-quoted source for "self-made millionaires", so its weakness is said out loud ("self-reported") and shown ("from a company that sells financial courses"), followed by a study that found a very different share. A critic would cut 9 s here for pace; it stays, because the brief says to show where studies disagree.
4. **No overclaiming.** "Made the most" is answered with what the data can show: account counts at one firm and what surveyed millionaires say they did. The script says "the common millionaire path", not "the way to become a millionaire", and ends "Neither is guaranteed."
5. **Cut for accuracy:** "largest survey of millionaires ever" (Ramsey's own claim, unverifiable); ranking numbers on the careers list (the source gives a list, not a ranking); any total count of U.S. millionaires (sources disagree by definition); any Forbes dollar figures.
6. **Wording fixed after the speech-recognition check:** "seven hundred fifty-five thousand four oh one k accounts" was heard as "755,401 accounts" → "workplace retirement accounts"; "company four oh one k." → "company four oh one k plan."
7. **Retention risk that remains:** the middle (18–43 s) is survey talk; it is carried by the 100-figure colour changes and the CAUTION stamp. If the test is approved and posted, watch the retention graph there first.
""")
(EP / "script.md").write_text("\n".join(L) + "\n")

# ------------------------------------------------------------------ research.md
R = ["# Research and sources — millionaire and billionaire paths (test, Dec 7, 2026)\n",
     "Every figure below was opened this run (WebFetch on the page or PDF named; the workspace proxy blocks direct downloads from "
     "these sites, so no raw data files were downloaded). Latest editions as of December 2026. Numbers are used on screen only if "
     "they are in this list or computed from it in `spec.json` → `checks` (enforced by `pipeline/verify.py`).\n",
     "## Facts used\n"]
for i, f in enumerate(spec["facts"], 1):
    R.append(f"{i}. **{f['claim']}**\n   - value(s): {f['value']}\n   - source: {f['source']}\n   - {f['url']}")
R.append("\n## Our math (run in code)\n")
for c in spec["checks"]:
    R.append(f"- `{c['expr']}` = {c['expect']} — {c['why']}")
R.append("""
## Where the studies disagree, and their weaknesses (said in the video or its description)

- **Fidelity 401(k) millionaires (755,000 on Sept 30, 2026).** Counts *accounts* at one provider, not people and not all U.S. millionaires. One person can hold several accounts; millionaires with money elsewhere are not counted. Fidelity's Q3 2026 press release text does not print the count; Fidelity gave it to Money (Nov 23, 2026). I found no second outlet for the Q3 figure. It is consistent with the Q2 record of 769,000 (Money Sept 9, 2026; Bloomberg Sept 3, 2026) and with the roughly 2% fall in average balances. Fidelity is a retirement-plan provider, so it has an interest in the "save steadily in your plan" story; the numbers are still counts from its own books.
- **"Has been saving for 25 years" and "puts in about 17% of pay"** are averages for those accounts at one point in time (25 years: Q2 2026; age 58 and about 17% / 26% with employer money: Q3 2026). They do not mean every account holder saved 17% for 25 years, and they describe people who got there (survivorship), not everyone who tried. The staircase therefore has equal steps and shows no balance curve.
- **Ramsey Solutions, National Study of Millionaires (79% inherited nothing; 8 in 10 used a company 401(k); top five careers).** Self-reported online survey, fielded Nov 17, 2017 – Jan 31, 2018, by a company that sells financial courses, books and coaching and refers investors to paid partners. Sample drawn from a third-party panel plus Ramsey's own audience; no margin of error published; the page does not define the millionaire threshold. It is old (2017–18) but still the latest edition. The video says "self-reported" aloud and shows who published it.
- **Bank of America Private Bank, 2024 Study of Wealthy Americans (25% / 43% / 32%).** 1,007 people with at least $3 million in investable assets, so a richer group than "millionaires"; the narration says "multimillionaires". Also self-reported. This is the 2024 edition: the 2026 edition (June 2026) does not publish this split, so the latest edition that has it was used and the year is on screen. Bank of America sells wealth management.
- **Why 79% and 25% are not a contradiction in terms, but point the same way of caution:** Ramsey asks "did you receive any inheritance"; Bank of America's "self-made" also requires a middle-class or poor upbringing. Different questions, different groups. The honest summary is: most surveyed millionaires say they did not inherit their money, and a head start is still common among the very wealthy.
- **Billionaires, self-made share: 62% (Altrata) vs about 70% (UBS: 2,301 of 3,302) vs 71% (Forbes 400, U.S. only).** Definitions differ: Altrata has a middle group "inherited and self-made" (30.2%) and "fully inherited" 7.8%; UBS splits only into self-made and multi-generational and does not define the terms or give a data cut-off date in the report; Forbes scores its own list. Counts differ too: UBS 3,302 (47 markets), Forbes 3,428 (March 2026), Altrata 3,795 (2025 data). All three are shown side by side on screen. UBS and Altrata sell services to the wealthy.
- **"About 73% of the average billionaire's wealth is stakes in companies"** is Altrata's own sentence; its chart values are 38.0% public + 34.5% private = 72.5%. Altrata's holdings estimates are modelled, not audited.
- **Causation.** None of these sources shows that doing X *causes* wealth. The video describes what people who are already wealthy report or hold. The closing line says "Neither is guaranteed" and the example is labelled EXAMPLE, NOT GUARANTEED.

## Looked at, not used on screen

- Federal Reserve, Survey of Consumer Finances 2025 (report of Oct 9, 2026), Table 2: median net worth of the 75th–89.9th percentile group is $1,267,500, so more than about 1 in 6 U.S. families has a net worth above about $1.27 million (used in the description only). The report has no inheritance table; the microdata could not be downloaded here.
- Third-party analysis of the SCF 2025 microdata (inheritance received by wealth group) and Fed staff paper FEDS 2025-097 (2022 SCF): seen, not used, because I could not check the microdata myself.
- UBS Global Wealth Report 2026: no usable U.S. millionaire total in the pages I could open.
- Forbes World's Billionaires 2026 (3,428) and Altrata's count (3,795): kept in the facts list to show the range; only the UBS count is spoken.
- Spectrem, Northwestern Mutual, Fidelity Millionaire Outlook: no 2026 edition with a path breakdown could be opened; not used.

## Could not verify / limits of this run

- The 755,000 figure rests on one outlet quoting Fidelity (see above).
- Source pages were read through WebFetch (a page-to-text reader); key numbers were fetched twice. Direct file downloads from ubs.com, federalreserve.gov, altrata.com, forbes.com, fidelity.com and ramseysolutions.com were refused by the workspace proxy.
- vidIQ had 0 credits (resets Dec 22, 2026), so no vidIQ lookups shaped the title; see copy.md.
""")
(EP / "research.md").write_text("\n".join(R) + "\n")

# ------------------------------------------------------------------ copy.md
th = spec["thumbnail"]
C = ["# Upload copy — NOT POSTED (test for Michael's approval, Dec 7, 2026)\n",
     "Nothing here has been scheduled or published. No Metricool post was created and posted.md has no row for this video.\n",
     "## YouTube title\n", m["youtube_title"], f"\n({len(m['youtube_title'])} characters)\n",
     "Alternative with more careful wording (\"did ... take\" describes what people did; \"made\" can be read as cause), same length: "
     "Which Path Did Most Millionaires Take? (Billionaires Took Another)\n",
     "## YouTube description\n", "```", m["description"], "```\n",
     "## YouTube tags\n", ", ".join(m["youtube_tags"]), "\n## Hashtags\n", " ".join(m["hashtags"]),
     "\n## TikTok caption\n", "```", m["tiktok_caption"], "```",
     f"\n({len(m['tiktok_caption'])} characters; no #shorts on TikTok, per the standards)\n",
     "## Pinned-comment question\n", m["pinned_comment"],
     "\n## Thumbnail (thumbnail.jpg, 1080x1920)\n",
     f"{th['kicker']} / {th['title']} / {th['left_num']} {th['left_lab']} / {th['right_num']} {th['right_lab']} / {th['footer']}",
     "\n## How vidIQ and analytics shaped this\n", m["using_vidiq"]]
(EP / "copy.md").write_text("\n".join(C) + "\n")
print("script.md, research.md, copy.md written")
