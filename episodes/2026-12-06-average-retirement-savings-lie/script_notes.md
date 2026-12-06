# Script notes — 2026-12-06 "Average Retirement Savings Is a Lie (Where Do You Rank?)"

## Title ideas (all ≤70 characters)
1. Average Retirement Savings Is a Lie (Where Do You Rank?) — 56 chars; closest clone of the proven income title
2. $451,100 Average Retirement Savings Is a Lie (Where Do You Rank?) — 65 chars; adds the number (it is the average among families WITH an account, which the thumbnail footer and frame 1 state)
3. Average 401(k) & IRA Balance Is a Lie (Where Do You Rank?) — 58 chars; searchable "401(k)" / "IRA", names exactly what the Fed row measures

## Pinned comment
Which group are you in: no retirement account, under $106K, or over $106K?

## For the editor
- Length: 190 spoken words, 11 sentences. A scratch am_puck read outside the repo (same trim and pause rules as voice.py) came to about 71 s; "Where do you rank" starts at about 12.8 s, the rank payoff at about 41.5 s. The render pipeline was not run.
- reveal_frac values are estimates from that scratch read; tune them against build/timings.json.
- Age ladder: only the two ends are spoken ($48,400 under 35, $670,200 at 55–64) to stay inside the length; 35–44 and 45–54 are on the ladder only.
- "Under a quarter" is spoken; "4.26×" is on screen (compare tag). The "pulled up by the biggest accounts" line comes with the age ladder.
- Pronunciation: Kokoro reads "IRA" as letters only when its clause has three or more words. ", no IRA." comes out as "EER-uh"; "...type plan or IRA." (used here) is read correctly. Re-check build/phonemes.txt if sentence 3 is reworded.
- Scene types used: big_number, compare, statement, title, ladder, end_card only.

### Numbers on screen that need facts / checks / allowed_numbers in spec.json
All verified against numbers.md with pipeline/moneymath.py:
- Facts (Table 3): 54.9, 106.0, 451.1 → `round(451.1 * 1000)` = 451100, `round(106.0 * 1000)` = 106000
- Facts (Box 2, Table A): 48.4, 182.4, 415.8, 670.2; age labels 35, 44, 45, 54, 55, 64
- `round(451.1 / 106.0, 2)` = 4.26; `round(106.0 / 451.1 * 100, 1)` = 23.5 (backs "under a quarter")
- `round(100 - 54.9, 1)` = 45.1; `round(100 - 54.9)` = 45; `round(54.9)` = 55
- `54.9 / 2` = 27.45 (bar value); `round(54.9 / 2)` = 27; `round(100 - 54.9 / 2, 2)` = 72.55 (backs "more than 7 in 10")
- `months_to_target(300, 5, 106000)` = 218; 7% → 193; 9% → 174; `218 // 12` = 18, `218 % 12` = 2; `193 // 12` = 16, `193 % 12` = 1; `174 // 12` = 14, `174 % 12` = 6
- Constants to explain: 401 (plan name), 300 (example deposit), 5 / 7 / 9 (example rates), 7 and 10 ("7 in 10"), 100, 3 (Table 3), 2 (Box 2), 2025, 2026

### Accuracy basis for the two lines that are our own inference
- "Most aren't even close": the median ($106,000) is 23.5% of the average, so at least half of account-holding families hold under a quarter of it (about 72.5% of all families). Safe fallback ending: "and it's misleading."
- "Pulled up by the biggest accounts" (age ladder): a general property of averages. No medians by age are stated anywhere.
- The rank is by retirement-account balance only (401(k)-type plans and IRAs); pensions and other assets are not counted, and the Fed's unit is the family, so viewers compare their household total. The ladder detail and tag say this; the narration says "ranked by account balance".
