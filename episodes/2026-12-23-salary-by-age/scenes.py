"""Scenes, on-screen text, facts, checks and post copy for this episode (imported by make_spec.py).

Long-form (1920x1080). Timing lives under "at" keys as references to narration words ("4:half" = the word
"half" in sentence 4, "5$" = end of sentence 5, +/- seconds), so nothing drifts if the narration is
re-recorded. Every number that reaches the screen or the post text is listed in `facts` (sourced),
`checks` (recomputed by verify.py) or `allowed_numbers` (with a reason).

Colours mean the same thing in every scene: gold = median pay of all full-time workers, green = the highest
value in a chart, blue = men, teal = women, red = prices. Values are written in white.
"""
import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent

BLS = "https://www.bls.gov/news.release/archives/wkyeng_10212026.htm"
BLS_PREV = "https://www.bls.gov/news.release/archives/wkyeng_12042025.htm"
SSA = "https://www.ssa.gov/oact/cola/central.html"
CENSUS = "https://www.census.gov/library/publications/2026/demo/p60-289.html"

# BLS Table 3, third quarter 2026: (anchor letter, label, median usual weekly earnings, workers in thousands)
AGE = [("a", "16–19", 682, 1842), ("b", "20–24", 802, 9454), ("c", "25–34", 1173, 30075), ("d", "35–44", 1414, 29874),
       ("e", "45–54", 1407, 25113), ("f", "55–64", 1376, 20013), ("g", "65+", 1165, 5818)]
ANNUAL = {"a": 35500, "b": 41700, "c": 61000, "d": 73500, "e": 73200, "f": 71600, "g": 60600}  # weekly x 52, nearest $100
MEN = {"a": 704, "b": 843, "c": 1228, "d": 1536, "e": 1563, "f": 1545, "g": 1278}
WOMEN = {"a": 621, "b": 740, "c": 1103, "d": 1263, "e": 1230, "f": 1177, "g": 1042}
RATIO = {"a": 88, "b": 88, "c": 90, "d": 82, "e": 79, "f": 76, "g": 82}  # women's median as % of men's
# BLS Table 5: (weekly, yearly to the nearest $1,000, label under the column)
LADDER = [(634, 33000, "10% EARN LESS"), (849, 44000, "25% EARN LESS"), (1232, 64000, "HALF EARN LESS"),
          (1908, 99000, "TOP 25% STARTS"), (2919, 152000, "TOP 10% STARTS")]
EXAMPLE = [30000, 40000, 50000, 60000, 70000]  # made-up paychecks (median illustration)
EXAMPLE_JUMP = 170000
BG = {"blur": 7, "dim": 0.62}
NX, NW = 420, 440  # the free zone above the two shortest bars: centre x and widest text
T3 = "Source: U.S. Bureau of Labor Statistics, Usual Weekly Earnings, third quarter 2026 (USDL-26-1604), Table 3."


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


def count(to, x=None, y=None, size=80, t=None, out=None, color="white", prefix="$", suffix="", frm=0, dur=0.7, fx="pop", **kw):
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
    if x is None:
        del o["x"], o["y"]
    o.update(kw)
    return _at(o, t, out)


def line(pts, t=None, out=None, color="white", width=7, arrow=False, dur=0.5, **kw):
    o = {"t": "line", "pts": pts, "color": color, "width": width, "arrow": arrow, "dur": dur, "fx": "none"}
    o.update(kw)
    return _at(o, t, out)


def plain(text, x, y, size, t=None, out=None, color="navy", font="semi", **kw):
    """Flat text for cards: no outline, no shadow."""
    return tx(text, x, y, size, t, out, color, fx=kw.pop("fx", "fade"), font=font, stroke=0, shadow=False, **kw)


def tick(x, y, t, s=1.0, color="green"):
    return line([[x - 20 * s, y + 2 * s], [x - 5 * s, y + 18 * s], [x + 24 * s, y - 20 * s]], t=t, color=color, width=9, dur=0.3)


def box_around(anchor, w, h, t, out=None, dx=0, dy=0, color="gold"):
    return rect(None, None, w, h, t=t, out=out, fill="", alpha=0.0, outline=color, outline_w=5, fx="pop", anchor=anchor, dx=dx, dy=dy)


# ------------------------------------------------------------------ the age chart's fixed labels
def age_axis(fx="none"):
    return [tx(lab, size=34, anchor="base_" + L, dy=38, fx=fx) for L, lab, _, _ in AGE]


def age_values(fx="none"):
    return [tx(f"${ANNUAL[L]:,}", size=40, anchor="top_" + L, dy=-40, fx=fx) for L, _, _, _ in AGE]


def chart_title(text, sub, fx="none", hi="gold"):
    return [tx(text, x=90, y=124, size=56, align="left", hi=hi, fx=fx),
            tx(sub, x=90, y=182, size=26, align="left", color="dim", font="semi", fx=fx)]


SUB_AGES = "median pay per year (weekly pay × 52) · full-time workers · July–September 2026"


# ------------------------------------------------------------------ scenes
def hook():
    o1, o2 = "1-0.1", "2-0.1"
    return (chart_title("SALARY BY AGE IN AMERICA", SUB_AGES, fx="settle") + age_axis("settle") + age_values("settle") + [
        # sentence 0
        box_around("top_a", 196, 66, "0:thirty-five-0.1", out=o1, dy=-40),
        chip("TEENAGERS", size=26, t="0:teenagers-0.1", out=o1, anchor="top_a", dy=-104),
        box_around("top_d", 196, 66, "0:seventy-three-0.1", out=o1, dy=-40, color="green"),
        chip("HIGHEST", size=28, fill="green", t="0:seventy-three+0.2", anchor="top_d", dy=-106),
        chip("NO OLDER GROUP EARNS MORE", size=26, t="0:no-0.1", out=o2, anchor="top_f", dx=30, dy=-106, maxw=560),
        # sentence 1: the question stays up to the end of the scene (top right, beside the title)
        tx("WHERE DO [YOU] STAND?", 1450, 124, 52, t="1-0.05", fx="pop", maxw=760),
        # sentence 2
        chip("FIND YOUR AGE GROUP", NX - 24, 290, 30, t="2:find", maxw=NW),
        chip("COMING UP:\nTHE TOP 10% NUMBER", NX - 24, 404, 28, t="2:stay", fill="green", maxw=NW),
    ])


