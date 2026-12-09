"""Scenes, on-screen text, facts, checks and post copy for this episode (imported by make_spec.py).

Long-form (1920x1080). Timing lives under "at" keys as references to narration words ("4:half" = the word
"half" in sentence 4, "5$" = end of sentence 5, +/- seconds), so nothing drifts if the narration is
re-recorded. Every number that reaches the screen or the post text is listed in `facts` (sourced),
`checks` (recomputed by verify.py) or `allowed_numbers` (with a reason).

Colours mean the same thing in every scene: blue = pre-tax money, gold = after-tax money,
green = Roth / tax-free / open, red = taxable / closed.
"""
import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent

IR26 = "https://www.irs.gov/newsroom/401k-limit-increases-to-24500-for-2026-ira-limit-increases-to-7500"
IR27 = "https://www.irs.gov/newsroom/401k-limit-increases-to-25500-for-2027-ira-limit-remains-7500"
N2666 = "https://www.irs.gov/pub/irs-drop/n-26-66.pdf"
F8606 = "https://www.irs.gov/pub/irs-pdf/f8606.pdf"
I8606 = "https://www.irs.gov/pub/irs-pdf/i8606.pdf"
I8606_DFT = "https://www.irs.gov/pub/irs-dft/i8606--dft.pdf"
USC408 = "https://www.law.cornell.edu/uscode/text/26/408"
USC408A = "https://www.law.cornell.edu/uscode/text/26/408A"
HREPT = "https://www.govinfo.gov/content/pkg/CRPT-115hrpt466/html/CRPT-115hrpt466.htm"
FAQ = "https://www.irs.gov/retirement-plans/retirement-plans-faqs-regarding-iras"
ROTH_CHART = "https://www.irs.gov/retirement-plans/roth-comparison-chart"
ROLL_CHART = "https://www.irs.gov/pub/irs-tege/rollover_chart.pdf"
ROLL_PAGE = "https://www.irs.gov/retirement-plans/plan-participant-employee/rollovers-of-retirement-plan-and-ira-distributions"
P590A = "https://www.irs.gov/publications/p590a"
P590B = "https://www.irs.gov/pub/irs-pdf/p590b.pdf"
I5329 = "https://www.irs.gov/pub/irs-pdf/i5329.pdf"
IR_BRACKETS = ("https://www.irs.gov/newsroom/irs-releases-tax-inflation-adjustments-for-tax-year-2026-"
               "including-amendments-from-the-one-big-beautiful-bill")
ZOLLARS = "https://www.currentfederaltaxdevelopments.com/blog/2018/7/12/irs-indicates-agency-accepts-back-door-roth-ira-contribution-technique"
SLOTT = "https://fa-mag.com/news/irs-finally-says-back-door-roth-s-are-ok-39697.html"

WHO_ROWS = [("single_start_2026", 153000), ("single_end_2026", 168000), ("joint_start_2026", 242000), ("joint_end_2026", 252000),
            ("single_start_2027", 158000), ("single_end_2027", 173000), ("joint_start_2027", 250000), ("joint_end_2027", 260000)]
POT_ROWS = [("pre_tax", 67500), ("after_tax", 7500), ("converted", 7500), ("taxable", 6750), ("tax_free", 750)]
LADDER_ROWS = [("$0", 0, "green"), ("$7,500", 50, "gold"), ("$30,000", 80, "red"), ("$67,500", 90, "red"), ("$142,500", 95, "red")]
BG = {"blur": 7, "dim": 0.62}
CX = 1000  # hook / CTA: the free column between the two doors


# ------------------------------------------------------------------ overlay helpers
def _at(o, t, out):
    at = {}
    if t is not None:
        at["in"] = t
    if out is not None:
        at["out"] = out
    if at:
        o["at"] = at
    return o


def tx(text, x=None, y=None, size=60, t=None, out=None, color="white", fx="rise", **kw):
    o = {"t": "text", "text": text, "size": size, "color": color, "fx": fx}
    if x is not None:
        o["x"] = x
    if y is not None:
        o["y"] = y
    o.update(kw)
    return _at(o, t, out)


def chip(text, x=None, y=None, size=34, t=None, out=None, fill="gold", color="navy", fx="pop", **kw):
    o = tx(text, x, y, size, t, out, color, fx, **kw)
    o["t"], o["fill"] = "chip", fill
    return o


def count(to, x=None, y=None, size=80, t=None, out=None, color="gold", prefix="$", suffix="", frm=0, dur=0.9, fx="pop", **kw):
    o = {"t": "count", "count_to": to, "decimals": 0, "prefix": prefix, "suffix": suffix, "size": size, "color": color,
         "fx": fx, "dur": dur}
    if frm:
        o["count_from"] = frm
    if x is not None:
        o["x"] = x
    if y is not None:
        o["y"] = y
    o.update(kw)
    return _at(o, t, out)


def rect(x, y, w, h, t=None, out=None, fill="pill", alpha=0.88, outline="", fx="fade", **kw):
    o = {"t": "rect", "x": x, "y": y, "w": w, "h": h, "fill": fill, "fill_alpha": alpha, "outline": outline, "fx": fx}
    o.update(kw)
    return _at(o, t, out)


def line(pts, t=None, out=None, color="white", width=7, arrow=False, dur=0.5, **kw):
    o = {"t": "line", "pts": pts, "color": color, "width": width, "arrow": arrow, "dur": dur, "fx": "none"}
    o.update(kw)
    return _at(o, t, out)


def ring(x, y, r, t=None, out=None, color="gold", width=12, track="", dur=1.0, **kw):
    o = {"t": "ring", "x": x, "y": y, "r": r, "color": color, "width": width, "track": track, "dur": dur, "fx": "none"}
    o.update(kw)
    return _at(o, t, out)


def plain(text, x, y, size, t=None, out=None, color="navy", font="semi", **kw):
    """Flat text for cards: no outline, no shadow."""
    return tx(text, x, y, size, t, out, color, fx=kw.pop("fx", "fade"), font=font, stroke=0, shadow=False, **kw)


def tick(x, y, t, s=1.0, color="green"):
    return line([[x - 20 * s, y + 2 * s], [x - 5 * s, y + 18 * s], [x + 24 * s, y - 20 * s]], t=t, color=color, width=9, dur=0.3)


# ------------------------------------------------------------------ scenes
def hook():
    o1 = "1-0.15"
    return [
        tx("BACKDOOR ROTH IRA", y=138, size=88, fx="settle"),
        tx("TAX-FREE, OR [90% TAXABLE]?", y=236, size=54, hi="red", fx="settle", out=o1),
        chip("EXAMPLE", 1566, 236, 24, fx="settle", out=o1),
        chip("FRONT DOOR", size=28, fill="steel", fx="settle", anchor="front_mid", dy=-176),
        chip("BACK DOOR", size=28, fill="green", t="0:backdoor", anchor="back_top", dy=-6),
        # the December 31 calendar page
        rect(CX, 486, 300, 236, fill="paper", alpha=1.0, radius=22, fx="settle", out=o1),
        rect(CX, 400, 300, 64, fill="red", alpha=1.0, radius=22, fx="settle", out=o1),
        plain("DECEMBER", CX, 400, 34, color="white", font="black", fx="settle", out=o1),
        plain("31", CX, 516, 150, color="navy", font="black", fx="settle", out=o1),
        tx("[TAX-FREE]", CX, 668, 66, t="0:tax-free", out=o1, hi="green", fx="pop"),
        count(90, CX, 762, 70, t="0:ninety", out=o1, color="red", prefix="", suffix="% TAXABLE", dur=0.7, maxw=470),
        chip("IN OUR EXAMPLE", CX, 840, 26, t="0:ninety+0.15", out=o1),
        # sentence 1: what this video answers
        chip("HOW IT WORKS", CX, 450, 40, t="1:how", maxw=470),
        chip("WHO NEEDS IT", CX, 560, 40, t="1:who", maxw=470),
        chip("WHAT KEEPS IT TAX-FREE", CX, 670, 40, t="1:what", maxw=470),
    ]


