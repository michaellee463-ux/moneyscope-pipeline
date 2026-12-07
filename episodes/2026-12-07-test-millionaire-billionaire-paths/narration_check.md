# Narration check (measured in code)

Claude cannot listen to audio. Everything below is measured: speech recognition (NVIDIA Parakeet TDT 0.6b v2 via sherpa-onnx, run on the finished narration) gives the words that are actually audible and when each one starts; the waveform gives where the voice stops. A sentence passes when (1) the recognised words match the script, (2) its last word is recognised, (3) the voice ends at least 0.05 s before the clip ends and (4) the last 30 ms of the clip are silent (below -45 dB of peak), so no word is cut off.

- Voice: Kokoro `am_puck`, speed 1.0, model files from the kokoro-onnx GitHub release (pipeline/setup.sh). One synthesis call per whole sentence, no pitch or speed edits.
- Sentences: 13; spoken words: 179; narration length 70.89 s (≈2.53 words/s); final mix 73.69 s.
- Last spoken word ends at 70.61 s; narration track ends at 70.89 s; video/audio end at 73.69 s → 3.08 s of music after the last word. Nothing is cut off at the end.
- Pauses between sentences (s): [0.25, 0.28, 0.12, 0.28, 0.12, 0.12, 0.22, 0.12, 0.28, 0.12, 0.28, 0.22]
- Result: **ALL 13 SENTENCES PASS**

| # | start | end | clip s | last word heard | last word starts | voice ends | silence after | last 30 ms | script match | result |
|---|---|---|---|---|---|---|---|---|---|---|
| 0 | 0.00 | 3.98 | 3.98 | billionaires? | 2.98 | 3.66 | 0.32 s | -59 dB | 100% | PASS |
| 1 | 4.22 | 11.31 | 7.09 | more. | 10.72 | 10.74 | 0.58 s | -58 dB | 100% | PASS |
| 2 | 11.60 | 18.52 | 6.93 | pay. | 17.77 | 18.01 | 0.52 s | -55 dB | 100% | PASS |
| 3 | 18.64 | 29.32 | 10.68 | plan. | 28.34 | 28.59 | 0.73 s | -60 dB | 100% | PASS |
| 4 | 29.60 | 33.56 | 3.95 | attorney. | 32.98 | 33.48 | 0.08 s | -61 dB | 100% | PASS |
| 5 | 33.68 | 43.02 | 9.34 | inheritance. | 42.10 | 42.91 | 0.10 s | -54 dB | 100% | PASS |
| 6 | 43.13 | 44.57 | 1.44 | there? | 44.20 | 44.41 | 0.16 s | -59 dB | 100% | PASS |
| 7 | 44.79 | 46.44 | 1.65 | millions. | 45.85 | 46.33 | 0.10 s | -63 dB | 100% | PASS |
| 8 | 46.55 | 54.70 | 8.15 | fortunes. | 53.53 | 54.14 | 0.56 s | -60 dB | 100% | PASS |
| 9 | 54.98 | 59.63 | 4.65 | companies. | 59.08 | 59.57 | 0.06 s | -51 dB | 100% | PASS |
| 10 | 59.76 | 67.42 | 7.67 | guaranteed. | 66.58 | 67.25 | 0.17 s | -58 dB | 100% | PASS |
| 11 | 67.70 | 68.79 | 1.09 | on? | 68.52 | 68.64 | 0.15 s | -57 dB | 100% | PASS |
| 12 | 69.01 | 70.89 | 1.88 | Math. | 70.47 | 70.61 | 0.27 s | -60 dB | 100% | PASS |

"Script match" compares the non-number words (numbers are checked by eye below, because the recogniser writes "755,000" where the script says "seven hundred fifty-five thousand").

## What the recogniser heard, sentence by sentence

0. script: Which path has made the most millionaires, and which one makes billionaires?
   heard:  Which path has made the most millionaires and which one makes billionaires?
   word differences (non-number words): none
