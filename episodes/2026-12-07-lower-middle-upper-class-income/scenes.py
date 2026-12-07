"""Scenes, on-screen text, facts, checks and post copy for this episode (imported by make_spec.py).

Timing lives under "at" keys as references to narration words ("4:half" = the word "half" in
sentence 4, "5$" = end of sentence 5, +/- seconds), so nothing drifts if the narration is
re-recorded. Every number that reaches the screen or the post text is listed in `facts`
(sourced), `checks` (recomputed by verify.py) or `allowed_numbers` (with a reason).
"""

INC = "https://www.census.gov/library/publications/2026/demo/p60-289.html"
INC_PDF = "https://www2.census.gov/library/publications/2026/demo/p60-289.pdf"
INC_FIG3 = "https://www.census.gov/content/dam/Census/library/visualizations/2026/demo/p60-289/figure3.pdf"
INC_SRC = ("U.S. Census Bureau, Income in the United States: 2025, Current Population Reports P60-289, "
           "by Melissa Kollar and Zach Scherer, released September 15, 2026")
POV = "https://www.census.gov/library/publications/2026/demo/p60-290.html"
POV_SRC = "U.S. Census Bureau, Poverty in the United States: 2025, Current Population Reports P60-290, released September 15, 2026"
PEW = "https://www.pewresearch.org/social-trends/2026/03/25/the-united-states-at-250-how-the-country-has-changed-in-the-past-50-years/"
PEW_CHART = "https://www.pewresearch.org/chart/st_26-03-02_america250_incomeclass_all/"
PEW_METH = "https://www.pewresearch.org/wp-content/uploads/sites/20/2026/03/ST_2026.3.24_America250_Methodology.pdf"
PEW_SRC = "Pew Research Center, The United States at 250: How the Country Has Changed in the Past 50 Years, March 25, 2026"
PEW24 = "https://www.pewresearch.org/race-and-ethnicity/2024/05/31/the-state-of-the-american-middle-class/"
PEW24_PDF = "https://pewresearch.org/wp-content/uploads/sites/20/2024/05/RE_2024.05.31_American-Middle-Class_FINAL.pdf"
PEW24_SRC = ("Pew Research Center, The State of the American Middle Class, May 31, 2024 (full report PDF: terminology on page 4, "
             "methodology 'Adjusting income for household size' on page 24)")
# Added after the independent fact-check (Dec 7, 2026): Pew's newer three-person range. Description and TikTok caption only, not in the video.
PEW_OCT_METH = "https://www.pewresearch.org/social-trends/2026/10/14/economic-attitudes-methodology/"
PEW_OCT_SRC = ("Pew Research Center, Americans' Views of Economic Inequality, Its Causes and Who Should Fix It, October 14, 2026 "
               "(methodology; the same range is in the report chapter Trends in Income and Wealth Inequality)")

TAG_INC = "Source: U.S. Census Bureau, Income in the United States: 2025 (Sept. 15, 2026)"
LET = "abcdefghij"


def tx(text, y=None, size=80, t=None, color="white", fx="rise", **kw):
    o = {"t": "text", "text": text, "size": size, "color": color, "fx": fx}
    if y is not None:
        o["y"] = y
    if t:
        o["at"] = {"in": t}
    o.update(kw)
    return o


def chip(text, y=None, size=56, t=None, fill="gold", color="navy", fx="pop", **kw):
    o = tx(text, y, size, t, color, fx, **kw)
    o["t"], o["fill"] = "chip", fill
    return o


def count(to, y=None, size=120, t=None, color="gold", suffix="", dur=0.9, **kw):
    o = {"t": "count", "count_to": to, "decimals": 0, "suffix": suffix, "size": size, "color": color, "fx": "pop", "dur": dur}
    if y is not None:
        o["y"] = y
    if t:
        o["at"] = {"in": t}
    o.update(kw)
    return o


