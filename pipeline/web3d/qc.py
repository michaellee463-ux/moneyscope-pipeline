"""Final file check: python3 pipeline/web3d/qc.py <episode_dir>   -> build/video_qc.json, exit 1 on failure.
Size, codec, frame count and length, loudness and peak, and any black, frozen or silent stretch (the checks run side by side)."""
import json, re, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
ep = Path(sys.argv[1]); v = str(ep / "video.mp4"); tl = json.load(open(ep / "build/timeline.json")); ff = lambda *a: subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", v, *a, "-f", "null", "-"], capture_output=True, text=True).stderr
pr = json.loads(subprocess.run(["ffprobe", "-v", "error", "-count_packets", "-show_streams", "-show_format", "-of", "json", v], capture_output=True, text=True).stdout); V = next(s for s in pr["streams"] if s["codec_type"] == "video"); A = next(s for s in pr["streams"] if s["codec_type"] == "audio")
with ThreadPoolExecutor(3) as ex: vid, lou, sil = [f.result() for f in (ex.submit(ff, "-an", "-vf", "scale=480:-2,blackdetect=d=0.2:pix_th=0.06,freezedetect=n=-62dB:d=1.5"), ex.submit(ff, "-vn", "-af", "ebur128=peak=true"), ex.submit(ff, "-vn", "-af", "silencedetect=n=-45dB:d=1.2"))]
s = lou[lou.rindex("Summary"):]; I = float(re.search(r"I:\s+(-?[\d.]+) LUFS", s)[1]); P = float(re.search(r"Peak:\s+(-?[\d.]+) dBFS", s)[1]); mb = Path(v).stat().st_size / 1e6; dur = float(pr["format"]["duration"]); n = int(V["nb_read_packets"])
w, h = tl.get("w", 1920), tl.get("h", 1080); lo, hi = (61, 75) if h > w else (180, 360)   # a Short is 61 to 75 s, a long-form 3 to 6 minutes
r = {f"h264 {w}x{h} 30 fps yuv420p": (V["codec_name"], V["width"], V["height"], V["r_frame_rate"], V["pix_fmt"]) == ("h264", w, h, "30/1", "yuv420p"), "aac 48 kHz": (A["codec_name"], A["sample_rate"]) == ("aac", "48000"), f"all {tl['frames']} frames": n == tl["frames"], f"{lo} to {hi} s": lo <= dur <= hi, "picture and sound end together": abs(float(V["duration"]) - float(A["duration"])) < .12, "under 100 MB": mb < 100, "loudness -16 +-1": abs(I + 16) <= 1, "true peak under -1": P <= -1, "no black": "black_start" not in vid, "no silence over 1.2 s (before the last 3 s)": all(float(x) > dur - 4 for x in re.findall(r"silence_start: ([\d.]+)", sil))}
fr = [float(x) for x in re.findall(r"freeze_start: ([\d.]+)", vid)]; out = dict(ok=all(r.values()), checks=r, duration=round(dur, 2), frames=n, size_mb=round(mb, 1), lufs=I, true_peak=P, still_stretches_over_1_5s=fr)
json.dump(out, open(ep / "build/video_qc.json", "w"), indent=1); print(json.dumps(out, indent=1)); sys.exit(not out["ok"])
