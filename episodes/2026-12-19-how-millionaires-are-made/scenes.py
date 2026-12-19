"""Scenes, on-screen text, facts, checks and post copy for this episode (imported by make_spec.py).

Timing lives under "at" keys as references to narration words ("4:under" = the word "under" in
sentence 4, "5$" = end of sentence 5, +/- seconds), so nothing drifts if the narration is
re-recorded. Every number that reaches the screen or the post text is listed in `facts`
(sourced), `checks` (recomputed by verify.py) or `allowed_numbers` (with a reason).
"""

UBS_PDF = "https://www.ubs.com/content/dam/assets/wm/static/gwr/global-wealth-report-en-2026.pdf"
UBS_SRC = "UBS, Global Wealth Report 2026, published June 30, 2026"
NM = ("https://news.northwesternmutual.com/2025-11-04-Only-half-of-American-millionaires-plan-to-leave-an-inheritance-"
      "and-just-one-third-consider-themselves-wealthy,-according-to-Northwestern-Mutual-Planning-Progress-Study")
NM_SRC = ("Northwestern Mutual, 2025 Planning & Progress Study, conducted by The Harris Poll, news release of November 4, 2025 "
          "(and the study's high-net-worth results deck dated 10-30-2025)")
SCF = "https://www.federalreserve.gov/econres/scfindex.htm"
SCF_SRC = ("Federal Reserve Board, 2025 Survey of Consumer Finances, public data files; MoneyScope analysis of December 6, 2026 "
           "(scripts and stored results in episodes/2026-12-06-millionaire-billionaire-paths/research/)")
WG = "https://www.bls.gov/osmr/research-papers/2011/pdf/ec110030.pdf"
WG_SRC = ("Edward N. Wolff and Maury Gittleman, Inheritances and the Distribution of Wealth, Or Whatever Happened to the Great "
          "Inheritance Boom?, U.S. Bureau of Labor Statistics Working Paper 445, January 2011 (published in the Journal of "
          "Economic Inequality, 2014)")
FS = ("https://www.federalreserve.gov/econres/notes/feds-notes/"
      "how-does-intergenerational-wealth-transmission-affect-wealth-concentration-20180601.htm")
FS_SRC = ("Laura Feiveson and John Sabelhaus, How Does Intergenerational Wealth Transmission Affect Wealth Concentration?, "
          "FEDS Notes, Board of Governors of the Federal Reserve System, June 1, 2018")
MONEY_Q2 = "https://money.com/401k-millionaires-fidelity-retirement-savings/"
FID_Q2_SRC = ("Fidelity Investments retirement data for Q2 2026 (as of June 30, 2026), as reported by Money on September 9, 2026 "
              "(figures confirmed to Money by a Fidelity spokesperson) and by CBS News on September 4, 2026")
MONEY_Q3 = "https://money.com/retirement-savings-401k-millionaires-drop-market-volatility/"
CBS_Q2 = "https://cbsnews.com/news/401k-millionaires-record-fidelity-retirement-savings"
FID_CBS_SRC = ("Fidelity Investments retirement data for Q2 2026, as reported by CBS News on September 4, 2026 "
               "(Sturdy stock market mints a record number of 401(k) millionaires)")
FID_Q3_SRC = ("Fidelity Investments retirement data for Q3 2026 (as of September 30, 2026), as reported by Money on November 23, 2026")
RAMSEY = "https://www.ramseysolutions.com/retirement/the-national-study-of-millionaires-research"
RAMSEY_SRC = "Ramsey Solutions, The National Study of Millionaires (survey fielded November 17, 2017, to January 31, 2018)"
BDF = "https://www.banque-france.fr/en/publications-and-statistics/publications/share-inheritance-aggregate-wealth"
BDF_SRC = "Banque de France blog post by Garbinti on the share of inheritance in aggregate wealth, December 21, 2018"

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


def sub(text, y, t, size=29):
    """Small grey line under a headline: who measured it and when."""
    return tx(text, y, size, t, color="dim", font="bold", stroke=0)


