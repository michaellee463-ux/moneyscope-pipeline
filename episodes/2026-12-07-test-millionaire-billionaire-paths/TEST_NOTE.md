# TEST RUN — NOT POSTED

This episode is a test made on Dec 7, 2026 at Michael's request (topic given by him directly: which path made the most
millionaires according to real data, then the same for billionaires).

- **It has not been posted or scheduled anywhere.** No Metricool post was created, `posted.md` has no row for it, and
  `topics/moneyscope.md` was not read or changed.
- It waits for Michael's approval. If approved, it still needs the normal posting step (fresh fact check, commit-pinned media
  URLs, Metricool schedule from `config/publish.json`, posted.md row).
- Lives on branch `claude/test-millionaire-paths` only (not on main).

## What is different from a normal daily episode

- Graphics: real 3D scenes (headless Blender 4.0 Cycles: perspective camera, sun shadows, six sets) under a full-resolution 2D
  text layer, instead of the flat `pipeline/render.py` scenes. Code is in `tools/`:
  `make_spec.py` (script, on-screen text, facts, checks, copy) → `pipeline/verify.py`, `voice.py`, `audio.py` →
  `tools/align.py` (speech recognition: word times) → `tools/scene3d.py` (3D frames, 720x1280, + label anchors) →
  `tools/overlay.py` (text layer at 1080x1920, thumbnail) → `pipeline/finalize.py` (encode + checks) → `tools/report.py`
  (narration check, QC report with a scan of every frame; `tools/qc_notes.md` holds the hand-written review notes) →
  `tools/make_docs.py` (script.md, research.md, copy.md).
  `run_test.sh` lists the exact commands.
- Length limit for this test: 61.0–75.0 s. Final file: 73.688 s (ffprobe).
- Two fix-and-rebuild rounds were allowed and both were used; what each changed is in `qc_report.md`.
- Files: `video.mp4`, `thumbnail.jpg` (1080x1920), `script.md`, `research.md`, `numbers.md`, `narration_check.md`,
  `qc_report.md`, `copy.md`, `spec.json`.
