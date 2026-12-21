"""Builds spec.json for this episode (sentences, 3D scenes, facts, checks, post text).
Usage: python3 make_spec.py   (writes spec.json next to this file)"""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

SENTENCES = [
    ("One hundred dollars in U.S. stocks in nineteen twenty-eight grew to one point one six million by twenty twenty-five.",
     "$100 in U.S. stocks in 1928 grew to $1.16 million by 2025", "hook"),
    ("In Treasury bonds: under eight thousand.",
     "In Treasury bonds: under $8,000", "normal"),
    ("Why does anyone still own bonds?",
     "WHY does anyone still own bonds?", "question"),
    ("By nineteen thirty-two, stocks had crashed sixty-five percent, and took until nineteen thirty-six to recover.",
     "By 1932, stocks had crashed 65%, and took until 1936 to recover", "normal"),
    ("In two thousand eight they lost thirty-seven percent, while bonds gained twenty.",
     "In 2008 they lost 37%, while bonds gained 20%", "normal"),
    ("Still, stocks ended with about a hundred fifty times as much.",
     "Still, stocks ended with about 150 times as much", "normal"),
    ("One reason people hold bonds: in twenty-one of the twenty-six years stocks fell, bonds rose.",
     "One reason people hold bonds: in 21 of the 26 years stocks fell, bonds rose", "reveal"),
    ("But after inflation, bonds bought at the end of nineteen forty took fifty-one years to break even.",
     "But after inflation, bonds bought at the end of 1940 took 51 years to break even", "normal"),
    ("Over all ninety-eight years, their buying power grew about four times. Stocks: over six hundred times.",
     "Over all 98 years, their buying power grew about 4 times. Stocks: over 600 times", "normal"),
    ("A new hundred-year study shows a similar gap: one dollar became almost fifteen thousand in stocks, a hundred seventeen in bonds.",
     "A new 100-year study shows a similar gap: $1 became almost $15,000 in stocks, $117 in bonds", "normal"),
    ("But that's history before fees and taxes, not a promise: in the eighteen hundreds, the same study says, they ran like a horse race.",
     "But that's history before fees and taxes, not a promise: in the 1800s, the same study says, they ran like a horse race", "reveal"),
    ("Which do you hold: stocks, bonds, or both?",
     "Which do YOU hold: stocks, bonds, or both?", "question"),
    ("Comment one word, and follow MoneyScope for more money math.",
     "Comment ONE word, and follow MoneyScope for more money math", "normal"),
]

spec = {
    "slug": HERE.name,
    "series": "One-off (stocks or bonds)",
    "status": "Built 2026-12-21 for the Monday Short (Michael's queued topic). Posting details are in posted.md and runs/.",
    "topic": ("Choosing stocks or bonds? Show their growth side by side over the last 100 years (Michael's queued topic). "
              "Angle: $100 in U.S. stocks at the start of 1928 became $1.16 million by the end of 2025, and under $8,000 in "
              "10-year Treasury bonds (NYU Stern data, 98 years), so why does anyone own bonds? Because in 21 of the 26 years "
              "stocks fell, bonds rose. But bonds have their own risk, inflation. A new 100-year study (1926 to 2025) shows a "
              "similar gap, and the same book warns that the 1800s looked different."),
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