def build(spec):
    S = spec["scenes"]

    # hook: the number and the three answers are on screen from the first frame
    S.append({"id": "hook", "plate": "paths", "at": {"start": "0"}, "drift": 0.04,
              "tag": "Source: UBS Global Wealth Report 2026 · over 440,000 more U.S. millionaires in 2025\n"
                     "Millionaire here: an adult with a net worth of $1 million or more",
              "overlays": [
                  tx("AMERICA ADDED", 292, 56, fx="settle"),
                  tx("[1,200+]", 410, 170, fx="settle", maxw=900),
                  tx("NEW MILLIONAIRES A DAY", 540, 64, fx="settle", maxw=900),
                  tx("IN 2025 · UBS GLOBAL WEALTH REPORT", 612, 30, fx="settle", color="dim", font="bold", stroke=0,
                     at={"out": "1-0.12"}),
                  chip("HOW ARE THEY MADE?", 628, 52, "1-0.04", fill="white"),
                  tx("INHERITED?", None, 40, None, "gold", "settle", anchor="over_a", dy=-38),
                  tx("SELF-MADE?", None, 40, None, "green", "settle", anchor="over_b", dy=-38),
                  tx("WINDFALL?", None, 40, None, "steel", "settle", anchor="over_c", dy=-38),
              ]})

    # what millionaires say about themselves (The Harris Poll for Northwestern Mutual)
    rows = [("SELF-MADE", 79, "green"), ("INHERITED", 12, "gold"), ("WINDFALL", 5, "steel")]
    ov = [tx("WHAT MILLIONAIRES [SAY]", 296, 62, "2-0.02"),
          sub("THE HARRIS POLL FOR NORTHWESTERN MUTUAL · 2025", 368, "2+0.05"),
          count(79, None, 100, "2:seventy-nine-0.12", "green", "%", 0.7, anchor="top_a", dy=-62),
          tx("MOST CALL IT\n[SELF-MADE]", 640, 64, "2:called-0.05", hi="green", x=742),
          tx("12%", None, 66, "2:twelve-0.08", "gold", "pop", anchor="top_b", dy=-46),
          tx("5%", None, 66, "2:twelve+0.12", "steel", "pop", anchor="top_c", dy=-46)]
    for i, (lab, v, col) in enumerate(rows):
        ov.append(tx(lab, None, 30, "2+0.15", col, "fade", anchor="base_" + LET[i], dy=34))
    S.append({"id": "poll", "plate": "poll", "at": {"start": "2-0.10"}, "overlays": ov,
              "tag": "Source: Northwestern Mutual 2025 Planning & Progress Study (The Harris Poll)\n"
                     "969 adults with $1 million+ in investable assets · 4% other or not sure · to scale",
              "rows": [{"label": lab, "value": v, "color": col} for lab, v, col in rows]})

    # what Federal Reserve survey data shows: about half have received an inheritance or a large gift
    S.append({"id": "fed", "plate": "halves", "at": {"start": "3-0.08"},
              "tag": "Federal Reserve 2025 Survey of Consumer Finances · public data, MoneyScope analysis\n"
                     "Households worth $1 million+ · ever received an inheritance, trust or large gift",
              "overlays": [
                  tx("FEDERAL RESERVE SURVEY DATA", 296, 54, "3:federal-0.1"),
                  sub("U.S. HOUSEHOLDS WORTH $1 MILLION OR MORE · 2025", 364, "3:federal+0.1"),
                  tx("[ABOUT HALF] REPORT AN\nINHERITANCE OR LARGE GIFT", 500, 54, "3:half-0.08", fx="pop"),
                  count(49, None, 92, "3:half-0.04", "gold", "%", 0.6, anchor="over_a", dy=-96),
                  tx("INHERITANCE OR GIFT", None, 27, "3:half+0.1", "gold", "fade", anchor="over_a", dy=-30),
                  count(51, None, 92, "3:half+0.2", "white", "%", 0.6, anchor="over_b", dy=-96),
                  tx("NONE", None, 30, "3:half+0.35", "white", "fade", anchor="over_b", dy=-30),
              ]})

    # how much of their wealth those transfers explain (Wolff and Gittleman, Fed surveys 1989-2007)
    rows = [("INHERITANCES & GIFTS", 18.7, "gold"), ("EVERYTHING ELSE", 81.3, "steel")]
    S.append({"id": "slice", "plate": "slice", "at": {"start": "4-0.08"},
              "tag": "Study: Wolff & Gittleman (2014), Federal Reserve surveys 1989–2007 · net worth $1 million+\n"
                     "Past transfers grown at 3% a year after inflation · by survey year: 8.9% to 26.4% · to scale",
              "rows": [{"label": lab, "value": v, "color": col} for lab, v, col in rows],
              "overlays": [
                  tx("HOW MUCH OF THEIR WEALTH?", 296, 58, "4-0.02"),
                  sub("MILLIONAIRE HOUSEHOLDS · FED SURVEYS, 1989–2007", 366, "4+0.05"),
                  tx("[UNDER A FIFTH]", 486, 92, "4:under-0.06", fx="pop"),
                  count(18.7, None, 88, "4:those-0.08", "gold", "%", 0.6, anchor="mid_a", dx=40, dy=-22, align="left", decimals=1),
                  tx("INHERITANCES\n& GIFTS", None, 30, "4:those+0.05", "gold", "fade", anchor="mid_a", dx=44, dy=62, align="left"),
                  count(81.3, None, 64, "4:averaged-0.05", "white", "%", 0.6, anchor="mid_b", dx=40, dy=-18, align="left", decimals=1),
                  tx("EVERYTHING ELSE", None, 30, "4:averaged+0.1", "white", "fade", anchor="mid_b", dx=44, dy=34, align="left"),
              ]})

    # where economists disagree: the same surveys give 26% or 51%, depending on the growth rate assumed
    rows = [("IF PAST GIFTS GREW\n3% A YEAR", 26), ("IF THEY GREW\n5% A YEAR", 51)]
    t_in = ("5:twenty-six", "5:fifty-one")
    ov = [tx("ECONOMISTS [DISAGREE]", 296, 64, "5:economists-0.1"),
          sub("SHARE OF ALL U.S. WEALTH TRACED TO INHERITANCES & GIFTS", 368, "5:fed-0.05", 27),
          chip("SAME SURVEYS · DIFFERENT ASSUMPTION", 468, 38, "5:depending-0.05", fill="white")]
    for i, (lab, v) in enumerate(rows):
        ov.append(tx("ALL U.S. WEALTH", None, 26, "5+0.7", "white", "fade", anchor="top_" + LET[i], dy=-66))
        ov.append(count(v, None, 84, t_in[i] + "-0.12", "navy", "%", 0.7, anchor="mid_" + LET[i], stroke=0, shadow=False))
        ov.append(tx(lab, None, 28, t_in[i] + "+0.25", "gold", "fade", anchor="base_" + LET[i], dy=48))
    S.append({"id": "argue", "plate": "estimates", "at": {"start": "5-0.08"}, "overlays": ov,
              "tag": "Source: Feiveson & Sabelhaus, Federal Reserve FEDS Notes (June 1, 2018)\n"
                     "Inheritances and gifts received, grown at 3% or 5% a year after inflation · to scale",
              "rows": [{"label": lab.replace("\n", " "), "value": v} for lab, v in rows]})

    # what every source shows: time (Fidelity's 401(k) millionaires)
    S.append({"id": "time", "plate": "stairs", "at": {"start": "6-0.08"},
              "tag": "Fidelity Investments data for June 30, 2026, reported by Money (Sept. 9, 2026)\n"
                     "401(k) accounts of $1 million+ at Fidelity · 755,000 on Sept. 30 · one step per year (illustration)",
              "overlays": [
                  tx("WHAT DOES SHOW UP: [TIME]", 296, 62, "6-0.02"),
                  sub("FIDELITY'S 401(K) MILLIONAIRES · JUNE 2026", 368, "6:fidelity's-0.05"),
                  chip("A RECORD 769,000 ACCOUNTS", 452, 40, "6:millionaires-0.05", fill="white"),
                  tx("AVERAGE AGE", None, 28, "6:average-0.05", "white", "fade", anchor="pawn_over", dy=-112),
                  count(58, None, 84, "6:fifty-eight-0.12", "green", "", 0.6, anchor="pawn_over", dy=-50),
                  count(25, 700, 170, "6:saving-0.25", "gold", "", 0.8, x=300),
                  tx("YEARS OF SAVING", 818, 40, "6:saving-0.2", x=300),
              ]})

    # how much they put away: 17.3% of pay themselves, 25.8% with employer money
    rows = [("THEIR OWN PAY", 17.3, "gold"), ("EMPLOYER", 8.5, "green")]
    S.append({"id": "rate", "plate": "gauge", "at": {"start": "7-0.08"},
              "tag": "Fidelity Investments data, Q2 2026, reported by Money (Sept. 9, 2026) · full ring = 100% of pay\n"
                     "Average for Fidelity's 401(k) millionaires: 17.3% own pay + 8.5% employer = 25.8% · to scale",
              "rows": [{"label": lab, "value": v, "color": col} for lab, v, col in rows],
              "overlays": [
                  tx("THEY PUT AWAY", 292, 54, "7-0.02"),
                  tx("ABOUT [26%] OF PAY", 392, 92, "7:about-0.08", fx="pop"),
                  tx("COUNTING EMPLOYER MONEY", 486, 40, "7:twenty-six+0.3"),
                  chip("17.3% OWN PAY", None, 32, "7:put-0.05", fill="gold", anchor="center", dy=-38),
                  chip("8.5% EMPLOYER", None, 32, "7:twenty-six+0.05", fill="green", anchor="center", dy=38),
              ]})

    # the answer
    S.append({"id": "answer", "plate_from": "time", "at": {"start": "8-0.08"}, "drift": 0.05,
              "tag": "Sources: UBS · The Harris Poll · Federal Reserve · Wolff & Gittleman · Fidelity (links in the description)",
              "overlays": [
                  {"t": "dim", "alpha": 0.66, "fx": "fade"},
                  tx("THE DATA POINTS TO", 430, 58, "8-0.02"),
                  tx("[SLOW]", 590, 230, "8:slow-0.08", fx="pop"),
                  tx("DECADES OF\nSTEADY INVESTING", 810, 66, "8:decades-0.05"),
                  tx("FOR ABOUT HALF:\n[AN INHERITANCE OR LARGE GIFT]", 1030, 52, "8:and-0.05", maxw=940),
              ]})

    # comment question and follow
    S.append({"id": "end", "plate_from": "hook", "at": {"start": "9-0.14"}, "drift": 0.03,
              "tag": "Sources: UBS (2026) · The Harris Poll for Northwestern Mutual (2025) · Federal Reserve · Fidelity (2026)",
              "overlays": [
                  {"t": "dim", "alpha": 0.74, "fx": "fade"},
                  tx("WHAT % OF [YOUR] PAY", 540, 84, "9-0.05", fx="pop"),
                  tx("[DO YOU INVEST?]", 668, 108, "9:do-0.06", fx="pop"),
                  chip("COMMENT YOUR NUMBER", 840, 56, "10-0.05", fill="gold"),
                  chip("FOLLOW MONEYSCOPE", 1040, 58, "10:follow-0.05", fill="white"),
                  tx("FOR MORE MONEY MATH", 1128, 34, "10:for-0.05"),
                  tx("Not financial advice.", 1262, 34, None, "dim", "fade", font="bold", stroke=0),
              ]})

    # ------------------------------------------------------------------ facts (all opened December 19, 2026)
    spec["facts"] = [
        {"value": "1,200", "claim": "Page 21: 'the United States stands out by virtue of having created over 440,000 new millionaires "
         "in 2025', 'an increase of 1.9% over 2024, or over 1,200 new millionaires per day'; 'over 40% of the world's USD millionaires "
         "live in the United States', 'more than 23.6 million people out of the roughly 57.5 million millionaires in our sample'. "
         "Page 38: net worth or wealth is 'the value of financial assets and real assets (principally housing) owned by private "
         "individuals, less their debts'", "source": UBS_SRC, "url": UBS_PDF},
        {"value": "79", "claim": "'Nearly eight in 10 (79%) American millionaires say their net worth was \"self-made,\" while just 12% "
         "inherited their wealth, and 5% came into it through a windfall event like winning the lottery.' Deck: self-made 79%, "
         "inherited 12%, windfall 5%, other 2%, not sure 2%; base 969 high-net-worth adults, defined as total household investable "
         "assets, excluding pensions, retirement plans and property, greater than $1,000,000; online survey of 4,626 U.S. adults, "
         "January 2 to 19, 2025", "source": NM_SRC, "url": NM},
        {"value": "48.55", "claim": "Households with a net worth of $1,000,000 or more (29,064,321 households, 21.53% of all households, "
         "2025 dollars, home equity included): 48.55% answered yes and 51.45% no to 'Have you (or your spouse/partner) ever received "
         "an inheritance, or been given substantial assets in a trust or in some other form?' (variable X5801); all households: 26.16% "
         "yes. Median age of the reference person in millionaire households: 63. Public files released October 9, 2026",
         "source": SCF_SRC, "url": SCF},
        {"value": "18.7", "claim": "Table 8, present value of wealth transfers as a percent of net worth, wealth class $1,000,000 or over "
         "(1998 dollars): 23.6 (1989), 26.4 (1992), 21.4 (1995), 16.5 (1998), 8.9 (2001), 17.8 (2004), 16.1 (2007); unweighted average "
         "1989-2007: 18.7. Table 4, percent of that class receiving a wealth transfer: 47.9, 46.1, 48.2, 44.9, 40.4, 38.4, 47.3; average "
         "44.7. Transfers are accumulated 'at a real interest rate of 3.0 percent'; the recall method 'is likely to have serious "
         "under-reporting problems'. Abstract: for all households transfers fell from 29 to 19 percent of net worth",
         "source": WG_SRC, "url": WG},
        {"value": "26", "claim": "'we estimate that 26 percent of total wealth can be accounted for by intergenerational transfers' "
         "(3 percent real return); 'Using a real interest rate of 5 percent, the estimated share of wealth accounted for by "
         "intergenerational transfers jumps to 51 percent'; the choice of interest rate 'clearly matters' and 'is one of the main "
         "points of contention in the older literature'; the survey does not capture in-kind transfers such as tuition, and "
         "inheritances exclude transfers to surviving spouses", "source": FS_SRC, "url": FS},
        {"value": "769,000", "claim": "'A record 769,000 savers had at least $1 million in their workplace retirement accounts at the "
         "end of June'; 'The average 401(k) millionaire was 58 years old and had been saving for 25 years'; 'The average individual "
         "savings rate among 401(k) millionaires was 17.3%'; 'When employer contributions were included, the average savings rate "
         "rose to 25.8%'. CBS News: a record 769,000 in the second quarter, up 19% from the first quarter",
         "source": FID_Q2_SRC, "url": MONEY_Q2},
        {"value": "755,000", "claim": "755,000 Fidelity 401(k) accounts 'held at least $1 million, a drop of about 2% from the previous "
         "quarter'; 'The typical 401(k) millionaire is 58 years old and has an average savings rate of about 17%', 'or 26% counting "
         "employer matching'", "source": FID_Q3_SRC, "url": MONEY_Q3},
        # description only (not in the video)
        {"value": "3", "claim": "'About 3% of Fidelity's 25.8 million 401(k) accounts have balances of at least $1 million.' "
         "(behind 'about 3% hold $1 million' in the description)",
         "source": FID_CBS_SRC, "url": CBS_Q2},
        {"value": "10,000", "claim": "Survey of 'over 10,000 U.S. millionaires': 'The overwhelming majority (79%) of millionaires in the "
         "U.S. did not receive any inheritance at all'; 'one in five millionaires (21%) received some inheritance'; 'only 3% received "
         "an inheritance of $1 million or more'; they 'worked, saved and invested for an average of 28 years'. The study page "
         "gives no millionaire definition, weighting or margin of error", "source": RAMSEY_SRC, "url": RAMSEY},
        {"value": "80", "claim": "'Franco Modigliani estimate[d] the share of inherited wealth in the United States at 20-30%', while "
         "'Laurence J. Kotlikoff and Lawrence H. Summers argued that it was 80%'; such estimates are 'by nature, fragile'",
         "source": BDF_SRC, "url": BDF},
    ]
    spec["checks"] = [
        {"expr": "round(440000 / 365)", "expect": 1205, "why": "440,000 new millionaires in a 365-day year: about 1,205 a day (UBS: 'over 1,200')"},
        {"expr": "int(440000 / 365 > 1200)", "expect": 1, "why": "'over twelve hundred a day' holds for UBS's 'over 440,000'"},
        {"expr": "79 + 12 + 5 + 2 + 2", "expect": 100, "why": "the Harris Poll answers add up (self-made, inherited, windfall, other, not sure)"},
        {"expr": "2 + 2", "expect": 4, "why": "other (2%) plus not sure (2%)"},
        {"expr": "round(48.55)", "expect": 49, "why": "share of millionaire households that ever received an inheritance or large gift, rounded"},
        {"expr": "round(51.45)", "expect": 51, "why": "share that never did, rounded"},
        {"expr": "round(48.55 + 51.45, 2)", "expect": 100.0, "why": "the two halves add up"},
        {"expr": "round(48.55 / 10)", "expect": 5, "why": "five of the ten figures in the scene received one"},
        {"expr": "round(51.45 / 10)", "expect": 5, "why": "and five did not"},
        {"expr": "round((23.6 + 26.4 + 21.4 + 16.5 + 8.9 + 17.8 + 16.1) / 7, 1)", "expect": 18.7,
         "why": "average of the seven surveys (matches the paper's printed unweighted average)"},
        {"expr": "int(18.7 < 100 / 5)", "expect": 1, "why": "18.7% is under a fifth (20%)"},
        {"expr": "100 / 5", "expect": 20, "why": "a fifth, in percent"},
        {"expr": "round(100 - 18.7, 1)", "expect": 81.3, "why": "the rest of millionaires' net worth"},
        {"expr": "round(25.8 - 17.3, 1)", "expect": 8.5, "why": "employer money: total savings rate minus the saver's own rate"},
        {"expr": "round(17.3 + 8.5, 1)", "expect": 25.8, "why": "own pay plus employer adds back to the total"},
        {"expr": "round(25.8)", "expect": 26, "why": "about twenty-six percent of pay"},
        {"expr": "round(17.3)", "expect": 17, "why": "about 17% from their own pay (matches Fidelity's Q3 wording)"},
        {"expr": "round(100 * (769000 - 755000) / 769000)", "expect": 2, "why": "drop from June 30 to September 30, % (matches 'about 2%')"},
        {"expr": "round(100 * 769000 / 25800000)", "expect": 3,
         "why": "share of Fidelity's 25.8 million 401(k) accounts with $1 million or more, % (CBS News: 'about 3%')"},
    ]
    spec["allowed_numbers"] = [
        {"n": 1, "why": "$1 million, the millionaire threshold"},
        {"n": 401, "why": "401(k), the name of the workplace retirement plan"},
        {"n": 365, "why": "days in a year"},
        {"n": 30, "why": "calendar dates: June 30 and September 30, the ends of Fidelity's second and third quarters"},
        {"n": 11, "why": "month number inside the Northwestern Mutual link (2025-11-04)"},
        {"n": 110030, "why": "file number inside the Bureau of Labor Statistics link (ec110030.pdf)"},
        {"n": 20180601, "why": "date inside the Federal Reserve link (20180601 = June 1, 2018)"},
    ]

    # Vertical 9:16 cover for the Short: a plain question (Michael's preference) over a 3D still of the two answers.
    spec["thumbnail"] = {
        "image": "build/thumb_plate.png",
        "kicker": "1,200 NEW MILLIONAIRES A DAY",
        "lines": [["SELF-MADE", "green"], ["OR", "white", 120], ["INHERITED?", "gold"]],
        "text_bottom": 1040,
    }

    hashtags = ["#Millionaire", "#SelfMade", "#Inheritance", "#PersonalFinance", "#MoneyMath", "#Shorts"]
    description = (
        "How are most American millionaires made: self-made or inherited? What the data shows, what it does not show, and where "
        "researchers disagree.\n\n"
        "• The U.S. gained over 440,000 millionaires in 2025, over 1,200 a day (UBS Global Wealth Report 2026; adults with a net "
        "worth of $1 million or more, homes included)\n"
        "• What millionaires say: 79% call their wealth self-made, 12% inherited and 5% a windfall (The Harris Poll for "
        "Northwestern Mutual, January 2025; 969 adults with $1 million or more in investable assets)\n"
        "• What Federal Reserve survey data shows: 49% of households worth $1 million or more have received an inheritance, a trust "
        "or a large gift, and 51% never have (2025 Survey of Consumer Finances; MoneyScope analysis of the public data)\n"
        "• How much of their wealth that explains: 18.7% on average across the Fed's 1989 to 2007 surveys, so under a fifth "
        "(Wolff and Gittleman). By survey year it ranged from 8.9% to 26.4%\n"
        "• Where economists disagree: Federal Reserve researchers traced 26% of all U.S. household wealth to inheritances and gifts "
        "if those are assumed to grow 3% a year after inflation, and 51% at 5%. Older estimates run from 20-30% (Modigliani) to "
        "80% (Kotlikoff and Summers)\n"
        "• What does show up is time: Fidelity counted a record 769,000 401(k) accounts with $1 million or more on June 30, 2026 "
        "(755,000 on September 30). The average 401(k) millionaire was 58, had been saving for 25 years and was putting away 17.3% of "
        "pay, or 25.8% with employer money\n\n"
        "How the math works: 440,000 new millionaires ÷ 365 days is about 1,205 a day. \"About half\" is 48.55% yes and 51.45% never, "
        "shown as 49% and 51%. The employer share, 8.5% of pay, is 25.8% minus 17.3%.\n\n"
        "What each source does and does not show: the groups are not the same people. UBS counts adults by net worth, the Fed survey "
        "counts households by net worth, the Harris Poll counts adults with $1 million or more to invest outside retirement plans "
        "and homes, and Fidelity counts 401(k) accounts in the plans it runs (about 3% hold $1 million or more; its 25 years describes "
        "only them). The Harris Poll is self-reported. The Fed survey "
        "shows whether a household ever received an inheritance or a substantial gift, not how each fortune was built; Wolff and "
        "Gittleman note that such answers likely under-report transfers, and help such as paid tuition is not counted. The inherited "
        "share of wealth depends on the growth rate assumed for past gifts, which is why estimates differ so widely. A Ramsey "
        "Solutions survey (over 10,000 millionaires, 2017-2018) says 79% received no inheritance. That does not match the Fed's "
        "data, and Ramsey's study page gives no millionaire definition or margin of error, so it is not used here. The opening scene, the "
        "ten figures (49% and 51% shown as five each) and the stairs are illustrations; the charts are drawn to scale.\n\n"
        + " ".join(hashtags) + "\n\n"
        "Sources:\n"
        "UBS, Global Wealth Report 2026 (June 30, 2026): over 440,000 new U.S. millionaires in 2025, over 1,200 a day: " + UBS_PDF + "\n"
        "Northwestern Mutual, 2025 Planning & Progress Study, conducted by The Harris Poll (Nov. 4, 2025): 79% self-made, "
        "12% inherited, 5% windfall: " + NM + "\n"
        "Federal Reserve Board, 2025 Survey of Consumer Finances, public data (MoneyScope analysis, Dec. 6, 2026: 48.55% yes, "
        "51.45% never): " + SCF + "\n"
        "Wolff and Gittleman, \"Inheritances and the Distribution of Wealth\" (BLS Working Paper 445, 2011; Journal of Economic "
        "Inequality, 2014): 18.7% of net worth, households worth $1 million or more (1998 dollars), 1989-2007 average: " + WG + "\n"
        "Feiveson and Sabelhaus, \"How Does Intergenerational Wealth Transmission Affect Wealth Concentration?\" FEDS "
        "Notes, Federal Reserve Board, June 1, 2018: 26% at a 3% real return, 51% at 5%: " + FS + "\n"
        "Fidelity Investments, Q2 2026 data, via Money (Sept. 9, 2026): 769,000 accounts, age 58, 25 years, 17.3% and 25.8%: "
        + MONEY_Q2 + "\n"
        "Fidelity Investments, Q3 2026 data, via Money (Nov. 23, 2026): 755,000 accounts: " + MONEY_Q3 + "\n"
        "Banque de France blog (Garbinti, Dec. 21, 2018): Modigliani's 20-30% and Kotlikoff and Summers's 80%: " + BDF + "\n"
        "Ramsey Solutions, The National Study of Millionaires: " + RAMSEY + "\n\n"
        "Not financial advice."
    )
    tiktok = (
        "America added over 1,200 new millionaires a day last year. Self-made or inherited?\n\n"
        "In a Harris Poll for Northwestern Mutual (2025), 79% of American millionaires called their wealth self-made and 12% "
        "inherited. But in the Federal Reserve's 2025 Survey of Consumer Finances, 49% of millionaire households report an "
        "inheritance or a large gift and 51% report none. A study of earlier Fed surveys put those transfers at under a fifth of "
        "millionaires' wealth, and Fed researchers get 26% or 51% of all U.S. wealth depending on the growth rate assumed. What does "
        "show up is time: Fidelity's 401(k) millionaires average 58 years old and have been saving for 25 years; they put away "
        "about 26% of pay, employer money included (June 2026).\n\n"
        "What percent of YOUR pay do you invest?\n\n"
        "▶ More money math on YouTube: search \"MoneyScope\" \U0001F4B8\n\n"
        "#moneytok #personalfinance #moneyscope #millionaire #selfmade #investing\n\n"
        "Source: UBS Global Wealth Report 2026; Northwestern Mutual 2025 Planning & Progress Study (The Harris Poll); Federal Reserve "
        "2025 Survey of Consumer Finances (MoneyScope analysis of public data); Wolff & Gittleman (2014); Feiveson & Sabelhaus, "
        "FEDS Notes (2018); Fidelity Investments via Money (Sept. 9, 2026). Millionaire means different things by source: UBS and "
        "the Fed use a net worth of $1 million or more, the Harris Poll $1 million or more in investable assets, Fidelity a 401(k) "
        "balance of $1 million or more.\n\n"
        "Not financial advice."
    )
    spec["metadata"] = {
        "using_vidiq": ("Using vidIQ: no credits today (the balance was checked first and was zero; the plan resets later this "
                        "month), so no paid vidIQ lookups ran. Used instead: Metricool analytics for the MoneyScope brand "
                        "(read-only) and web trends. Metricool: the earlier December millionaire Short is the third most-viewed "
                        "video on both YouTube and TikTok over the last five weeks and has the channel's best TikTok like rate, "
                        "and myth or 'where do you rank' frames lead on YouTube. Web trends: UBS's 'over 1,200 new U.S. "
                        "millionaires a day' was widely covered this summer, and '79% of millionaires are self-made' pieces keep "
                        "circulating. So: the news number on the first frame, a two-option question in the title and on the cover "
                        "(self-made or inherited?), and a one-number comment prompt. The exact figures are in research.md."),
        "angle": ("Self-made or inherited? What millionaires say (79% self-made in a Harris Poll), what Federal Reserve survey data "
                  "shows (about half have received an inheritance or a large gift), how much of their wealth that explains (under a "
                  "fifth on average in an academic study, and economists disagree: 26% or 51% of all wealth depending on the growth "
                  "rate assumed), and the one thing that does show up: time (Fidelity's 401(k) millionaires average 58 years old "
                  "and have been saving for 25 years; they put away about 26% of pay, employer money included). Different from "
                  "the earlier December Short, which was about what "
                  "millionaire households own; this one is about where the wealth came from."),
        "youtube_title": "America Added 1,200+ Millionaires a Day: Self-Made or Inherited?",
        "youtube_tags": ["how millionaires are made", "self made millionaire", "inherited wealth", "millionaire statistics",
                         "how most millionaires got rich", "millionaires in america", "inheritance", "401k millionaire",
                         "Federal Reserve Survey of Consumer Finances", "personal finance", "money math", "MoneyScope"],
        "hashtags": hashtags,
        "description": description,
        "tiktok_caption": tiktok,
        "pinned_comment": ("What percent of your pay do you invest, counting any employer match? Fidelity's 401(k) millionaires "
                           "average about 26% with employer money (17.3% on their own). Drop your number below. Sources are in "
                           "the description. Not financial advice."),
    }