def roth():
    return [
        tx("WHAT A [ROTH IRA] IS", y=138, size=84, hi="green", fx="settle"),
        chip("FRONT DOOR:\nCONTRIBUTE DIRECTLY", size=26, fill="steel", fx="none", anchor="front_mid", dy=-176, maxw=420),
        chip("BACK DOOR", size=28, fill="green", fx="none", anchor="back_top", dy=-6),
        line([[800, 610], [880, 592], [960, 556], [1040, 502], [1120, 432], [1200, 352]], t="2:grows-0.2", color="green",
             width=11, arrow=True, dur=1.4),
        chip("GROWS TAX-FREE", CX, 690, 38, t="2:grows", fill="green", maxw=470),
        chip("QUALIFIED WITHDRAWALS\nIN RETIREMENT: TAX-FREE", CX, 800, 30, t="2:qualified", fill="green", maxw=470),
    ]


def who():
    o26 = "5:moved-0.1"
    t27 = "5:moved"

    def money(v, anchor, t, out=None, color="white", side="right", frm=0):
        return count(v, size=46, t=t, out=out, color=color, anchor=anchor, dx=-8 if side == "right" else 8, dy=46,
                     align=side, frm=frm, dur=0.7, fx="rise")

    def sub(text, anchor, t, out=None, color="dim", side="right"):
        return tx(text, size=24, t=t, out=out, color=color, anchor=anchor, dx=-8 if side == "right" else 8, dy=92,
                  align=side, font="bold", fx="fade")
    return [
        tx("WHO CAN USE THE [FRONT DOOR]?", x=90, y=132, size=62, align="left", hi="green", fx="settle"),
        tx("ROTH IRA INCOME LIMITS · [2026]", x=90, y=206, size=38, align="left", out=o26, fx="fade"),
        tx("ROTH IRA INCOME LIMITS · [2027]", x=90, y=206, size=38, align="left", t=t27, hi="green", fx="pop"),
        chip("NEW FROM THE IRS", 1016, 196, 26, t="5:moved+0.2", fill="green"),  # 196, not 206: clear of the red marker
        tx("income = modified adjusted gross income", x=1836, y=132, size=24, align="right", color="dim", font="semi", fx="fade"),
        # legend
        rect(1244, 264, 26, 26, fill="green", alpha=1.0, radius=5), plain("FULL CONTRIBUTION", 1268, 264, 25, color="white", align="left", font="bold"),
        rect(1570, 264, 26, 26, fill="gold", alpha=1.0, radius=5), plain("REDUCED", 1594, 264, 25, color="white", align="left", font="bold"),
        rect(1746, 264, 26, 26, fill="red", alpha=1.0, radius=5), plain("NONE", 1770, 264, 25, color="white", align="left", font="bold"),
        tx("THE FRONT DOOR [CLOSES]\nFOR HIGH EARNERS", 960, 560, 84, t="3+0.2", out="3:single-0.3", hi="red", fx="pop"),
        # bar names, on the bars
        plain("SINGLE FILER", None, None, 30, t="3:single+0.5", font="black", anchor="single_left", dx=30, dy=44, align="left"),
        plain("MARRIED FILING JOINTLY", None, None, 30, t="4:married+0.5", font="black", anchor="joint_left", dx=30, dy=44, align="left"),
        # 2026
        money(153000, "single_a26_front", "3:one-0.1", o26), sub("PHASE-OUT STARTS", "single_a26_front", "3:one+0.2", o26),
        money(168000, "single_b26_front", "3:one#2-0.1", o26, "red", "left"),
        sub("NO DIRECT CONTRIBUTION", "single_b26_front", "3:one#2+0.2", o26, "red", "left"),
        money(242000, "joint_a26_front", "4:two-0.1", o26), sub("PHASE-OUT STARTS", "joint_a26_front", "4:two+0.2", o26),
        money(252000, "joint_b26_front", "4:two#2-0.1", o26, "red", "left"),
        sub("NO DIRECT CONTRIBUTION", "joint_b26_front", "4:two#2+0.2", o26, "red", "left"),
        # 2027: the cutoffs move up
        money(158000, "single_a27_front", t27, frm=153000), sub("PHASE-OUT STARTS", "single_a27_front", t27),
        money(173000, "single_b27_front", t27, color="red", side="left", frm=168000),
        sub("NO DIRECT CONTRIBUTION", "single_b27_front", t27, color="red", side="left"),
        money(250000, "joint_a27_front", t27, frm=242000), sub("PHASE-OUT STARTS", "joint_a27_front", t27),
        money(260000, "joint_b27_front", t27, color="red", side="left", frm=252000),
        sub("NO DIRECT CONTRIBUTION", "joint_b27_front", t27, color="red", side="left"),
        # sentence 6
        tx("BELOW THE RANGE: [CONTRIBUTE DIRECTLY]. NO BACKDOOR NEEDED.", y=856, size=38, t="6:below", out="6:and-0.1", hi="green"),
        tx("A ROTH 401(k) AT WORK HAS [NO INCOME LIMIT] (IF YOUR PLAN OFFERS ONE)", y=856, size=36, t="6:and", hi="green"),
    ]


def legal():
    o_rules, o_cong = "10-0.12", "11-0.12"
    return [
        tx("WHY THE BACKDOOR IS [LEGAL]", x=90, y=138, size=66, align="left", hi="green", fx="settle"),
        chip("BACK DOOR", size=28, fill="green", fx="settle", anchor="back_top", dy=-6),
        tx("THE BACKDOOR IS FOR PEOPLE\n[ABOVE] THE INCOME LIMITS", 520, 500, 52, t="7:for-0.1", out="8-0.12", hi="gold", maxw=860),
        tx("TWO RULES, SIDE BY SIDE", x=90, y=212, size=34, align="left", color="dim", t="7:two", out=o_rules, fx="fade"),
        # rule 1
        rect(520, 400, 880, 236, t="8-0.05", out=o_rules, outline="blue"),
        chip("RULE 1", 190, 326, 28, t="8", out=o_rules, fill="blue", color="white"),
        tx("ANYONE WITH EARNED INCOME CAN CONTRIBUTE\nTO A [TRADITIONAL IRA], AT ANY INCOME", 520, 406, 34, t="8:anyone",
           out=o_rules, hi="blue", maxw=820),
        tx("High earners with a retirement plan at work just can't deduct it", 520, 484, 25, t="8:high", out=o_rules,
           color="dim", font="semi", fx="fade"),
        # rule 2
        rect(520, 664, 880, 216, t="9-0.05", out=o_rules, outline="green"),
        chip("RULE 2", 190, 596, 28, t="9", out=o_rules, fill="green"),
        tx("SINCE [2010]: NO INCOME LIMIT ON\n[CONVERTING] IT TO A ROTH IRA", 520, 682, 36, t="9:since", out=o_rules,
           hi="green", maxw=820),
        # Congress, 2017
        rect(520, 500, 880, 470, t="10:congress-0.1", out=o_cong, outline="gold"),
        chip("CONGRESS · 2017 CONFERENCE REPORT", 520, 318, 28, t="10:congress", out=o_cong),
        tx("“…the individual can make\na contribution to a traditional IRA\nand convert the traditional IRA\nto a Roth IRA.”",
           520, 480, 44, t="10:conference", out=o_cong, font="bold", maxw=810, fx="fade"),
        tx("House Report 115-466 (Dec. 15, 2017)\nConference report on the Tax Cuts and Jobs Act", 520, 668, 24, t="10:congress+0.4",
           out=o_cong, color="dim", font="semi", fx="fade", maxw=820),
        # IRS official, 2018
        rect(520, 490, 880, 430, t="11-0.05", outline="green"),
        chip("AN IRS OFFICIAL · 2018 TAX WEBCAST", 520, 328, 28, t="11", fill="green"),
        tx("“IT'S [ALLOWED]\n[UNDER THE LAW].”", 520, 476, 64, t="11:said", hi="green", maxw=800, fx="pop"),
        tx("An IRS tax law specialist, on a webcast of July 10, 2018,\nas reported by Tax Notes", 520, 606, 24, t="11+0.3",
           color="dim", font="semi", fx="fade", maxw=820),
        tx("INFORMAL REMARKS, NOT FORMAL IRS GUIDANCE", 520, 668, 24, t="11+0.5", color="gold", font="bold", fx="fade", maxw=820),
    ]


