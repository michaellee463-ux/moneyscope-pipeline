# QC report (2026-12-07 Short)

Measured by code on the final `video.mp4` and `thumbnail.jpg` (`ffprobe`) and read from the build's QC files (`build/audio_qc.json`, `build/video_qc.json`, `build/words.json`; the `build/` folder is not committed).

## video.mp4
- Duration: **72.78 s** (rule: 61.0 to 75.0 s): PASS
- Video: h264 (High), 1080x1920, 30/1 fps, yuv420p, 2183 frames
- Audio: aac, 48000 Hz, 2 channels
- Size: 16.0 MB, sha256 b1651b65a63f9b3db02dbbe08a7a1f0f2c04a5a2c975ecba267e7cfc10a83f99
- Vertical 1080x1920: PASS

## thumbnail.jpg
- 1080x1920, JPEG, 201 KB, sha256 a3b0b54c6a5f222accb2f6d0f26115cef93c91496f53870d94674fc93ed2aa6d

## Number gate (`pipeline/verify.py`)
- verify ok: 205 numbers checked against 68 sourced/computed values

## Audio QC (`build/audio_qc.json`): PASS
- question_loudness: ok {"detail": []}
- sentence_level_spread_db: ok {"value": 0.45}
- clipping: ok {"clipped_samples": 0}
- peak: ok {"sample_peak_dbfs": -1.5, "true_peak_dbfs": -1.5}
- integrated_lufs: ok {"value": -15.99}
- clicks_at_pauses: ok {"at_s": []}
- duration_61_90: ok {"value": 72.78}

## Narration never cut off (`build/words.json`): PASS
- sentences_decay_to_silence: ok {"detail": []}
- last_word_before_narration_end: ok {"last_word_end": 69.98, "narration_s": 69.98}
- word_count_matches_script: ok {"words": 188}
- mix_runs_past_last_word: ok {"mix_s": 72.78, "margin_s": 2.8}
- last_word_audible_in_mix: ok {"rms": 0.0239}

## Video QC (`build/video_qc.json`): PASS
- h264: True
- 1080x1920: True
- 30fps: True
- aac: True
- duration_61_90: True
- under_100mb: True
- duration: 72.78
- size_mb: 16.0

## Looked at by eye (frames taken from the final `video.mp4`)
- 0.0 s (first frame) and 1.0 s: the payoff is on screen from frame 1 ("WHAT INCOME IS MIDDLE CLASS? $58,307 TO $174,920 A YEAR · BY ONE
  WIDELY USED YARDSTICK", three houses labelled LOWER / MIDDLE / UPPER, source line "the Census Bureau defines no classes").
- 4.0, 10.5, 18.0, 26.8, 34.2, 44.5, 50.2, 54.5, 62.6, 63.9, 66.5 and 72.7 s: every scene reads correctly, no overlapping or
  clipped text, captions match the narration, source line present in every scene, "Not financial advice." on the end card.
- 3D plates: 545 rendered frames scanned in code for pure-black patches (none). Charts are drawn from `scenes[].rows`
  (rule bars, ring, towers, fifths); the opening podium is an illustration.
- `thumbnail.jpg`: vertical 1080x1920, headline "LOWER, MIDDLE OR UPPER CLASS?" with the kicker "NEW CENSUS DATA"; readable at
  phone-grid size (180x320) and in a 3:4 centre crop.
- Audio measured on the final file: -16.0 LUFS integrated, true peak -1.5 dBFS, no silent gap of 0.6 s or more; the last second
  of speech is at -23.1 dB mean and the music tail after it at -39.1 dB mean, so the narration ends before the video does.

## Fix rounds used: 1 of 2 (2D overlays only, no new 3D render, no new narration)
- First build: four labels were on screen too briefly ("TOP 5% ALONE: 23.5%" 0.33 s, "10.2% · 34.5 MILLION PEOPLE" 0.82 s, the bottom
  fifth's "3.0%" 0.96 s, and the ring's "18% UPPER", whose final value showed for about 0.3 s). Their start times were moved earlier
  (now 2.7 s, 2.2 s, 2.0 s and 1.0 s on screen); all frames were composed again and the video encoded again.

## Not done in this step (by design)
- No independent fact-check yet, nothing posted or scheduled, the topic is still in the queue, `posted.md` is unchanged.

## After the independent fact-check (posting step, 2026-12-07)
- Verdict in `check_report.md`: FIX NEEDED, copy only. The video and the cover passed. Applied: Fix 1 and Fix 2 in the YouTube
  description, and the report's optional TikTok caption wording. Edited in `scenes.py`, then `python3 make_spec.py` wrote
  `spec.json`, and `copy.md` was written again from it by code.
- Nothing was rendered or encoded again. `video.mp4` and `thumbnail.jpg` have the same sha256 as above (b1651b65... and a3b0b54c...).
- `spec.json` compared with the build's version in code: only `facts` (one added, Pew's October 14, 2026 range), `checks` (six
  added) and `metadata.description` / `metadata.tiktok_caption` differ. `sentences`, `scenes` and `thumbnail` are identical, so
  nothing spoken or on screen changed.
- Number gate again (`pipeline/verify.py`): verify ok: 224 numbers checked against 74 sourced/computed values.
- YouTube description: 4,642 characters (limit 5,000), no "<" or ">". TikTok caption: 1,286 characters (limit 2,200). Both end
  with the sources and "Not financial advice.". The three replacement texts in `check_report.md` are in the description word for word.
- The Pew October 14, 2026 pages (methodology and report chapter) were opened again in the posting step: $66,700 to $200,000 for a
  household of three, 2025 ASEC, 2024 dollars.

