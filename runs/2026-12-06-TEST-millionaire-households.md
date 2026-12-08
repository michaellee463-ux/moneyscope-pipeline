# 2026-12-06 TEST (not posted): What 29 Million Millionaire Households Have in Common (Not a Business)

- **Status: PASSED by Michael on 2026-12-06 (10:20 PM ET) and posted on 2026-12-07 at 17:00 ET (first scheduled for 2026-12-08 16:00 ET, moved at his request); see runs/2026-12-07-POSTED-millionaire-households.md.** It was built as a test for his review and stayed unposted until he passed it. The topic was never in the topic queue.
- Episode: episodes/2026-12-06-millionaire-billionaire-paths (74.2 s, 1080x1920, all QC passed), branch `claude/project-thread-t61ijr`.
- Topic (Michael): which path made the most millionaires to date, then billionaires.
- Data: Fed 2025 Survey of Consumer Finances public data files (own weighted analysis, code and results in the episode's `research/`), Forbes World's Billionaires 2026 facts (3,428; 67% self-made), UBS Billionaire Ambitions 2026 (3,302).
- Using vidIQ: 0 credits (resets 2026-12-22), no paid lookups. Metricool: myth-busting framing leads the channel. Web: "what millionaires have in common" is evergreen; UBS published its yearly billionaire report Dec 3.
- Fable 5.2 (max) ran every step, including two independent fact-checks by separate Fable max checkers.
- Fact-check round 1: all numbers reproduced from the raw data, FAIL on wording ("path", "paycheck", "held for decades", "of any size", "29 million millionaires"). Script rewritten as "what they have in common" and re-recorded.
- Fact-check round 2: PASS WITH FIXES, no wrong number. Applied both must-fix items (on-screen "DO THESE HOUSEHOLDS OWN A BUSINESS?", TikTok caption gives both halves of the inheritance split) plus "the catch is age", "owned today", and the Forbes wording in the description. Left as is: the closing question "Which one are you building?" and "About half received".
- First video on the 3D pipeline (`"renderer": "3d"`): 14 scenes, 711 3D frames (about 55 min on 4 cores), text and captions composed in 2D. Two render bugs found and fixed on the way: persistent render data made the denoiser black out chart bars (now off), and scenes now render one process each.
- Cloud limit: the Fed data files (federalreserve.gov downloads, Berkeley SDA tool) are blocked from the cloud workspace, so the microdata step ran in a browser on Michael's Mac. Michael wants all future runs cloud-only: either allow federalreserve.gov in the cloud environment's network settings or build Fed topics on published tables (Fed web pages open with WebFetch).
- Pinned comment: Which one are you building: a home and a retirement account, a business stake, or both?