def steps():
    o13 = "14-0.12"
    return [
        tx("THE BACKDOOR, IN [3 STEPS]", x=90, y=128, size=60, align="left", fx="settle"),
        chip("TRADITIONAL IRA", size=28, fill="blue", color="white", fx="settle", anchor="under_trad", dy=30),
        chip("ROTH IRA", size=28, fill="green", fx="settle", anchor="under_roth", dx=-84, dy=30),
        chip("AFTER-TAX MONEY", size=26, fill="gold", fx="settle", anchor="under_bank", dx=92, dy=30),
        # step 1
        chip("STEP 1", 695, 520, 30, t="12:step"),
        line([[606, 585], [786, 585]], t="12:step+0.1", arrow=True, dur=0.5),
        tx("CONTRIBUTE", 695, 632, 28, t="12:contribute", fx="fade", maxw=200),
        tx("NO DEDUCTION", 695, 670, 23, t="12:no", color="gold", fx="fade", maxw=200),
        # limits
        tx("IRA LIMIT · 2026 AND 2027", 960, 196, 26, t="13:limit", out=o13, color="dim", font="bold", fx="fade"),
        count(7500, 960, 256, 84, t="13:seven-0.1", out=o13),
        tx("[$8,600] IF YOU'RE 50 OR OLDER", 1440, 256, 40, t="13:eight-0.1", out=o13, maxw=640),
        # step 2
        chip("STEP 2", 1250, 520, 30, t="14:step"),
        line([[1136, 585], [1362, 585]], t="14:step+0.1", arrow=True, dur=0.5),
        tx("CONVERT", 1250, 632, 28, t="14:convert", fx="fade", maxw=220),
        tx("ANY GROWTH BETWEEN THE TWO STEPS\nIS [TAXABLE] WHEN YOU CONVERT", 1400, 232, 34, t="14:any", hi="red", maxw=820),
    ]


def form():
    rows = [("LINE 1", "Your nondeductible (after-tax) contribution", "15:report"),
            ("LINE 6", "Value of ALL your traditional, SEP and SIMPLE IRAs on December 31", "15:report+0.5"),
            ("LINE 8", "Amount you converted to Roth IRAs", "15:report+1.0"),
            ("LINE 18", "Taxable amount of the conversion", "15:report+1.5")]
    ov = [
        chip("STEP 3", 468, 150, 34, fx="settle"),
        tx("REPORT IT ON [FORM 8606]", x=590, y=150, size=66, align="left", fx="settle"),
        rect(960, 500, 1180, 440, fill="paper", alpha=0.97, radius=16, t="15+0.1"),
        rect(960, 322, 1180, 84, fill="navy", alpha=1.0, radius=16, t="15+0.1"),
        plain("FORM 8606 · NONDEDUCTIBLE IRAs", 410, 322, 34, t="15+0.15", color="white", font="black", align="left"),
        plain("FILED WITH YOUR TAX RETURN", 1510, 322, 24, t="15:with", color="gold", font="bold", align="right"),
    ]
    for i, (ln, text, t) in enumerate(rows):
        y = 414 + i * 84
        ov += [rect(476, y, 136, 54, fill="navy", alpha=1.0, radius=10, t=t),
               plain(ln, 476, y, 26, t=t, color="white", font="black"),
               plain(text, 570, y, 30, t=t, align="left", maxw=930)]
        if i < 3:
            ov.append(rect(960, y + 42, 1100, 3, fill="dim", alpha=0.5, radius=1, t=t))
    ov += [
        tx("IT SHOWS THE IRS THOSE DOLLARS WERE [ALREADY TAXED]", y=778, size=40, t="15:shows", hi="gold"),
        chip("SKIP IT: A $50 PENALTY CAN APPLY", 960, 852, 30, t="15:skipping", fill="red", color="white"),
    ]
    return ov


def clean():
    return [
        tx("NO OTHER TRADITIONAL IRA MONEY?", x=90, y=128, size=56, align="left", fx="settle"),
        tx("THE MATH IS SIMPLE", x=90, y=196, size=36, align="left", color="dim", t="16:math", fx="fade"),
        chip("TRADITIONAL IRA", size=28, fill="blue", color="white", fx="none", anchor="under_trad", dy=30),
        chip("ROTH IRA", size=28, fill="green", fx="none", anchor="under_roth", dx=-84, dy=30),
        chip("NOTHING ELSE IN ANY\nTRADITIONAL, SEP OR SIMPLE IRA", size=26, t="16:only", out="16:seven-0.25", fill="steel",
             anchor="over_trad", dy=-30, maxw=560),
        count(7500, size=64, t="16:seven-0.1", suffix=" IN", anchor="over_trad", dy=-14),
        count(7500, size=56, t="16:seven#2-0.1", suffix=" CONVERTED", color="green", anchor="over_roth", dx=-70, dy=-58, maxw=620),
        rect(360, 520, 440, 300, t="16:zero-0.15", outline="green"),
        tx("TAXABLE", 360, 424, 44, t="16:zero-0.1", fx="fade"),
        count(0, 360, 548, 170, t="16:zero-0.1", color="green", dur=0.2),
    ]