def source():
    xs = (340, 960, 1580)
    cy, w, h = 520, 580, 560
    return [
        tx("WHAT THESE NUMBERS ARE", y=150, size=66, fx="settle"),
        # the source
        rect(xs[0], cy, w, h, outline="gold", fx="settle"),
        chip("THE SOURCE", xs[0], 290, 30, fx="settle"),
        tx("U.S. BUREAU OF\nLABOR STATISTICS", xs[0], 398, 40, t="3:bureau-0.1", fx="fade", maxw=520),
        tx("JULY–SEPTEMBER [2026]", xs[0], 506, 34, t="3:july-0.1", fx="fade", maxw=520),
        count(122, xs[0], 612, 80, t="3:one-0.1", color="gold", prefix="", suffix=" MILLION", maxw=520),
        tx("full-time wage and salary workers", xs[0], 692, 26, t="3:full-time-0.1", color="dim", font="semi", fx="fade", maxw=520),
        # what is counted
        rect(xs[1], cy, w, h, t="4-0.05", outline="green"),
        chip("WHAT IS COUNTED", xs[1], 290, 30, t="4", fill="green"),
        tx("USUAL [WEEKLY] PAY,\nBEFORE TAXES", xs[1], 398, 40, t="4:usual-0.1", fx="fade", maxw=520),
        tx("with the overtime, tips and\ncommissions they usually get", xs[1], 506, 27, t="4:including-0.1", color="dim",
           font="semi", fx="fade", maxw=520),
        tx("WEEKLY [× 52] = A YEAR", xs[1], 612, 44, t="4:multiply-0.1", fx="pop", maxw=520),
        tx("the × 52 is MoneyScope math", xs[1], 692, 26, t="4:multiply+0.2", color="dim", font="semi", fx="fade", maxw=520),
        # who is in
        rect(xs[2], cy, w, h, t="5-0.05", outline="steel"),
        chip("FULL-TIME ONLY", xs[2], 290, 30, t="5", fill="steel"),
        tx("[35+] HOURS A WEEK", xs[2], 398, 44, t="5:thirty-five-0.1", fx="pop", maxw=520),
        tx("NOT IN THESE NUMBERS:", xs[2], 506, 28, t="5:so", color="dim", font="bold", fx="fade", maxw=520),
        chip("PART-TIME WORKERS", xs[2], 592, 30, t="5:part-time-0.1", fill="red", color="white"),
        chip("THE SELF-EMPLOYED", xs[2], 692, 30, t="5:self-employed-0.1", fill="red", color="white"),
    ]


def median():
    rx = 1540  # the free column right of the paychecks
    return [
        tx("[MEDIAN] = THE ONE IN THE MIDDLE", x=90, y=124, size=56, align="left", hi="green", fx="settle"),
        tx("illustration: 5 made-up paychecks, lowest to highest", x=90, y=182, size=26, align="left", color="dim", font="semi", fx="fade"),
        tx("MEDIAN", size=27, t="6:median#2-0.1", color="green", anchor="med_end", dx=18, align="left", fx="pop"),
        # sentence 7: the average lifts off
        # the average starts on the same height as the median (label above "MEDIAN"), then rises with the top paycheck
        tx("AVERAGE", size=27, t="7-0.05", out="7:biggest+0.2", anchor="med_end", dx=18, dy=-36, align="left", fx="fade"),
        tx("AVERAGE", size=27, t="7:biggest+0.8", anchor="avg_end", dx=18, align="left", fx="fade"),
        chip("THE BIGGEST\nPAYCHECK", size=24, t="7:biggest-0.1", out="8:average-0.2", anchor="tall_top", dx=-186, dy=60, fill="gold"),
        tx("NOW [4 OF 5] EARN LESS\nTHAN THE AVERAGE", size=30, t="7:pull+0.8", out="8:average", anchor="avg_end", dx=-470, dy=-150,
           maxw=540),
        # sentence 8: Social Security's wage data
        chip("SOCIAL SECURITY WAGE DATA · 2025", rx, 286, 26, t="8-0.05", fill="steel", maxw=640),
        tx("AVERAGE", rx, 356, 30, t="8:average-0.1", fx="fade"),
        count(69862, rx, 426, 84, t="8:sixty-nine-0.1", color="gold", dur=0.8),
        tx("MEDIAN", rx, 520, 30, t="8:median-0.1", fx="fade"),
        count(46798, rx, 590, 84, t="8:forty-six-0.1", color="green", dur=0.8),
        tx("everyone with wages in 2025,\npart-time and part-year workers included", rx, 678, 23, t="8:average+0.3", color="dim",
           font="semi", fx="fade", maxw=600),
        # sentence 9
        tx("MOST WORKERS EARN\n[LESS] THAN THE AVERAGE", rx, 782, 36, t="9:most-0.1", hi="gold", maxw=640, fx="pop"),
    ]


