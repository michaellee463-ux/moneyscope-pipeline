#!/usr/bin/env bash
# Rebuilds this test episode from scratch. Run from the repo root after pipeline/setup.sh (Kokoro files, Python deps)
# and with Blender 4.0 on PATH. ASR model: sherpa-onnx NeMo Parakeet TDT 0.6b v2 (int8) from the k2-fsa/sherpa-onnx GitHub release.
# Does NOT post anything.
set -euo pipefail
EP=episodes/2026-12-07-test-millionaire-billionaire-paths
ASR=${ASR:-/tmp/asr/parakeet/sherpa-onnx-nemo-parakeet-tdt-0.6b-v2-int8}
python3 $EP/tools/make_spec.py
python3 pipeline/verify.py $EP
python3 pipeline/voice.py $EP
python3 pipeline/audio.py $EP
python3 $EP/tools/align.py $EP "$ASR"            # word timings -> build/words.json
python3 $EP/tools/timeline.py $EP                # prints scene windows and cues
for k in 0 1 2 3; do blender -b -t 1 -P $EP/tools/scene3d.py -- $EP render $k 4 > $EP/build/render_$k.log 2>&1 & done; wait
blender -b -t 1 -P $EP/tools/scene3d.py -- $EP anchors
blender -b -P $EP/tools/scene3d.py -- $EP thumb
python3 $EP/tools/overlay.py $EP frames
python3 $EP/tools/overlay.py $EP thumb
python3 pipeline/finalize.py $EP
python3 $EP/tools/report.py $EP
python3 $EP/tools/make_docs.py $EP
