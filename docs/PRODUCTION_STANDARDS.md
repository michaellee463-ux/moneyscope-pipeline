# MONEYSCOPE production standards

The daily task reads this file at the start of every run and follows it exactly.
If a rule here cannot be met, the run does **not** post; it writes a failure note (see the end).

## 1. Topic
- **Channel focus (owner's standing rule, Nov 29, 2026): investing and growing wealth for the normal person.** Not a loans-and-interest channel.
  - Core lanes: compounding and time (starting at 25 vs 35), what small monthly amounts grow into, retirement accounts (401(k), employer match, IRA, Roth vs traditional, contribution limits, catch-up), HSAs, how fees drag on growth over decades, diversified low-cost index investing *as a concept*, dollar-cost averaging / time in the market, emergency fund and high-yield savings vs inflation, Treasury bills and I bonds (how they work, current rates), Social Security and retirement timing, net worth and retirement savings by age (Fed SCF), the cost of waiting.
  - Debt, loans and interest-cost videos: **at most one in seven**, and only when framed around wealth (e.g. what that interest could have grown into). Never two in a row. Check `posted.md` before choosing one.
  - Within these lanes, pick the most viral angle available **today**: seasonal moments (new contribution limits, Social Security COLA, tax season, year-end, Fed rate decisions) and current news, plus what vidIQ shows.
- Format: "money math you can see". Shocking true numbers, scale comparisons, side-by-side ladders ($200/month from 25 vs 35, a 1% fee over 30 years, match vs no match, median vs average).
- **Growth rates:** any assumed return must be labelled on screen as an example ("Example: 7% a year, not guaranteed"), preferably shown at 2–3 rates side by side. Never present a return as expected, typical or promised unless it comes from a primary source and is labelled as historical.
- **The most extreme TRUE number is on screen at frame 1**, at full value (no count-up on the hook).
- Some videos open with a cliffhanger wh-question.
- Recurring series: **"What If You Invested…"** (main series) and **"The Real Cost of…"** (now framed as opportunity cost: what a habit, fee or delay costs in lost growth), plus one-offs. Roughly 2 series episodes per week.
- Never repeat a topic in `posted.md` (same core comparison = repeat, even with new numbers, unless the data year changed and the hook is new).
- **Never**: individual stock, fund, ETF or crypto picks or tickers; "buy X"; guaranteed returns; get-rich-quick claims; market predictions. Teach the math and the trade-off.

## 2. Accuracy (non-negotiable)
- Every number comes from a **primary source** (Census, BLS, IRS, SSA, Federal Reserve incl. SCF, BEA, Treasury/TreasuryDirect, SEC Investor.gov, CFPB, FDIC…) read in this run, using the most recent year available.
- Label the year on screen (scene `tag`). Never mix years in one comparison without saying so on screen.
- All math runs in code: add helpers to `pipeline/moneymath.py`, put every computed value in `spec.checks` (expression + expected value). `pipeline/verify.py` must pass; it fails on any number that is not a sourced fact, a computed check, or an explained constant.
- If a number cannot be verified, cut it. Examples/hypotheticals (e.g. "$35 a month") must be labelled as an example on screen.

## 3. Script and voice
- Schedule: a Short every day except Wednesday, which gets a long-form 16:9 video (1920x1080, 3–6 min, chapters, 1280x720 thumbnail). See docs/DAILY_TASK_PROMPT.md.
- Length: final Short 61–90 s. Hook sentence first, CTA last ("Follow MoneyScope for …").
- Spoken text (`say`) writes every number as words ("twenty-two point three six percent"); captions (`caption`) use numerals.
- Questions: **wh-questions only** (why/what/where/which/how). No yes/no, tag ("right?") or fragment questions; rewrite those as statements. `voice.py` enforces this.
- Kokoro TTS, voice **am_puck**, speed **1.0**, model files only from the kokoro-onnx GitHub release (`pipeline/setup.sh`). Never try Hugging Face first.
- One synth call per **whole sentence**. Never split at commas. Never pitch-bend. Never peak-normalize phrases.
- Pauses (Michael, Nov 30 2026: "the voice is choppy"): keep the model's own comma pauses (no stretching); ~0.12 s added between sentences, ~0.25 s after the hook, questions and big reveals (`kind`: hook / question / reveal). Narration should flow; total silence under ~15% of the track. Merge very short sentences rather than stacking them. Short tight pauses shorten the video, so plan about 200-215 spoken words for 61-75 s.
- Every sentence levelled to the same loudness, then one compressor + limiter on the whole narration. Final mix −16 LUFS (±1), true peak ≤ −1 dBFS. Music low underneath (17 dB under voice).
- Read `build/phonemes.txt` every run and fix any word that is mis-phonemized (respell it in `say`).
- `audio.py` QC must pass: no question > 1 dB louder than its neighbours, no clicks at pauses, no clipping, peak ≤ −1 dBFS.

## 4. Visuals
- 1080×1920, 30 fps, H.264 + AAC, rendered headless in Blender. **Shorts use the 3D look** (`"renderer": "3d"`: real Cycles 3D scenes from the episode's `plates.py`, with text, count-up numbers and captions composed on top; Michael passed the first one on Dec 6, 2026). Long-form can use the same 3D look since Dec 9, 2026 (`"format": "long"` + `"renderer": "3d"`: 1280×720 plates composed at 1920×1080, see `learnings.md` item 21). A build that runs out of time for 3D uses the classic renderer (`pipeline/render.py`, flat emission shading).
- Dark navy background; accents green (good), gold (neutral/brand), red (cost/danger); Archivo Black font; burned-in captions.
- Classic renderer scene types: `big_number`, `statement`, `title`, `ladder`, `compare`, `end_card`. Each scene starts at a sentence index (`at`); ladder rows reveal at sentence indices.
- Every data scene has a `tag` with the source and year (e.g. "Q3 2026 · Federal Reserve G.19").
- **Nothing a viewer has to read may flash by** (added Dec 23 2026 after a fact-check on another channel flagged notes that were up for under a second). `pipeline/dwell.py` runs in `run.sh` and stops the build if an unspoken note (3 or more words the narrator is not saying) is readable for under 3 s, or 0.3 s a word, or if any label or number is readable for under 1.5 s. Readable time is the time on screen minus the fades. The result goes into `qc.md`.
- Thumbnail (`pipeline/thumbnail.py`): a Short gets a **vertical 1080×1920 (9:16) cover**, never a horizontal one (Michael, Dec 6 2026; it is also what YouTube and Metricool ask for on Shorts and the shape of a TikTok cover). Long-form keeps 1280×720. Keep everything that matters between y 240 and 1680 (grids crop covers to 3:4, feeds cover the bottom). Layouts: a big headline (a question or the key number) over a 3D still, or kicker + the two numbers that make the point, or a bar chart. Check it by eye at phone-grid size before posting.

## 5. Post text
- YouTube title ≤ 70 characters, curiosity + number. Shorts type, not made for kids, public, AI-content declaration on (synthetic voice).
- Description: the math in bullets, how the math works, hashtags, then **Sources:** (name, release date, figure, URL), and it **ends with "Not financial advice."**
- TikTok caption: hook line, the key number with source + year, a wh-question, the line `▶ More money math on YouTube: search "MoneyScope" 💸`, 4–6 hashtags (include #moneytok #personalfinance #moneyscope; no #shorts), Source line, ends with "Not financial advice." Under 2,200 characters.

## 6. Posting
- Posting time **4:00 PM America/New_York** on both platforms (YouTube + TikTok, every video). If TikTok flags spam/pacing, post TikTok at 5:00 PM (≥ 1 h apart).
- Media URL: commit the MP4 + thumbnail, then use the **commit-pinned raw URL** `https://raw.githubusercontent.com/<owner>/<repo>/<sha>/<path>`. Never `/main/`.
- Destinations come **only** from `config/publish.json`. Never post to Explorer Man (Metricool brand 7928588, YouTube `UCxg5spwhAkHj7STl7kJswrg`, TikTok `Explorerman-s4r`). If a destination ID is not in `config/publish.json` → do not post.
- Before scheduling, count this month's published + pending posts for the posting service. If the plan limit would be hit → stop and leave a note.

## 7. Failure handling
- If any step fails (connector down, plan limit, render error, QC fail, unverifiable number): finish every step that can still be done, **do not post a broken video**, and write `runs/<date>-FAILED.md` saying what failed, the exact error, and what the owner must do. Commit it.
- On success append to `posted.md`: date, topic, series, key numbers, sources, post IDs, media URLs.
