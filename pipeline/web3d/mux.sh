#!/bin/bash
# Joins the rendered pieces with the final mix: pipeline/web3d/mux.sh <episode_dir>   -> <episode_dir>/video.mp4 (under 95 MB, because GitHub refuses files over 100 MB)
set -e; EP=$(realpath "$1"); W=${MS_WORK:-/tmp/ms_work/$(basename "$EP")}; cd "$W"
N=$(python3 -c "import json;print(-(-json.load(open('$EP/build/timeline.json'))['frames']//150))"); G=$(ls segs/seg_*.mp4 | grep -vc part); [ "$N" = "$G" ] || { echo "only $G of $N pieces are rendered"; exit 1; }
ls segs/seg_*.mp4 | grep -v part | sort | sed "s/^/file '/;s/$/'/" > list.txt; V="-c:v libx264 -profile:v high -pix_fmt yuv420p -r 30 -g 60 -colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv"
ffmpeg -y -loglevel error -f concat -safe 0 -i list.txt -i "$EP/build/mix.wav" -map 0:v -map 1:a $V -preset medium -crf 18 -maxrate 9M -bufsize 18M -c:a aac -b:a 192k -ar 48000 -movflags +faststart out.mp4
S=$(stat -c %s out.mp4); echo "crf 18: $((S/1000000)) MB"
if [ "$S" -gt 95000000 ]; then
  D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 out.mp4); B=$(python3 -c "print(int(92e6*8/$D/1000-192-8))"); echo "two passes at $B kbps"
  ffmpeg -y -loglevel error -f concat -safe 0 -i list.txt $V -preset slow -b:v ${B}k -pass 1 -an -f null /dev/null
  ffmpeg -y -loglevel error -f concat -safe 0 -i list.txt -i "$EP/build/mix.wav" -map 0:v -map 1:a $V -preset slow -b:v ${B}k -maxrate 9M -bufsize 18M -pass 2 -c:a aac -b:a 192k -ar 48000 -movflags +faststart out.mp4
fi
cp out.mp4 "$EP/video.mp4"; ls -la "$EP/video.mp4"
