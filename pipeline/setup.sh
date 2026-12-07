#!/usr/bin/env bash
# One-time (per cloud run) environment setup. Safe to re-run.
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
PY="${PYTHON:-python3}"
PIP="$PY -m pip install --quiet --break-system-packages"

# Python deps (voice, audio, encode, thumbnail)
$PIP kokoro-onnx soundfile librosa pyloudnorm imageio-ffmpeg pillow numpy fonttools

# Blender: apt first (cloud Linux), else the bpy wheel from PyPI
if ! command -v blender >/dev/null && [ ! -x /Applications/Blender.app/Contents/MacOS/Blender ]; then
  if command -v apt-get >/dev/null; then
    if [ "$(id -u)" = 0 ]; then SUDO=""; elif sudo -n true 2>/dev/null; then SUDO=sudo; else SUDO=""; fi
    $SUDO apt-get update -qq && $SUDO apt-get install -y -qq blender >/dev/null || true
  fi
  command -v blender >/dev/null || $PIP bpy || echo "WARNING: no Blender and no bpy wheel"
fi

# 3D episodes ("renderer": "3d") render inside python3 and need Blender as a Python module (the bpy wheel),
# also when a blender program is installed. The 3D pipeline was built and tested on bpy 5.3.0.
$PY -c "import bpy" 2>/dev/null || $PIP bpy==5.3.0 || $PIP bpy \
  || echo "WARNING: bpy wheel not installed: 3D episodes cannot render (classic episodes still can)"

# Kokoro model files: ONLY from the kokoro-onnx GitHub release (never Hugging Face)
mkdir -p "$ROOT/models"
REL=https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0
[ -s "$ROOT/models/kokoro-v1.0.onnx" ] || curl -sSLf -o "$ROOT/models/kokoro-v1.0.onnx" "$REL/kokoro-v1.0.onnx"
[ -s "$ROOT/models/voices-v1.0.bin" ]  || curl -sSLf -o "$ROOT/models/voices-v1.0.bin"  "$REL/voices-v1.0.bin"
echo "setup ok"
