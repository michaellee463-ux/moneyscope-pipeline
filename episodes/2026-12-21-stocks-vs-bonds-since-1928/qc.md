# QC report (2026-12-21 Short)

Measured by code on the final `video.mp4` and `thumbnail.jpg` (`ffprobe`) and read from the build's QC files (`build/audio_qc.json`, `build/video_qc.json`, `build/words.json`; the `build/` folder is not committed).

## video.mp4
- Duration: **70.32 s** (rule: 61.0 to 75.0 s): PASS
- Video: h264 (High), 1080x1920, 30/1 fps, yuv420p, 2109 frames
- Audio: aac, 48000 Hz, 2 channels
- Size: 14.3 MB, sha256 5b5ebc31186372589ee94c59238d90f8f27ff357f758465f5d17db5ad1a5d49e
- Vertical 1080x1920: PASS

## thumbnail.jpg
- 1080x1920, JPEG, 183 KB, sha256 d6d54199faf71b1c07d02fe82d7bce940c1c812f0b852cf2733e5e523a7b99e2

## Number gate (`pipeline/verify.py`)
- verify ok: 596 numbers checked against 869 sourced/computed values

## Audio QC (`build/audio_qc.json`): PASS
- question_loudness: ok {"detail": []}
- sentence_level_spread_db: ok {"value": 0.46}
- clipping: ok {"clipped_samples": 0}
- peak: ok {"sample_peak_dbfs": -1.5, "true_peak_dbfs": -1.5}
- integrated_lufs: ok {"value": -16.0}
- clicks_at_pauses: ok {"at_s": []}
- duration_61_90: ok {"value": 70.32}
- Final file measured again (ffmpeg ebur128 on `video.mp4`): integrated -16.0 LUFS, loudness range 2.9 LU, true peak -1.5 dBFS. Silences of 0.6 s or longer at -45 dB: none.
- The audio inside `video.mp4` is the checked mix: decoded and compared with `build/mix.wav` in code, correlation 0.9998 at zero offset.

## Narration never cut off (`build/words.json`): PASS
- sentences_decay_to_silence: ok
- last_word_before_narration_end: ok {"last_word_end": 67.517, "narration_s": 67.517}
- word_count_matches_script: ok {"words": 180}
- mix_runs_past_last_word: ok {"mix_s": 70.317, "margin_s": 2.8}
- last_word_audible_in_mix: ok {"rms": 0.0299}

## Video QC (`build/video_qc.json`)
- {"ok": true, "checks": {"h264": true, "1080x1920": true, "30fps": true, "aac": true, "duration_61_90": true, "under_100mb": true}, "duration": 70.32, "size_mb": 14.3}

## 3D plates
- 435 rendered frames (bonds 22, century 37, cushion 63, hook 50, real 52, ride 147, under 64), 540x960 each; every expected frame is present: PASS.
- Pure-black scan in code (share of pixels with R, G and B at 2 or less, worst frame per scene): bonds 0.000%, century 0.000%, cushion 0.000%, hook 0.000%, real 0.000%, ride 0.000%, under 0.000%.

## On-screen labels
- 103 text labels and counters; shortest time on screen checked in code from the word timings: all 2.0 s or longer: PASS

## Looked at by eye
- 30 frames pulled from the final `video.mp4` with ffmpeg (0.0, 1.0, 5.0, 9.0, 11.0, 14.5, 17.0, 20.5, 22.5, 25.5, 26.5, 28.5,
  30.5, 32.5, 34.5, 36.0, 38.5, 40.5, 42.0, 44.8, 46.5, 48.5, 50.5, 53.0, 55.0, 57.5, 60.5, 62.5, 65.0 and 70.2 s) and looked
  at as contact sheets. The 2008 callouts, the chart's end frame and the after-inflation chart were also looked at near full size.
- Frame 1 (0.0 s) carries the most extreme true number at full value: "$1.16 MILLION", with the stock column and the bond
  tile ("$7,753") drawn to scale. Nothing counts up from zero.
- Each scene shows what the narration says at that moment: the close-up of the bond tile with "$7,753" and the question chip
  (9 to 12 s); the chart drawing itself to 1932 (−65%, labelled "year-end 1928 to year-end 1932"), 1936, 2008 (stocks −37%,
  bonds +20%) and 2025 with both end values and "≈150× as much"; 26 tiles with 21 gold and 5 red, each with its year; the
  after-inflation bond line dropping to −55% in 1981 and crossing the 1940 level at 1991 ("51 years to break even"); the cube
  count (about 4 vs 618); the 100-year columns ($14,751 and $117); the caveat card; the end card with the three words.
