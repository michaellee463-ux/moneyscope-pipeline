"""Builds spec.json for this episode (sentences, chapters, scenes, facts, checks, post text).
Wednesday long-form (16:9, "format": "long") on the 3D path ("renderer": "3d"): real Blender plates plus
2D charts and text composed on top. Usage: python3 make_spec.py   (writes spec.json next to this file)"""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

# (spoken text: numbers as words, caption: numerals, kind, optional pause after in seconds)
SENTENCES = [
    # 0  THE DECEMBER 31 NUMBER
    ("One number, locked in on December thirty-first, decides whether a backdoor Roth IRA is tax-free, or, in our example, ninety percent taxable.",
     "One number, locked in on December 31, decides whether a backdoor Roth IRA is tax-free, or, in our example, 90% taxable", "hook"),
    ("How does the backdoor Roth actually work, who needs it, and what keeps it tax-free?",
     "How does the backdoor Roth actually work, who needs it, and what keeps it tax-free?", "question", 0.45),
    # 2  WHO NEEDS IT
    ("A Roth IRA is the account where money grows tax-free, and qualified withdrawals in retirement come out tax-free too.",
     "A Roth IRA is the account where money grows tax-free, and qualified withdrawals in retirement come out tax-free too", "normal"),
    ("But the front door closes for high earners: for twenty twenty-six, a single filer starts losing the right to contribute at one hundred fifty-three thousand dollars of income, and loses it completely at one hundred sixty-eight thousand.",
     "But the front door closes for high earners: for 2026, a single filer starts losing the right to contribute at $153,000 of income, and loses it completely at $168,000", "normal"),
    ("For married couples filing jointly, that range is two hundred forty-two thousand to two hundred fifty-two thousand dollars.",
     "For married couples filing jointly, that range is $242,000 to $252,000", "normal"),
    ("And for twenty twenty-seven, the I R S just moved those cutoffs up, to one hundred seventy-three thousand and two hundred sixty thousand.",
     "And for 2027, the IRS just moved those cutoffs up, to $173,000 and $260,000", "normal"),
    ("Below the start of those ranges, nobody needs a backdoor: you can contribute directly. And a Roth four oh one k at work, if your plan offers one, has no income limit.",
     "Below the start of those ranges, nobody needs a backdoor: you can contribute directly. And a Roth 401(k) at work, if your plan offers one, has no income limit", "normal", 0.45),
    # 7  WHY IT'S LEGAL
    ("The backdoor is for people above those lines, and it exists because two rules sit side by side.",
     "The backdoor is for people above those lines, and it exists because two rules sit side by side", "normal"),
    ("Rule one: anyone with earned income can put money into a traditional IRA, at any income level. High earners with a retirement plan at work just can't deduct it.",
     "Rule one: anyone with earned income can put money into a traditional IRA, at any income level. High earners with a retirement plan at work just can't deduct it", "normal"),
    ("Rule two: since twenty ten, there's no income limit on converting a traditional IRA into a Roth IRA.",
     "Rule two: since 2010, there's no income limit on converting a traditional IRA into a Roth IRA", "normal"),
    ("And Congress put it in writing: the conference report on the twenty seventeen tax law says a person over the income limit can contribute to a traditional IRA, and convert it to a Roth.",
     "And Congress put it in writing: the conference report on the 2017 tax law says a person over the income limit can contribute to a traditional IRA, and convert it to a Roth", "reveal"),
    ("In twenty eighteen, an I R S official said it plainly on a tax webcast: it's allowed under the law.",
     "In 2018, an IRS official said it plainly on a tax webcast: it's allowed under the law", "normal", 0.45),
    # 12  THE 3 STEPS
    ("Here's the move, in three steps. Step one: contribute to a traditional IRA, and take no deduction.",
     "Here's the move, in three steps. Step one: contribute to a traditional IRA, and take no deduction", "normal"),
    ("The limit is seven thousand five hundred dollars for twenty twenty-six, and the same for twenty twenty-seven, or eight thousand six hundred if you're fifty or older.",
     "The limit is $7,500 for 2026, and the same for 2027, or $8,600 if you're 50 or older", "normal"),
    ("Step two: convert that money to a Roth IRA. Any growth between the two steps is taxable when you convert.",
     "Step two: convert that money to a Roth IRA. Any growth between the two steps is taxable when you convert", "normal"),
    ("Step three: report it on Form eighty-six oh six with your tax return. That form shows the I R S those dollars were already taxed, and skipping it can mean a fifty-dollar penalty.",
     "Step three: report it on Form 8606 with your tax return. That form shows the IRS those dollars were already taxed, and skipping it can mean a $50 penalty", "normal"),
    ("If that's the only traditional IRA money you have, the math is simple: seven thousand five hundred in, seven thousand five hundred converted, zero taxable.",
     "If that's the only traditional IRA money you have, the math is simple: $7,500 in, $7,500 converted, $0 taxable", "normal", 0.4),
    # 17  THE TRAP
    ("But if it isn't, here's the trap, and it's the main way this goes wrong: the pro rate a rule.",
     "But if it isn't, here's the trap, and it's the main way this goes wrong: the pro-rata rule", "reveal"),
    ("The tax code treats all of your traditional IRAs as one pot, including sep and simple IRAs, and every dollar you convert is a blend of the whole pot.",
     "The tax code treats all of your traditional IRAs as one pot, including SEP and SIMPLE IRAs, and every dollar you convert is a blend of the whole pot", "normal"),
    ("Example: you have sixty-seven thousand five hundred dollars in an old rollover IRA, all pre-tax, and you add seven thousand five hundred after-tax.",
     "Example: you have $67,500 in an old rollover IRA, all pre-tax, and you add $7,500 after-tax", "normal"),
    ("The pot is now seventy-five thousand dollars, and only ten percent of it has ever been taxed.",
     "The pot is now $75,000, and only 10% of it has ever been taxed", "normal"),
    ("So when you convert seven thousand five hundred, only seven hundred fifty dollars is tax-free. The other six thousand seven hundred fifty is taxable income.",
     "So when you convert $7,500, only $750 is tax-free. The other $6,750 is taxable income", "reveal"),
    ("At an example twenty-four percent federal rate, that's one thousand six hundred twenty dollars of tax, on a move you expected to be free.",
     "At an example 24% federal rate, that's $1,620 of tax, on a move you expected to be free", "normal"),
    ("Even a small leftover IRA matters: with just seven thousand five hundred dollars of pre-tax money, half the conversion is taxable.",
     "Even a small leftover IRA matters: with just $7,500 of pre-tax money, half the conversion is taxable", "normal"),
    ("And the pot is measured on December thirty-first of the year you convert, not on the day you convert. So an old four oh one k rolled into an IRA later that year still counts.",
     "And the pot is measured on December 31 of the year you convert, not on the day you convert. So an old 401(k) rolled into an IRA later that year still counts", "normal"),
    ("What's not in the pot: money still inside a four oh one k, and your spouse's IRAs.",
     "What's not in the pot: money still inside a 401(k), and your spouse's IRAs", "normal", 0.45),
    # 26  HOW PEOPLE KEEP IT CLEAN
    ("That's why some people first roll their pre-tax IRA money into a workplace plan, if the plan accepts it. Only pre-tax dollars can make that move, so the pot can be all after-tax money by December thirty-first.",
     "That's why some people first roll their pre-tax IRA money into a workplace plan, if the plan accepts it. Only pre-tax dollars can make that move, so the pot can be all after-tax money by December 31", "normal"),
    ("Three more rules to know. One: a conversion can't be undone. That option ended in twenty eighteen.",
     "Three more rules to know. One: a conversion can't be undone. That option ended in 2018", "normal"),
    ("Two: each conversion starts its own five-year clock. Take out converted money that was taxable, before five years and before age fifty-nine and a half, and a ten percent penalty can apply.",
     "Two: each conversion starts its own 5-year clock. Take out converted money that was taxable, before 5 years and before age 59½, and a 10% penalty can apply", "normal"),
    ("Three: the earnings generally come out tax-free only after five years and age fifty-nine and a half.",
     "Three: the earnings generally come out tax-free only after 5 years and age 59½", "normal", 0.45),
    # 30  RECAP
    ("So the clean version is: check for pre-tax IRA money first, contribute after-tax, convert, and file Form eighty-six oh six every year you do it.",
     "So the clean version is: check for pre-tax IRA money first, contribute after-tax, convert, and file Form 8606 every year you do it", "normal"),
    ("If you have a rollover IRA, a sep, or a simple, or you're not sure what counts, that's the time to talk to a tax professional, before you convert, not after.",
     "If you have a rollover IRA, a SEP, or a SIMPLE, or you're not sure what counts, that's the time to talk to a tax professional, before you convert, not after", "normal"),
    ("Which door is yours: the front door, the back door, or still deciding?",
     "Which door is yours: the front door, the back door, or still deciding?", "question"),
    ("Comment front, back, or deciding, send this to anyone who just rolled a four oh one k into an IRA, and follow MoneyScope for more money math.",
     "Comment FRONT, BACK or DECIDING, send this to anyone who just rolled a 401(k) into an IRA, and follow MoneyScope for more money math", "normal"),
]