def ages():
    ov = chart_title("EVERY AGE GROUP: [MEDIAN] FULL-TIME PAY", SUB_AGES, fx="settle") + age_axis("settle")
    week_cue = {"a": "six", "b": "eight"}
    for i, (L, lab, w, n) in enumerate(AGE):
        s = 10 + i
        ov.append(tx(f"${w:,} A WEEK", size=23, t=f"{s}:{week_cue.get(L, 'one')}-0.1", color="dim", font="bold", anchor="top_" + L,
                     dy=-86, fx="fade"))
        ov.append(count(ANNUAL[L], size=40, t=f"{s}:about-0.1", anchor="top_" + L, dy=-40, dur=0.6))
    ov += [
        tx("FEWER THAN [2 MILLION]\nTEENS WORK FULL-TIME", NX, 330, 32, t="10:fewer-0.1", out="11:eight-0.1", maxw=NW),
        line([{"anchor": "top_b", "dx": 76, "dy": 8}, {"anchor": "top_c", "dx": -76, "dy": 8}], t="12:that's-0.1", out="13-0.1",
             color="green", width=8, arrow=True, dur=0.5),
        tx("[+46%] VS. AGES 20–24\nTHE BIGGEST STEP", NX, 330, 34, t="12:that's-0.1", out="13-0.1", hi="green", maxw=NW),
        chip("HIGHEST", size=28, fill="green", t="13:highest-0.1", anchor="top_d", dy=-136),
        tx("[$7 A WEEK] LESS\nBASICALLY A TIE", NX, 330, 34, t="14:that's-0.1", out="15-0.1", maxw=NW),
        tx("NEARLY [6 MILLION]\nSTILL WORK FULL-TIME", NX - 20, 330, 32, t="16:nearly-0.1", out="17-0.1", maxw=NW - 40),
        tx("MORE THAN YOUR GROUP'S NUMBER:", NX, 250, 24, t="17:earn-0.1", color="dim", font="bold", fx="fade", maxw=NW),
        tx("[TOP HALF] FOR YOUR AGE", NX, 298, 34, t="17:top-0.1", hi="green", fx="pop", maxw=NW),
        tx("LESS:", NX, 366, 24, t="17:earn#2-0.1", color="dim", font="bold", fx="fade", maxw=NW),
        tx("BOTTOM HALF", NX, 412, 34, t="17:earn#2+0.15", fx="pop", maxw=NW),
    ]
    return ov


def shape():
    o18 = "19-0.1"
    curve = line([{"anchor": "top_" + L} for L, _, _, _ in AGE], t="18:shape-0.1", color="white", width=7, dur=1.6)
    return (chart_title("EVERY AGE GROUP: [MEDIAN] FULL-TIME PAY", SUB_AGES) + age_axis() + [curve] + age_values() + [
        tx("[STEEP CLIMB]\nTO AGES 35–44", NX, 330, 36, t="18:steep-0.1", out=o18, hi="green", maxw=NW),
        chip("ALMOST FLAT", size=28, t="18:almost-0.1", out="20-0.1", anchor="top_d", dx=112, dy=-112),
        chip("LOWER", size=28, fill="steel", t="18:then-0.1", out="20-0.1", anchor="top_g", dy=-112),
        # sentences 19 and 20: the caution
        chip("ONE CAUTION", NX, 258, 26, t="19-0.05", maxw=NW),
        tx("A [SNAPSHOT],\nNOT A FORECAST", NX, 352, 40, t="19:snapshot-0.1", maxw=NW, fx="pop"),
        tx("different people, same 3 months", NX, 440, 23, t="19:different-0.1", color="dim", font="semi", fx="fade", maxw=NW),
        line([{"anchor": "top_d", "dy": -70}, {"anchor": "top_d", "dy": -86}, {"anchor": "top_e", "dy": -86}, {"anchor": "top_e", "dy": -70}],
             t="20:says", color="gold", width=6, dur=0.5),
        chip("ABOUT THE SAME PAY, 10 YEARS APART", size=26, t="20:says+0.2", anchor="top_e", dx=20, dy=-126, maxw=640),
    ])


EDU_X0, EDU_PX = 470, 900 / 1752  # left edge of the bars; pixels per weekly dollar (same for all four bars)


def edu():
    def bar(value, y, fill, t, h=78):
        w = round(value * EDU_PX)
        return rect(EDU_X0 + w / 2, y, w, h, t=t, fill=fill, alpha=1.0, radius=10, grow="x", dur=0.8, fx="none")

    def name(text, y, t):
        return tx(text, x=EDU_X0 - 30, y=y, size=26, align="right", t=t, font="bold", fx="fade", maxw=400)

    def val(value, y, t):
        return count(value, x=EDU_X0 + round(value * EDU_PX) + 30, y=y, size=50, t=t, align="left", suffix=" A WEEK", dur=0.7, fx="fade")
    return [
        tx("AGE IS [NOT] THE BIGGEST DIVIDER", y=146, size=64, hi="gold", fx="settle"),
        tx("median weekly pay · full-time workers age 25 and older", y=214, size=27, color="dim", font="semi", fx="fade"),
        name("BACHELOR'S DEGREE\nOR MORE", 330, "21:those-0.1"), bar(1752, 330, "green", "21:one-0.1"), val(1752, 330, "21:one-0.1"),
        name("HIGH SCHOOL\nDIPLOMA ONLY", 440, "21:against-0.1"), bar(993, 440, "gold", "21:nine-0.1"), val(993, 440, "21:nine-0.1"),
        rect(960, 526, 1500, 3, t="22-0.05", fill="dim", alpha=0.5, radius=1),
        tx("THE GAPS, SIDE BY SIDE", x=EDU_X0 - 30, y=572, size=24, align="right", t="22-0.05", color="dim", font="bold", fx="fade", maxw=400),
        name("DEGREE VS.\nHIGH SCHOOL", 650, "22:gap-0.1"), bar(759, 650, "green", "22:seven-0.1"), val(759, 650, "22:seven-0.1"),
        name("WIDEST GAP BETWEEN\nAGE GROUPS OVER 25", 770, "22:widest-0.1"), bar(249, 770, "gold", "22:widest-0.1"),
        tx("$249 A WEEK", x=EDU_X0 + round(249 * EDU_PX) + 30, y=770, size=50, align="left", t="22:widest+0.2", fx="fade"),
        chip("ABOUT 3× WIDER", 1530, 650, 32, t="22:three-0.1"),
    ]


