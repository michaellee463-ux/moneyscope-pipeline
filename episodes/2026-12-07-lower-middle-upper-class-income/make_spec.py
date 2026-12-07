"""Builds spec.json for this episode (sentences, 3D scenes, facts, checks, post text).
Usage: python3 make_spec.py   (writes spec.json next to this file)"""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

SENTENCES = [
    ("Middle class in America now means about fifty-eight thousand to one hundred seventy-five thousand dollars a year, by one widely used yardstick.",
     "Middle class in America now means about $58,000 to $175,000 a year, by one widely used yardstick", "hook"),
    ("Which class does your household land in?",
     "Which class does YOUR household land in?", "question"),
    ("The Census Bureau draws no class lines, but reports the median household made eighty-seven thousand four hundred sixty dollars in twenty twenty-five.",
     "The Census Bureau draws no class lines, but reports the median household made $87,460 in 2025", "normal"),
    ("The yardstick is Pew Research Center's: middle income is two-thirds to double that median, below is lower income, above is upper.",
     "The yardstick is Pew Research Center's: middle income is two-thirds to double that median, below is lower income, above is upper", "normal"),
    ("By Pew's count, about half of American adults are middle income, three in ten lower, and about two in ten upper.",
     "By Pew's count, about half of American adults are middle income, 3 in 10 lower, and about 2 in 10 upper", "normal"),
    ("But household size moves the lines: a single person is middle income from about thirty-seven thousand dollars, while a family of four needs about seventy-three thousand.",
     "But household size moves the lines: a single person is middle income from about $37,000, while a family of four needs about $73,000", "reveal"),
    ("Census data shows more levels: about one in ten Americans falls below the official poverty line, and the top tenth of households makes over two hundred sixty-one thousand dollars.",
     "Census data shows more levels: about 1 in 10 Americans falls below the official poverty line, and the top tenth of households makes over $261,000", "normal"),
    ("Split households into five equal groups, and the top fifth collects fifty-two percent of all income, while the bottom fifth gets three percent.",
     "Split households into five equal groups, and the top fifth collects 52% of all income, while the bottom fifth gets 3%", "reveal"),
    ("Which class are you in?", "Which class are YOU in?", "question"),
    ("Comment lower, middle, or upper, and follow MoneyScope for more money math.",
     "Comment LOWER, MIDDLE or UPPER, and follow MoneyScope for more money math", "normal"),
]

spec = {
    "slug": HERE.name,
    "series": "One-off (where do you rank)",
    "status": "Built 2026-12-07 for the Monday Short (Michael's queued topic). Posting details are in posted.md and runs/.",
    "topic": ("Where people fall in lower, middle and upper class based on US Census data, plus the other income levels the "
              "Census data shows (Michael's topic and note). Class lines: Pew Research Center's two-thirds-to-double rule on the "
              "Census Bureau's 2025 median; extra levels: official poverty line, top tenth, income fifths, top 5 percent."),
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
