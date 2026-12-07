# QC report

## Measured (ffprobe and code, on the finished video.mp4)

- File: video.mp4, 35.7 MB
- ffprobe: h264 1080x1920 yuv420p at 30.00 fps, 2210 frames; audio aac 48000 Hz, 2 ch
- **Duration (ffprobe, container): 73.688 s**; video stream 73.667 s; audio stream 73.688 s

| check | result |
|---|---|
| 1080x1920 | PASS |
| h264 video | PASS |
| yuv420p | PASS |
| 30 fps | PASS |
| aac audio | PASS |
| duration 61.0-75.0 s (this test's limit) | PASS |
| video stream within 0.1 s of audio | PASS |
| first frame is not empty | PASS |
| under 100 MB | PASS |
| audio QC ok | PASS |
| narration check ok | PASS |
| frame scan: the only sudden jumps are the 9 camera cuts | PASS |
| frame scan: no frozen frames | PASS |
| frame scan: no dark or empty frames | PASS |

Frame samples (mean brightness / contrast of the decoded frame, 0-255): first @ 0.00s: 59 / 64; 1s @ 1.00s: 59 / 65; mid @ 36.84s: 41 / 46; last @ 73.59s: 54 / 58

Frame scan: all 2210 decoded frames compared with the next one (108x192 grey, mean absolute difference). Typical difference 0.41; camera cuts found at frames 125 (hook → accounts, 35), 346 (accounts → stairs, 26), 557 (stairs → survey, 29), 886 (survey → careers, 20), 1008 (careers → caution, 19), 1292 (caution → question, 34), 1500 (scale → ubs, 33), 1648 (ubs → stakes, 23), 1791 (stakes → paths, 29). Scene changes inside one continuous camera move, where the text fades instead of cutting: 1342 (question → scale, 1.5), 2029 (paths → end, 2.4). Unexpected jumps: none. Frozen frames: none. Darkest frame: 126 (mean 29.5 of 255).

Audio QC (pipeline/audio.py): {"question_loudness": {"ok": true, "detail": []}, "sentence_level_spread_db": {"ok": true, "value": 0.44}, "clipping": {"ok": true, "clipped_samples": 0}, "peak": {"ok": true, "sample_peak_dbfs": -2.1600000858306885, "true_peak_dbfs": -2.2}, "integrated_lufs": {"ok": true, "value": -16.01}, "clicks_at_pauses": {"ok": true, "at_s": []}, "duration_61_90": {"ok": true, "value": 73.69}}

Narration: see narration_check.md (ALL SENTENCES PASS).

## Review notes (written by hand after looking at the frames)

Build history: first build, then two fix-and-rebuild rounds (two was the limit for this test).

- Round 1 (text layer only): 3x3 median on the 3D layer before the upscale (removes the dither speckle on flat surfaces), wider wrap for the right-hand path text, end card laid out again.
- Round 2 (the final file): one 3D frame rendered again (frame 125, the last frame of the opening shot, where the 1,000-cube block was hidden one frame early; the frame scan above found it); the opening label now reads "WORLDWIDE · UBS COUNT" (the count is UBS's, and other sources count differently) and the label block sits about 10 px higher so it never touches the block; the question and the path text now fade out where the camera move continues into the next scene; dark pill behind "FROM A COMPANY THAT SELLS FINANCIAL COURSES".

Looked at, image by image: 28 frames of the first build; 14 frames from the round 1 video and 65 frames at animation cue moments; about 15 stills of the changed scenes and 8 exact frames decoded from the final file; the thumbnail.

- Frame 1 already shows the title, both headline numbers, the 3D set and the first caption.
- In the frames looked at, every label is readable and nothing covers the caption or the source tag. Labels that sit on moving 3D objects follow them (their positions are exported from the 3D scene for every frame).
- Every data scene carries its source tag; "self-reported" and "definitions differ" are on screen where they apply.
- Set in code, not counted by eye: 755 gold bars (1 per 1,000 accounts), 25 steps, 100 figures (79 green, then 80 gold, then 25 / 43 / 32), 1,000 cubes (10 x 10 x 10), column heights 2,301 : 1,001, stack heights 38.0 : 34.5 : 25.8 : 1.7.

Known limits:

- Nobody listened to the audio. The narration check is waveform analysis plus speech recognition (narration_check.md).
- The 3D layer is rendered at 720x1280 with 4 samples per pixel and upscaled to 1080x1920; the text layer is native 1080x1920. 3D edges are slightly soft on a large screen.
- The encoder's `-shortest` leaves 2,210 video frames (73.667 s) under 73.688 s of audio; the last 0.02 s of music plays over the last frame.
- Counters (0 → 755,000, YEAR 1 to 25, 1 → 1,000, 0 → 3,302, the two UBS counters) show in-between values while they run; only the end values are data.
- `pipeline/finalize.py` checks the normal 61 to 90 s window; this test's 61.0 to 75.0 s limit is checked in `tools/report.py`.
- Not posted and not scheduled, so none of the posting-step checks (public media URLs, Metricool) were run.
