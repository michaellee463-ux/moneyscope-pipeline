"""Builds spec.json for this episode (sentences, 3D scenes, facts, checks, post text).
Usage: python3 make_spec.py   (writes spec.json next to this file)"""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

SENTENCES = [
    ("America added over twelve hundred new millionaires a day last year.",
     "America added over 1,200 new millionaires a day last year", "hook"),
    ("How are most millionaires actually made?",
     "How are most millionaires actually MADE?", "question"),
    ("In a Harris Poll, seventy-nine percent of American millionaires called their wealth self-made, twelve percent inherited, and five percent a windfall.",
     "In a Harris Poll, 79% of American millionaires called their wealth self-made, 12% inherited, and 5% a windfall", "normal"),
    ("But in Federal Reserve survey data, about half of millionaire households report an inheritance or a large gift, and about half report none.",
     "But in Federal Reserve survey data, about half of millionaire households report an inheritance or a large gift, and about half report none", "reveal"),
    ("A study of earlier Fed surveys found those transfers averaged under a fifth of millionaires' wealth.",
     "A study of earlier Fed surveys found those transfers averaged under a fifth of millionaires' wealth", "normal"),
    ("And economists disagree: Fed researchers traced twenty-six percent of all American wealth to inheritances and gifts, or fifty-one percent, depending on the growth rate assumed.",
     "And economists disagree: Fed researchers traced 26% of all American wealth to inheritances and gifts, or 51%, depending on the growth rate assumed", "reveal"),
    ("What does show up is time: Fidelity's four oh one k millionaires average fifty-eight years old, and have been saving for twenty-five years.",
     "What does show up is time: Fidelity's 401(k) millionaires average 58 years old, and have been saving for 25 years", "normal"),
    ("They put away about twenty-six percent of pay, counting employer money.",
     "They put away about 26% of pay, counting employer money", "normal"),
    ("So the data points to slow: decades of steady investing, and for about half, an inheritance or a large gift.",
     "So the data points to SLOW: decades of steady investing, and for about half, an inheritance or a large gift", "reveal"),
    ("What percent of your pay do you invest?",
     "What percent of YOUR pay do you invest?", "question"),
    ("Comment your number, and follow MoneyScope for more money math.",
     "Comment YOUR number, and follow MoneyScope for more money math", "normal"),
]

spec = {
    "slug": HERE.name,
    "series": "One-off (self-made or inherited)",
    "status": "Built 2026-12-19 for the Saturday Short (Michael's queued topic). Posting details are in posted.md and runs/.",
    "topic": ("Based on data, how are most millionaires made in the USA (Michael's queued topic). Angle: self-made or inherited? "
              "What millionaires say (Harris Poll for Northwestern Mutual), what Federal Reserve survey data shows about "
              "inheritances and gifts, how much of their wealth those transfers explain and why economists disagree, and the "
              "one thing every source shows: time (Fidelity's 401(k) millionaires)."),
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
