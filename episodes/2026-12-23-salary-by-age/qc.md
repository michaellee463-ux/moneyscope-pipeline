# QC report (2026-12-23 long-form)

Written by `docs.py qc`: measured by code on the final `video.mp4` and `thumbnail.jpg` (`ffprobe`, `ffmpeg`) and read from the build's QC files (`build/audio_qc.json`, `build/video_qc.json`, `build/words.json`, `build/dwell.json`; the `build/` folder is not committed).

## video.mp4
- Duration: **310.68 s** (5:10; rule for a long-form: 180 to 360 s): PASS
- Video: h264 (High), 1920x1080, 30/1 fps, yuv420p, 9320 frames
- Audio: aac, 48000 Hz, 2 channels
- Size: 32.9 MB (rule: under 100 MB): PASS; sha256 e315ae9d6185861c929c61837aa5f42cd687a01d3879d6e7b78edd29773849ac
- Landscape 1920x1080: PASS

## thumbnail.jpg
- 1280x720, JPEG, 143 KB (rule: 1280x720, under 2 MB): PASS; sha256 52179db685c474af98b7cd239f87d7e00470828c01697ddb2d3d7cd377fe86f2

## Number gate (`pipeline/verify.py`)
- verify ok: 578 numbers checked against 129 sourced/computed values

## Audio QC (`build/audio_qc.json`): PASS
- question_loudness: ok {"detail": []}
- sentence_level_spread_db: ok {"value": 0.63}
- clipping: ok {"clipped_samples": 0}
- peak: ok {"sample_peak_dbfs": -1.5, "true_peak_dbfs": -1.5}
- integrated_lufs: ok {"value": -16.01}
- clicks_at_pauses: ok {"at_s": []}
- duration_180_360: ok {"value": 310.68}
- Final file measured again (ffmpeg ebur128 on `video.mp4`): integrated -16.0 LUFS (rule: -16 ±1), loudness range 2.7 LU, true peak -1.5 dBFS (rule: -1 or lower). Silences of 0.8 s or longer at -45 dB: none.

## Narration never cut off (`build/words.json`): PASS
- sentences_decay_to_silence: ok {}
- last_word_before_narration_end: ok {"last_word_end": 307.884, "narration_s": 307.884}
- word_count_matches_script: ok {"words": 854}
- mix_runs_past_last_word: ok {"mix_s": 310.684, "margin_s": 2.8}
- last_word_audible_in_mix: ok {"rms": 0.0148}

## Video QC (`build/video_qc.json`)
- {"ok": true, "checks": {"h264": true, "1920x1080": true, "30fps": true, "aac": true, "duration_180_360": true, "under_100mb": true}, "duration": 310.68, "size_mb": 32.9}

## 3D plates (Blender, Cycles)
- 518 rendered frames (ages 169, hook 58, ladder 125, median 88, sex 78), 1280x720 each; every expected frame is present: PASS.
- Pure-black scan in code (share of pixels with R, G and B at 2 or less, worst frame per scene, every rendered frame scanned): ages 0.000%, hook 0.000%, ladder 0.000%, median 0.000%, sex 0.000%.

## On-screen dwell (`pipeline/dwell.py`, `build/dwell.json`): PASS
- 210 text labels, chips and counters. Unspoken notes (3 or more words the narrator does not say while they are up): 66; the shortest stays readable for 3.27 s (rule: 3.0 s or longer, and 0.3 s per word).
- Shortest label or number of any kind: 1.58 s (rule: 1.5 s or longer). Shortest source line: 11.19 s.
- Readable time = time on screen minus 0.4 s of fade in and out (and minus the count-up time for a counter).

## Copy
- Title 68 characters (limit 70): PASS
- YouTube description 3,602 UTF-8 bytes (limit 5,000): PASS; starts its chapter list at 0:00 with 8 chapters, each 10 s or longer; ends with "Not financial advice.": PASS
- TikTok caption 807 characters (limit 2,200); ends with "Not financial advice.": PASS
- Tags 282 characters (limit 500)

## Looked at by eye (not by code)
- **The final `video.mp4`:** 46 frames pulled from the finished file with ffmpeg, from 0.0 s to 310.4 s, at least two in every one of the eleven scenes (two to eight a scene), laid out as eight contact sheets and looked at one by one. What was looked for and found:
  - Frame 1 (0.0 s) shows all seven yearly figures at their full value ($35,500, $41,700, $61,000, $73,500, $73,200, $71,600, $60,600). No count-up in the hook.
  - No label sits on another label, on a column's number or on the caption pill. The source line is on every scene and is readable.
  - Each chart is in the state the narrator is describing: the age columns appear one by one as each age group is spoken, the men and women pairs stand before their numbers are read, the ladder's steps rise as each line is spoken, the red prices bar grows after the gold pay bar.
  - The end card shows the question, ABOVE and BELOW, the comment prompt, the send-this line, "FOLLOW MONEYSCOPE" and "Not financial advice."
- **Seen and left as it is:** a counting number shows in-between values for a moment while the narrator starts to say it (118.0 s shows $72,145 on its way to $73,200; 180.0 s shows $1,723 on its way to $1,752). It is on the spoken value by the time the number has been said.
- **The same 46 times were looked at earlier on the composed PNG frames**, before the encode. That look found one thing: the pay-ladder scene opened on an empty floor for about 6 seconds (3:55 to 4:01). Fixed (below), then looked at again on frames 7140, 7230, 7420 and 8190 and in the final file at 239.0, 246.0, 252.0, 258.0, 263.5, 269.0 and 272.8 s.
- **Before the render:** every 3D scene was looked at as preview stills (360p, three per scene) and then as full-size check frames taken from the finished plates.
- **`thumbnail.jpg`:** looked at at full size and at 336 and 168 pixels wide (phone-grid size). The headline is readable at 168 wide; "$73,500" is readable at 336 wide; nothing overlaps the columns.
- **Narration:** there is no audio playback in this workspace, so it was not heard. Checked instead by reading Kokoro's phoneme output for all 40 sentences (`build/phonemes.txt`, printed in `script.md`), before the build and again after it: every dollar amount, percentage, year and age range is read as the script has it, and "Bureau", "median", "bachelor's" and "MoneyScope" are pronounced correctly. The word-timing checks above cover cut-offs (the last word ends at 307.88 s; the file runs to 310.68 s).

## Fix rounds
- **Before the full render (stills only, no render time):** two layout rounds on the preview stills (label and chip positions), and one round for the dwell check, which at first failed four items (two hook chips readable for 1.2 to 1.4 s, "NOW 4 OF 5 EARN LESS THAN THE AVERAGE" for 2.97 s, "BOTTOM HALF" for 0.68 s). All were fixed in `scenes.py`.
- **3D render: once.** 518 frames at 1280x720, 12 samples, `--fast-denoise`, 2,609 seconds on 4 cores. No frame was rendered a second time.
- **Compose: once in full** (9,321 frames), then frames 7048 to 8212 (the pay-ladder scene) once more for the fix below.
- **The one fix after the full build:** the five rung names of the pay ladder ("10% EARN LESS" to "TOP 10% STARTS") now show dimmed from the start of the scene and light up as each step rises, so the floor is never empty. It is a 2D overlay change in `scenes.py`; `verify.py` and `dwell.py` were run again and passed.
- **Encode:** the first run was stopped by me while it was still checking frames, so the fix could go in; the second run finished and is the file here. The file has 9,320 video frames: the encode ends with the audio, one frame before the last composed frame.
- Fix-and-rebuild rounds after the full build: **1** (limit 2).

