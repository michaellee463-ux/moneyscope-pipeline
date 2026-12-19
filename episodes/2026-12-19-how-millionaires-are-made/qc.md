# QC report (2026-12-19 Short)

Measured by code on the final `video.mp4` and `thumbnail.jpg` (`ffprobe`) and read from the build's QC files (`build/audio_qc.json`, `build/video_qc.json`, `build/words.json`; the `build/` folder is not committed).

## video.mp4
- Duration: **67.37 s** (rule: 61.0 to 75.0 s): PASS
- Video: h264 (High), 1080x1920, 30/1 fps, yuv420p, 2020 frames
- Audio: aac, 48000 Hz, 2 channels
- Size: 14.0 MB, sha256 98c2d1fd7c01e1f4e4486e3e6616015051bf3138af6a6f9ac698b20a50bc875d
- Vertical 1080x1920: PASS

## thumbnail.jpg
- 1080x1920, JPEG, 194 KB, sha256 b1a1645a656a617fec087f45b3cb1cf927e7aeee56ff2893b93242183c5a5be3

## Number gate (`pipeline/verify.py`)
- verify ok: 234 numbers checked against 87 sourced/computed values

## Audio QC (`build/audio_qc.json`): PASS
- question_loudness: ok {"detail": []}
- sentence_level_spread_db: ok {"value": 0.36}
- clipping: ok {"clipped_samples": 0}
- peak: ok {"sample_peak_dbfs": -1.5, "true_peak_dbfs": -1.5}
- integrated_lufs: ok {"value": -15.99}
- clicks_at_pauses: ok {"at_s": []}
- duration_61_90: ok {"value": 67.37}
- Final file measured again: -16.0 LUFS, peak -1.5 dBFS, no silence of 0.6 s or longer (at -45 dB).

## Narration never cut off (`build/words.json`): PASS
- sentences_decay_to_silence: ok
- last_word_before_narration_end: ok {"last_word_end": 64.566, "narration_s": 64.566}
- word_count_matches_script: ok {"words": 174}
- mix_runs_past_last_word: ok {"mix_s": 67.366, "margin_s": 2.8}
- last_word_audible_in_mix: ok {"rms": 0.0289}
- Voice: Kokoro `am_puck` (model files from the kokoro-onnx GitHub release). The phonemes of all 11 sentences were read
  before the build and again after sentence 8 changed: every word and number is pronounced as written (`script.md`).

## Video QC (`build/video_qc.json`): PASS
- h264, 1080x1920, 30 fps, aac, duration in range, under 100 MB: all true (67.37 s, 14.0 MB)

## Looked at by eye (frames taken from the final `video.mp4`)
- 0.0 s (first frame) and 1.0 s: the news number is on screen from frame 1 ("1,200+ NEW U.S. MILLIONAIRES A DAY", three
  stands with a gift, a nest egg and coins; source line names UBS).
- 5.5, 9, 13.5, 19, 23, 28, 34, 39.5, 44, 48.3, 51.5, 56, 58.8, 62 and 67.2 s: every scene reads correctly, no overlapping
  or clipped text, captions match the narration, source line present in every scene, "Not financial advice." on the end card.
  The frame at 56 s catches the last label mid-fade (normal fade-in).
- 3D plates: 513 rendered frames (hook 83, poll 69, fed 80, slice 58, argue 76, time 99, rate 48) scanned in code for
  pure-black patches (none). Charts are drawn from the scenes' data (poll bars 79/12/5, the 18.7% slice, the 26% and 51%
  columns, the 17.3% + 8.5% ring); the three stands, the ten figures (49%/51% shown as five and five) and the staircase
  (25 steps) are illustrations.
- On-screen labels: every label stays up 2.0 s or longer (checked in code from the word timings).
- `thumbnail.jpg`: vertical 1080x1920, kicker "1,200 NEW MILLIONAIRES A DAY", headline "SELF-MADE OR INHERITED?" over a
  3D still (nest egg and gift); the headline is readable at 180x320 (phone grid size).

