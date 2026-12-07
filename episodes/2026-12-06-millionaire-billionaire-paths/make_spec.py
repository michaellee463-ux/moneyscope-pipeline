"""Builds spec.json for this episode (sentences, 3D scenes, facts, checks, post text).
Usage: python3 make_spec.py   (writes spec.json next to this file)"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent

SENTENCES = [
    ("America has twenty-nine million millionaire households, about one in five.",
     "America has 29 million millionaire households, about 1 in 5", "hook"),
    ("What do most of them have in common?",
     "What do most of them have in common?", "question"),
    ("Federal Reserve data shows two in three don't own a business at all, and for only one in ten is a business their biggest asset.",
     "Federal Reserve data shows 2 in 3 don't own a business at all, and for only 1 in 10 is a business their biggest asset", "normal"),
    ("About half received an inheritance or a large gift, and about half say they never did.",
     "About half received an inheritance or a large gift, and about half say they never did", "normal"),
    ("What most of them share is ordinary: a home and a retirement account.",
     "What most of them share is ordinary: a home and a retirement account", "reveal"),
    ("Ninety-six percent own their home, eighty-seven percent have retirement accounts, and for nearly six in ten, one of those two is their biggest asset.",
     "96% own their home, 87% have retirement accounts, and for nearly 6 in 10, one of those two is their biggest asset", "normal"),
    ("Nearly one in three has at least a million dollars in retirement accounts alone.",
     "Nearly 1 in 3 has at least $1 million in retirement accounts alone", "normal"),
    ("The catch is age: the typical millionaire household is headed by someone sixty-three years old.",
     "The catch is age: the typical millionaire household is headed by someone 63 years old", "normal"),
    ("Climb higher and the picture flips: above twenty-five million dollars, almost nine in ten own a stake in a private business.",
     "Climb higher and the picture flips: above $25 million, almost 9 in 10 own a stake in a private business", "reveal"),
    ("At the very top, Forbes counts about thirty-four hundred billionaires worldwide.",
     "At the very top, Forbes counts about 3,400 billionaires worldwide", "normal"),
    ("Two in three are self-made entrepreneurs and investors, and the rest are heirs.",
     "2 in 3 are self-made entrepreneurs and investors, and the rest are heirs", "normal"),
    ("So the pattern is ownership: most millionaire households hold ordinary assets, and the biggest fortunes are tied to owning businesses.",
     "So the pattern is ownership: most millionaire households hold ordinary assets, and the biggest fortunes are tied to owning businesses", "reveal"),
    ("Which one are you building?", "Which one are YOU building?", "question"),
    ("Follow MoneyScope for more money math.", "Follow MoneyScope for more money math", "normal"),
]

spec = {
    "slug": HERE.name,
    "series": "One-off (myth-busting)",
    "status": "Test build, PASSED by Michael on Dec 6, 2026 (10:20 PM ET), with a new vertical thumbnail he asked for. Posting details are in posted.md and runs/.",
    "topic": "What most millionaire households have in common (Fed SCF 2025 microdata: home + retirement accounts vs business vs inheritance), then billionaires (Forbes 2026, UBS Dec 2026). Michael's topic: which path made the most millionaires, then billionaires.",
    "renderer": "3d",
    "sentences": [{"say": s, "caption": c, "kind": k} for s, c, k in SENTENCES],
    "scenes": [],
}
try:
    from scenes import build  # scenes.py adds scenes, facts, checks, metadata
    build(spec)
except ImportError:
    pass
(HERE / "spec.json").write_text(json.dumps(spec, indent=1, ensure_ascii=False) + "\n")
print("spec.json written:", len(spec["sentences"]), "sentences,", sum(len(s[0].split()) for s in SENTENCES), "words,", len(spec["scenes"]), "scenes")
