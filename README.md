# MONEYSCOPE pipeline

Daily personal-finance Shorts / TikToks: "money math you can see".
A scheduled Claude task runs once a day, writes one episode spec, builds the video with the scripts here, commits it, and schedules it for 4:00 PM ET.

**Read [`docs/PRODUCTION_STANDARDS.md`](docs/PRODUCTION_STANDARDS.md) first. Every run follows it.**

## Layout
| Path | What |
|---|---|
| `pipeline/setup.sh` | Installs Python deps, Blender (apt) or `bpy`, Kokoro model (GitHub release only) |
| `pipeline/run.sh episodes/<slug>` | Builds one episode: verify → voice → audio → render → encode → thumbnail |
| `pipeline/verify.py` | Accuracy gate: every number must be sourced, computed in code, or explained |
| `pipeline/moneymath.py` | Money-math helpers (payoff, compounding, …). Add new ones here |
| `pipeline/voice.py` | Kokoro am_puck narration, one call per sentence, comma pauses, levelling |
| `pipeline/audio.py` | Generated music, compressor + limiter, −16 LUFS mix, audio QC |
| `pipeline/render.py` | Headless Blender (Cycles) 1080×1920 graphics + burned-in captions |
| `pipeline/scene3d.py`, `render3d.py`, `compose.py`, `wordtimes.py` | 3D pipeline (`"renderer": "3d"` in spec.json): real 3D scenes + crisp 2D text, see "3D episodes" below. With `"format": "long"` the same path makes the 1920×1080 long-form (1280×720 plates, landscape layout, chapter name + progress bar, shape overlays) |
| `pipeline/finalize.py` | H.264/AAC encode + video QC |
| `pipeline/thumbnail.py` | Thumbnail: vertical 1080×1920 (9:16) cover for Shorts, 1280×720 for long-form (bars, two numbers, or a poster over a 3D still) |
| `config/publish.json` | The only accounts the task may post to (+ forbidden Explorer Man IDs) |
| `episodes/<date>-<slug>/` | `spec.json` (script, scenes, facts, checks, post text), `video.mp4`, `thumbnail.jpg` |
| `posted.md` | Every posted video: date, topic, numbers, sources, post IDs. Never repeat a topic |
| `runs/` | Failure notes from daily runs |

`build/` folders and `models/` are not committed.

## Episode spec (short version)
`spec.json` has `sentences` (`say` = spoken words, numbers as words; `caption` = on-screen text; `kind` = hook/question/reveal), `scenes` (start at a sentence index), `facts` (value + source + URL), `checks` (math expressions re-run by `verify.py`), `allowed_numbers` (constants with a reason), `thumbnail`, and `metadata` (title, description, tags, TikTok caption). Copy the newest episode as a template.

## 3D episodes (`"renderer": "3d"`)
First used for `episodes/2026-12-06-millionaire-billionaire-paths` (copy it as a template). `pipeline/run.sh` picks this path by itself.
- The episode folder holds `make_spec.py` (narration), `scenes.py` (on-screen text, facts, checks, post copy) and `plates.py` (one small Blender scene per shot, built with the kit in `pipeline/scene3d.py`). `python3 make_spec.py` writes `spec.json`.
- Timing is tied to narration words: `"4:home"` = the word "home" in sentence 4, `"5$"` = end of sentence 5, plus or minus seconds (`pipeline/wordtimes.py`). Re-recording the voice does not break the sync, and `wordtimes.py` also proves that no sentence is cut off.
- `render3d.py` renders only the frames in which something moves (a few hundred, 720x1280, Cycles, about 4.5 s each on 4 cores), one process per scene. `compose.py` holds the last 3D frame in between, adds a slow push-in, and draws text, count-up numbers, captions and source lines at 1080x1920.
- Chart heights come from `scenes[].rows` in `spec.json`, so `verify.py` checks every plotted value. Charts use orthographic cameras, so bars and rings are exactly to scale.
- After a re-record, only scenes whose wording changed need a new 3D render: delete `build/plates/<scene id>` and run `render3d.py <episode> --only <scene id>`.
- Thumbnail: give `plates.py` a `THUMB` scene (a still with the subject in the lower half). `render3d.py --thumb` draws it once at 1080x1920 into `build/thumb_plate.png`, and `thumbnail.py` puts the headline from `thumbnail.lines` on top (`run.sh` does both).
- Keep persistent render data off (the default): with it on, the denoiser blacked out chart bars. `render3d.py --preview` renders 3 small stills per scene for layout checks.

## Build locally
```bash
bash pipeline/setup.sh
bash pipeline/run.sh episodes/2026-11-24-real-cost-black-friday
```
On a Mac with Blender.app, run.sh uses it automatically (GPU render ≈ 15–20 min). In the cloud it uses `blender` from apt or the `bpy` wheel (CPU render, slower).