## Fix rounds
- Round 1 (before the first build finished): preview frames showed labels over a column face and over column tops
  (moved); the small poll numbers counted through wrong values (now they pop); three wordings tightened for accuracy
  ("economists disagree", the question no longer says "them", "an inheritance or a large gift" instead of "some family
  help"). The build was restarted once; finished frames were kept.
- No rebuild after the full build.

## Not done by design (posting step)
- No independent fact-check yet, nothing scheduled or posted, `posted.md` and the topic queue untouched.
- For the fact-checker: the 49% / 51% inheritance split comes from the stored 2026-12-06 analysis of the Fed's 2025 SCF
  microdata (`episodes/2026-12-06-millionaire-billionaire-paths/research/`); the Fed's files cannot be downloaded in the
  cloud workspace, so it was not re-run today. The Fidelity figures were read in press coverage of Fidelity's quarterly
  analysis (the Q3 account count from one outlet). See `research.md` for what each source does and does not show.

## After the independent fact-check (2026-12-19, copy only)
- The independent fact-check failed the upload copy only. Its three copy fixes are applied in `scenes.py`, `spec.json` and
  `copy.md` (what changed and why: `research.md`, "After the independent fact-check"). No re-render: `video.mp4` and
  `thumbnail.jpg` still have the sha256 values listed above (checked in code).
- Number gate again (`pipeline/verify.py`): verify ok: 237 numbers checked against 87 sourced/computed values
- `spec.json` compared in code with the built version: sentences, scenes, thumbnail, title, tags, hashtags and pinned comment
  are identical. Changed: `metadata.description`, `metadata.tiktok_caption`, `metadata.angle`, one new fact (CBS News, the 3%
  share of Fidelity's 401(k) accounts), one reworded fact note (Ramsey) and one new check (769,000 / 25.8 million = 3%).
- Lengths: title 64 characters; YouTube description 4,974 characters and 4,987 UTF-8 bytes (YouTube's limit is 5,000 bytes;
  with the fixes alone it was 5,007 bytes, so the months in the Sources block are abbreviated); TikTok caption 1,440
  characters (limit 2,200); pinned comment 237 characters.
- Copy rules checked in code: the description and the TikTok caption end with "Not financial advice." and list sources; the
  TikTok caption has the YouTube pointer line, six hashtags (with #moneytok #personalfinance #moneyscope, no #shorts) and
  the wh-question; `copy.md` holds the same strings as `spec.json`.
- Still not scheduled or posted.

## After the re-check (2026-12-19, copy only)
- A second independent check of the fixed copy asked for two more wording changes in the YouTube description (the Fidelity
  bullet and the Fidelity scope note; `research.md`, "Re-check of the fixed copy"); with them it passes. No re-render:
  `video.mp4` and `thumbnail.jpg` still have the sha256 values listed above (checked in code).
- Number gate again (`pipeline/verify.py`): verify ok: 238 numbers checked against 87 sourced/computed values
- `spec.json` compared in code with the version before the re-check: only `metadata.description` changed, and it equals the
  earlier text with exactly the two replacements.
- Lengths: title 64 characters; YouTube description 4,983 characters and 4,996 UTF-8 bytes (limit 5,000 bytes); TikTok
  caption 1,440 characters (limit 2,200); pinned comment 237 characters. `copy.md` holds the same strings as `spec.json`.

## Scheduled (2026-12-19, 08:53 ET)
- YouTube Short 475893019 and TikTok 475893295 through Metricool brand 8429668 for 2026-12-19 16:00 America/New_York,
  auto-publish; both PENDING at read-back, and the texts read back match `spec.json` and `copy.md` (compared in code).
  Media: the commit-pinned raw URLs at 2b03938 (HTTP 200, same sha256 as above). See `runs/2026-12-19-POSTED.md`.
