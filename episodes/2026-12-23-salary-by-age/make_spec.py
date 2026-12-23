"""Builds spec.json for this episode (sentences, chapters, scenes, facts, checks, post text).
Wednesday long-form (16:9, "format": "long") on the 3D path ("renderer": "3d"): real Blender charts plus
2D text, counters and captions composed on top. Usage: python3 make_spec.py   (writes spec.json next to this file)"""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

# (spoken text: numbers as words, caption: numerals, kind, optional pause after in seconds)
SENTENCES = [
    # 0  SALARY BY AGE
    ("This is the typical full-time pay in America at every age: about thirty-five thousand five hundred dollars a year for teenagers, about seventy-three thousand five hundred for ages thirty-five to forty-four, and no older group earns more.",
     "This is the typical full-time pay in America at every age: about $35,500 a year for teenagers, about $73,500 for ages 35 to 44, and no older group earns more", "hook"),
    ("Where do you stand for your age?",
     "Where do you stand for your age?", "question"),
    ("Find your age group, and stay for the number that puts a paycheck in the top ten percent.",
     "Find your age group, and stay for the number that puts a paycheck in the top 10%", "normal", 0.45),
    # 3  WHAT THESE NUMBERS ARE
    ("These numbers come from the Bureau of Labor Statistics, for July through September of twenty twenty-six, and they cover one hundred twenty-two million full-time wage and salary workers.",
     "These numbers come from the Bureau of Labor Statistics, for July through September of 2026, and they cover 122 million full-time wage and salary workers", "normal"),
    ("It's their usual weekly pay before taxes, including the overtime, tips and commissions they usually get, and we multiply it by fifty-two weeks to show a year.",
     "It's their usual weekly pay before taxes, including the overtime, tips and commissions they usually get, and we multiply it by 52 weeks to show a year", "normal"),
    ("Full-time means thirty-five hours a week or more, so part-time workers and the self-employed are not in these numbers.",
     "Full-time means 35 hours a week or more, so part-time workers and the self-employed are not in these numbers", "normal"),
    ("And every figure is a median: line up all the workers by pay, and the median is the one in the middle.",
     "And every figure is a median: line up all the workers by pay, and the median is the one in the middle", "normal"),
    ("An average is different, because the biggest paychecks pull it up.",
     "An average is different, because the biggest paychecks pull it up", "normal"),
    ("Social Security's wage data for twenty twenty-five shows it: the average was about sixty-nine thousand nine hundred dollars, but the median was about forty-six thousand eight hundred.",
     "Social Security's wage data for 2025 shows it: the average was about $69,900, but the median was about $46,800", "normal"),
    ("So most workers earn less than the average, and that's why we use the median here.",
     "So most workers earn less than the average, and that's why we use the median here", "normal", 0.45),
    # 10  EVERY AGE GROUP
    ("Start with teenagers, sixteen to nineteen: six hundred eighty-two dollars a week, about thirty-five thousand five hundred a year. Fewer than two million of them work full-time.",
     "Start with teenagers, 16 to 19: $682 a week, about $35,500 a year. Fewer than 2 million of them work full-time", "normal"),
    ("Ages twenty to twenty-four: eight hundred two dollars a week, about forty-one thousand seven hundred a year.",
     "Ages 20 to 24: $802 a week, about $41,700 a year", "normal"),
    ("Twenty-five to thirty-four: one thousand one hundred seventy-three dollars a week, about sixty-one thousand a year. That's forty-six percent more than ages twenty to twenty-four, the biggest step on the chart.",
     "25 to 34: $1,173 a week, about $61,000 a year. That's 46% more than ages 20 to 24, the biggest step on the chart", "normal"),
    ("Thirty-five to forty-four: one thousand four hundred fourteen dollars a week, about seventy-three thousand five hundred a year, the highest of any age group.",
     "35 to 44: $1,414 a week, about $73,500 a year, the highest of any age group", "reveal"),
    ("Forty-five to fifty-four: one thousand four hundred seven dollars a week, about seventy-three thousand two hundred a year. That's seven dollars a week less, basically a tie.",
     "45 to 54: $1,407 a week, about $73,200 a year. That's $7 a week less, basically a tie", "normal"),
    ("Fifty-five to sixty-four: one thousand three hundred seventy-six dollars a week, about seventy-one thousand six hundred a year.",
     "55 to 64: $1,376 a week, about $71,600 a year", "normal"),
    ("And sixty-five and older, for the nearly six million still working full-time: one thousand one hundred sixty-five dollars a week, about sixty thousand six hundred a year.",
     "And 65 and older, for the nearly 6 million still working full-time: $1,165 a week, about $60,600 a year", "normal"),
    ("If you work full-time and earn more than your group's number, you're in the top half for your age. Earn less, and you're in the bottom half.",
     "If you work full-time and earn more than your group's number, you're in the top half for your age. Earn less, and you're in the bottom half", "normal", 0.45),
    # 18  THE SHAPE, AND ONE CAUTION
    ("Look at the shape: a steep climb to the thirty-five to forty-four group, almost flat through fifty-four, then lower.",
     "Look at the shape: a steep climb to the 35 to 44 group, almost flat through 54, then lower", "normal"),
    ("One caution: this is a snapshot of different people in the same three months, not a forecast of your own pay.",
     "One caution: this is a snapshot of different people in the same 3 months, not a forecast of your own pay", "normal"),
    ("It doesn't say your pay stops rising at forty-five. It says the people who are forty-five to fifty-four today earn about the same as the group ten years younger.",
     "It doesn't say your pay stops rising at 45. It says the people who are 45 to 54 today earn about the same as the group 10 years younger", "normal"),
    ("And age is not the biggest divider. Among full-time workers twenty-five and older, those with a bachelor's degree or more have a median of one thousand seven hundred fifty-two dollars a week, against nine hundred ninety-three for those with only a high school diploma.",
     "And age is not the biggest divider. Among full-time workers 25 and older, those with a bachelor's degree or more have a median of $1,752 a week, against $993 for those with only a high school diploma", "normal"),
    ("That gap, seven hundred fifty-nine dollars a week, is about three times the widest gap between any two age groups over twenty-five.",
     "That gap, $759 a week, is about 3 times the widest gap between any two age groups over 25", "normal", 0.45),
    # 23  MEN AND WOMEN BY AGE
    ("Now split each age group into men and women.",
     "Now split each age group into men and women", "normal"),
    ("Men's median is highest at forty-five to fifty-four: one thousand five hundred sixty-three dollars a week, about eighty-one thousand three hundred a year.",
     "Men's median is highest at 45 to 54: $1,563 a week, about $81,300 a year", "normal"),
    ("Women's median is highest one group earlier, at thirty-five to forty-four: one thousand two hundred sixty-three dollars a week, about sixty-five thousand seven hundred a year.",
     "Women's median is highest one group earlier, at 35 to 44: $1,263 a week, about $65,700 a year", "normal"),
    ("And the gap is wider in the older groups: women's median is about ninety percent of men's at twenty-five to thirty-four, and about seventy-six percent at fifty-five to sixty-four.",
     "And the gap is wider in the older groups: women's median is about 90% of men's at 25 to 34, and about 76% at 55 to 64", "normal"),
    ("These are raw medians: they don't adjust for occupation, hours or experience.",
     "These are raw medians: they don't adjust for occupation, hours or experience", "normal", 0.45),
    # 28  TOP 25% AND TOP 10%
    ("Now forget age, and rank yourself against all one hundred twenty-two million full-time workers.",
     "Now forget age, and rank yourself against all 122 million full-time workers", "normal"),
    ("The bottom ten percent earn less than six hundred thirty-four dollars a week, about thirty-three thousand a year.",
     "The bottom 10% earn less than $634 a week, about $33,000 a year", "normal"),
    ("A quarter earn less than eight hundred forty-nine dollars a week, about forty-four thousand a year.",
     "A quarter earn less than $849 a week, about $44,000 a year", "normal"),
    ("The middle is one thousand two hundred thirty-two dollars a week, about sixty-four thousand a year.",
     "The middle is $1,232 a week, about $64,000 a year", "normal"),
    ("Above one thousand nine hundred eight dollars a week, about ninety-nine thousand a year, you're in the top quarter.",
     "Above $1,908 a week, about $99,000 a year, you're in the top quarter", "normal"),
    ("And the top ten percent starts at two thousand nine hundred nineteen dollars a week: about one hundred fifty-two thousand dollars a year.",
     "And the top 10% starts at $2,919 a week: about $152,000 a year", "reveal", 0.5),
    # 34  PAY VS. PRICES
    ("One more number: over the past year, that median paycheck grew one point five percent, while consumer prices rose three point five percent.",
     "One more number: over the past year, that median paycheck grew 1.5%, while consumer prices rose 3.5%", "normal"),
    ("So the typical paycheck lost ground to prices.",
     "So the typical paycheck lost ground to prices", "normal", 0.45),
    # 36  RECAP
    ("So: find your age group's median, see which side of it you're on, and remember it measures a paycheck, not wealth.",
     "So: find your age group's median, see which side of it you're on, and remember it measures a paycheck, not wealth", "normal"),
    ("A bigger paycheck only builds wealth when part of it gets saved and invested.",
     "A bigger paycheck only builds wealth when part of it gets saved and invested", "normal"),
    ("Where do you stand: above or below the median for your age?",
     "Where do you stand: above or below the median for your age?", "question"),
    ("Comment your age group and above or below, send this to someone who's about to ask for a raise, and follow MoneyScope for more money math.",
     "Comment your age group and ABOVE or BELOW, send this to someone who's about to ask for a raise, and follow MoneyScope for more money math", "normal"),
]