def sex():
    o26 = "26:women's-0.25"
    ov = chart_title("MEN AND WOMEN, BY AGE", "median weekly pay · full-time workers · July–September 2026", fx="settle")
    ov += [chip("MEN", 1516, 124, 28, fill="blue", color="white", fx="settle"), chip("WOMEN", 1706, 124, 28, fill="teal", fx="settle")]
    ov += [tx(lab, size=34, anchor="base_" + L, dy=42, fx="settle") for L, lab, _, _ in AGE]
    for i, (L, lab, _, _) in enumerate(AGE):
        t = f"23+{1.0 + 0.06 * i:.2f}"
        ov.append(tx(f"${MEN[L]:,}", size=22, t=t, out=o26, font="bold", anchor="m_" + L, dx=-10, dy=-24, fx="fade"))
        ov.append(tx(f"${WOMEN[L]:,}", size=22, t=t, out=o26, font="bold", anchor="w_" + L, dx=10, dy=-24, fx="fade"))
    ov += [
        # sentence 24: men
        box_around("m_e", 96, 46, "24:highest-0.1", out=o26, dx=-10, dy=-24, color="blue"),
        chip("MEN: HIGHEST AT 45–54", NX, 236, 24, t="24:highest-0.1", out=o26, fill="blue", color="white", maxw=NW),
        count(1563, NX, 292, 44, t="24:one-0.1", out=o26, suffix=" A WEEK", maxw=NW),
        count(81300, NX, 338, 28, t="24:about-0.1", out=o26, prefix="ABOUT $", suffix=" A YEAR", color="dim", maxw=NW),
        # sentence 25: women
        box_around("w_d", 96, 46, "25:highest-0.1", out=o26, dx=10, dy=-24, color="teal"),
        chip("WOMEN: HIGHEST AT 35–44", NX, 400, 24, t="25:highest-0.1", out=o26, fill="teal", maxw=NW),
        count(1263, NX, 456, 44, t="25:one#2-0.1", out=o26, suffix=" A WEEK", maxw=NW),
        count(65700, NX, 502, 28, t="25:about-0.1", out=o26, prefix="ABOUT $", suffix=" A YEAR", color="dim", maxw=NW),
        # sentence 26: women's median as a share of men's
        tx("WOMEN'S MEDIAN\nAS A SHARE OF MEN'S", NX, 300, 34, t="26:women's-0.1", maxw=NW),
    ]
    for i, (L, lab, _, _) in enumerate(AGE):
        hi = L in ("c", "f")
        t = {"c": "26:ninety-0.1", "f": "26:seventy-six-0.1"}.get(L, f"26:women's+{0.3 + 0.06 * i:.2f}")
        ov.append(count(RATIO[L], size=44 if hi else 34, t=t, color="gold" if hi else "white", prefix="", suffix="%", anchor="pair_" + L,
                        dy=-40, dur=0.5, fx="pop" if hi else "fade"))
    ov.append(tx("RAW MEDIANS: NOT ADJUSTED FOR\nOCCUPATION, HOURS OR EXPERIENCE", NX - 20, 420, 25, t="27:raw-0.1", color="gold", font="bold",
                 fx="fade", maxw=400))
    return ov


def ladder():
    letters = "abcde"
    ov = chart_title("ALL [122 MILLION] FULL-TIME WORKERS", "usual weekly pay · per year = weekly pay × 52 · July–September 2026", fx="settle")
    ov.append(tx("FORGET AGE.\n[WHERE DO YOU RANK?]", 470, 330, 42, t="28:rank-0.1", maxw=560, fx="pop"))
    cues = [("29:six", "29:about"), ("30:eight", "30:about"), ("31:one", "31:about"), ("32:one", "32:about"), ("33:two", "33:about")]
    names = ["29:bottom", "30:quarter", "31:middle", "32:above", "33:top"]
    for i, (w, yr, lab) in enumerate(LADDER):
        a = "top_" + letters[i]
        last = i == len(LADDER) - 1
        # the five rungs are named from the start of the scene (dim), so the empty floor reads as a ladder to be filled;
        # each name turns white (the last one green) when its step grows
        ov.append(tx(lab, size=26, t=f"28:forget+{0.5 + 0.15 * i:.2f}", out=names[i] + "-0.1", anchor="base_" + letters[i], dy=40, color="dim",
                     fx="fade", maxw=280))
        ov.append(tx(lab, size=26, t=names[i] + "-0.1", anchor="base_" + letters[i], dy=40, color="green" if last else "white", fx="fade", maxw=280))
        ov.append(tx(f"${w:,} A WEEK", size=24, t=cues[i][0] + "-0.1", color="dim", font="bold", anchor=a, dy=-106 if last else -84, fx="fade"))
        ov.append(count(yr, size=56 if last else 40, t=cues[i][1] + "-0.1", anchor=a, dy=-56 if last else -40, color="green" if last else "white",
                        dur=0.8 if last else 0.6))
    ov.append(chip("THE MEDIAN", size=24, t="31:middle-0.1", anchor="top_c", dy=-140))
    ov.append(chip("TOP 10%", size=34, fill="green", t="33:top-0.1", anchor="top_e", dy=-170))
    return ov


def prices():
    base, px = 724, 100  # baseline y; pixels per percentage point (same for both bars)
    xa, xb, w = 720, 1200, 240

    def bar(pct, x, fill, t):
        h = round(pct * px)
        return rect(x, base - h / 2, w, h, t=t, fill=fill, alpha=1.0, radius=10, grow="y", dur=0.8, fx="none")
    return [
        tx("ONE MORE NUMBER: PAY VS. PRICES", y=146, size=64, fx="settle"),
        tx("change from July–September 2025 to July–September 2026", y=214, size=27, color="dim", font="semi", fx="fade"),
        rect(960, base + 2, 900, 4, fill="dim", alpha=0.7, radius=2, fx="settle"),
        tx("MEDIAN WEEKLY PAY", xa, base + 44, 28, fx="settle", maxw=420),
        tx("CONSUMER PRICES (CPI-U)", xb, base + 44, 28, fx="settle", maxw=420),
        bar(1.5, xa, "gold", "34:grew-0.1"),
        count(1.5, xa, base - 150 - 56, 76, t="34:one#2-0.1", color="gold", prefix="+", suffix="%", decimals=1, dur=0.7),
        bar(3.5, xb, "red", "34:rose-0.1"),
        count(3.5, xb, base - 350 - 56, 76, t="34:three-0.1", color="red", prefix="+", suffix="%", decimals=1, dur=0.7),
        tx("THE TYPICAL PAYCHECK [LOST GROUND] TO PRICES", y=846, size=40, t="35-0.1", hi="red", fx="pop"),
    ]


