"""Scenes, on-screen text, facts, checks and post copy for this episode (imported by make_spec.py).

Timing lives under "at" keys as references to narration words ("4:paycheck" = the word
"paycheck" in sentence 4, "5$" = end of sentence 5, +/- seconds), so nothing drifts if the
narration is re-recorded. Every number that reaches the screen or the post text is listed in
`facts` (sourced), `checks` (recomputed by verify.py) or `allowed_numbers` (with a reason).
"""

FED = "https://www.federalreserve.gov/econres/scfindex.htm"
FED_SRC = ("Federal Reserve Board, 2025 Survey of Consumer Finances, public data files released October 9, 2026 "
           "(summary extract SCFP2025, file updated November 18, 2026, and the full public data set); "
           "MoneyScope weighted analysis, code in research/")
FORBES = "https://www.forbes.com/sites/chasewithorn/2026/03/10/2026-worlds-billionaires-list-facts-and-figures/"
FORBES_SRC = "Forbes, World's Billionaires List: Facts And Figures, by Chase Peterson-Withorn, March 10, 2026"
UBS = "https://www.ubs.com/global/en/media/display-page-ndp/en-20261203-bar26.html"

TAG_FED = "Source: Federal Reserve, 2025 Survey of Consumer Finances · MoneyScope analysis of the public data"
TAG_FORBES = "Source: Forbes World's Billionaires List 2026 · net worths as of March 1, 2026"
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

    # 0-6.5 s  hook: the number is on screen from the first frame
    S.append({"id": "hook", "plate": "field", "at": {"start": "0"}, "drift": 0.04,
              "tag": TAG_FED + "\nMillionaire household = net worth of $1 million or more, home equity included",
              "overlays": [
                  {"t": "dim", "alpha": 0.5, "fx": "fade", "at": {"in": "1-0.15"}},
                  tx("[29 MILLION]", 322, 170, fx="settle", maxw=960),
                  tx("MILLIONAIRE HOUSEHOLDS\nIN AMERICA", 498, 60, fx="settle"),
                  chip("ABOUT 1 IN 5 HOUSEHOLDS", 668, 52, "0:about-0.06", fill="green", at={"in": "0:about-0.06", "out": "1-0.12"}),
                  tx("WHAT DO MOST OF THEM\nHAVE IN COMMON?", 712, 60, "1-0.05", fx="pop"),
                  chip("A BUSINESS?", 872, 58, "1+0.14", fill="white"),
                  chip("AN INHERITANCE?", 1000, 58, "1:most+0.1", fill="white"),
                  chip("SOMETHING ELSE?", 1128, 58, "1:of+0.1", fill="white"),
              ]})

    # 6.5-10.4 s  two in three own no business
    S.append({"id": "bizthree", "plate": "lots_three", "at": {"start": "2-0.10"},
              "tag": TAG_FED + "\nBusiness = any privately held business interest owned today. Public stocks are not counted.",
              "overlays": [
                  tx("DO THESE HOUSEHOLDS\nOWN A BUSINESS?", 318, 64, "2-0.05"),
                  tx("[2 IN 3] DON'T", 512, 116, "2:two-0.08", fx="pop"),
                  {"t": "cross", "anchor": "pad_b", "size": 120, "fx": "pop", "at": {"in": "2:don't-0.03"}},
                  {"t": "cross", "anchor": "pad_c", "size": 120, "fx": "pop", "at": {"in": "2:don't+0.1"}},
                  tx("NO BUSINESS", None, 33, "2:own", anchor="front_b", dy=50),
                  tx("NO BUSINESS", None, 33, "2:own+0.1", anchor="front_c", dy=50),
                  tx("OWNS ONE", None, 33, "2:business+0.2", color="green", anchor="front_a", dy=50),
              ]})

    # 10.4-14.0 s  a business is the biggest asset for one in ten
    S.append({"id": "bizten", "plate": "lots_ten", "at": {"start": "2:and-0.06"},
              "tag": TAG_FED + "\nBiggest asset among seven groups: home, retirement, business, investments, other real estate, cash, other",
              "overlays": [
                  tx("BUSINESS IS THEIR\nBIGGEST ASSET FOR", 318, 62, "2:and"),
                  tx("ONLY [1 IN 10]", 512, 116, "2:only-0.05", fx="pop"),
              ]})

    # 14.0-19.1 s  about half received an inheritance or a large gift, about half say they never did
    S.append({"id": "inherit", "plate": "gifts", "at": {"start": "3-0.08"},
              "tag": TAG_FED + "\nInheritances, trusts and other large gifts ever received, as reported by the household",
              "overlays": [
                  tx("[ABOUT HALF]", 306, 122, "3:about-0.08", fx="pop"),
                  tx("RECEIVED AN INHERITANCE\nOR A LARGE GIFT", 466, 58, "3:received-0.05"),
                  tx("RECEIVED ONE", None, 34, "3:inheritance", color="gold", anchor="back_mid", dy=-34),
                  tx("ABOUT HALF SAY THEY NEVER DID", None, 38, "3:about#2-0.05", anchor="front_mid", dy=54),
              ]})

    # 19.1-23.5 s  what most of them share: a home and a retirement account
    S.append({"id": "duo", "plate": "duo", "at": {"start": "4-0.08"},
              "tag": TAG_FED + "\nA snapshot of what millionaire households own today, not a history of how they got there",
              "overlays": [
                  tx("WHAT MOST OF THEM SHARE", 300, 62, "4"),
                  tx("[IS ORDINARY]", 408, 104, "4:is-0.08", fx="pop"),
                  tx("A HOME", None, 40, "4:home", anchor="under_a", dy=58),
                  tx("A RETIREMENT\nACCOUNT", None, 40, "4:retirement", anchor="under_b", dy=80),
                  chip("84% HAVE BOTH", None, 50, "4:retirement+0.5", fill="green", anchor="mid_over", dy=-36),
              ]})

    # 23.5-28.0 s  96% own their home, 87% have retirement accounts
    S.append({"id": "rings", "plate": "rings", "at": {"start": "5-0.12"}, "tag": TAG_FED,
              "rows": [{"label": "OWN THEIR HOME", "value": 96.05}, {"label": "HAVE RETIREMENT ACCOUNTS", "value": 87.14}],
              "overlays": [
                  tx("AMONG MILLIONAIRE\nHOUSEHOLDS", 312, 62, "5-0.08"),
                  count(96, None, 124, "5+0.02", "gold", "%", 1.0, anchor="top_a", dy=-118, ease="io"),
                  tx("OWN THEIR\nHOME", None, 40, "5:own", anchor="bottom_a", dy=86),
                  count(87, None, 124, "5:eighty-seven+0.02", "green", "%", 1.0, anchor="top_b", dy=-118, ease="io"),
                  tx("HAVE RETIREMENT\nACCOUNTS", None, 40, "5:have", anchor="bottom_b", dy=86),
              ]})

    # 28.0-32.2 s  biggest asset chart
    rows = [("RETIREMENT ACCOUNTS", 29.17, "green", True), ("HOME", 28.73, "green", True), ("STOCKS, FUNDS, BONDS", 18.14, "steel", False),
            ("A BUSINESS", 10.18, "gold", False), ("OTHER REAL ESTATE", 9.58, "steel", False), ("CASH AND OTHER", 4.21, "steel", False)]
    ov = [tx("THEIR BIGGEST ASSET", 292, 70, "5:and-0.1"),
          tx("SHARE OF MILLIONAIRE HOUSEHOLDS", 362, 30, "5:and-0.05", color="dim", font="bold", stroke=0),
          tx("[NEARLY 6 IN 10]", 456, 92, "5:nearly-0.06", fx="pop")]
    for i, (lab, v, col, _) in enumerate(rows):
        ov.append(tx(lab, None, 31, f"5:and{-0.05 + 0.07 * i:+.2f}", anchor="start_" + LET[i], dy=-27, align="left", fx="fade"))
        ov.append(count(round(v), None, 46, f"5:and{0.2 + 0.07 * i:+.2f}", "white" if col == "steel" else col, "%", 0.5,
                        anchor="end_" + LET[i], dx=22, dy=6, align="left"))
    S.append({"id": "assets", "plate": "hbars", "at": {"start": "5:and-0.12"}, "tag": TAG_FED, "overlays": ov,
              "rows": [{"label": lab, "value": v, "color": col, "flash": fl} for lab, v, col, fl in rows]})

    # 32.2-36.8 s  one in three has $1M+ in retirement accounts alone
    S.append({"id": "eggs", "plate": "eggs", "at": {"start": "6-0.06"}, "tag": TAG_FED,
              "overlays": [
                  tx("[NEARLY 1 IN 3]", 312, 112, "6-0.02", fx="pop"),
                  tx("HAS [$1 MILLION+]", 442, 74, "6:has-0.06"),
                  tx("IN RETIREMENT ACCOUNTS ALONE", 530, 46, "6:in#2-0.06"),
                  chip("$1M+", None, 48, "6:million", anchor="over_big", dy=-30),
              ]})

    # 36.8-42.7 s  the catch is age
    rows = [("UNDER\n35", 1.68, "steel"), ("35-44", 13.07, "steel"), ("45-54", 23.62, "steel"), ("55-64", 32.31, "gold"),
            ("65-74", 30.91, "green"), ("75+", 33.74, "green")]
    ov = [tx("[THE CATCH: AGE]", 300, 96, "7-0.02", fx="pop"),
          tx("SHARE OF EACH AGE GROUP\nWORTH $1 MILLION+", 430, 40, "7:the#2-0.1"),
          tx("TYPICAL AGE", 596, 40, "7:typical", x=262),
          tx("[63]", 700, 150, "7:sixty-three-0.06", fx="pop", x=262)]
    for i, (lab, v, col) in enumerate(rows):
        ov.append(tx(lab, None, 27, "7+0.1", anchor="base_" + LET[i], dy=46 if "\n" in lab else 34, fx="fade"))
        ov.append(tx(f"{round(v)}%", None, 40, f"7{0.55 + 0.13 * i:+.2f}", "white" if col == "steel" else col, "pop", anchor="top_" + LET[i], dy=-34))
    S.append({"id": "age", "plate": "agebars", "at": {"start": "7-0.06"}, "overlays": ov,
              "tag": TAG_FED + "\nAge of the household's reference person; median age of millionaire households shown",
              "rows": [{"label": lab.replace("\n", " "), "value": v, "color": col} for lab, v, col in rows]})

    # 42.7-50.5 s  climb higher and the picture flips
    rows = [("UNDER\n$1M", 10.45, "steel"), ("$1-5M", 28.07, "steel"), ("$5-10M", 42.97, "steel"), ("$10-25M", 59.16, "gold"),
            ("$25M+", 88.18, "green")]
    ov = [tx("WHO OWNS A BUSINESS STAKE?", 296, 62, "8-0.02"),
          tx("BY HOUSEHOLD NET WORTH", 366, 34, "8+0.1", color="dim", font="bold", stroke=0),
          tx("ABOVE $25 MILLION", 520, 40, "8:above", x=330),
          count(88, 632, 150, "8:almost-0.06", "green", "%", 0.9, x=330),
          tx("OWN A STAKE IN A\nPRIVATE BUSINESS", 758, 36, "8:own-0.05", x=330)]
    for i, (lab, v, col) in enumerate(rows):
        ov.append(tx(lab, None, 27, "8+0.1", anchor="base_" + LET[i], dy=46 if "\n" in lab else 34, fx="fade"))
        if i < 4:
            ov.append(tx(f"{round(v)}%", None, 40, f"8{0.45 + 0.3 * i:+.2f}", "white" if col == "steel" else col, "pop", anchor="top_" + LET[i], dy=-34))
    S.append({"id": "stairs", "plate": "stairs", "at": {"start": "8-0.06"}, "overlays": ov,
              "tag": TAG_FED + "\nStake = any privately held business interest. The $25M+ group is a small sample.",
              "rows": [{"label": lab.replace("\n", " "), "value": v, "color": col} for lab, v, col in rows]})

    # 50.5-55.2 s  billionaires
    S.append({"id": "towers", "plate": "towers", "at": {"start": "9-0.14"}, "tag": TAG_FORBES,
              "overlays": [
                  tx("AT THE VERY TOP", 292, 62, "9-0.05"),
                  count(3428, 424, 168, "9:about-0.4", "gold", "", 1.25),
                  tx("BILLIONAIRES WORLDWIDE", 556, 58, "9:billionaires-0.3"),
              ]})

    # 55.2-60.0 s  self-made vs heirs
    S.append({"id": "donut", "plate": "donut", "at": {"start": "10-0.06"}, "tag": TAG_FORBES,
              "rows": [{"label": "SELF-MADE", "value": 67}, {"label": "HEIRS", "value": 33}],
              "overlays": [
                  tx("THE WORLD'S BILLIONAIRES", 292, 56, "10-0.05"),
                  tx("[2 IN 3] SELF-MADE", 404, 94, "10+0.02", hi="green", fx="pop"),
                  tx("ENTREPRENEURS AND INVESTORS", 494, 38, "10:entrepreneurs-0.05"),
                  count(67, None, 62, "10+0.02", "navy", "%", 1.0, anchor="self_mid", stroke=0, shadow=False, ease="io", fx="fade"),
                  tx("HEIRS", None, 44, "10:heirs-0.25", "navy", "pop", anchor="heir_mid", stroke=0, shadow=False),
              ]})

    # 60.0-67.9 s  the pattern
    S.append({"id": "pattern", "plate": "pattern", "at": {"start": "11-0.06"},
              "tag": "Sources: Federal Reserve, 2025 Survey of Consumer Finances (MoneyScope analysis) · Forbes 2026",
              "overlays": [
                  tx("THE PATTERN:", 288, 62, "11"),
                  tx("[OWNERSHIP]", 392, 112, "11:ownership-0.06", fx="pop"),
                  tx("MOST\nMILLIONAIRE\nHOUSEHOLDS", None, 40, "11:most-0.05", anchor="left_over", dy=-158),
                  tx("HOLD ORDINARY ASSETS", None, 30, "11:hold", color="dim", font="bold", stroke=3, anchor="left_over", dy=-50),
                  tx("BIGGEST\nFORTUNES", None, 42, "11:biggest-0.05", anchor="right_over", dy=-116),
                  tx("TIED TO OWNING\nBUSINESSES", None, 30, "11:tied", color="dim", font="bold", stroke=3, anchor="right_over", dy=-30),
              ]})

    # 67.9 s to the end  comment question and follow
    S.append({"id": "end", "plate_from": "pattern", "at": {"start": "12-0.14"}, "drift": 0.03,
              "tag": "Sources: Federal Reserve, 2025 Survey of Consumer Finances · Forbes World's Billionaires List 2026",
              "overlays": [
                  {"t": "dim", "alpha": 0.72, "fx": "fade"},
                  tx("WHICH ONE ARE YOU", 610, 78, "12-0.05", fx="pop"),
                  tx("[BUILDING?]", 742, 140, "12:building-0.08", fx="pop"),
                  chip("FOLLOW MONEYSCOPE", 950, 58, "13-0.05"),
                  tx("FOR MORE MONEY MATH", 1040, 34, "13:for-0.05"),
                  tx("Not financial advice.", 1262, 34, None, "dim", "fade", font="bold", stroke=0),
              ]})

    # ------------------------------------------------------------------ facts (all opened and computed Dec 6, 2026)
    def fed(value, claim):
        return {"value": value, "claim": claim, "source": FED_SRC, "url": FED}

    spec["facts"] = [
        fed("29,064,321", "Households with net worth of $1,000,000 or more, home equity included: 29,064,321 of 134,963,691 households (21.53%)"),
        fed("21,097,115", "Households with net worth of $1,000,000 or more NOT counting home equity: 21,097,115 (15.63%)"),
        fed("66.44", "Share of millionaire households with no privately held business interest: 66.44% (33.56% have one)"),
        fed("10.18", "A business is the largest of seven asset groups for 10.18% of millionaire households"),
        fed("51.45", "Question X5801, self-reported: have you (or your spouse/partner) ever received an inheritance, or been given "
            "substantial assets in a trust or in some other form? Millionaire households: 48.55% yes, 51.45% no"),
        fed("20.02", "Same question X5801, households with net worth under $1,000,000: 20.02% yes"),
        fed("96.05", "Millionaire households that own their primary home: 96.05%"),
        fed("87.14", "Millionaire households with retirement accounts (IRAs and 401(k)-type plans): 87.14%"),
        fed("83.89", "Millionaire households that both own their primary home and have retirement accounts: 83.89%"),
        fed("29.17", "Largest asset group of millionaire households: retirement accounts 29.17%, home 28.73%, stocks/funds/bonds outside "
            "retirement accounts 18.14%, business 10.18%, other real estate 9.58%, cash 3.16%, other 1.05%"),
        fed("32.36", "Millionaire households whose retirement accounts alone are $1,000,000 or more: 9,404,621 = 32.36%"),
        fed("63", "Median age of the reference person of millionaire households: 63"),
        fed("1.68", "Share of each age group (reference person) that is a millionaire household: under 35 1.68%, 35-44 13.07%, "
            "45-54 23.62%, 55-64 32.31%, 65-74 30.91%, 75 and older 33.74%"),
        fed("88.18", "Share with a privately held business interest by net worth: under $1 million 10.45%, $1-5 million 28.07%, "
            "$5-10 million 42.97%, $10-25 million 59.16%, $25 million or more 88.18% (419 sample families in the top group)"),
        fed("46.84", "Share of households WITH a privately held business interest that are millionaire households: 46.84%; "
            "share of households without one: 16.92%"),
        {"value": "3,428", "claim": "A record 3,428 billionaires on the 2026 list, net worths as of March 1, 2026",
         "source": FORBES_SRC, "url": FORBES},
        {"value": "67", "claim": "67% of the world's billionaires are self-made", "source": FORBES_SRC, "url": FORBES},
        {"value": "3,302", "claim": "UBS counts 3,302 billionaires worldwide in its own 2026 report (different method and dates)",
         "source": "UBS, Billionaire Ambitions Report 2026, media release December 3, 2026", "url": UBS},
    ]
    spec["checks"] = [
        {"expr": "round(29064321 / 1e6)", "expect": 29, "why": "millionaire households, in millions"},
        {"expr": "round(100 * 29064321 / 134963691, 1)", "expect": 21.5, "why": "share of all households, %"},
        {"expr": "round(134963691 / 29064321)", "expect": 5, "why": "about 1 in 5 (1 in 4.6)"},
        {"expr": "round(21097115 / 1e6)", "expect": 21, "why": "millionaire households without home equity, in millions"},
        {"expr": "round(100 * 21097115 / 134963691, 1)", "expect": 15.6, "why": "same, share of all households"},
        {"expr": "round(66.44 / 100 * 3)", "expect": 2, "why": "2 in 3 own no business"},
        {"expr": "round(66.44)", "expect": 66, "why": "no business, %"},
        {"expr": "round(10.18 / 10)", "expect": 1, "why": "1 in 10: business is the biggest asset"},
        {"expr": "round(10.18)", "expect": 10, "why": "business is the biggest asset, %"},
        {"expr": "round(51.45)", "expect": 51, "why": "say they never received an inheritance or large gift, % (about half)"},
        {"expr": "round(100 - 51.45, 2)", "expect": 48.55, "why": "say they did receive one, %"},
        {"expr": "round(48.55)", "expect": 49, "why": "same, rounded (about half)"},
        {"expr": "round(20.02)", "expect": 20, "why": "households under $1 million that received one, %"},
        {"expr": "round(83.89)", "expect": 84, "why": "own their home AND have retirement accounts, %"},
        {"expr": "round(46.84)", "expect": 47, "why": "households with a business stake that are millionaire households, %"},
        {"expr": "round(16.92)", "expect": 17, "why": "households without a business stake that are millionaire households, %"},
        {"expr": "round(96.05)", "expect": 96, "why": "own their home, %"},
        {"expr": "round(87.14)", "expect": 87, "why": "have retirement accounts, %"},
        {"expr": "round(29.17 + 28.73, 2)", "expect": 57.9, "why": "retirement accounts or home is the biggest asset, %"},
        {"expr": "round((29.17 + 28.73) / 10)", "expect": 6, "why": "nearly 6 in 10"},
        {"expr": "round(29.17 + 28.73)", "expect": 58, "why": "same, rounded %"},
        {"expr": "round(29.17)", "expect": 29, "why": "bar label"},
        {"expr": "round(28.73)", "expect": 29, "why": "bar label"},
        {"expr": "round(18.14)", "expect": 18, "why": "bar label"},
        {"expr": "round(9.58)", "expect": 10, "why": "bar label"},
        {"expr": "round(3.16 + 1.05, 2)", "expect": 4.21, "why": "cash and other, plotted value"},
        {"expr": "round(3.16 + 1.05)", "expect": 4, "why": "bar label"},
        {"expr": "round(32.36)", "expect": 32, "why": "retirement accounts alone at $1 million or more, %"},
        {"expr": "round(32.36 / 100 * 3)", "expect": 1, "why": "nearly 1 in 3"},
        {"expr": "round(1.68)", "expect": 2, "why": "age bar label"},
        {"expr": "round(13.07)", "expect": 13, "why": "age bar label"},
        {"expr": "round(23.62)", "expect": 24, "why": "age bar label"},
        {"expr": "round(32.31)", "expect": 32, "why": "age bar label"},
        {"expr": "round(30.91)", "expect": 31, "why": "age bar label"},
        {"expr": "round(33.74)", "expect": 34, "why": "age bar label"},
        {"expr": "round(10.45)", "expect": 10, "why": "net worth bar label"},
        {"expr": "round(28.07)", "expect": 28, "why": "net worth bar label"},
        {"expr": "round(42.97)", "expect": 43, "why": "net worth bar label"},
        {"expr": "round(59.16)", "expect": 59, "why": "net worth bar label"},
        {"expr": "round(88.18)", "expect": 88, "why": "net worth bar label"},
        {"expr": "round(88.18 / 10)", "expect": 9, "why": "almost 9 in 10"},
        {"expr": "round(3428, -2)", "expect": 3400, "why": "about thirty-four hundred billionaires"},
        {"expr": "100 - 67", "expect": 33, "why": "not self-made (heirs), plotted remainder"},
    ]
    spec["allowed_numbers"] = [
        {"n": 3, "why": "denominator in '2 in 3' and '1 in 3'; also December 3 (UBS release date)"},
        {"n": 25, "why": "net worth band: $25 million or more"},
        {"n": 5, "why": "net worth bands $1-5M and $5-10M"},
        {"n": 35, "why": "age band"}, {"n": 44, "why": "age band"}, {"n": 45, "why": "age band"}, {"n": 54, "why": "age band"},
        {"n": 55, "why": "age band"}, {"n": 64, "why": "age band"}, {"n": 65, "why": "age band"}, {"n": 74, "why": "age band"},
        {"n": 75, "why": "age band"},
        {"n": 401, "why": "401(k) plan name"},
        {"n": 2022, "why": "title of the Fed report: Changes in U.S. Family Finances from 2022 to 2025"},
        {"n": 26, "why": "file name in a source link (scf26.pdf, bar26.html)"},
        {"n": 20261203, "why": "date code inside the UBS source link"},
    ]

    # Vertical 9:16 cover for the Short. Headline chosen by Michael (Dec 6, 2026): "How do millionaires make their money?"
    # The picture is the still that render3d.py --thumb draws from plates.THUMB (home, nest egg, business tower).
    spec["thumbnail"] = {
        "image": "build/thumb_plate.png",
        "kicker": "FEDERAL RESERVE DATA",
        "lines": [["HOW DO", "white", 132], ["MILLIONAIRES", "gold"], ["MAKE THEIR", "white", 128], ["MONEY?", "green", 232]],
        "text_bottom": 938,
    }

    hashtags = ["#Millionaire", "#PersonalFinance", "#Investing", "#Retirement", "#MoneyMath", "#Shorts"]
    description = (
        "What do America's millionaire households have in common? I ran the numbers on the Federal Reserve's newest Survey of "
        "Consumer Finances (2025 data, released October 2026). Here is what they own:\n\n"
        "• 29 million households, about 1 in 5 (21.5%), have a net worth of $1 million or more, home equity included\n"
        "• 2 in 3 (66%) own no stake in a private business, and a business is the biggest asset for only 1 in 10 (10%)\n"
        "• About half (49%) say they received an inheritance, a trust or another large gift at some point, and about half (51%) "
        "say they never did. Among households under $1 million, 20% say they did\n"
        "• What most of them share is ordinary: 96% own their home, 87% have retirement accounts (401(k)-type plans and IRAs) "
        "and 84% have both. For nearly 6 in 10 (58%), one of those two is their biggest asset\n"
        "• Nearly 1 in 3 (32%) has $1 million or more in retirement accounts alone\n"
        "• The catch is age: the typical (median) millionaire household is headed by someone 63 years old. Only 2% of households "
        "headed by someone under 35 are millionaire households, compared with about a third of those 55 and older\n"
        "• Higher up, the picture flips. The share with a stake in a private business rises with net worth: 10% under $1 million, "
        "28% at $1-5 million, 43% at $5-10 million, 59% at $10-25 million and 88% above $25 million\n"
        "• Billionaires: Forbes counted a record 3,428 worldwide (net worths as of March 1, 2026) and classes 67% as self-made; "
        "the rest inherited some or all of their fortune. UBS's separate December 2026 report counts 3,302 using its own method and dates\n\n"
        "How to read this: the survey is a snapshot of what households own today. It is not a history of how each one built its "
        "wealth, and it cannot prove cause and effect. A household that sold its business years ago counts here as owning none. "
        "Owning a business stake still goes with wealth: 47% of households that have one are millionaire households, against 17% of "
        "those that don't. \"Millionaire household\" means net worth (assets minus debts) of $1 million or more in 2025 dollars, "
        "home equity included; without home equity it is about 21 million households (15.6%). \"Business\" means any privately held "
        "business interest, active or passive; publicly traded stocks count as investments. \"Biggest asset\" compares seven groups, "
        "with the home counted at its full market value: home, retirement accounts, business, stocks/funds/bonds outside retirement "
        "accounts, other real estate, cash, and everything else. The inheritance question asks whether the household ever received an "
        "inheritance or was given substantial assets in a trust or some other form; the answers are self-reported. Age is the age of "
        "the household's reference person. The group above $25 million is small in the survey (419 sample families), so its 88% is "
        "less precise. The shares are MoneyScope's weighted estimates from the Fed's public data file, which is slightly altered for "
        "privacy, so they can differ a little from Fed-published tables. The billionaire figures are worldwide estimates by Forbes. "
        "Nothing here is a promise: owning a home and a retirement account does not guarantee wealth, and investments can lose value.\n\n"
        + " ".join(hashtags) + "\n\n"
        "Sources:\n"
        "Federal Reserve Board, 2025 Survey of Consumer Finances, public data files released October 9, 2026, summary extract file "
        "updated November 18, 2026 (MoneyScope analysis): https://www.federalreserve.gov/econres/scfindex.htm\n"
        "Federal Reserve Board, \"Changes in U.S. Family Finances from 2022 to 2025: Evidence from the Survey of Consumer Finances,\" "
        "October 2026: https://www.federalreserve.gov/publications/files/scf26.pdf\n"
        "Forbes, \"World's Billionaires List: Facts And Figures,\" March 10, 2026: " + FORBES + "\n"
        "UBS, Billionaire Ambitions Report 2026, December 3, 2026: " + UBS + "\n\n"
        "Not financial advice."
    )
    tiktok = (
        "29 million US households are millionaire households, about 1 in 5. What do most of them have in common?\n\n"
        "Federal Reserve data: 2 in 3 don't own a business. About half say they received an inheritance or a large gift, and about "
        "half say they never did. "
        "What most share is ordinary: 96% own their home and 87% have retirement accounts. The typical one is headed by someone 63. "
        "Above $25 million, almost 9 in 10 own a stake in a private business.\n\n"
        "Which one are YOU building?\n\n"
        "▶ More money math on YouTube: search \"MoneyScope\" \U0001F4B8\n\n"
        "#moneytok #personalfinance #moneyscope #millionaire #investing #retirement\n\n"
        "Source: Federal Reserve, Survey of Consumer Finances 2025 (public data, MoneyScope analysis); Forbes World's Billionaires "
        "List 2026. A snapshot of what households own today, not a history of how they got there and not a promise of results.\n\n"
        "Not financial advice."
    )
    spec["metadata"] = {
        "using_vidiq": ("Using vidIQ: the account has no credits left until the plan resets later this month, so no paid lookups ran. "
                        "Used Metricool analytics instead: the channel's breakout Short is the myth-busting 'Average American Income Is "
                        "a Lie', far ahead of every other video in the last month. Web trend searches: what millionaires have in common "
                        "is an evergreen search and UBS published its yearly billionaire report this week. So: a myth-busting frame built "
                        "on fresh Fed data, the headline number on the first frame, and a comment question at the end."),
        "youtube_title": "What 29 Million Millionaire Households Have in Common (Not a Business)",
        "youtube_tags": ["what millionaires own", "millionaire households", "millionaire statistics", "millionaire net worth",
                         "survey of consumer finances", "federal reserve", "retirement accounts", "home equity", "billionaires",
                         "self made billionaires", "personal finance", "money math", "shorts"],
        "hashtags": hashtags,
        "description": description,
        "tiktok_caption": tiktok,
        "pinned_comment": "Which one are you building: a home and a retirement account, a business stake, or both?",
    }
