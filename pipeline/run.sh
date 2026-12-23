#!/usr/bin/env bash
# Build one episode end to end:  pipeline/run.sh episodes/<slug>
# Steps stop at the first failure (set -e). Nothing here posts anything.
set -euo pipefail
EP="${1:?usage: pipeline/run.sh episodes/<slug>}"
HERE="$(cd "$(dirname "$0")" && pwd)"
ROOT="$(cd "$HERE/.." && pwd)"
PY="${PY:-python3}"

# Blender: prefer a blender binary (apt / Blender.app); fall back to `python -c import bpy`.
if [ -n "${BLENDER:-}" ]; then :;
elif command -v blender >/dev/null; then BLENDER=blender;
elif [ -x /Applications/Blender.app/Contents/MacOS/Blender ]; then BLENDER=/Applications/Blender.app/Contents/MacOS/Blender;
else BLENDER=""; fi

# 3D episodes ("renderer": "3d" in spec.json): real 3D plates (render3d.py) + 2D text and captions (compose.py).
RENDERER="$("$PY" -c "import json,sys; print(json.load(open(sys.argv[1] + '/spec.json')).get('renderer', 'classic'))" "$EP")"
if [ "$RENDERER" = "3d" ]; then
  echo "== 1/7 verify numbers";  "$PY" "$HERE/verify.py" "$EP"
  echo "== 2/7 narration";       "$PY" "$HERE/voice.py" "$EP"
  echo "== 3/7 music + mix + audio QC"; "$PY" "$HERE/audio.py" "$EP"
  echo "== 4/7 word timings + never-cut-off check"; "$PY" "$HERE/wordtimes.py" "$EP"
  # nothing a viewer has to read may flash by (unspoken notes 3 s or longer); DWELL=0 skips it for an old episode
  if [ "${DWELL:-1}" != "0" ]; then echo "== 4b on-screen dwell check"; "$PY" "$HERE/dwell.py" "$EP"; fi
  echo "== 5/7 3D plates (only the frames in which something moves)"
  # RENDER3D_ARGS: extra options for the plates, e.g. RENDER3D_ARGS="--fast-denoise" for a long-form episode
  # shellcheck disable=SC2086
  "$PY" "$HERE/render3d.py" "$EP" ${RENDER3D_ARGS:-} > "$EP/build/render3d.log" 2>&1 || { tail -30 "$EP/build/render3d.log"; echo "3D render failed"; exit 1; }
  grep -E "^PLATE|^RENDER3D DONE" "$EP/build/render3d.log"
  # one more still for the vertical thumbnail (plates.THUMB); thumbnail.py puts the headline on it
  "$PY" "$HERE/render3d.py" "$EP" --thumb > "$EP/build/render3d_thumb.log" 2>&1 || { tail -30 "$EP/build/render3d_thumb.log"; echo "thumbnail still failed"; exit 1; }
  grep -E "^THUMB" "$EP/build/render3d_thumb.log"
  echo "== 6/7 compose frames (plates + text + captions)"
  rm -rf "$EP/build/frames"
  "$PY" "$HERE/compose.py" "$EP" --jobs "${COMPOSE_JOBS:-4}"
  echo "== 7/7 encode + video QC + thumbnail"
  "$PY" "$HERE/finalize.py" "$EP"
  "$PY" "$HERE/thumbnail.py" "$EP"
  echo "BUILD OK: $EP/video.mp4  $EP/thumbnail.jpg"
  exit 0
fi

echo "== 1/6 verify numbers";  "$PY" "$HERE/verify.py" "$EP"
echo "== 2/6 narration";       "$PY" "$HERE/voice.py" "$EP"
echo "== 3/6 music + mix + audio QC"; "$PY" "$HERE/audio.py" "$EP"
echo "== 4/6 render";
rm -rf "$EP/build/frames"
JOBS="${RENDER_JOBS:-2}"   # parallel renderer processes sharing the frames folder
: > "$EP/build/render.log"
for j in $(seq 1 "$JOBS"); do
  if [ -n "$BLENDER" ]; then
    "$BLENDER" -b --factory-startup -P "$HERE/render.py" -- "$EP" > "$EP/build/render.$j.log" 2>&1 &
  else
    "$PY" "$HERE/render.py" "$EP" > "$EP/build/render.$j.log" 2>&1 &
  fi
  sleep 20
done
wait || true
cat "$EP"/build/render.*.log >> "$EP/build/render.log"
grep -q "RENDER DONE" "$EP/build/render.log" || { tail -30 "$EP/build/render.log"; echo "render failed"; exit 1; }
if [ -f "$EP/build/frame_map.json" ]; then  # long-form: fill still frames from their source frame
  "$PY" - "$EP" <<'PYEOF'
import json, shutil, sys
from pathlib import Path
b = Path(sys.argv[1]) / "build"
m = json.loads((b / "frame_map.json").read_text())
for f, s in m["copy"].items():
    dst = b / "frames" / f"{int(f):04d}.png"
    if not dst.exists() or dst.stat().st_size == 0:
        shutil.copyfile(b / "frames" / f"{int(s):04d}.png", dst)
print("filled", len(m["copy"]), "still frames")
PYEOF
fi
echo "== 5/6 encode + video QC"; "$PY" "$HERE/finalize.py" "$EP"
echo "== 6/6 thumbnail";        "$PY" "$HERE/thumbnail.py" "$EP"
echo "BUILD OK: $EP/video.mp4  $EP/thumbnail.jpg"
