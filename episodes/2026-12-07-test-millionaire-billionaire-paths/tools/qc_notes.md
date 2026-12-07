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