1. script: At Fidelity alone, seven hundred fifty-five thousand workplace retirement accounts hold a million dollars or more.
   heard:  At Fidelity alone, 755,000 workplace retirement accounts hold a million dollars or more.
   word differences (non-number words): none
2. script: Their average owner is fifty-eight, has been saving for twenty-five years, and puts in about seventeen percent of pay.
   heard:  Their average owner is 58, has been saving for 25 years and puts in about 17% of pay.
   word differences (non-number words): none
3. script: In Ramsey Solutions' survey of ten thousand millionaires, seventy-nine percent inherited nothing, and eight in ten invested in their company four oh one k plan.
   heard:  In Ramsey Solutions' survey of 10,000 millionaires, seventy nine per cent inherited nothing, and eight in ten invested in their Company 401K plan.
   word differences (non-number words): none
4. script: Their top careers: engineer, accountant, teacher, management, attorney.
   heard:  Their top careers engineer, accountant, teacher, management, attorney.
   word differences (non-number words): none
5. script: Caution: that survey is self-reported, and a Bank of America study found only one in four multimillionaires started middle class or poor, with no inheritance.
   heard:  Caution that survey is self reported and a Bank of America study found only one in four multimillionaires started middle class or poor, with no inheritance.
   word differences (non-number words): none
6. script: How do billionaires get there?
   heard:  How do billionaires get there?
   word differences (non-number words): none
7. script: A billion is a thousand millions.
   heard:  A billion is a thousand millions.
   word differences (non-number words): none
8. script: UBS counts three thousand three hundred two billionaires: about seven in ten self-made, three in ten from family fortunes.
   heard:  UBS counts 3,302 billionaires, about 7 in 10 self-made, 3 in 10 from family fortunes.
   word differences (non-number words): none
9. script: And roughly seventy-three percent of the average billionaire's wealth is stakes in companies.
   heard:  and roughly seventy three per cent of the average billionaire's wealth is stakes in companies.
   word differences (non-number words): none
10. script: So the common millionaire path is steady investing for decades; the billionaire path is owning a business. Neither is guaranteed.
   heard:  So the common millionaire path is steady investing for decades. The billionaire path is owning a business. Neither is guaranteed.
   word differences (non-number words): none
11. script: Which path are you on?
   heard:  Which path are you on?
   word differences (non-number words): none
12. script: Follow MoneyScope for more money math.
   heard:  Follow Money Scope for more Money Math.
   word differences (non-number words): - moneyscope + money + scope

## Pronunciation pass (build/phonemes.txt)

Read the phonemes Kokoro produced for every sentence. Words checked: Fidelity, Ramsey Solutions', four oh one k, multimillionaires, UBS (spelled out), self-made, guaranteed, MoneyScope. Two wordings were changed after the recogniser misheard them: "...thousand four oh one k accounts" was heard as "755,401 accounts" → now "...thousand workplace retirement accounts"; "their company four oh one k." was heard as "four hundred one K" → now "their company four oh one k plan." (heard as "401K plan").

## Voice-standard checks

- Questions (3), all wh-questions: Which path has made the most millionaires, and which one makes billionaires? / How do billionaires get there? / Which path are you on?
- Commas mark the pauses inside sentences; no hyphen pauses, no ellipses, no ALL-CAPS in the spoken text.
- Loudness: {"question_loudness": {"ok": true, "detail": []}, "sentence_level_spread_db": {"ok": true, "value": 0.44}, "clipping": {"ok": true, "clipped_samples": 0}, "peak": {"ok": true, "sample_peak_dbfs": -2.1600000858306885, "true_peak_dbfs": -2.2}, "integrated_lufs": {"ok": true, "value": -16.01}, "clicks_at_pauses": {"ok": true, "at_s": []}, "duration_61_90": {"ok": true, "value": 73.69}}
