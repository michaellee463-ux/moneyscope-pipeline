# QC - Emergency Fund Test: Half of Us Are Out at $2,000. Are You? (2027-01-02)

## The file
- 1080x1920, 30 fps, h264 high, yuv420p; AAC 48 kHz stereo. 66.23 s, 1,987 frames, 57.9 MB.
- Loudness -16.0 LUFS integrated, true peak -1.6 dBTP. No black frames, no frozen stretch, no long silence before the tail.
- `python3 pipeline/web3d/qc.py` -> `"ok": true` on every check.

## Numbers
- `research/bill_math.py` turns the Fed survey's brackets (18 / 12 / 9 / 11 / 12 / 38%) into "can cover" counts (82, 70, 61, 50, 38) and checks the $25-a-week weeks. Pass.
- `pipeline/verify.py`: 152 numbers in the script, on screen and in the copy checked against 54 sourced or computed values. Pass.
- The 100 pieces really are 100, and the number standing after each bill matches the survey. One coin is $25, drawn to scale.

## Text on screen
- `render.js audit` + `textcheck.py`: 69 texts, shortest unspoken note 3.2 s, no overlaps, captions above y 1,480.

## Sound
- Kokoro am_puck. Parakeet speech recognition typed out the narration: only trivial differences from the script (`listen_check.txt`).

## Fixed before the fact-check
- Three notes were up too briefly; the "100" touched "STILL"; the bill cards flew up behind the headline and now shrink in place. Segments 0 to 5 drawn again and joined, all checks run again.

## Independent fact-check (a separate Opus 5.6 agent at max effort, given only the files)
- Round 1: PASS, nothing that had to be fixed. It counted the pieces by eye (82, 70, 61, 50, 38 standing, 59 orange) and opened the Fed's table, supplement, main report and hardships chapter.
- Added from its optional remarks: one description line, "Each bill is its own test; they are not added together."
- It can't hear audio; pronunciation rests on the phonemes and the speech-recognition log.