def pot():
    o17, o18 = "18-0.15", "19-0.12"
    return [
        # sentence 17: the trap
        tx("THE TRAP", 960, 400, 130, t="17:trap-0.1", out=o17, color="red", fx="pop"),
        tx("THE [PRO-RATA] RULE", 960, 560, 96, t="17:pro-0.1", out=o17, fx="pop"),
        tx("THE MAIN WAY A BACKDOOR ROTH GOES WRONG", 960, 676, 36, t="17:main", out=o17, color="dim", fx="fade"),
        tx("THE [PRO-RATA] RULE", x=90, y=128, size=62, align="left", t="18-0.1", hi="red", fx="fade"),
        # sentence 18: one pot
        tx("ALL YOUR TRADITIONAL IRAs = [ONE POT]", x=90, y=200, size=36, align="left", t="18:all", out=o18, fx="fade"),
        chip("TRADITIONAL IRAs", 566, 440, 32, t="18:traditional", out=o18, fill="blue", color="white"),
        chip("SEP IRAs", 566, 540, 32, t="18:sep", out=o18, fill="blue", color="white"),
        chip("SIMPLE IRAs", 566, 640, 32, t="18:simple", out=o18, fill="blue", color="white"),
        tx("EVERY DOLLAR YOU CONVERT IS\nA [BLEND] OF THE WHOLE POT", 1290, 520, 50, t="18:every", out=o18, maxw=900),
        # sentence 19: the example
        chip("EXAMPLE", 1740, 128, 30, t="19-0.05"),
        count(67500, size=58, t="19:sixty-seven-0.1", color="blue", anchor="pot_left", dx=-22, dy=-22, align="right", dur=0.9),
        tx("PRE-TAX", size=32, t="19:all", anchor="pot_left", dx=-22, dy=34, align="right", fx="fade"),
        tx("old rollover IRA", size=24, t="19:old", color="dim", font="semi", anchor="pot_left", dx=-22, dy=76, align="right", fx="fade"),
        count(7500, size=52, t="19:seven-0.1", anchor="pot_left_after", dx=-22, dy=-26, align="right", dur=0.5),
        tx("AFTER-TAX", size=30, t="19:after-tax", anchor="pot_left_after", dx=-22, dy=24, align="right", fx="fade"),
        # sentence 20: the pot
        count(75000, size=50, t="20:seventy-five-0.1", frm=67500, prefix="THE POT: $", color="white", anchor="pot_top", dy=-44, dur=0.7),
        tx("ONLY [10%]\nALREADY TAXED", size=40, t="20:ten-0.1", maxw=330, fx="pop", anchor="pot_after", dx=420, dy=4),
        line([{"anchor": "pot_after", "dx": 250}, {"anchor": "pot_after", "dx": 160}], t="20:ten+0.1", color="gold", arrow=True, dur=0.4),
        # sentence 21: the conversion
        tx("CONVERT [$7,500]", size=36, t="21:convert-0.1", out="21:only-0.1", anchor="small_top", dy=-40, fx="pop"),
        tx("YOUR [$7,500] CONVERSION", size=40, t="21:only+0.5", anchor="conv_top", dy=-44, maxw=560, fx="fade"),
        tx("shown 10x larger", size=22, t="21:only+0.6", color="dim", font="semi", anchor="conv_base", dy=34, fx="fade"),
        count(750, size=58, t="21:seven#2-0.1", anchor="conv_right_free", dx=22, dy=-26, align="left", dur=0.5),
        tx("TAX-FREE", size=30, t="21:tax-free", anchor="conv_right_free", dx=22, dy=24, align="left", fx="fade"),
        count(6750, size=66, t="21:six-0.1", color="red", anchor="conv_right", dx=22, dy=-26, align="left", dur=0.7),
        tx("TAXABLE\nINCOME", size=32, t="21:taxable", anchor="conv_right", dx=22, dy=54, align="left", fx="fade"),
        # sentence 22: the tax bill
        rect(960, 672, 400, 236, t="22-0.05", outline="red"),
        tx("EXAMPLE [24%] FEDERAL RATE", 960, 592, 25, t="22:example", font="bold", maxw=360, fx="fade"),
        count(1620, 960, 672, 92, t="22:one-0.1", color="red", dur=0.8),
        tx("OF TAX", 960, 750, 32, t="22:tax", fx="fade"),
    ]


def ladder():
    ov = [
        tx("EVEN A SMALL LEFTOVER IRA MATTERS", x=90, y=128, size=54, align="left", fx="settle"),
        tx("SHARE OF A $7,500 CONVERSION THAT IS TAXABLE", x=90, y=196, size=30, align="left", color="dim", font="bold", fx="fade"),
        chip("EXAMPLE", 1740, 128, 30, fx="settle"),
    ]
    for i, (lab, pct, col) in enumerate(LADDER_ROWS):
        a = "top_" + "abcde"[i]
        t = f"23+{0.75 + 0.15 * i:.2f}"
        ov.append(count(pct, size=60, t=t, color=col, prefix="", suffix="%", anchor=a, dy=-44, dur=0.5))
        ov.append(tx(lab, size=30, t=t, anchor=a, dy=-98, fx="fade"))
    ov += [
        tx("PRE-TAX IRA MONEY ON DEC 31", size=24, t="23+1.6", color="dim", font="bold", anchor="top_a", dx=-10, dy=-146, fx="fade"),
        rect(None, None, 236, 160, t="23:half-0.2", fill="", alpha=0.0, outline="gold", outline_w=5, fx="pop", anchor="top_b", dy=-72),
        chip("HALF IS TAXABLE", size=28, t="23:half", anchor="top_b", dy=-196),
    ]
    return ov


def dec31():
    x0, x1, y = 260, 1660, 560
    return [
        tx("THE POT IS MEASURED ON [DECEMBER 31]", y=150, size=64, hi="red", fx="settle"),
        tx("OF THE YEAR YOU CONVERT, NOT ON THE DAY YOU CONVERT", y=226, size=32, color="dim", t="24:year", fx="fade"),
        line([[x0, y], [x1, y]], t="24", width=8, dur=0.9),
        line([[x0, y - 26], [x0, y + 26]], t="24", width=8, dur=0.2),
        tx("JAN 1", x0, y + 66, 30, t="24+0.2", color="dim", fx="fade"),
        ring(x1, y, 36, t="24:december-0.1", color="red", width=12, dur=0.5),
        tx("DEC 31", x1, y + 84, 38, t="24:december", color="red", fx="pop"),
        chip("THE POT IS MEASURED HERE", x1 - 110, y - 108, 30, t="24:december+0.2", fill="red", color="white"),
        line([[640, y - 30], [640, y + 30]], t="24:convert", width=8, dur=0.2, color="gold"),
        chip("YOU CONVERT", 640, y - 92, 30, t="24:convert"),
        line([[1180, y - 30], [1180, y + 30]], t="24:old", width=8, dur=0.2, color="blue"),
        chip("LATER THAT YEAR: AN OLD 401(k)\nIS ROLLED INTO AN IRA", 1180, y + 128, 28, t="24:old", fill="blue", color="white"),
        tx("IT [STILL COUNTS]", 1180, y + 240, 50, t="24:later", hi="red", fx="pop"),
    ]


def notpot():
    return [
        tx("WHAT'S [NOT] IN THE POT", y=170, size=76, hi="green", fx="settle"),
        rect(560, 540, 640, 300, t="25:money-0.1", outline="green"),
        tx("MONEY STILL INSIDE\nA [401(k)]", 606, 540, 44, t="25:money", hi="green", maxw=440),
        tick(308, 540, "25:money+0.2", 1.5),
        rect(1360, 540, 640, 300, t="25:your-0.1", outline="green"),
        tx("YOUR SPOUSE'S\n[IRAs]", 1406, 540, 44, t="25:your", hi="green", maxw=440),
        tick(1108, 540, "25:your+0.2", 1.5),
        tx("Each spouse has their own pot and own Form 8606.", y=762, size=30, color="dim",
           font="semi", t="25:and", fx="fade"),
    ]