def recap():
    items = [("FIND YOUR AGE GROUP'S MEDIAN", "36:find"), ("SEE WHICH SIDE OF IT YOU'RE ON", "36:see"),
             ("IT MEASURES A PAYCHECK, NOT WEALTH", "36:remember")]
    ov = [tx("THE [RECAP]", y=150, size=72, hi="green", fx="settle"),
          rect(960, 420, 1180, 340, outline="steel", fx="settle")]
    for i, (text, t) in enumerate(items):
        y = 322 + i * 98
        ov += [tick(470, y, t + "+0.1", 1.25), tx(text, x=530, y=y, size=42, align="left", t=t + "-0.1", fx="fade", maxw=960)]
    ov += [
        rect(960, 730, 1380, 176, t="37-0.05", fill="gold", alpha=0.97, radius=24),
        plain("A BIGGER PAYCHECK ONLY BUILDS WEALTH", 960, 690, 40, t="37", font="black", maxw=1300),
        plain("WHEN PART OF IT GETS SAVED AND INVESTED", 960, 760, 44, t="37:when-0.1", font="black", fx="pop", maxw=1300),
    ]
    return ov


def cta():
    return (chart_title("WHERE DO [YOU] STAND?", SUB_AGES) + age_axis() + age_values() + [
        chip("ABOVE", NX - 110, 286, 38, fill="green", t="38:above-0.1"),
        chip("BELOW", NX + 110, 286, 38, fill="steel", t="38:below-0.1"),
        tx("COMMENT YOUR AGE GROUP\n+ [ABOVE] OR [BELOW]", NX, 404, 30, t="39:comment-0.1", maxw=NW, fx="pop"),
        chip("SEND THIS TO SOMEONE ABOUT TO ASK FOR A RAISE", 1400, 252, 26, t="39:send-0.1", fill="blue", color="white", maxw=760),
        tx("FOLLOW [MONEYSCOPE]", 1470, 122, 50, t="39:follow-0.1", fx="pop", maxw=620),
        tx("for more money math", 1470, 176, 26, t="39:follow+0.3", color="dim", font="semi", fx="fade", maxw=620),
    ])


def scene_list():
    age_rows = [{"label": lab, "value": w} for _, lab, w, _ in AGE]
    sex_rows = [{"label": f"{who} {lab}", "value": d[L], "sex": who, "age": L} for L, lab, _, _ in AGE
                for who, d in (("men", MEN), ("women", WOMEN))]
    ladder_rows = [{"label": lab, "value": w} for w, _, lab in LADDER]
    ex_rows = [{"label": "made-up paycheck", "value": v} for v in EXAMPLE] + [{"label": "top paycheck after the jump", "value": EXAMPLE_JUMP}]
    yearly = " Yearly = weekly × 52 (MoneyScope math)."
    return [
        {"id": "hook", "plate": "agebars", "at": {"start": "0", "teen": "0:teenagers", "peak": "0:seventy-three", "older": "0:no"},
         "rows": age_rows, "overlays": hook(), "tag": T3 + yearly},
        {"id": "source", "plate_from": "hook", "at": {"start": "3-0.08"}, "bg": BG, "overlays": source(),
         "tag": "Source: U.S. Bureau of Labor Statistics, Usual Weekly Earnings of Wage and Salary Workers, third quarter 2026 (USDL-26-1604), technical note"},
        {"id": "median", "plate": "lineup", "at": {"start": "6-0.08", "line": "6:line", "mid": "6:median#2", "avg": "7", "jump": "7:biggest", "rise": "7:pull"},
         "rows": ex_rows, "drift": 0.03, "overlays": median(),
         "tag": "Illustration: made-up paychecks. Wage data: Social Security Administration, Measures of central tendency for wage data, 2025 (net compensation)."},
        {"id": "ages", "plate": "agebuild", "at": {"start": "10-0.08", "grow": ["10:teenagers", "11", "12", "13", "14", "15", "16"], "peak": "13:highest"},
         "rows": age_rows, "drift": 0.0, "overlays": ages(), "tag": T3 + yearly},
        {"id": "shape", "plate_from": "ages", "at": {"start": "18-0.08"}, "drift": 0.0, "overlays": shape(),
         "tag": T3 + " Yearly = weekly × 52. A snapshot, not a forecast."},
        {"id": "edu", "plate_from": "ages", "at": {"start": "21-0.08"}, "bg": BG, "overlays": edu(),
         "tag": "Source: U.S. Bureau of Labor Statistics, Usual Weekly Earnings, third quarter 2026 (USDL-26-1604), text and Table 3. The two gaps: MoneyScope math."},
        {"id": "sex", "plate": "sexbars", "at": {"start": "23-0.08", "men": "24:highest", "women": "25:highest"},
         "rows": sex_rows, "drift": 0.0, "overlays": sex(),
         "tag": T3 + " Percentages: MoneyScope math. Raw medians."},
        {"id": "ladder", "plate": "ladder", "at": {"start": "28-0.08", "grow": ["29:bottom", "30:quarter", "31:middle", "32:above", "33:top"]},
         "rows": ladder_rows, "drift": 0.0, "overlays": ladder(),
         "tag": "Source: U.S. Bureau of Labor Statistics, Usual Weekly Earnings, third quarter 2026 (USDL-26-1604), Table 5." + yearly},
        {"id": "prices", "plate_from": "ladder", "at": {"start": "34-0.08"}, "bg": BG, "overlays": prices(),
         "tag": "Source: U.S. Bureau of Labor Statistics, USDL-26-1604: median weekly earnings and the CPI-U, third quarter 2025 to third quarter 2026"},
        {"id": "recap", "plate_from": "ages", "at": {"start": "36-0.08"}, "bg": BG, "overlays": recap(),
         "tag": "Educational content from U.S. Bureau of Labor Statistics data for July–September 2026. Not financial advice."},
        {"id": "cta", "plate_from": "ages", "at": {"start": "38-0.08"}, "drift": 0.0, "overlays": cta(),
         "tag": T3 + " Yearly = weekly × 52. Not financial advice."},
    ]