- No label sits on another label, on a chart line or on the caption pill. Source lines are readable on every scene. The end
  card shows "Not financial advice."
- `thumbnail.jpg` looked at: vertical 1080x1920, headline "STOCKS OR BONDS?", kicker "$100 SINCE 1928", the finished chart
  under it, brand mark clear of both lines.
- Listen-check by phonemes: all 13 sentences were read in `build/phonemes.txt` (copied into `script.md`). "U.S." is spoken as
  letters, the years and amounts read as written, "fifteen thousand" is "fˈɪftiːn" (not fifty), and the re-recorded sentence
  reads "a similar gap". The audio itself was checked by code only (this build machine has no speakers): loudness, clipping,
  clicks, silence scan and the five cut-off checks above.

## Fix rounds
- Before the full build (stills at 360 px, two looks): text moved off the green wall in the close-up, chart callouts moved off
  the "$100K" label, the stock end label moved inside the chart, the bond end label shortened to "$7,753", tile labels aligned,
  the cube camera moved closer, the end-card words spaced evenly, the cover's brand mark moved clear of the bond line.
- The 3D render was started once at 720 px, timed at 12.5 s a frame on this machine (4.1 s on Dec 19), stopped and restarted
  at 540x960 in two parallel jobs with shorter camera and line moves. No scene content changed.
- One sentence was re-recorded while the render ran: "shows the same gap" became "shows a similar gap", because the two
  sources' ratios are about 126 and 149 times. Kokoro gives the same audio for the same text, so sentences 0 to 8 kept their
  exact timings (checked in code: every word start identical); later sentences moved by 0.053 s and their scenes were
  rendered after the change.
- One 2D-only nudge before the compose: the 2008 callouts moved 25 px left so "+20%" clears the stock line.
- After the full build: nothing needed fixing, so 0 of the 2 allowed fix-and-rebuild rounds were used.

## Not done by design (posting step)
- No independent fact-check yet. Nothing is scheduled or posted. The topic is still in the queue, `posted.md` is unchanged,
  and the tracker was not touched. Those belong to the next steps.

## After the independent fact-check (2026-12-21, copy only)
- The independent fact-check passed the video and asked for one required and two optional copy fixes. All three are applied
  in `scenes.py`, `spec.json` and `copy.md` (what changed and why: `research.md`, "After the independent fact-check"). No
  re-render: `video.mp4` and `thumbnail.jpg` still have the sha256 values listed above (checked in code).
- Number gate again (`pipeline/verify.py`): verify ok: 605 numbers checked against 870 sourced/computed values
- `spec.json` compared in code with the built version: sentences, scenes, facts, allowed numbers, thumbnail, title, tags,
  hashtags, pinned comment and angle are identical. Changed: `metadata.description` (the built text with exactly two
  replacements), `metadata.tiktok_caption` (the built text with exactly one replacement) and five new checks (4.12, under
  $8,000 and 4.5% a year with the implied 2025 bond value; the year-ends of 1937 through 1943 below the end of 1928; the
  ends of 1936 and 1944 above it). `research/analysis.py` has the same math in a new section 9 (results file re-written).
- Lengths: title 56 characters; YouTube description 4,180 characters and 4,196 UTF-8 bytes (YouTube's limit is 5,000 bytes);
  TikTok caption 1,257 characters (limit 2,200); pinned comment 298 characters.
- Copy rules checked in code: the description and the TikTok caption end with "Not financial advice." and list sources; the
  TikTok caption has the YouTube pointer line, six hashtags (with #moneytok #personalfinance #moneyscope, no #shorts) and
  the wh-question; `copy.md` was written from `spec.json` by code and read back (the same strings).
- Still not scheduled or posted at this commit.

## Scheduled (2026-12-21, 05:57 ET)
- YouTube Short 478297733 and TikTok 478298257 through Metricool brand 8429668 for 2026-12-21 16:00 America/New_York,
  auto-publish; both PENDING at read-back, and the texts read back match `spec.json` and `copy.md` (compared in code).
  Media: the commit-pinned raw URLs at da807be (HTTP 200, same sha256 as above). See
  `runs/2026-12-21-POSTED-stocks-vs-bonds-since-1928.md`.