def fix():
    return [
        tx("HOW SOME PEOPLE [KEEP IT CLEAN]", x=90, y=128, size=58, align="left", hi="green", fx="settle"),
        # three headings on one row, each with a small second line (the plan's block is a little lower than the pot's top)
        tx("WORKPLACE PLAN", size=32, anchor="plan_top", dy=-130, fx="settle"),
        tx("such as a 401(k)", size=24, color="dim", font="semi", anchor="plan_top", dy=-92, fx="fade"),
        tx("YOUR IRA POT", size=32, anchor="pot_top", dy=-92, fx="settle"),
        tx("all traditional, SEP and SIMPLE IRAs", size=24, color="dim", font="semi", anchor="pot_top", dy=-54, fx="fade", maxw=470),
        tx("YOUR CONVERSION", size=32, anchor="conv_top", dy=-92, fx="settle"),
        tx("shown 10x larger", size=24, color="dim", font="semi", anchor="conv_top", dy=-54, fx="fade"),
        line([[784, 540], [504, 540]], t="26:roll", color="blue", width=9, arrow=True, dur=0.6),
        tx("ROLL [PRE-TAX]\nMONEY IN", 644, 456, 28, t="26:roll", hi="blue", maxw=270, fx="fade"),
        tx("ONLY IF THE PLAN ACCEPTS IT", size=25, t="26:if", color="gold", font="bold", anchor="plan_base", dy=36, maxw=430, fx="fade"),
        tx("ONLY PRE-TAX DOLLARS CAN MOVE", size=25, t="26:only", font="bold", anchor="pot_base", dy=36, maxw=430, fx="fade"),
        chip("POT ON DEC 31:\nALL AFTER-TAX", 1256, 470, 28, t="26:so"),
        tx("ALL AFTER-TAX: [$0 TAXABLE]", size=27, t="26:all", hi="green", font="bold", anchor="conv_base", dy=36, maxw=470, fx="pop"),
    ]


def rules():
    xs = (340, 960, 1580)
    cy, w, h = 540, 580, 560
    return [
        tx("[3 MORE RULES] TO KNOW", y=150, size=66, fx="settle"),
        # 1: no undo
        rect(xs[0], cy, w, h, t="27:one-0.1", outline="red"),
        chip("1", xs[0], 318, 40, t="27:one", fill="red", color="white"),
        tx("NO UNDO", xs[0], 420, 64, t="27:one+0.1", color="red", fx="pop"),
        tx("A conversion can't\nbe reversed.", xs[0], 548, 34, t="27:conversion", font="bold", fx="fade", maxw=500),
        tx("That option ended in 2018.", xs[0], 668, 28, t="27:that", color="dim", font="semi", fx="fade", maxw=500),
        # 2: the five-year clock
        rect(xs[1], cy, w, h, t="28:two-0.1", outline="gold"),
        chip("2", xs[1], 318, 40, t="28:two"),
        ring(xs[1] - 196, 420, 40, t="28:five-year", color="gold", width=11, track="steel", dur=2.4),
        tx("5-YEAR CLOCK", xs[1] + 46, 396, 44, t="28:five-year-0.1", color="gold", fx="pop", maxw=400),
        tx("FOR EACH CONVERSION", xs[1] + 46, 448, 26, t="28:five-year+0.2", font="bold", fx="fade", maxw=400),
        tx("Take out converted money\nthat was taxable\nbefore 5 years and before age 59½:", xs[1], 570, 28, t="28:take",
           font="bold", fx="fade", maxw=520),
        tx("A [10% PENALTY] CAN APPLY", xs[1], 716, 36, t="28:ten", hi="red", fx="pop", maxw=520),
        # 3: earnings
        rect(xs[2], cy, w, h, t="29:three-0.1", outline="green"),
        chip("3", xs[2], 318, 40, t="29:three", fill="green"),
        tx("EARNINGS", xs[2], 420, 64, t="29:earnings-0.1", color="green", fx="pop"),
        tx("Generally tax-free only after", xs[2], 540, 30, t="29:generally", font="bold", fx="fade", maxw=520),
        tx("[5 YEARS]\nAND AGE [59½]", xs[2], 652, 50, t="29:five", hi="green", fx="pop", maxw=520),
    ]


def recap():
    items = [("CHECK FOR PRE-TAX IRA MONEY FIRST", "30:check"), ("CONTRIBUTE AFTER-TAX", "30:contribute"),
             ("CONVERT", "30:convert"), ("FILE FORM 8606 EVERY YEAR YOU DO IT", "30:file")]
    ov = [tx("THE [CLEAN] VERSION", y=150, size=72, hi="green", fx="settle"),
          rect(960, 440, 1180, 400, t="30+0.1", outline="steel")]
    for i, (text, t) in enumerate(items):
        y = 300 + i * 92
        ov += [tick(470, y, t + "+0.1", 1.25), tx(text, x=530, y=y, size=42, align="left", t=t, fx="fade", maxw=960)]
    ov += [
        rect(960, 760, 1380, 176, t="31-0.05", fill="gold", alpha=0.97, radius=24),
        plain("ROLLOVER, SEP OR SIMPLE IRA? NOT SURE WHAT COUNTS?", 960, 716, 32, t="31", font="black"),
        plain("TALK TO A TAX PROFESSIONAL BEFORE YOU CONVERT", 960, 786, 44, t="31:that's-0.2", font="black", fx="pop", maxw=1300),
    ]
    return ov


def cta():
    return [
        tx("WHICH DOOR IS YOURS?", y=140, size=88, fx="settle"),
        chip("FRONT", size=44, fill="steel", t="32:front", anchor="front_mid", dy=-176),
        chip("BACK", size=44, fill="green", t="32:back", anchor="back_top", dy=-10),
        chip("STILL DECIDING", CX, 452, 38, t="32:still", maxw=470),
        tx("COMMENT:\n[FRONT] · [BACK] · [DECIDING]", CX, 576, 40, t="33", maxw=470, fx="pop"),
        chip("SEND THIS TO ANYONE\nWHO JUST ROLLED A 401(k)\nINTO AN IRA", CX, 716, 26, t="33:send", fill="blue", color="white", maxw=470),
        tx("FOLLOW [MONEYSCOPE]", CX, 846, 44, t="33:follow", maxw=470, fx="pop"),
    ]