# ------------------------------------------------------------------ facts, checks, copy
REL = "U.S. Bureau of Labor Statistics, Usual Weekly Earnings of Wage and Salary Workers, Third Quarter 2026 (news release USDL-26-1604, Oct. 21, 2026)"
FACTS = [
    {"claim": "Median usual weekly earnings of full-time wage and salary workers age 16 and over, third quarter 2026 (July-September), not seasonally adjusted",
     "value": "$1,232 a week; 122,190 thousand workers (\"the nation's 122.2 million full-time wage and salary workers\")",
     "source": REL + ", text and Table 3", "url": BLS},
    {"claim": "Median usual weekly earnings by age group (16 to 19, 20 to 24, 25 to 34, 35 to 44, 45 to 54, 55 to 64, 65 and over), both sexes, third quarter 2026",
     "value": "$682 (1,842 thousand workers) · $802 (9,454 thousand) · $1,173 (30,075 thousand) · $1,414 (29,874 thousand) · $1,407 (25,113 thousand) · $1,376 (20,013 thousand) · $1,165 (5,818 thousand)",
     "source": REL + ", Table 3", "url": BLS},
    {"claim": "Median usual weekly earnings of men by age group (same groups), third quarter 2026",
     "value": "$704 · $843 · $1,228 · $1,536 · $1,563 · $1,545 · $1,278; all men 16 and over $1,352",
     "source": REL + ", Table 3", "url": BLS},
    {"claim": "Median usual weekly earnings of women by age group (same groups), third quarter 2026",
     "value": "$621 · $740 · $1,103 · $1,263 · $1,230 · $1,177 · $1,042; all women 16 and over $1,127, or 83.4 percent of the $1,352 median for men",
     "source": REL + ", text and Table 3", "url": BLS},
    {"claim": "Deciles and quartiles of usual weekly earnings, all full-time wage and salary workers age 16 and over, third quarter 2026",
     "value": "first decile $634 · first quartile $849 · median $1,232 · third quartile $1,908 · ninth decile $2,919",
     "source": REL + ", Table 5", "url": BLS},
    {"claim": "Median usual weekly earnings by education, full-time workers age 25 and over, third quarter 2026",
     "value": "$819 without a high school diploma · $993 high school graduates (no college) · $1,752 at least a bachelor's degree",
     "source": REL + ", text", "url": BLS},
    {"claim": "Change in median weekly earnings from a year earlier, and consumer prices over the same period",
     "value": "\"1.5 percent higher than a year earlier, compared with a gain of 3.5 percent in the Consumer Price Index for All Urban Consumers (CPI-U)\"",
     "source": REL + ", text", "url": BLS},
    {"claim": "Median usual weekly earnings of full-time wage and salary workers, third quarter 2025 (for the year-over-year check)",
     "value": "$1,214",
     "source": "U.S. Bureau of Labor Statistics, Usual Weekly Earnings of Wage and Salary Workers, Third Quarter 2025 (news release USDL-25-1529, Dec. 4, 2025)",
     "url": BLS_PREV},
    {"claim": "What the survey counts: usual weekly earnings, full-time, wage and salary workers",
     "value": "Earnings before taxes and other deductions, including any overtime pay, commissions or tips usually received, at the main job; full-time = usually 35 hours or more per week; wage and salary workers exclude all self-employed people",
     "source": REL + ", technical note", "url": BLS},
    {"claim": "Average and median net compensation of all wage earners, 2025",
     "value": "average $69,861.77 · median $46,797.90",
     "source": "Social Security Administration, Office of the Chief Actuary, Measures of central tendency for wage data (2025 row)", "url": SSA},
    {"claim": "Median earnings in 2025 (cross-check, description only)",
     "value": "full-time, year-round workers $66,620; all workers $52,770",
     "source": "U.S. Census Bureau, Income in the United States: 2025 (report P60-289, Sept. 15, 2026)", "url": CENSUS},
]

