# QC - What If You Invested at the WORST Possible Time, Every Time? (2026-12-30)

## The file
- 1920x1080, 30 fps, h264 high, yuv420p, bt709; AAC 48 kHz stereo.
- 249.75 s (4:10), 7,492 frames, 91.9 MB (two-pass at 2,746 kbps, so it stays under GitHub's 100 MB limit).
- Loudness -16.0 LUFS integrated, true peak -1.5 dBTP. No black frames, no silence over 1.2 s before the tail.
- `python3 pipeline/web3d/qc.py` -> `"ok": true` on every check.

## Numbers
- `pipeline/verify.py`: 474 numbers in the script, on screen and in the upload copy checked against 207 sourced or computed values. Pass.
- `make_spec.py`: 309 on-screen texts, title 60 characters, description 3,921 bytes, TikTok caption 744 characters.
- Every dollar figure comes from `research/market_sim.py`, which runs the four savers month by month over Robert Shiller's S&P 500 series (with dividends) from January 1987 to December 2026, using NYU Stern and FRED data for cash and bills and the BLS consumer price index for today's money. The S&P 500 close of 7,393.40 on December 29, 2026 is the last real data point; October to December 2026 dividends are assumed to stay at September's level, which is stated in the description.

## Text on screen
- `pipeline/web3d/textcheck.py`: 178 texts, 32 notes. Shortest unspoken note 3.1 s, shortest label 1.5 s. No overlaps, nothing outside the frame.
- Rule used: any unspoken text of three or more words must be readable for at least 3 s and at least 0.3 s a word; any label at least 1.5 s.

## Sound
- Kokoro am_puck at speed 1.0, one call per sentence, pauses by sentence kind.
- All 42 phoneme lines read back and checked by hand; no word cut off; music bed mixed under the voice.

## Independent fact-check (fresh agent, Opus at max effort)
- Round 1: FIX NEEDED. Every spoken and written number was confirmed against the agent's own simulation and its own sources (Shiller, SteelCerberus daily S&P data, slickcharts, NYU Stern, FRED TB3MS, BLS CPI, Federal Reserve History, nippon.com). The fault was in the drawing: year labels on the S&P and Nikkei charts were drawn at a different depth from the crest they belonged to, so perspective slid them sideways - "1990" sat under the 1987 crash, the doubling lines read 2x where the crest was 2.67x, and the Nikkei axis read about 30 years against the spoken 34.
- Fixes applied: both supplied patches, plus three hand edits (the "record close to lowest close" note now draws only on the Black Monday card so it has time to be read; the board column header reads "S&P 500 drop"; the 26-of-60 line keys off the right word), and two description additions explaining that the 40-year periods overlap and that tops and bottoms are monthly averages.
- Round 2: the 30 affected segments were re-rendered and the file re-encoded. Frames pulled from the finished video at the crash cards and at the Nikkei chart show each year label under its own year, the Nikkei axis spanning 1989 to 2025 with the 34-year line between the two flags, and the Black Monday note on its own card. Pass.
- Not independently verified, and said so in the description: the October to December 2026 dividend assumption, and the 0.0043 inch bill thickness (an older Bureau of Engraving and Printing fact sheet).
