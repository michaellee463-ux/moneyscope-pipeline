# Every number on screen, and where it comes from (test, Dec 7, 2026)

All on-screen strings live in `spec.json` → `scenes`; `pipeline/verify.py` checks every number in them against the sourced
facts and computed checks (304 numbers checked, 95 sourced/computed values; the count includes the upload copy). Full source list with URLs: `research.md`.
Counters that build on screen show intermediate values while they run; only their final value is a data point.

| scene (time) | number on screen | what it is | source |
|---|---|---|---|
| hook (0.0–4.1) | 755,000 | Fidelity 401(k) accounts holding $1 million or more, Sept 30, 2026 | Fidelity Q3 2026 retirement analysis; count reported by Money, Nov 23, 2026 |
| hook | 3,302 (label: BILLIONAIRES · WORLDWIDE · UBS COUNT) | billionaires in UBS's 2026 count (47 markets); Forbes counts 3,428 and Altrata 3,795 (description only) | UBS Billionaire Ambitions Report 2026 (Dec 3, 2026) |
| hook | 401(k) | plan name | — |
| accounts (4.1–11.5) | counter 0 → 755,000 | same Fidelity count | as above |
| accounts | $1 MILLION+ | the account threshold | Fidelity / Money |
| accounts | SEPT 30, 2026 | date of the count | Fidelity / Money |
| accounts | 1 GOLD BAR = 1,000 ACCOUNTS | the 3D field has 755 bars: 755,000 ÷ 1,000 | our math |
| stairs (11.5–18.6) | AGE 58 | average age of a Fidelity 401(k) millionaire | Money, Nov 23, 2026 (Q3 2026) and Sept 9, 2026 (Q2 2026), quoting Fidelity |
| stairs | 25 YEARS OF SAVING; YEAR 1…25 counter; 25 steps | average time they had been saving (June 30, 2026 data) | Money, Sept 9, 2026, quoting Fidelity (also Bloomberg, Sept 3, 2026) |
| stairs | ~17% OF PAY | average employee savings rate of these account holders (17.3% in Q2 2026) | Money, Nov 23 and Sept 9, 2026, quoting Fidelity |
| stairs | ~26% WITH EMPLOYER MONEY | same, including employer contributions (25.8% in Q2 2026) | same |
| stairs, question | $1 MILLION | label on the single gold cube | — |
| survey (18.6–29.5) | 10,000 | millionaires surveyed ("over 10,000") | Ramsey Solutions, National Study of Millionaires (fielded Nov 17, 2017 – Jan 31, 2018) |
| survey | 79% | said they received no inheritance | Ramsey Solutions |
| survey | 8 IN 10 | invested in their company's 401(k) | Ramsey Solutions |
| survey | 100 FIGURES = 100% | how to read the 3D crowd (79 green, then 80 gold) | our graphic |
| careers (29.5–33.6) | TOP 5 | five careers listed by the study, in its order | Ramsey Solutions |
| caution (33.6–43.1) | $3 MILLION+ | who was surveyed: at least $3M in investable assets | Bank of America Private Bank, 2024 Study of Wealthy Americans (1,007 respondents) |
| caution | 25% / 43% / 32% | self-made / head start / legacy wealth | Bank of America Private Bank 2024 |
| caution | ONLY 1 IN 4 | 25% = 1 in 4 (100 ÷ 25) | our math on the Bank of America figure |
| scale (44.7–50.0) | $1 BILLION = 1,000 × $1 MILLION; counter 1 → 1,000 | arithmetic; the 3D block is 10 × 10 × 10 cubes | our math |
| scale | counter 0 → 3,302; BILLIONAIRES WORLDWIDE; UBS COUNT, 2026 | billionaires counted by UBS | UBS Billionaire Ambitions Report 2026 |
| ubs (50.0–54.9) | 2,301 | self-made billionaires | UBS 2026 |
| ubs | 1,001 | multi-generational ("family fortunes") billionaires | UBS 2026 |
| ubs | ABOUT 7 IN 10 / ABOUT 3 IN 10 | 2,301 ÷ 3,302 = 69.7%; 1,001 ÷ 3,302 = 30.3% | our math on UBS |
| ubs | 62% ALTRATA · 70% UBS · 71% FORBES 400 | self-made share by source (definitions differ) | Altrata Billionaire Census 2026 (62.0%); UBS (69.7% → 70%); Forbes 400, Sept 2026 (71%) |
| stakes (54.9–59.7) | 38.0% / 34.5% / 25.8% / 1.7% | public company stakes / private company stakes / liquid assets / real estate & luxury, share of the average billionaire's assets | Altrata Billionaire Census 2026 (2025 data) |
| stakes | ABOUT 73% | stakes in listed or private companies ("Some 73%" in the report; 38.0 + 34.5 = 72.5) | Altrata 2026 |
| paths (59.7–67.6) | $500 A MONTH FOR 40 YEARS; 5% → $763K · 7% → $1.31M · 9% → $2.34M | labelled example, not a forecast: end-of-month deposits, monthly compounding, before fees, taxes and inflation ($240,000 put in) | our math (`pipeline/moneymath.fv_monthly`) |
| source tags | 2026, Q3 2026, Q2 2026, Nov 23 2026, Dec 3 2026, 2017–2018, 2024, 1,007, $3M+, 2025 data | dates and sample sizes of the sources | the sources themselves |
| captions | 755,000; $1 million; 58; 25 years; 17%; 10,000; 79%; 8 in 10; 401(k); 1 in 4; 1,000; 3,302; 7 in 10; 3 in 10; 73% | the spoken numbers as numerals | as above |

Bar and column heights are in proportion to the numbers they show (2,301 : 1,001; 38.0 : 34.5 : 25.8 : 1.7), from a zero baseline.
The staircase has 25 equal steps on purpose: it shows years, not account balances.