EX = "[30000, 40000, 50000, 60000, 170000]"
CHECKS = (
    [{"expr": f"round(annualize({w}), -2)", "expect": ANNUAL[L], "why": f"ages {lab}: ${w:,} a week x 52, to the nearest $100"} for L, lab, w, _ in AGE]
    + [{"expr": f"round(annualize({w}), -3)", "expect": yr, "why": f"{lab.lower()}: ${w:,} a week x 52, to the nearest $1,000"} for w, yr, lab in LADDER]
    + [{"expr": f"round(pct_of({WOMEN[L]}, {MEN[L]}))", "expect": RATIO[L], "why": f"ages {lab}: women's median as a percent of men's"} for L, lab, _, _ in AGE]
    + [
        {"expr": "round(annualize(1563), -2)", "expect": 81300, "why": "men 45 to 54: $1,563 a week x 52, to the nearest $100"},
        {"expr": "round(annualize(1263), -2)", "expect": 65700, "why": "women 35 to 44: $1,263 a week x 52, to the nearest $100"},
        {"expr": "round(pct_more(1173, 802))", "expect": 46, "why": "ages 25 to 34 vs. ages 20 to 24"},
        {"expr": "1414 - 1407", "expect": 7, "why": "ages 35 to 44 vs. 45 to 54, dollars a week"},
        {"expr": "1752 - 993", "expect": 759, "why": "bachelor's degree or more vs. high school diploma only, dollars a week"},
        {"expr": "spread([1173, 1414, 1407, 1376, 1165])", "expect": 249, "why": "widest gap between two age groups over 25, dollars a week"},
        {"expr": "round(759 / 249)", "expect": 3, "why": "the education gap is about 3 times that (3.05)"},
        {"expr": "round(122190 / 1000)", "expect": 122, "why": "122,190 thousand workers = about 122 million"},
        {"expr": "round(5818 / 1000)", "expect": 6, "why": "5,818 thousand full-time workers age 65 and over = nearly 6 million"},
        {"expr": "int(1842 / 1000) + 1", "expect": 2, "why": "1,842 thousand full-time workers age 16 to 19 = fewer than 2 million"},
        {"expr": "round(69861.77)", "expect": 69862, "why": "Social Security average net compensation, 2025, to the dollar"},
        {"expr": "round(46797.90)", "expect": 46798, "why": "Social Security median net compensation, 2025, to the dollar"},
        {"expr": "round(69861.77, -2)", "expect": 69900, "why": "the same average as spoken (about $69,900)"},
        {"expr": "round(46797.90, -2)", "expect": 46800, "why": "the same median as spoken (about $46,800)"},
        {"expr": "round(pct_more(1232, 1214), 1)", "expect": 1.5, "why": "median weekly pay, third quarter 2025 to third quarter 2026 (BLS says 1.5 percent)"},
        {"expr": "mean([30000, 40000, 50000, 60000, 70000])", "expect": 50000, "why": "illustration: the 5 made-up paychecks average $50,000 at first"},
        {"expr": f"median({EX})", "expect": 50000, "why": "illustration: the median stays at $50,000 after the top paycheck jumps to $170,000"},
        {"expr": f"mean({EX})", "expect": 70000, "why": "illustration: the average after the top paycheck jumps to $170,000"},
        {"expr": f"count_below({EX}, mean({EX}))", "expect": 4, "why": "illustration: 4 of the 5 paychecks are then below the average"},
        {"expr": f"count_below({EX}, 1000000)", "expect": 5, "why": "illustration: 5 made-up paychecks"},
    ])

ALLOWED = [
    (2026, "year of the data"), (2025, "year of the Social Security wage data and of the earlier quarter"),
    (52, "weeks in a year (weekly pay x 52)"), (10, "bottom / top 10% (first and ninth decile); 10 years apart"),
    (25, "25% (first quartile) and top 25% (third quartile); age 25 and older"), (3, "third quarter; same 3 months; Table 3"),
    (5, "Table 5"), (100, "rounding note: nearest $100"), (1000, "rounding note: nearest $1,000"),
    (30000, "made-up paycheck in the median illustration (bar height only)"), (40000, "made-up paycheck (bar height only)"),
    (60000, "made-up paycheck (bar height only)"), (170000, "made-up top paycheck after the jump (bar height only)"),
    (140, "vidIQ credits at the start, internal using_vidiq note (not posted)"), (20, "vidIQ credits used, internal note; also ages 20 to 24"),
    (750, "vidIQ search-volume band, internal using_vidiq note"), (71800, "vidIQ search volume for 'net worth by age', internal note"),
    (537, "views (thousands) of a UK outlier video, internal using_vidiq note"), (21, "outlier multiple, internal using_vidiq note; Oct. 21"),
    (43, "outlier multiple, internal using_vidiq note"), (95, "vidIQ title score, internal note"), (89, "vidIQ title score, internal note"),
    (8429668, "Metricool brand id, internal using_vidiq note"), (1044, "YouTube views of the income-rank Short (Metricool), internal note"),
    (1028, "TikTok views of the middle-class Short (Metricool), internal note"), (1, "frame 1, internal using_vidiq note"),
]

TITLE = "Salary by Age in America: How Do You Compare? (2026, Every Age Group)"
PINNED = ("Where do you stand? Comment your age group + ABOVE or BELOW the median 👇 Median full-time pay per year: 16–19 $35,500 · "
          "20–24 $41,700 · 25–34 $61,000 · 35–44 $73,500 · 45–54 $73,200 · 55–64 $71,600 · 65+ $60,600 (BLS, July–September 2026, weekly pay × 52)")
TAGS = ["salary by age", "average salary by age", "median salary by age", "income by age", "average income by age",
        "salary by age 2026", "how much do americans make", "median income", "average salary", "top 10 percent income",
        "where do you rank", "wages", "bureau of labor statistics", "personal finance", "moneyscope"]
HASHTAGS = "#SalaryByAge #Income #Salary #PersonalFinance #MoneyMath"
USING_VIDIQ = ("vidIQ had 140 credits and 20 were used (keyword research, outliers, two title scores). Keyword research: 'average salary by age', "
               "'median salary by age' and 'income by age' each show under 750 U.S. searches a month, while 'net worth by age' shows about 71,800, "
               "so search demand is small and the video has to earn its clicks from browse. Outliers: the salary-by-age 'how do you compare' format "
               "is breaking out in the UK right now (one video at 537K views in three weeks, small channels at 21x to 43x their usual views) with almost "
               "no U.S. version. Title scores: 95 for the chosen title, 89 for an 'Average' variant. Metricool (brand 8429668, read-only): the channel's "
               "best YouTube video is the income-rank Short (1,044 views) and its best TikTok is the middle-class Short (1,028 views). Chosen because of "
               "that: the 'Salary by Age ... How Do You Compare?' title in a U.S. frame, 'where do you stand' on the cover, and every age group on frame 1.")


def chapter_lines(spec):
    p = HERE / "build" / "timings.json"
    if not p.exists():  # first run, before the narration exists: placeholders, replaced when make_spec.py runs again
        return [f"0:00 {c['title']}" for c in spec["chapters"]]
    tim = json.loads(p.read_text())
    out = []
    for c in spec["chapters"]:
        t = 0 if c["start_sentence"] == 0 else int(tim["sentences"][c["start_sentence"]]["start"])
        out.append(f"{t // 60}:{t % 60:02d} {c['title']}")
    return out