def scene_list():
    rows = lambda rr: [{"label": a, "value": b} for a, b in rr]  # noqa: E731
    return [
        {"id": "hook", "plate": "doors", "at": {"start": "0"}, "overlays": hook(),
         "tag": "Example math: MoneyScope, with the IRS Form 8606 method. Rules: IRS and the Internal Revenue Code."},
        {"id": "roth", "plate_from": "hook", "at": {"start": "2-0.08"}, "overlays": roth(),
         "tag": "Source: Internal Revenue Code section 408A; IRS Publication 590-B (2025)"},
        {"id": "who", "plate": "incomebars", "at": {"start": "3-0.08"}, "rows": rows(WHO_ROWS), "overlays": who(),
         "tag": "Source: IRS news releases IR-2025-111 (2026 limits, Nov. 13, 2025) and IR-2026-136 (2027 limits, Nov. 12, 2026); IRS Roth comparison chart"},
        {"id": "legal", "plate": "doors_legal", "at": {"start": "7-0.08"}, "overlays": legal(),
         "tag": "Sources: Internal Revenue Code section 408A; IRS Publication 590-A (2025); House Report 115-466 (Dec. 15, 2017)"},
        {"id": "steps", "plate": "accounts", "at": {"start": "12-0.08"}, "overlays": steps(),
         "tag": "Source: IRS news releases IR-2025-111 and IR-2026-136 (IRA limits); IRS, Retirement plans FAQs regarding IRAs"},
        {"id": "form", "plate_from": "steps", "at": {"start": "15-0.08"}, "bg": BG, "overlays": form(),
         "tag": "Source: IRS, 2026 Form 8606; IRS, Instructions for Form 8606 (2025, and the 2026 draft)"},
        {"id": "clean", "plate_from": "steps", "at": {"start": "16-0.08"}, "overlays": clean(),
         "tag": "Example math: MoneyScope, with the IRS Form 8606 method. Assumes no growth between the two steps."},
        {"id": "pot", "plate": "pot", "at": {"start": "17-0.08"}, "rows": rows(POT_ROWS), "overlays": pot(),
         "tag": "Rule: Internal Revenue Code section 408(d)(2); IRS Form 8606. Example math: MoneyScope. 24% is an example federal rate."},
        {"id": "ladder", "plate": "taxbars", "at": {"start": "23-0.08"}, "overlays": ladder(),
         "rows": [{"label": a, "value": b, "color": c} for a, b, c in LADDER_ROWS],
         "tag": "Example math: MoneyScope, with the IRS Form 8606 method ($7,500 after-tax contribution, all of it converted)"},
        {"id": "dec31", "plate_from": "pot", "at": {"start": "24-0.08"}, "bg": BG, "overlays": dec31(),
         "tag": "Source: IRS, 2026 Form 8606, line 6 (value of all your traditional IRAs as of December 31); Internal Revenue Code section 408(d)(2)"},
        {"id": "notpot", "plate_from": "pot", "at": {"start": "25-0.08"}, "bg": BG, "overlays": notpot(),
         "tag": "Source: IRS, Form 8606 and its instructions; Internal Revenue Code section 408(d)(2)"},
        {"id": "fix", "plate": "fix", "at": {"start": "26-0.08"}, "rows": rows(POT_ROWS), "overlays": fix(),
         "tag": "Source: Internal Revenue Code section 408(d)(3); IRS rollover chart; IRS: a plan is not required to accept rollovers"},
        {"id": "rules", "plate_from": "steps", "at": {"start": "27-0.08"}, "bg": BG, "overlays": rules(),
         "tag": "Source: IRS, Retirement plans FAQs regarding IRAs; Internal Revenue Code section 408A(d); IRS Form 5329 instructions"},
        {"id": "recap", "plate_from": "legal", "at": {"start": "30-0.08"}, "bg": BG, "overlays": recap(),
         "tag": "Educational example, federal rules as of December 2026. Not tax or financial advice."},
        {"id": "cta", "plate_from": "hook", "at": {"start": "32-0.08"}, "overlays": cta(),
         "tag": "Educational example, federal rules as of December 2026. Not tax or financial advice."},
    ]


# ------------------------------------------------------------------ facts, checks, copy
FACTS = [
    {"claim": "Roth IRA contribution phase-out for 2026, single and head of household (modified adjusted gross income)",
     "value": "$153,000 to $168,000",
     "source": "IRS news release IR-2025-111, Nov. 13, 2025 (Notice 2025-67)", "url": IR26},
    {"claim": "Roth IRA contribution phase-out for 2026, married filing jointly",
     "value": "$242,000 to $252,000", "source": "IRS news release IR-2025-111, Nov. 13, 2025 (Notice 2025-67)", "url": IR26},
    {"claim": "Roth IRA contribution phase-out, married filing separately (lived with spouse); not indexed",
     "value": "$0 to $10,000", "source": "IRS news releases IR-2025-111 and IR-2026-136", "url": IR27},
    {"claim": "Roth IRA contribution phase-out for 2027, single and head of household",
     "value": "$158,000 to $173,000",
     "source": "IRS news release IR-2026-136, Nov. 12, 2026, and IRS Notice 2026-66", "url": IR27},
    {"claim": "Roth IRA contribution phase-out for 2027, married filing jointly",
     "value": "$250,000 to $260,000", "source": "IRS news release IR-2026-136, Nov. 12, 2026, and IRS Notice 2026-66", "url": N2666},
    {"claim": "IRA contribution limit for 2026 and for 2027; catch-up at age 50 and over",
     "value": "$7,500; catch-up $1,100 (so $8,600 at age 50 and over)",
     "source": "IRS news releases IR-2025-111 (2026) and IR-2026-136 (2027: the limit 'remains $7,500', the catch-up 'remains $1,100')",
     "url": IR26},
    {"claim": "Deadline for 2026 IRA contributions (description only)",
     "value": "April 15, 2027", "source": "IRS, 2026 Form 8606 (line 4) and draft 2026 instructions (Sept. 21, 2026)", "url": I8606_DFT},
    {"claim": "A designated Roth account in a 401(k) has no income limit",
     "value": "No income limitation to participate",
     "source": "IRS, Roth comparison chart (page last reviewed Sept. 4, 2026)", "url": ROTH_CHART},
    {"claim": "Anyone with taxable compensation can contribute to a traditional IRA; the deduction, not the contribution, is limited by income for people covered by a workplace plan",
     "value": "You can contribute if you received taxable compensation during the year",
     "source": "IRS Publication 590-A (2025); IRS, Retirement plans FAQs regarding IRAs (page last reviewed Nov. 17, 2026)", "url": P590A},
    {"claim": "No income limit on converting a traditional IRA to a Roth IRA since 2010",
     "value": "The $100,000 income limit on conversions was removed for tax years beginning after December 31, 2009 (so, since 2010)",
     "source": "Internal Revenue Code (26 U.S.C.) section 408A(c)(3), as amended by Public Law 109-222, section 512", "url": USC408A},
    {"claim": "Conference report on the 2017 tax law: a person over the Roth income limit can contribute to a traditional IRA and convert it",
     "value": "\"...the individual can make a contribution to a traditional IRA and convert the traditional IRA to a Roth IRA.\"",
     "source": "House Report 115-466 (conference report on H.R. 1, Tax Cuts and Jobs Act, Dec. 15, 2017), page 289, footnotes 268 and 269 (repeated in 276 and 277)",
     "url": HREPT},
    {"claim": "An IRS official said in 2018, on a tax webcast, that the backdoor Roth is allowed under the law (informal remarks, not formal guidance)",
     "value": "\"But in this one that we're talking about, it's allowed under the law.\"",
     "source": "Donald Kieffer Jr., tax law specialist, IRS Tax-Exempt and Government Entities Division, Tax Talk Today webcast, July 10, 2018, as reported by Tax Notes Today (July 11, 2018); read in Ed Zollars, Current Federal Tax Developments, July 12, 2018, and Ed Slott, Financial Advisor magazine, July 11, 2018",
     "url": ZOLLARS},
    {"claim": "A conversion is taxed on any untaxed amounts and is reported on Form 8606",
     "value": "A conversion to a Roth IRA results in taxation of any untaxed amounts in the traditional IRA",
     "source": "IRS, Retirement plans FAQs regarding IRAs (page last reviewed Nov. 17, 2026)", "url": FAQ},
    {"claim": "Form 8606 for 2026: what the lines hold",
     "value": "Line 1 nondeductible contributions; line 6 value of all your traditional IRAs as of December 31, 2026; line 8 net amount converted to Roth IRAs; line 10 = line 5 divided by line 9; line 18 taxable amount",
     "source": "IRS, 2026 Form 8606, Nondeductible IRAs", "url": F8606},
    {"claim": "Penalty for not filing Form 8606 to report a nondeductible contribution",
     "value": "$50, unless you can show reasonable cause ($100 for overstating nondeductible contributions)",
     "source": "IRS, Instructions for Form 8606 (2025, dated Dec. 10, 2025; same in the 2026 draft)", "url": I8606},
    {"claim": "Pro-rata rule: all IRAs are treated as one contract, valued at the close of the calendar year",
     "value": "All individual retirement plans shall be treated as 1 contract; value computed as of the close of the calendar year",
     "source": "Internal Revenue Code (26 U.S.C.) section 408(d)(2)", "url": USC408},
    {"claim": "On Form 8606, 'traditional IRA' includes SEP and SIMPLE IRAs; each spouse files a separate form",
     "value": "The term traditional IRA includes traditional SEP IRAs and traditional SIMPLE IRAs",
     "source": "IRS, Instructions for Form 8606 (2025, and the 2026 draft)", "url": I8606},
    {"claim": "Only pre-tax IRA money can be rolled into a workplace plan, and it is treated as leaving the IRA first",
     "value": "Roll-in limited to the portion includible in gross income; traditional IRA to qualified plan (pre-tax): Yes",
     "source": "Internal Revenue Code (26 U.S.C.) section 408(d)(3)(A)(ii) and (H); IRS rollover chart", "url": ROLL_CHART},
    {"claim": "A workplace plan does not have to accept rollovers",
     "value": "Your retirement plan is not required to accept rollover contributions",
     "source": "IRS, Rollovers of retirement plan and IRA distributions (page last reviewed May 31, 2026)", "url": ROLL_PAGE},
    {"claim": "A conversion cannot be undone (recharacterized) since 2018",
     "value": "Effective January 1, 2018, a conversion to a Roth IRA cannot be recharacterized",
     "source": "IRS, Retirement plans FAQs regarding IRAs (page last reviewed Nov. 17, 2026)", "url": FAQ},
    {"claim": "Five-year rules: earnings are tax-free in a qualified distribution (5 tax years and age 59½, death, disability or a first home); each conversion has its own 5-year period for the 10% additional tax on the part that was taxable",
     "value": "5-taxable-year period; age 59½; 10% additional tax on early distributions",
     "source": "Internal Revenue Code (26 U.S.C.) sections 408A(d)(2), 408A(d)(3)(F) and 72(t); IRS, Instructions for Form 5329 (2025, dated Nov. 19, 2025); IRS Publication 590-B (2025)",
     "url": I5329},
    {"claim": "24% is a 2026 federal income tax bracket (used only as an example rate)",
     "value": "24% for incomes over $105,700 ($211,400 for married couples filing jointly)",
     "source": "IRS news release IR-2025-103, Oct. 9, 2025 (Revenue Procedure 2025-32)", "url": IR_BRACKETS},
]

