# QC report (2026-12-09 long-form)

Measured by code on the final `video.mp4` and `thumbnail.jpg` (`ffprobe`) and read from the build's QC files (`build/audio_qc.json`, `build/video_qc.json`, `build/words.json`; the `build/` folder is not committed).

## video.mp4
- Duration: **297.68 s** (4:57.68; rule for long-form: 3 to 6 minutes): PASS
- Video: h264 (High), 1920x1080, 30/1 fps, yuv420p, 8930 frames
- Audio: aac, 48000 Hz, 2 channels
- Size: 48.8 MB, sha256 fca7af2a0b432143b1e7651892bc34ebe38b966f412540a8638aabc8273600c5
- Landscape 1920x1080: PASS

## thumbnail.jpg
- 1280x720, JPEG, 152 KB, sha256 ef26a468ddb864b30d44a2060a39494fb97823730dac54bd69a3170887309888: PASS

## Number gate (`pipeline/verify.py`)
- verify ok: 416 numbers checked against 91 sourced/computed values

## Audio QC (`build/audio_qc.json`): PASS
- question_loudness: ok {"detail": []}
- sentence_level_spread_db: ok {"value": 0.49}
- clipping: ok {"clipped_samples": 0}
- peak: ok {"sample_peak_dbfs": -1.5, "true_peak_dbfs": -1.5}
- integrated_lufs: ok {"value": -16.0}
- clicks_at_pauses: ok {"at_s": []}
- duration_180_360: ok {"value": 297.68}

## Narration never cut off (`build/words.json`): PASS
- sentences_decay_to_silence: ok {"detail": []}
- last_word_before_narration_end: ok {"last_word_end": 294.88, "narration_s": 294.88}
- word_count_matches_script: ok {"words": 817}
- mix_runs_past_last_word: ok {"mix_s": 297.68, "margin_s": 2.8}
- last_word_audible_in_mix: ok {"rms": 0.0166}

## Video QC (`build/video_qc.json`): PASS
- h264: True
- 1920x1080: True
- 30fps: True
- aac: True
- duration_180_360: True
- under_100mb: True
- duration: 297.68
- size_mb: 48.8

## Narration (Kokoro `am_puck`, speed 1.0, model files from the kokoro-onnx GitHub release)
- 34 sentences, 817 words, narration track 294.88 s (2.77 words/s); the words in `build/words.json` match the script sentence by sentence (0 mismatches).
- Every sentence's own audio decays to silence (last 30 ms of each sentence at -53 dBFS or quieter), so none is cut off.
- The speech itself ends at about 294.2 s (the unvoiced "th" of the last word, "math", at 294.05 to 294.2 s by band energy); the word-timing file puts the last word's end at the end of the sentence audio, 294.88 s; the mix and the video run to 297.68 s, so the last word ends 3.5 s before the audio ends.
- Final file: -16.0 LUFS integrated, sample peak -1.5 dBFS; narration and the final audio line up within 10 ms (cross-correlation), so the chapter times in the description match the video.
- Pronunciation: `build/phonemes.txt` read sentence by sentence (copied into `script.md`). One respelling in `say`: "pro-rata" is written "pro rate a" (read "pro-RAY-tuh"); "IRA" (eye-are-ay), "I R S", "four oh one k", "eighty-six oh six", "sep", "simple", "Roth", "backdoor" and "MoneyScope" read correctly.

## Looked at by eye (frames taken from `video.mp4`)
- 0.0 s (first frame) and 1.0 s: "BACKDOOR ROTH IRA / TAX-FREE, OR 90% TAXABLE? [EXAMPLE]" with the December 31 calendar page between the locked front door and the back door; source line "Example math: MoneyScope, with the IRS Form 8606 method".
- Final build: 15, 30, 45, 60, 75, 88, 90, 99, 101.5, 104, 120, 135, 150, 165, 180, 195, 210, 217.5, 223.5, 225, 235.5, 240, 255, 270, 277, 285 and 297.5 s; first full build (same frames except the round-2 changes): 7, 22, 29, 30.5, 31.5, 33, 35, 37, 52, 67, 82, 112, 127, 142, 157, 172, 187, 202, 217, 232, 247, 262, 277 and 290 s. Every scene reads correctly, no overlapping or clipped text, captions match the narration, the chapter name and source line are on every scene, "EXAMPLE" is on every example scene, and the 2018 quote card carries "INFORMAL REMARKS, NOT FORMAL IRS GUIDANCE" from the moment it opens.
- Income bars (0:23 to 1:02): drawn to scale from $0; the gold phase-out range starts where the green bar ends for 2026 and moves to the 2027 places only when "moved" is said.
- 3D plates: 502 rendered frames scanned in code for pure-black patches (none); the first frames of every drawn run of all 7 plates checked in contact sheets.
- `thumbnail.jpg`: 1280x720, "IRS RULES · 2026 & 2027 / BACKDOOR ROTH IRA / THE DEC 31 TAX TRAP" over the open back door; readable at 320x180.

## Fix rounds used: 2 of 2 (no new narration)
- Round 1 (3D): two plates showed a stale 3D state in the frames drawn just before an animation (the 2026 income bars showed the gold range and red block at their 2027 places; the small conversion column stood on the right-hand pedestal). `plates.py` got an `init` for each of those animations and 101 frames of the 'who' and 'pot' plates were drawn again (97 in the morning session, 4 lead-in frames found and redrawn in the finishing session).
- Round 2 (2D only): the two quote cards were empty for 4 to 5 s and the "informal remarks" caveat was on screen only 1.7 s; three labels were on screen under 1.6 s; the "NEW FROM THE IRS" chip covered the top of a 3D marker. Their times and one position were changed in `scenes.py`, then every frame was composed and encoded again.