CHAPTERS = [
    {"title": "Salary by age: the full chart", "start_sentence": 0, "short": "Salary by age"},
    {"title": "What these numbers are (median vs. average)", "start_sentence": 3, "short": "What the numbers are"},
    {"title": "Every age group, 16-19 to 65+", "start_sentence": 10, "short": "Every age group"},
    {"title": "The shape, and one caution", "start_sentence": 18, "short": "The shape + one caution"},
    {"title": "Men and women by age", "start_sentence": 23, "short": "Men and women by age"},
    {"title": "Top 25% and top 10%: where the lines are", "start_sentence": 28, "short": "Top 25% and top 10%"},
    {"title": "Pay vs. prices", "start_sentence": 34, "short": "Pay vs. prices"},
    {"title": "Recap", "start_sentence": 36, "short": "Recap"},
]


def sentence(row):
    d = {"say": row[0], "caption": row[1], "kind": row[2]}
    if len(row) > 3:
        d["pause_after"] = row[3]
    return d


spec = {
    "slug": HERE.name,
    "format": "long",
    "renderer": "3d",
    "series": "One-off (long-form explainer)",
    "status": "Built 2026-12-23 for the Wednesday long-form (Michael's queued topic). Posting details are added to posted.md and runs/ by the posting step.",
    "topic": ("Where do you stand with the average/median salary of someone of YOUR age. Do every age group. (Michael's topic.) "
              "Angle: find your age group: the median full-time pay for every age (BLS, July-September 2026), why median "
              "and not average, where pay peaks, men and women by age, and the weekly pay that starts the top 25% and top 10%."),
    "post_at_et": "2026-12-23T16:00:00-05:00",
    "chapters": CHAPTERS,
    "sentences": [sentence(r) for r in SENTENCES],
    "scenes": [],
}
try:
    from scenes import build  # scenes.py adds scenes, facts, checks, metadata
    build(spec)
except ImportError:
    pass
(HERE / "spec.json").write_text(json.dumps(spec, indent=1, ensure_ascii=False) + "\n")
print("spec.json written:", len(spec["sentences"]), "sentences,", sum(len(s[0].split()) for s in SENTENCES), "words,", len(spec["scenes"]), "scenes")
