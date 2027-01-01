# QC - Stocks, Gold, Bonds or Savings: Which One LOST $171 in 2026? (2027-01-01)

## The file
- 1080x1920, 30 fps, h264 high, yuv420p, bt709; AAC 48 kHz stereo.
- 67.22 s, 2,016 frames, 69.2 MB.
- Loudness -16.0 LUFS integrated, true peak -1.5 dBTP. No black frames, no frozen stretch over 1.5 s, no silence over 1.2 s before the tail.
- `python3 pipeline/web3d/qc.py` -> `"ok": true` on every check.

## Numbers
- `research/year_math.py` computes every result from the source values (S&P 500 total return, Comex gold settlements, two bond index funds, the FDIC average savings rate, CPI) and asserts each rounded number that is spoken or drawn. Pass.
- `pipeline/verify.py`: 212 numbers in the script, on screen and in the upload copy checked against 97 sourced or computed values. Pass.
- Every stack is drawn to scale: one coin is $20, and a part of a coin is a thinner coin.

## Text on screen
- `render.js audit` + `textcheck.py`: 113 texts, 16 notes. Shortest unspoken note 3.1 s, shortest label 1.5 s. No overlaps, nothing outside the frame, nothing under the Shorts buttons. The captions are checked too now: every caption box ends above y 1,480 and its words stay left of x 955.

## Sound
- Kokoro am_puck, one call per sentence. 16 sentences, 188 words, last word at 64.4 s.
- A second program (Parakeet speech recognition) typed out the finished narration: only number and spelling style differ from the script (`listen_check.txt`). No word cut off.

## Looked at
- Frames of every scene from the finished file. Two small things changed before the fact-check: the crown dropped in behind the headline and now lands from just above the head, and the winner's hop went up into the third headline and is now lower. Two of 14 pieces re-rendered and joined again.

## Independent fact-check (a separate Opus 5.6 agent at max effort, given only the files)
- Round 1: every number in the video, the cover, the title and the TikTok caption right. To fix: the source line for the funds now links the exact fund list and says the returns are not adjusted for inflation; gold funds after fees are about $825 to $827; high-yield savings (around 4%, about $1,040) named next to Treasury bills, so "only stocks cleared that line" clearly means these four; the captions sat 65 px too low and three of them ran under the buttons.
- Changed after round 1: captions, source line and stacks moved up by about 70 px, the whole video drawn again; the crown no longer touches a headline or the follow button; the floor grid no longer shows through the coins of the ranking; the "+$74" label sits clear of the gold piece's face; four description lines and one tag.
- Round 2 (the same checker, on the redrawn file): video, cover, title, tags, TikTok caption and pinned comment pass; captions measured on real frames (box ends at about y 1,474, words end at x 937 at most); all 10 links opened again. One description sentence still wrong ("everything is drawn smaller": only the coins get thinner) and replaced with the checker's exact wording.
- Two optional remarks also done before posting: the red arrow no longer starts and stops over the gold stack (it hinted at the answer), and the "+$74" label now hangs on the left of the green stack instead of above the gold piece. Four of 14 pieces drawn again, joined, and `qc.py`, `textcheck.py` and `verify.py` run again: all pass. Frames of those pieces looked at in the finished file.