CHECKS = [
    {"expr": "pro_rata(7500, 67500, 7500)['pot']", "expect": 75000, "why": "the example pot: $67,500 pre-tax + $7,500 after-tax (Form 8606 line 9)"},
    {"expr": "round(pro_rata(7500, 67500, 7500)['ratio'] * 100)", "expect": 10, "why": "share of the pot already taxed (Form 8606 line 10 = 0.100)"},
    {"expr": "pro_rata(7500, 67500, 7500)['nontaxable']", "expect": 750, "why": "tax-free part of the $7,500 conversion"},
    {"expr": "pro_rata(7500, 67500, 7500)['taxable']", "expect": 6750, "why": "taxable part of the $7,500 conversion"},
    {"expr": "pro_rata(7500, 67500, 7500)['taxable_pct']", "expect": 90, "why": "taxable share in the example"},
    {"expr": "pro_rata(7500, 67500, 7500)['basis_left']", "expect": 6750, "why": "after-tax money left in the pot for later years"},
    {"expr": "tax_at(6750, 24)", "expect": 1620, "why": "tax on $6,750 at an example 24% federal rate"},
    {"expr": "pro_rata(7500, 0, 7500)['taxable']", "expect": 0, "why": "clean case: no other traditional IRA money, nothing taxable"},
    {"expr": "pro_rata(7500, 0, 7500)['taxable_pct']", "expect": 0, "why": "ladder: $0 pre-tax"},
    {"expr": "pro_rata(7500, 7500, 7500)['taxable_pct']", "expect": 50, "why": "ladder: $7,500 pre-tax, half is taxable"},
    {"expr": "pro_rata(7500, 30000, 7500)['taxable_pct']", "expect": 80, "why": "ladder: $30,000 pre-tax"},
    {"expr": "pro_rata(7500, 142500, 7500)['taxable_pct']", "expect": 95, "why": "ladder: $142,500 pre-tax"},
    {"expr": "7500 + 1100", "expect": 8600, "why": "IRA limit plus catch-up at age 50 and over"},
    {"expr": "67500 + 7500", "expect": 75000, "why": "pre-tax plus after-tax"},
    {"expr": "30000 + 0", "expect": 30000, "why": "ladder input: example pre-tax balance"},
    {"expr": "142500 + 0", "expect": 142500, "why": "ladder input: example pre-tax balance"},
    {"expr": "67500 + 0", "expect": 67500, "why": "example pre-tax rollover IRA balance"},
]

ALLOWED = [
    (2026, "tax year"), (2027, "tax year"), (2010, "year conversions lost their income limit"), (2017, "year of the tax law"),
    (2018, "year of the IRS official's remark and the end of recharacterized conversions"), (31, "December 31"),
    (401, "401(k)"), (8606, "IRS form number"), (5329, "IRS form number"), (59, "age 59½"), (50, "age 50 and over / $50 penalty"),
    (3, "three steps / three rules"), (5, "five-year rules"), (1, "step, rule or line number"), (2, "step or rule number"),
    (6, "Form 8606 line number"), (8, "Form 8606 line number"), (18, "Form 8606 line number"), (10, "10% / shown 10x larger"),
    (24, "example federal rate, a 2026 bracket"), (0, "zero taxable"), (408, "Internal Revenue Code section 408 / 408A"),
    (590, "IRS Publication 590-A / 590-B"), (2025, "publication year"),
    (27, "layout anchor name for the 2027 bar positions (single_a27 ...), never shown"),
    (150, "vidIQ monthly credits, in the internal using_vidiq note (not posted)"),
    (8429668, "Metricool brand id, in the internal using_vidiq note (not posted)"),
    (892, "TikTok views of the Roth Short (Metricool), internal using_vidiq note"),
    (157, "YouTube views of the Roth Short (Metricool), internal using_vidiq note"),
    (124, "average view seconds of the earlier long-form (Metricool), internal using_vidiq note"),
    (22, "vidIQ credit reset date, internal using_vidiq note"), (12, "month number in a date, internal using_vidiq note"),
]

TITLE = "Backdoor Roth IRA 2026 & 2027: Who Needs It + the Dec 31 Tax Trap"
PINNED = "Which door is yours: FRONT (under the income limit), BACK (over it) or still DECIDING? One word 👇"
TAGS = ["backdoor roth ira", "backdoor roth", "roth ira", "roth ira income limits 2026", "roth ira income limits 2027",
        "backdoor roth ira 2026", "backdoor roth ira 2027", "pro rata rule", "form 8606", "roth conversion", "traditional ira",
        "high earners", "retirement", "taxes", "personal finance", "moneyscope"]
