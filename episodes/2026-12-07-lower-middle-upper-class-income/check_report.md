# Independent fact-check (step B): MoneyScope Short, 2026-12-07

"What Income Is Middle Class? $58K–$175K (Where Do You Rank?)"

Checked on 2026-12-07, about 07:20 ET, by a Fable 5.2 max agent that had not seen how the video was made. Verdict formed from
`video.mp4`, `thumbnail.jpg`, `script.md` and `copy.md` only; `research.md`, `spec.json`, `qc.md` and `README.md` were opened
afterward, only to compare.

Files checked (sha256):
- `video.mp4` b1651b65a63f9b3db02dbbe08a7a1f0f2c04a5a2c975ecba267e7cfc10a83f99
- `thumbnail.jpg` a3b0b54c6a5f222accb2f6d0f26115cef93c91496f53870d94674fc93ed2aa6d
- `copy.md` 504748323ded9f5f27997023f95a044246090267d6044216c0f255acdfc823f9
- `script.md` 077423a250b3274d4421d16dff69a4710b13a5eaa89b18bddd9a72e3360653ea

## VERDICT = FIX NEEDED (copy-only, no re-render)

The video and the cover pass: every spoken and on-screen number matches a primary source I opened myself, the math is right,
the charts labelled "to scale" are to scale, the narration is complete and the length is in range. Two sentences in the
YouTube description are wrong or misleading and must be changed before posting. `video.mp4` and `thumbnail.jpg` do not change.

### Fix 1 (required, copy-only): the description calls an older Pew figure "Pew's latest"

- Where: YouTube description, 5th bullet ("Household size moves the lines..."). Source text is in `scenes.py` line 272, which
  feeds `spec.json` `metadata.description` and `copy.md`.
- What is wrong: it says "Pew's latest middle-income range for a household of three is about $63,500 to $190,500 (2024 data)".
  That range is from Pew's March 25, 2026 fact sheet (2024 American Community Survey). Pew published a newer one on
  October 14, 2026, in "Americans' Views of Economic Inequality, Its Causes and Who Should Fix It": **$66,700 to $200,000** for
  a household of three (2024 income, 2025 Current Population Survey ASEC, in 2024 dollars). The build's research did not find
  this report.
- Sources (each opened in this check; the figure was read in three places):
  - Methodology: https://www.pewresearch.org/social-trends/2026/10/14/economic-attitudes-methodology/
    "In the 2025 ASEC, a middle income household with three people has an income between $66,700 and $200,000 (in 2024 dollars)."
  - Report PDF, page 11: https://www.pewresearch.org/wp-content/uploads/sites/20/2026/10/ST_2026.10.13_economic-attitudes_report.pdf
    "In 2024, a family of three would be "middle income" with an income between $66,700 and $200,000."
  - Chapter page (text version): https://www.pewresearch.org/social-trends/2026/10/14/trends-in-income-and-wealth-inequality-2026/markdown