CHAPTERS = [
    {"title": "The December 31 number", "start_sentence": 0, "short": "The December 31 number"},
    {"title": "Who needs a backdoor Roth (2026 and 2027 income limits)", "start_sentence": 2, "short": "Who needs a backdoor Roth"},
    {"title": "Why it's legal", "start_sentence": 7, "short": "Why it's legal"},
    {"title": "The 3 steps", "start_sentence": 12, "short": "The 3 steps"},
    {"title": "The trap: the pro-rata rule", "start_sentence": 17, "short": "The trap: the pro-rata rule"},
    {"title": "How people keep it clean", "start_sentence": 26, "short": "Keeping it clean"},
    {"title": "3 more rules: no undo and the 5-year clocks", "start_sentence": 27, "short": "3 more rules"},
    {"title": "Recap, and when to call a tax pro", "start_sentence": 30, "short": "Recap"},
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
    "status": "Built 2026-12-09 for the Wednesday long-form (Michael's queued topic); finished that evening, so it posts Thu 2026-12-10 16:00 ET. Posting details are in posted.md and runs/.",
    "topic": ("How to accurately and legally do a backdoor Roth IRA for high earners over the income threshold, and who needs "
              "to do it (Michael's topic). Angle: the December 31 number (Form 8606 line 6, the pro-rata rule) that decides "
              "whether the move is tax-free."),
    "post_at_et": "2026-12-10T16:00:00-05:00",  # built Dec 9; finished after 15:30 ET, so it posts Thu Dec 10 at 16:00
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
