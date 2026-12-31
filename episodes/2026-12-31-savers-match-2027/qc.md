# QC - Saver's Match 2027: Who Gets $1,000 a Year From the Government? (2026-12-31)

## The file
- 1080x1920, 30 fps, h264 high, yuv420p, bt709; AAC 48 kHz stereo.
- 72.7 s, 2,181 frames, 35.7 MB.
- Loudness -16.0 LUFS integrated, true peak -1.5 dBTP. No black frames, no frozen stretch over 1.5 s, no silence over 1.2 s before the tail.
- `python3 pipeline/web3d/qc.py` -> `"ok": true` on every check. An earlier join ran before the last piece had finished rendering and came out 150 frames short; `qc.py` caught it, and `mux.sh` now refuses to join while a piece is missing.

## Numbers
- `pipeline/verify.py`: 224 numbers in the script, on screen and in the upload copy checked against 71 sourced or computed values. Pass.
- `make_spec.py`: 134 income and match pairs shown by the moving counter are each recomputed with the IRS phase-out formula. Pass.
- `research/match_math.py` reproduces both worked examples in IRS Notice 2026-48 exactly ($30,000 single: 19%, $285; $63,000 joint: 14%, $140 and $280).

## Text on screen
- `pipeline/web3d/textcheck.py`: 108 texts, 21 notes. Shortest unspoken note 3.8 s, shortest label 1.6 s. No overlaps, nothing outside the frame, nothing under the Shorts buttons.

## Sound
- Kokoro am_puck, one call per sentence. 14 sentences, 209 words, last word at 69.9 s.
- A second program (Parakeet speech recognition) typed out the finished narration: only number and spelling style differ from the script (`listen_check.txt`). No word cut off.

## Independent fact-check (fresh agent, Opus at max effort)
- Round 1: FIX NEEDED. Every spoken line and every number confirmed against IRS.gov, Notice 2026-48 and the Economic Innovation Group post; the gauges, coins, stacks and crowd were measured and are to scale. Two wording faults: step 1's small text made it sound as if the account you save in must accept the match (only the account that receives it must), and the description dated the Census survey "2024" when the 2024 SIPP covers 2023.
- Both fixed, 8 of 15 pieces re-rendered, plus smaller wording changes in the description.
- Round 2: the video passes with no further change. One description sentence was still one-sided (the author gives reasons the counts could be too high and too low); replaced with the checker's exact sentence before posting.
- Could not be confirmed by anyone yet: the final regulations and the finished Form 8880-A had not been published on December 31, 2026.