def build(spec):
    S = spec["scenes"]

    # hook: the answer is on screen from the first frame
    S.append({"id": "hook", "plate": "podium", "at": {"start": "0"}, "drift": 0.04,
              "tag": "Rule: Pew Research Center · Median: U.S. Census Bureau, 2025 income\n"
                     "All household sizes together · the Census Bureau defines no classes",
              "overlays": [
                  tx("WHAT INCOME IS", 292, 56, fx="settle"),
                  tx("[MIDDLE CLASS?]", 386, 120, fx="settle", maxw=900),
                  tx("[$58,307] TO [$174,920]", 518, 88, fx="settle", maxw=900),
                  tx("A YEAR · BY ONE WIDELY USED YARDSTICK", 606, 36, fx="settle", at={"out": "0:by-0.02"}),
                  tx("A YEAR · [BY ONE WIDELY USED YARDSTICK]", 606, 36, fx="pop", at={"in": "0:by-0.06", "out": "1-0.12"}),
                  chip("WHICH CLASS ARE YOU?", 616, 52, "1-0.04", fill="white"),
                  tx("LOWER", None, 40, None, "steel", "settle", anchor="over_a", dy=-36),
                  tx("MIDDLE", None, 44, None, "gold", "settle", anchor="over_b", dy=-46),
                  tx("UPPER", None, 40, None, "green", "settle", anchor="over_c", dy=-54),
                  tx("UNDER\n$58,307", None, 34, "0:fifty-eight-0.08", "steel", "pop", anchor="under_a", dy=46),
                  tx("$58,307 TO\n$174,920", None, 34, "0:to-0.08", "gold", "pop", anchor="under_b", dy=46),
                  tx("OVER\n$174,920", None, 34, "0:one-0.08", "green", "pop", anchor="under_c", dy=46),
              ]})

    # the Census Bureau draws no class lines; it reports the median
    S.append({"id": "median", "plate": "median_row", "at": {"start": "2-0.10"},
              "tag": TAG_INC + "\nMoney income before taxes · half of households made more, half made less",
              "overlays": [
                  tx("THE CENSUS BUREAU", 300, 58, "2-0.02"),
                  tx("[DRAWS NO CLASS LINES]", 388, 72, "2:draws-0.05", fx="pop"),
                  tx("MEDIAN HOUSEHOLD INCOME, 2025", 520, 44, "2:reports"),
                  count(87460, 646, 150, "2:eighty-seven-0.12", "gold", "", 1.0, prefix="$"),
                  tx("THE HOUSEHOLD IN THE EXACT MIDDLE", None, 32, "2:median", anchor="center_front", dy=30),
              ]})

    # Pew's rule on that median: two-thirds to double
    rows = [("TWO-THIRDS OF THE MEDIAN", 58307, "steel"), ("THE MEDIAN", 87460, "gold"), ("DOUBLE THE MEDIAN", 174920, "green")]
    t_lab = ("3:two-thirds-0.10", "3+0.05", "3:double-0.10")
    t_val = ("3:two-thirds+0.10", "3+0.25", "3:double+0.10")
    ov = [tx("PEW RESEARCH CENTER'S RULE", 298, 56, at={"in": "3-0.02", "out": "3:below-0.15"}),
          tx("MIDDLE INCOME =", 380, 46, at={"in": "3:middle-0.05", "out": "3:below-0.15"}),
          tx("[TWO-THIRDS] TO [DOUBLE] THE MEDIAN", 462, 54, fx="pop", at={"in": "3:two-thirds-0.06", "out": "3:below-0.15"}),
          chip("BELOW $58,307 = LOWER INCOME", 330, 46, "3:below-0.05", fill="steel"),
          chip("ABOVE $174,920 = UPPER INCOME", 450, 46, "3:above-0.05", fill="green")]
    for i, (lab, v, col) in enumerate(rows):
        ov.append(tx(lab, None, 31, t_lab[i], anchor="start_" + LET[i], dy=-27, align="left", fx="fade"))
        ov.append(count(v, None, 50, t_val[i], col, "", 0.5, prefix="$", anchor="end_" + LET[i], dx=22, dy=6, align="left"))
    S.append({"id": "rule", "plate": "rulebars", "at": {"start": "3-0.08"}, "overlays": ov,
              "tag": "Rule: Pew Research Center · applied to the Census Bureau's 2025 median by MoneyScope\n"
                     "Not adjusted for household size or local costs · bar lengths to scale",
              "rows": [{"label": lab, "value": v, "color": col} for lab, v, col in rows]})

    # where adults fall (Pew's own count)
    S.append({"id": "shares", "plate": "donut3", "at": {"start": "4-0.08"},
              "tag": "Source: Pew Research Center (Mar. 25, 2026), analysis of Census Bureau survey data\n"
                     "Share of U.S. adults in each income tier, 2024 · income adjusted for household size",
              "rows": [{"label": "LOWER INCOME", "value": 30}, {"label": "MIDDLE INCOME", "value": 52}, {"label": "UPPER INCOME", "value": 18}],
              "overlays": [
                  tx("WHERE U.S. ADULTS FALL", 298, 60, "4-0.02"),
                  tx("PEW RESEARCH CENTER'S COUNT · 2024 DATA", 370, 32, "4+0.05", color="dim", font="bold", stroke=0),
                  tx("[ABOUT HALF] ARE MIDDLE INCOME", 468, 54, "4:half-0.08", fx="pop"),
                  tx("3 IN 10 LOWER · ABOUT 2 IN 10 UPPER", 546, 40, "4:three-0.05"),
                  count(52, None, 66, "4:half-0.08", "navy", "%", 0.7, anchor="mid_m", dy=-16, stroke=0, shadow=False, ease="io", fx="fade"),
                  tx("MIDDLE", None, 30, "4:half+0.15", "navy", "fade", anchor="mid_m", dy=34, stroke=0, shadow=False),
                  count(30, None, 60, "4:three-0.08", "white", "%", 0.7, anchor="mid_l", dy=-14, ease="io", fx="fade"),
                  tx("LOWER", None, 28, "4:three+0.15", "white", "fade", anchor="mid_l", dy=32),
                  tx("18%", None, 56, "4:two-0.08", "white", "pop", anchor="mid_u", dy=-14),
                  tx("UPPER", None, 27, "4:two-0.04", "white", "fade", anchor="mid_u", dy=30),
              ]})

    # household size moves the lines
    S.append({"id": "sizes", "plate": "sizes", "at": {"start": "5-0.08"},
              "tag": "Pew Research Center, 2024 data: middle income starts near $63,500 for a household of three\n"
                     "Other sizes: MoneyScope math with Pew's square-root size adjustment",
              "overlays": [
                  tx("[HOUSEHOLD SIZE]", 304, 100, "5-0.02", fx="pop"),
                  tx("MOVES THE LINES", 414, 62, "5:moves-0.05"),
                  tx("1 PERSON", None, 42, "5:single-0.05", anchor="over_a", dy=-168),
                  tx("MIDDLE INCOME FROM ABOUT", None, 25, "5:middle-0.05", "dim", font="bold", stroke=3, anchor="over_a", dy=-118),
                  count(37000, None, 84, "5:thirty-seven-0.12", "gold", "", 0.7, prefix="$", anchor="over_a", dy=-50),
                  tx("FAMILY OF 4", None, 42, "5:family-0.05", anchor="over_b", dy=-168),
                  tx("MIDDLE INCOME FROM ABOUT", None, 25, "5:needs-0.05", "dim", font="bold", stroke=3, anchor="over_b", dy=-118),
                  count(73000, None, 84, "5:seventy-three-0.12", "green", "", 0.7, prefix="$", anchor="over_b", dy=-50),
              ]})

    # more levels in Census data: the official poverty line
    S.append({"id": "poverty", "plate": "poverty", "at": {"start": "6-0.08"},
              "tag": "Source: U.S. Census Bureau, Poverty in the United States: 2025 (Sept. 15, 2026)\nOfficial poverty measure, people of all ages",
              "overlays": [
                  tx("MORE LEVELS IN CENSUS DATA", 298, 54, "6-0.02"),
                  tx("[ABOUT 1 IN 10]", 408, 112, "6:about-0.06", fx="pop"),
                  tx("AMERICANS LIVE BELOW THE\nOFFICIAL POVERTY LINE", 540, 46, "6:americans-0.05"),
                  chip("10.2% · 34.5 MILLION PEOPLE", 668, 44, "6:falls-0.05", fill="red", color="white"),
              ]})

    # the top tenth of households
    rows = [("BOTTOM 10%\nMAKE LESS", 20010), ("THE MEDIAN", 87460), ("TOP 10%\nMAKE MORE", 261300)]
    ov = [tx("THE TOP TENTH OF HOUSEHOLDS", 298, 52, "6:and"),
          tx("MAKES OVER", 366, 42, "6:makes-0.05"),
          count(261300, 500, 118, "6:two-0.12", "gold", "", 1.0, prefix="$", x=352),
          tx("$20,010", None, 38, "6:and+0.55", anchor="top_a", dy=-32, fx="pop"),
          tx("$87,460", None, 38, "6:and+0.75", anchor="top_b", dy=-32, fx="pop")]
    for i, (lab, v) in enumerate(rows):
        ov.append(tx(lab, None, 26, "6:and+0.15", anchor="base_" + LET[i], dy=48 if "\n" in lab else 36, fx="fade"))
    S.append({"id": "top10", "plate": "skyline", "at": {"start": "6:and-0.06"}, "overlays": ov,
              "tag": TAG_INC + "\nHousehold income at the 10th percentile, the median and the 90th percentile · heights to scale",
              "rows": [{"label": lab.replace("\n", " "), "value": v} for lab, v in rows]})

    # five equal groups of households and their share of all income
    rows = [("BOTTOM\nFIFTH", 3.0, "steel"), ("SECOND", 8.2, "steel"), ("MIDDLE", 13.9, "gold"), ("FOURTH", 22.5, "steel"),
            ("TOP\nFIFTH", 52.4, "green")]
    ov = [tx("FIVE EQUAL GROUPS OF HOUSEHOLDS", 296, 52, "7-0.02"),
          tx("SHARE OF ALL HOUSEHOLD INCOME", 364, 32, "7+0.1", color="dim", font="bold", stroke=0),
          tx("THE TOP FIFTH COLLECTS", 520, 36, "7:top-0.05", x=330),
          count(52.4, 632, 150, "7:fifty-two-0.08", "green", "%", 0.9, x=330, decimals=1),
          tx("OF ALL INCOME", 752, 38, "7:of-0.05", x=330),
          chip("TOP 5% ALONE: 23.5%", 856, 40, "7:income+0.12", x=318)]
    for i, (lab, v, col) in enumerate(rows):
        ov.append(tx(lab, None, 26, "7+0.1", anchor="base_" + LET[i], dy=46 if "\n" in lab else 34, fx="fade"))
        if i < 4:
            t = "7:bottom-0.08" if i == 0 else f"7{0.5 + 0.16 * i:+.2f}"
            ov.append(tx(f"{v:.1f}%", None, 44 if i == 0 else 36, t, "white", "pop", anchor="top_" + LET[i], dy=-34))
    S.append({"id": "fifths", "plate": "fifths", "at": {"start": "7-0.08"}, "overlays": ov,
              "tag": TAG_INC.replace("(Sept. 15, 2026)", "(Figure 3)") + "\nShare of aggregate household income, before taxes · bar heights to scale",
              "rows": [{"label": lab.replace("\n", " "), "value": v, "color": col} for lab, v, col in rows]})

    # comment question and follow
    S.append({"id": "end", "plate_from": "hook", "at": {"start": "8-0.14"}, "drift": 0.03,
              "tag": "Sources: U.S. Census Bureau (income and poverty, 2025) · Pew Research Center (income tiers, 2024)",
              "overlays": [
                  {"t": "dim", "alpha": 0.74, "fx": "fade"},
                  tx("WHICH CLASS", 540, 88, "8-0.05", fx="pop"),
                  tx("[ARE YOU IN?]", 672, 132, "8:are-0.08", fx="pop"),
                  tx("COMMENT YOURS", 800, 38, "9-0.02"),
                  chip("LOWER", 884, 52, "9:lower-0.05", fill="steel", x=226),
                  chip("MIDDLE", 884, 52, "9:middle-0.05", fill="gold", x=540),
                  chip("UPPER", 884, 52, "9:upper-0.05", fill="green", x=852),
                  chip("FOLLOW MONEYSCOPE", 1040, 58, "9:follow-0.05", fill="white"),
                  tx("FOR MORE MONEY MATH", 1128, 34, "9:for-0.05"),
                  tx("Not financial advice.", 1262, 34, None, "dim", "fade", font="bold", stroke=0),
              ]})

    # ------------------------------------------------------------------ facts (all opened Dec 7, 2026)
    spec["facts"] = [
        {"value": "87,460", "claim": "Median household income was $87,460 in 2025, an increase of 2.6% from the 2024 estimate of $85,210; "
         "household income in 2025 was the highest on record dating back to 1967 (money income, before taxes)", "source": INC_SRC, "url": INC},
        {"value": "20,010", "claim": "Household income at the 10th percentile in 2025: $20,010 (report text, Money Income Inequality)",
         "source": INC_SRC, "url": INC_PDF},
        {"value": "261,300", "claim": "Household income at the 90th percentile in 2025: $261,300; ratios 90th/10th 13.06, 50th/10th 4.37, 90th/50th 2.99",
         "source": INC_SRC, "url": INC_PDF},
        {"value": "52.4", "claim": "Shares of aggregate household income by quintile, 2025: lowest 3.0%, second 8.2%, third 13.9%, fourth 22.5%, "
         "highest 52.4%; the top 5 percent of households received 23.5%; Gini index 0.490 (Figure 3 and report text)",
         "source": INC_SRC, "url": INC_FIG3},
        {"value": "10.2", "claim": "Official poverty rate in 2025: 10.2 percent (down 0.5 percentage points); 34.5 million people in poverty; "
         "Supplemental Poverty Measure rate 13.1 percent", "source": POV_SRC, "url": POV},
        {"value": "52", "claim": "Percent of adults in each income tier, 2024: lower income 30%, middle income 52%, upper income 18% "
         "(1970: 26%, 59%, 14%); Pew analysis of the Census Bureau's American Community Survey (IPUMS)", "source": PEW_SRC, "url": PEW_CHART},
        {"value": "63,500", "claim": "Middle-income households have two-thirds to double the national median income, lower-income less, "
         "upper-income more; household incomes are adjusted for household size; in 2024 the national middle-income range was about "
         "$63,500 to $190,500 annually for a household of three", "source": PEW_SRC + " (methodology)", "url": PEW_METH},
        {"value": "0.5", "claim": "Size adjustment: adjusted household income = household income / (household size)^N with N = 0.5 "
         "(the square root of household size), then scaled to a three-person household", "source": PEW24_SRC, "url": PEW24_PDF},
        # description and TikTok caption only (found by the independent fact-check; opened again before posting)
        {"value": "66,700", "claim": "Pew's newer range: 'In the 2025 ASEC, a middle income household with three people has an income "
         "between $66,700 and $200,000 (in 2024 dollars)'; the report chapter says 'In 2024, a family of three would be \"middle income\" "
         "with an income between $66,700 and $200,000'; data: Current Population Survey, Annual Social and Economic Supplement (ASEC), "
         "the source of the Census Bureau's annual income and poverty estimates", "source": PEW_OCT_SRC, "url": PEW_OCT_METH},
    ]
    spec["checks"] = [
        {"expr": "round(87460 * 2 / 3)", "expect": 58307, "why": "two-thirds of the 2025 median household income"},
        {"expr": "87460 * 2", "expect": 174920, "why": "double the 2025 median household income"},
        {"expr": "round(87460 * 2 / 3, -3)", "expect": 58000, "why": "about fifty-eight thousand"},
        {"expr": "round(87460 * 2, -3)", "expect": 175000, "why": "about one hundred seventy-five thousand"},
        {"expr": "round(87460 * 2 / 3 / 1000)", "expect": 58, "why": "$58K in the title"},
        {"expr": "round(87460 * 2 / 1000)", "expect": 175, "why": "$175K in the title"},
        {"expr": "round(100 * (87460 - 85210) / 85210, 1)", "expect": 2.6, "why": "rise in the median from 2024 to 2025, % (matches the Census Bureau's 2.6%)"},
        {"expr": "30 + 52 + 18", "expect": 100, "why": "Pew's three income tiers add up to all adults"},
        {"expr": "round(52 / 10)", "expect": 5, "why": "about half (5 in 10) of adults are middle income"},
        {"expr": "round(30 / 10)", "expect": 3, "why": "3 in 10 adults are lower income"},
        {"expr": "round(18 / 10)", "expect": 2, "why": "about 2 in 10 adults are upper income"},
        {"expr": "round(63500 * (1 / 3) ** 0.5)", "expect": 36662, "why": "middle income starts here for one person (Pew's 3-person $63,500 scaled by the square root of size)"},
        {"expr": "round(63500 * (1 / 3) ** 0.5, -3)", "expect": 37000, "why": "same, rounded: about $37,000"},
        {"expr": "round(190500 * (1 / 3) ** 0.5, -3)", "expect": 110000, "why": "upper income starts here for one person, rounded"},
        {"expr": "round(63500 * (2 / 3) ** 0.5, -3)", "expect": 52000, "why": "middle income starts here for two people, rounded"},
        {"expr": "round(190500 * (2 / 3) ** 0.5, -3)", "expect": 156000, "why": "upper income starts here for two people, rounded"},
        {"expr": "round(63500 * (4 / 3) ** 0.5)", "expect": 73323, "why": "middle income starts here for four people"},
        {"expr": "round(63500 * (4 / 3) ** 0.5, -3)", "expect": 73000, "why": "same, rounded: about $73,000"},
        {"expr": "round(190500 * (4 / 3) ** 0.5, -3)", "expect": 220000, "why": "upper income starts here for four people, rounded"},
        {"expr": "round(63500 * (5 / 3) ** 0.5, -3)", "expect": 82000, "why": "middle income starts here for five people, rounded"},
        {"expr": "round(190500 * (5 / 3) ** 0.5, -3)", "expect": 246000, "why": "upper income starts here for five people, rounded"},
        {"expr": "round(66700 * (1 / 3) ** 0.5)", "expect": 38509, "why": "middle income would start here for one person on Pew's October 2026 range (3-person $66,700 scaled by the square root of size)"},
        {"expr": "round(66700 * (1 / 3) ** 0.5, -2)", "expect": 38500, "why": "same, rounded to the nearest hundred: near $38,500 (description only)"},
        {"expr": "round(66700 * (4 / 3) ** 0.5)", "expect": 77019, "why": "middle income would start here for four people on Pew's October 2026 range"},
        {"expr": "round(66700 * (4 / 3) ** 0.5, -2)", "expect": 77000, "why": "same, rounded to the nearest hundred: near $77,000 (description only)"},
        {"expr": "round(100 * (66700 - 63500) / 63500)", "expect": 5, "why": "Pew's October 2026 lower line is about 5% above its March 2026 line (TikTok caption)"},
        {"expr": "round(100 * (200000 - 190500) / 190500)", "expect": 5, "why": "and the upper line is about 5% higher too"},
        {"expr": "round(261300, -3)", "expect": 261000, "why": "over two hundred sixty-one thousand (90th percentile $261,300)"},
        {"expr": "round(261300 / 20010, 2)", "expect": 13.06, "why": "90th/10th percentile ratio (matches the Census Bureau's 13.06)"},
        {"expr": "round(261300 / 20010)", "expect": 13, "why": "about 13 times"},
        {"expr": "round(10.2 / 10)", "expect": 1, "why": "about 1 in 10 people below the official poverty line"},
        {"expr": "round(52.4)", "expect": 52, "why": "top fifth's share of income, rounded"},
        {"expr": "round(3.0)", "expect": 3, "why": "bottom fifth's share of income, rounded"},
        {"expr": "round(3.0 + 8.2 + 13.9 + 22.5 + 52.4, 1)", "expect": 100.0, "why": "the five shares add up"},
        {"expr": "round(3.0 + 8.2 + 13.9 + 22.5, 1)", "expect": 47.6, "why": "the other four fifths together, less than the top fifth's 52.4"},
    ]
    spec["allowed_numbers"] = [
        {"n": 10, "why": "denominator in '1 in 10', '3 in 10', '2 in 10'; also 'top 10%' and 'bottom 10%' (tenths)"},
        {"n": 4, "why": "household size: a family of four"},
        {"n": 90, "why": "90th percentile"},
        {"n": 20, "why": "a fifth is 20% of households"},
    ]

    # Vertical 9:16 cover for the Short: a plain question (Michael's preference, Dec 6, 2026) over the 3D podium still.
    spec["thumbnail"] = {
        "image": "build/thumb_plate.png",
        "kicker": "NEW CENSUS DATA",
        "lines": [["LOWER,", "white", 150], ["MIDDLE", "gold"], ["OR UPPER", "white", 150], ["CLASS?", "green", 232]],
        "text_bottom": 938,
    }

    hashtags = ["#MiddleClass", "#Income", "#PersonalFinance", "#MoneyMath", "#WhereDoYouRank", "#Shorts"]
    description = (
        "What income is lower, middle or upper class in America? The Census Bureau does not define classes, so this uses one "
        "widely used yardstick, Pew Research Center's rule (middle income = two-thirds to double the median household income), "
        "on the Census Bureau's newest numbers.\n\n"
        "• Median household income, 2025: $87,460 (Census Bureau, released September 15, 2026), up 2.6% from 2024 and the highest on record\n"
        "• Two-thirds of the median is $58,307. Double the median is $174,920\n"
        "• So, with all household sizes together: under about $58,000 is lower income, about $58,000 to $175,000 is middle income, "
        "and over about $175,000 is upper income\n"
        "• Where adults fall, by Pew's own count (2024 data, adjusted for household size): 30% lower income, 52% middle income, 18% upper income\n"
        "• Household size moves the lines. Pew's March 2026 analysis (2024 American Community Survey data) puts the middle-income range "
        "for a household of three at about $63,500 to $190,500. "
        "With Pew's size adjustment, middle income starts near $37,000 for one person, $52,000 for two, $73,000 for four and $82,000 for five; "
        "upper income starts near $110,000, $156,000, $220,000 and $246,000. "
        "A newer Pew report (October 14, 2026), using the Current Population Survey (the survey behind the Census Bureau's income report), "
        "puts the 2024 range for three people higher, at $66,700 to $200,000; on that range the lines would start near $38,500 for one person "
        "and $77,000 for four\n"
        "• More levels in the Census data (2025): about 1 in 10 people (10.2%, or 34.5 million) lived below the official poverty line. "
        "A household at the 10th percentile made $20,010, so the bottom tenth made less. A household at the 90th percentile made $261,300, "
        "so the top tenth made more. The 90th-percentile income is about 13 times the 10th-percentile income\n"
        "• Five equal groups of households (fifths) and their share of all household income: bottom fifth 3.0%, second 8.2%, middle 13.9%, "
        "fourth 22.5%, top fifth 52.4%. The top 5% of households alone received 23.5%\n\n"
        "How the math works: \"class\" is not an official statistic. The Census Bureau publishes income levels (the median, percentiles, "
        "fifths, the top 5% and the poverty line), not class labels. Pew's income tiers are one common way to draw the lines, and other "
        "researchers draw them differently. The $58,307 to $174,920 range is MoneyScope's math: Pew's rule applied to the Census Bureau's "
        "2025 median for all households, with no adjustment for household size or local cost of living. Pew's own figures adjust for "
        "household size (income divided by the square root of the number of people, then scaled to a household of three) and are for 2024, "
        "so they are not directly comparable with the all-sizes range above. The one-, two-, four- and "
        "five-person figures are MoneyScope's math from Pew's three-person range. Income here is money income before taxes; it leaves "
        "out noncash benefits and says nothing about wealth, debt or savings. The Census Bureau also publishes dollar cutoffs for each "
        "fifth (Historical Income Table H-1); they are not shown here. The opening podium is an illustration; the bars, the ring and "
        "the towers are drawn to scale.\n\n"
        + " ".join(hashtags) + "\n\n"
        "Sources:\n"
        "U.S. Census Bureau, \"Income in the United States: 2025\" (P60-289), September 15, 2026: median $87,460; 10th percentile $20,010; "
        "90th percentile $261,300; income shares by fifth and for the top 5%: " + INC + "\n"
        "U.S. Census Bureau, \"Poverty in the United States: 2025\" (P60-290), September 15, 2026: official poverty rate 10.2%, "
        "34.5 million people: " + POV + "\n"
        "Pew Research Center, \"The United States at 250: How the Country Has Changed in the Past 50 Years,\" March 25, 2026: income tiers "
        "in 2024 (30%, 52%, 18%) and the middle-income range for a household of three: " + PEW + "\n"
        "Pew Research Center, \"The State of the American Middle Class,\" May 31, 2024: definition of the income tiers; the household-size method is in the methodology of the full report linked there: " + PEW24 + "\n"
        "Pew Research Center, \"Americans' Views of Economic Inequality, Its Causes and Who Should Fix It,\" October 14, 2026: "
        "middle-income range of $66,700 to $200,000 for a household of three (2024 income); see its methodology: " + PEW_OCT_METH + "\n\n"
        "Not financial advice."
    )
    tiktok = (
        "What income is middle class in America? By one widely used yardstick: about $58,000 to $175,000 a year.\n\n"
        "That is Pew Research Center's rule (two-thirds to double the median) on the Census Bureau's new 2025 median household income "
        "of $87,460. Under about $58,000 is lower income, over about $175,000 is upper income. Household size moves the lines: middle income "
        "starts near $37,000 for one person and near $73,000 for a family of four (MoneyScope math from Pew's March 2026 range for a household of "
        "three, 2024 data; Pew's October 2026 report, from a different survey, puts these lines about 5% higher). "
        "Census data also shows about 1 in 10 Americans "
        "below the official poverty line, a top tenth of households above $261,300, and a top fifth that collects 52% of all income.\n\n"
        "Which class are YOU in: lower, middle or upper?\n\n"
        "▶ More money math on YouTube: search \"MoneyScope\" \U0001F4B8\n\n"
        "#moneytok #personalfinance #moneyscope #middleclass #income #wheredoyourank\n\n"
        "Source: U.S. Census Bureau, Income in the United States: 2025 and Poverty in the United States: 2025 (Sept. 15, 2026); "
        "Pew Research Center income tiers (Mar. 25, 2026). The Census Bureau defines no classes; the class lines are Pew's rule applied "
        "by MoneyScope, not adjusted for household size or local costs.\n\n"
        "Not financial advice."
    )
    spec["metadata"] = {
        "using_vidiq": ("Using vidIQ: no credits left until the plan resets later this month, so no paid lookups ran. Used Metricool "
                        "analytics for the MoneyScope brand instead (read-only): on YouTube the income-rank Short 'The \"Average\" "
                        "American Income Is a Lie (Where Do You Rank?)' is far ahead of every other video in the last month in views "
                        "and in average view time; on TikTok the myth-framed Roth IRA Short leads. Web search: 'what income is middle "
                        "class' has fresh explainers from several finance sites this year, and the Census Bureau's September income "
                        "report is the newest data. So: the searchable phrase 'What Income Is Middle Class?' plus '(Where Do You "
                        "Rank?)' in the title, the dollar answer on the first frame, and a one-word comment prompt (lower, middle or "
                        "upper). The exact figures are in research.md."),
        "angle": ("What income is middle class? Pew Research Center's two-thirds-to-double rule on the Census Bureau's new 2025 "
                  "median ($87,460) gives about $58,000 to $175,000; then where adults fall (30/52/18), how household size moves "
                  "the lines, and the other levels in Census data: the official poverty line, the top tenth, income fifths and the top 5%."),
        "youtube_title": "What Income Is Middle Class? $58K–$175K (Where Do You Rank?)",
        "youtube_tags": ["what income is middle class", "middle class income", "upper class income", "lower class income",
                         "income classes", "median household income", "household income percentile", "where do you rank",
                         "census bureau", "pew research", "income inequality", "personal finance", "money math", "shorts"],
        "hashtags": hashtags,
        "description": description,
        "tiktok_caption": tiktok,
        "pinned_comment": "Which class does your household land in: lower, middle or upper? And how many people live on that income?",
    }