def description(spec):
    ch = "\n".join(chapter_lines(spec))
    return f"""Salary by age in America, 2026 data: the typical (median) pay of full-time workers in every age group, where pay peaks, men and women by age, and the weekly pay that starts the top 25% and the top 10%. Find your age group and see where you stand.

Chapters:
{ch}

Median usual weekly pay of full-time wage and salary workers, July–September 2026 (U.S. Bureau of Labor Statistics). Yearly figures are the weekly number × 52, rounded to the nearest $100 (our math):
• Ages 16–19: $682 a week, about $35,500 a year
• Ages 20–24: $802 a week, about $41,700 a year
• Ages 25–34: $1,173 a week, about $61,000 a year
• Ages 35–44: $1,414 a week, about $73,500 a year (the highest)
• Ages 45–54: $1,407 a week, about $73,200 a year
• Ages 55–64: $1,376 a week, about $71,600 a year
• Ages 65+: $1,165 a week, about $60,600 a year

Men and women, median weekly pay, ages 16–19 to 65+ in the same order:
• Men: $704 · $843 · $1,228 · $1,536 · $1,563 · $1,545 · $1,278
• Women: $621 · $740 · $1,103 · $1,263 · $1,230 · $1,177 · $1,042
• Women's median as a share of men's: 88% · 88% · 90% · 82% · 79% · 76% · 82%. These are raw medians, not adjusted for occupation, hours or experience.

All 122.2 million full-time workers, any age (yearly figures rounded to the nearest $1,000):
• 10% earn less than $634 a week (about $33,000 a year) · 25% earn less than $849 (about $44,000)
• Median: $1,232 (about $64,000) · Top 25% starts at $1,908 (about $99,000) · Top 10% starts at $2,919 (about $152,000)

Also in the video:
• Education, full-time workers 25 and older: $1,752 a week with a bachelor's degree or more, $993 with a high school diploma only. That $759 gap is about 3 times the widest gap between two age groups over 25 ($249).
• Median weekly pay rose 1.5% from a year earlier while consumer prices (CPI-U) rose 3.5%.
• Average vs. median, Social Security wage data for 2025 (all wage earners, part-time included): average $69,861.77, median $46,797.90.

What the numbers mean: usual weekly earnings before taxes and other deductions, with the overtime, tips and commissions a worker usually gets, at the main job. Full-time means 35 or more hours a week. Part-time workers and the self-employed are not included. Not seasonally adjusted. This is a snapshot of different people in the same 3 months, not a forecast of anyone's pay. Cross-check: the Census Bureau's median earnings of full-time, year-round workers for 2025 is $66,620. The 5 paychecks in the median-vs-average animation are made up.

Where do you stand: ABOVE or BELOW the median for your age? Comment your age group 👇

{HASHTAGS}

Sources:
U.S. Bureau of Labor Statistics, Usual Weekly Earnings of Wage and Salary Workers, Third Quarter 2026 (news release USDL-26-1604, Oct. 21, 2026), text, Tables 3 and 5, technical note. {BLS}
Social Security Administration, Measures of central tendency for wage data (2025). {SSA}
U.S. Census Bureau, Income in the United States: 2025 (P60-289, Sept. 15, 2026). {CENSUS}
Yearly figures, percentages and gaps: MoneyScope calculation from the BLS weekly medians.

Not financial advice."""


TIKTOK = f"""The typical full-time pay at every age in America 📊

Median full-time pay per year (BLS, July–September 2026, weekly pay × 52): 16–19 $35,500 · 20–24 $41,700 · 25–34 $61,000 · 35–44 $73,500 · 45–54 $73,200 · 55–64 $71,600 · 65+ $60,600. The top 10% of all full-time workers starts at $2,919 a week, about $152,000 a year.

Where do you stand: above or below the median for your age? 👇

▶ More money math on YouTube: search "MoneyScope" 💸

#moneytok #personalfinance #salary #income #salarybyage #moneyscope

Full-time wage and salary workers only (35+ hours a week), before taxes. A snapshot, not a forecast.

Source: U.S. Bureau of Labor Statistics, Usual Weekly Earnings of Wage and Salary Workers, Third Quarter 2026 (USDL-26-1604), Tables 3 and 5. Yearly figures: MoneyScope math.

Not financial advice."""


def build(spec):
    spec["scenes"] = scene_list()
    spec["facts"] = FACTS
    spec["checks"] = CHECKS
    desc = description(spec)
    assert len(desc.encode("utf-8")) < 5000, f"description is {len(desc.encode('utf-8'))} bytes (YouTube limit: 5,000 bytes)"
    assert len(TITLE) <= 70, f"title is {len(TITLE)} characters"
    allowed = [{"n": n, "why": why} for n, why in ALLOWED]
    have = {a["n"] for a in allowed}
    stamps = set()
    for ln in chapter_lines(spec):
        stamps.update(int(x) for x in ln.split(" ")[0].split(":"))
    for n in sorted(stamps - have):
        allowed.append({"n": n, "why": "chapter timestamp"})
        have.add(n)
    for url in re.findall(r"https?://\S+", desc + " " + TIKTOK):  # digits inside source links (document numbers, dates)
        for m in re.findall(r"\d[\d,]*(?:\.\d+)?", url):
            n = float(m.replace(",", ""))
            if n not in have:
                allowed.append({"n": n, "why": "part of a source link"})
                have.add(n)
    spec["allowed_numbers"] = allowed
    spec["thumbnail"] = {
        "image": "build/thumb_plate.png",
        "kicker": "2026 DATA · EVERY AGE GROUP",
        "lines": [["SALARY", "white", 150], ["BY AGE", "gold", 150], ["WHERE DO", "white", 96], ["YOU STAND?", "green", 96]],
        "text_w": 540,
        "footer": "Median full-time pay · U.S.",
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