HASHTAGS = "#BackdoorRoth #RothIRA #Taxes #RetirementPlanning #PersonalFinance #MoneyMath"
USING_VIDIQ = ("vidIQ had 0 of 150 credits (resets 2026-12-22), so no paid lookups; Metricool read-only analytics for brand 8429668 "
               "and web searches were used instead. Metricool: the Roth IRA Short is the channel's best video on TikTok (892 views) "
               "and second best on YouTube (157 views), and the one earlier long-form held 124 s average view. Web: the IRS's "
               "2027 limits (Nov. 12, 2026) raised the Roth cutoffs, and year-end backdoor Roth coverage centres on the pro-rata rule "
               "and its December 31 date. Choices made from that: 'Backdoor Roth IRA' plus both years first in the title, the "
               "December 31 number as the hook, and the example's 90% taxable on frame 1.")


def chapter_lines(spec):
    tim = json.loads((HERE / "build" / "timings.json").read_text())
    out = []
    for c in spec["chapters"]:
        t = 0 if c["start_sentence"] == 0 else int(tim["sentences"][c["start_sentence"]]["start"])
        out.append(f"{t // 60}:{t % 60:02d} {c['title']}")
    return out


def description(spec):
    ch = "\n".join(chapter_lines(spec))
    return f"""Backdoor Roth IRA, step by step, with the IRS's 2026 and 2027 numbers: who needs one, why it's legal, the 3 steps, and the December 31 pro-rata rule that can turn a "tax-free" conversion 90% taxable (in our example).

Chapters:
{ch}

The numbers (IRS):
• Roth IRA income phase-out for 2026: $153,000 to $168,000 (single, head of household) · $242,000 to $252,000 (married filing jointly) · $0 to $10,000 (married filing separately, lived with spouse). Income means modified adjusted gross income.
• For 2027: $158,000 to $173,000 (single, head of household) · $250,000 to $260,000 (married filing jointly).
• IRA contribution limit for 2026 and 2027: $7,500, or $8,600 at age 50 and over. Contributions for 2026 can be made until April 15, 2027.
• No income limit on converting a traditional IRA to a Roth IRA since 2010, and none on a Roth 401(k) at work.

The 3 steps: (1) contribute to a traditional IRA and take no deduction; (2) convert it to a Roth IRA (any growth in between is taxable); (3) report it on Form 8606 with your tax return (skipping the form can mean a $50 penalty).

The trap, the pro-rata rule (EXAMPLE numbers):
• The tax code treats all your traditional, SEP and SIMPLE IRAs as one pot, measured on December 31 of the year you convert (Form 8606, line 6).
• Pot: $67,500 pre-tax (an old rollover IRA) + $7,500 after-tax = $75,000. Only 10% has been taxed.
• Convert $7,500: $750 is tax-free and $6,750 is taxable income (90%). At an example 24% federal rate, that's $1,620 of tax.
• Pre-tax IRA money on December 31 → taxable share of a $7,500 conversion: $0 → 0% · $7,500 → 50% · $30,000 → 80% · $67,500 → 90% · $142,500 → 95%.
• Not in the pot: money inside a 401(k) or other workplace plan, Roth IRAs, and your spouse's IRAs.
• Some people first roll pre-tax IRA money into a workplace plan, so the pot holds only after-tax money on December 31. Only pre-tax dollars can make that move, and a plan is not required to accept it.

3 more rules: a conversion can't be undone (that option ended in 2018) · each conversion starts its own 5-year clock for the 10% early-withdrawal penalty on the part that was taxable, before age 59½ · earnings generally come out tax-free only after 5 years and age 59½ (other cases: death, disability, a first home).

How the math works: the Form 8606 method. Tax-free share = your after-tax money ÷ (all traditional, SEP and SIMPLE IRA balances on December 31 + the amount converted that year). Examples assume no gains or losses between the steps and no other withdrawals. Federal income tax only: state taxes, Medicare premium effects and the "mega backdoor" 401(k) move are left out. The IRS has published no waiting period between the two steps; the 2018 remark by an IRS official was informal, not formal guidance. If you have a rollover, SEP or SIMPLE IRA, or you're not sure what counts, talk to a tax professional before you convert.

Which door is yours: FRONT, BACK or still DECIDING? 👇

{HASHTAGS}

Sources:
IRS news release IR-2025-111 (Nov. 13, 2025), 2026 limits. {IR26}
IRS news release IR-2026-136 (Nov. 12, 2026), 2027 limits. {IR27}
IRS, Form 8606 (2026) and Instructions for Form 8606. {F8606} · {I8606}
Internal Revenue Code sections 408(d)(2), 408(d)(3) and 408A. {USC408} · {USC408A}
House Report 115-466 (2017 tax law conference report), footnotes 268 and 269. {HREPT}
IRS, Retirement plans FAQs regarding IRAs. {FAQ}
IRS, Roth comparison chart. {ROTH_CHART}
IRS, Rollovers of retirement plan and IRA distributions. {ROLL_PAGE}
IRS Publications 590-A and 590-B (2025). {P590A}
IRS news release IR-2025-103 (2026 tax brackets; 24% is only an example rate). {IR_BRACKETS}
IRS official's remark: Tax Talk Today webcast, July 10, 2018, as reported by Tax Notes.
Example math: MoneyScope calculation.

Not financial advice."""


TIKTOK = f"""Backdoor Roth IRA: one number on December 31 decides if it's tax-free or, in our example, 90% taxable 🚪

The trap is the pro-rata rule: the tax code counts ALL your traditional, SEP and SIMPLE IRAs as one pot on Dec 31 (IRS Form 8606, line 6). Example: $67,500 pre-tax + $7,500 after-tax → convert $7,500 and $6,750 of it is taxable. Roth IRA income phase-out for 2026: $153,000 to $168,000 single, $242,000 to $252,000 married filing jointly (IRS, Nov. 2025).

Which door is yours: front, back or still deciding? 👇

▶ More money math on YouTube: search "MoneyScope" 💸

#moneytok #personalfinance #rothira #backdoorroth #taxes #moneyscope

Have a rollover, SEP or SIMPLE IRA? Talk to a tax professional before you convert.

Source: IRS news releases IR-2025-111 and IR-2026-136; IRS Form 8606 (2026); Internal Revenue Code section 408(d)(2). Example math: MoneyScope.

Not financial advice."""


def build(spec):
    spec["scenes"] = scene_list()
    spec["facts"] = FACTS
    spec["checks"] = CHECKS
    desc = description(spec)
    allowed = [{"n": n, "why": why} for n, why in ALLOWED]
    have = {a["n"] for a in allowed}
    stamps = set()
    for ln in chapter_lines(spec):
        stamps.update(int(x) for x in ln.split(" ")[0].split(":"))
    for n in sorted(stamps - have):
        allowed.append({"n": n, "why": "chapter timestamp"})
        have.add(n)
    for url in re.findall(r"https?://\S+", desc):  # digits inside source links (document numbers, dates)
        for m in re.findall(r"\d[\d,]*(?:\.\d+)?", url):
            n = float(m.replace(",", ""))
            if n not in have:
                allowed.append({"n": n, "why": "part of a source link"})
                have.add(n)
    spec["allowed_numbers"] = allowed
    spec["thumbnail"] = {
        "image": "build/thumb_plate.png",
        "kicker": "IRS RULES · 2026 & 2027",
        "lines": [["BACKDOOR", "white"], ["ROTH IRA", "green"], ["THE DEC 31", "white"], ["TAX TRAP", "red"]],
        "footer": "Who needs it · the 3 steps · the pro-rata rule",
    }
    spec["metadata"] = {
        "youtube_title": TITLE,
        "pinned_comment": PINNED,
        "using_vidiq": USING_VIDIQ,
        "youtube_tags": TAGS,
        "hashtags": HASHTAGS,
        "description": desc,
        "tiktok_caption": TIKTOK,
    }