- Replace the bullet with (numbers checked in Python: 66,700 x sqrt(1/3) = 38,509; 66,700 x sqrt(4/3) = 77,019):

  > • Household size moves the lines. Pew's March 2026 analysis (2024 American Community Survey data) puts the middle-income range for a household of three at about $63,500 to $190,500. With Pew's size adjustment, middle income starts near $37,000 for one person, $52,000 for two, $73,000 for four and $82,000 for five; upper income starts near $110,000, $156,000, $220,000 and $246,000. A newer Pew report (October 14, 2026), using the Current Population Survey (the survey behind the Census Bureau's income report), puts the 2024 range for three people higher, at $66,700 to $200,000; on that range the lines would start near $38,500 for one person and $77,000 for four

- Add one line to the "Sources:" block, before "Not financial advice.":

  > Pew Research Center, "Americans' Views of Economic Inequality, Its Causes and Who Should Fix It," October 14, 2026: middle-income range of $66,700 to $200,000 for a household of three (2024 income); see its methodology: https://www.pewresearch.org/social-trends/2026/10/14/economic-attitudes-methodology/

### Fix 2 (required, copy-only, same edit): the reason given for Pew's higher range is wrong

- Where: YouTube description, "How the math works" paragraph (`scenes.py` line 285).
- What is wrong: "Pew's own figures ... come from a different Census Bureau survey and year, the 2024 American Community Survey,
  which is why its range for a household of three is higher." An earlier year would normally make a range lower, not higher,
  and the survey is not the reason either: in the same survey and year (CPS ASEC, 2024 income) two-thirds of the Census Bureau's published median
  ($83,730, https://www.census.gov/library/publications/2025/demo/p60-286.html) is $55,820, while Pew's three-person line is
  $66,700. The gap comes from Pew's size adjustment scaled to three people.
- Replace that sentence with:

  > Pew's own figures adjust for household size (income divided by the square root of the number of people, then scaled to a household of three) and are for 2024, so they are not directly comparable with the all-sizes range above.

After both fixes the description is 4,642 characters (4,656 bytes), still ends with the sources and "Not financial advice.",
and has no "<" or ">". The new numbers ($66,700, $200,000, $38,500, $77,000) need entries in `spec.json` facts/checks so
`pipeline/verify.py` passes; rebuild the metadata without re-rendering and confirm the two sha256 values above are unchanged.
Record the October 2026 Pew source in `research.md`.

### Optional (not required to post)

- TikTok caption: it is accurate as written. For the same transparency, "(MoneyScope math from Pew's range for a household of
  three, which uses data for 2024)" could become "(MoneyScope math from Pew's March 2026 range for a household of three, 2024
  data; Pew's October 2026 report, from a different survey, puts these lines about 5% higher)". Caption would be 1,286 characters.
- Video, 34.6 to 45.3 s (household-size scene): it shows $37,000 and $73,000 with the on-screen source "Pew Research Center,
  2024 data: middle income starts near $63,500 for a household of three". That statement is true (Pew's March 2026
  methodology) and it is the same Pew analysis as the 30 / 52 / 18 split in the scene before it, so I do not require a
  re-render. If the video itself should carry Pew's newest figure, the values would be $38,509 (about $38,500) for one person
  and $77,019 (about $77,000) for four, from $66,700; that needs new narration for sentence 5 and a re-render of that scene,
  and another fact-check round.

## What I verified, and where

Census Bureau and Pew pages were opened with WebFetch (curl to census.gov is blocked by the workspace proxy). All arithmetic
was re-run in Python.

| Claim in the video / copy | Source value | Result |
|---|---|---|
| Median household income 2025: $87,460; up 2.6% from 2024; highest on record | Census P60-289 (Sept. 15, 2026): "$87,460, an increase of 2.6 percent from the 2024 estimate of $85,210"; "highest on record dating back to 1967". Also Census press release CB26-151 and the Census story page | Correct |
| Two-thirds = $58,307; double = $174,920; "about $58,000 to $175,000"; "$58K–$175K" | 87,460 x 2/3 = 58,306.67; x 2 = 174,920 | Correct |
| Census Bureau draws no class lines | census.gov: "The Census Bureau does not have an official definition of the "middle class,"" | Correct |
| Pew rule: middle income = two-thirds to double the median | Pew (May 31, 2024 report; March 2026 methodology; Oct. 2026 report): two-thirds to double the national median, after adjusting incomes for household size | Correct; the size adjustment is disclosed on screen ("Not adjusted for household size or local costs") |
| Pew's count: about half middle (52%), 3 in 10 lower (30%), about 2 in 10 upper (18%), adults, 2024 | Pew chart "Income class, % of adults in each income tier", 2024: 30 / 52 / 18 (2024 ACS). Read on the report page and on the chart page | Correct; still Pew's newest tier shares (the Oct. 2026 report gives none) |
| Pew three-person range $63,500 to $190,500 (2024 data) | Pew March 2026 methodology PDF: "In 2024, the national middle-income range was about $63,500 to $190,500 annually for a household of three." | Correct as a quote; NOT Pew's latest (Fix 1) |
| Square-root size method | Pew 2024 methodology: adjusted income = income / (household size)^0.5, scaled by 3^0.5 | Correct |
| One person about $37,000; family of four about $73,000 | 63,500 x sqrt(1/3) = 36,662; 63,500 x sqrt(4/3) = 73,323 | Correct as labelled (MoneyScope math from Pew's March range) |
| Description: $52,000 (2), $82,000 (5); upper $110,000, $156,000, $220,000, $246,000 | 51,848; 81,978; 109,985; 155,543; 219,970; 245,934 | Correct |
| About 1 in 10 Americans below the official poverty line; 10.2%, 34.5 million | Census P60-290 (Sept. 15, 2026): "fell 0.5 percentage points to 10.2 percent"; "34.5 million people in poverty in 2025" | Correct |
| Top tenth of households makes over $261,000 ($261,300); 10th percentile $20,010; about 13 times | P60-289 report text: "income at the 90th percentile ($261,300) was 13 times higher than income at the 10th percentile ($20,010)"; ratio 13.06. Second source: Axios, Sept. 16, 2026 | Correct |
| Fifths: 3.0 / 8.2 / 13.9 / 22.5 / 52.4%; top 5% 23.5% | P60-289 Figure 3 and report text ("lowest quintile received 3.0 percent", "highest quintile received 52.4 percent", "top 5 percent ... 23.5 percent"); shares sum to 100.0 | Correct |
| Historical Income Table H-1 has the dollar cutoffs for each fifth | Census: "Table H-1. Limits for Household Income Quintiles and Top 5 Percent of Households" | Correct |
| Source dates and report numbers (P60-289, P60-290, Sept. 15, 2026; Pew Mar. 25, 2026; Pew May 31, 2024) and all four URLs | Opened each | Correct |

Could not open: the Census .xlsx tables (WebFetch returns binary). No number in the video depends on them.

## Framing, hook, title, cover

- "Middle class" framing: honest. Frame 1 carries "BY ONE WIDELY USED YARDSTICK" and the line "the Census Bureau defines no
  classes"; the narration says at 11 s that the Census Bureau draws no class lines and names Pew at 20 s. Pew itself uses
  "middle class" and "middle income" interchangeably.
- Derived numbers are labelled on screen: "Rule: Pew Research Center · applied to the Census Bureau's 2025 median by
  MoneyScope · Not adjusted for household size or local costs" (19.7 to 27.6 s) and "Other sizes: MoneyScope math with Pew's
  square-root size adjustment" (34.6 to 45.3 s). Years are labelled: Census 2025, Pew 2024.
- The $58,307 to $174,920 range is lower than Pew's own three-person range because it is not size-adjusted. By Pew's own
  method it is the line for a household of about 2.3 to 2.5 people (3 x (58,307 / 66,700)^2 = 2.3; with 63,500, 2.5), so it
  is a fair "all sizes together" figure. The video does not claim that 52% of households fall inside that range.
- Title and hook: the answer is given at once and is the labelled figure; "(Where Do You Rank?)" is delivered (tiers, poverty
  line, bottom and top tenth, fifths). Not clickbait.
- Cover "NEW CENSUS DATA / LOWER, MIDDLE OR UPPER CLASS?": acceptable. The median is from the newest annual Census release
  and the video says in its first 20 seconds that the class lines are Pew's rule.
- No advice, no picks, no return claims. "Not financial advice." is on the end card.

## Drawings labelled "to scale" (measured on frames from the final video)

- Rule bars (26.8 s): 214 / 322 / 643 px. Ratios 0.665 and 1.997; data 0.667 and 2.000. To scale.
- Ring (34.3 s), after correcting for the tilt: middle 0 to 187 degrees (data 187.2), lower/upper boundary at about 294
  degrees (data 295.2). Shares read back as about 52 / 30 / 18. To scale. The near and far ring bands are both 130 px, so the
  view is orthographic.
- Towers (55.5 s): front-face heights 44.5 / 209 / 634 px. Linear in the data (slopes agree within 0.3%), with a constant
  offset of about 5 px at the edges. To scale.
- Fifths (63.5 s): front-face heights 23 / 75 / 133 / 217 / 519 px. Linear in the data (9.8 to 10.2 px per point between
  neighbouring bars), with a constant offset of about 7 px from the bevelled edges. To scale.
- The code confirms this: all four charts use an orthographic camera and sizes of `full * value / vmax` (ring angles
  `2*pi*value/100`). Because the top faces are visible, the smallest tower and bar look a little taller than their
  proportional height; the geometry is correct and the effect understates the gaps rather than exaggerating them.
- The opening podium, the row of houses and the pawns carry no scale claim. Pawn counts are right (10 with 1 marked; 1 and 4).
- Count-up numbers pass through intermediate values for about 1 s (for example $86,391 at 16.4 s, 38% at 29 s) and then hold
  the correct value. The hook number does not count up.

## Narration, pronunciation, length

- ffprobe: 72.78 s (rule 61.0 to 75.0), 1080x1920, 30 fps, H.264 High, yuv420p, AAC 48 kHz stereo, 2,183 frames, decodes
  without errors. Loudness -16.0 LUFS, true peak -1.5 dBFS.
- Narration matches the script: I synthesized each of the 10 sentences again with Kokoro am_puck at speed 1.0 and
  cross-correlated it with the video's audio. Whole-sentence correlation 0.95 to 0.97, each at the time listed in `script.md`.
- Not cut off: the last 0.8 s of each sentence is present (correlation 0.90 to 0.98; for sentence 5 the last spoken half
  second is 0.95). The last word ends at 69.94 to 69.98 s and the music fades for 2.8 s after it. Each sentence is one
  synth batch.
- Pronunciation: the phonemes in `script.md` are identical to what the Kokoro tokenizer produces for the spoken text (10 of
  10), 188 words. Read through: "Pew" pjˈuː, "used" jˈuːzd, "two-thirds", "median", "Bureau", "poverty", "MoneyScope" as
  "money scope", all numbers. No mispronunciation.
- Burned-in captions match the narration in every scene; numbers are written as words in the spoken text and as numerals on
  screen. Both questions are wh-questions; the CTA is last.

## Copy

- Title 60 characters. Description ends with Sources, then "Not financial advice."; hashtags come before the sources.
- TikTok caption 1,204 characters, has the hook line, the key number with source and year, a wh-question, the YouTube line,
  six hashtags (the three required ones, no #shorts), a Source line, and ends with "Not financial advice.".
- Every number in the title, description, TikTok caption and pinned comment was checked against the table above. The only
  errors are Fix 1 and Fix 2.

## Limits of this check

- No speech-to-text was available (installing one was not permitted in this session), so the narration was verified by
  re-synthesis and correlation rather than by transcription.
- Pew does not state which year's dollars its March 2026 range is in. The video calls it "2024 data", which is safe.

## Compared with the build's own notes (after the verdict)

- `research.md` quotes the same Census and Pew figures I found; no disagreement on any number in the video.
- `research.md` lists Pew's March 2026 range as Pew's figure and does not mention the October 14, 2026 report. That is the
  origin of Fix 1.
- `qc.md` duration, loudness, peak and checksums agree with my measurements.
