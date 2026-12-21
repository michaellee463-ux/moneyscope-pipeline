"""Scenes, on-screen text, facts, checks and post copy for this episode (imported by make_spec.py).

Timing lives under "at" keys as references to narration words ("4:lost" = the word "lost" in
sentence 4, "5$" = end of sentence 5, +/- seconds), so nothing drifts if the narration is
re-recorded. Every number that reaches the screen or the post text is listed in `facts`
(sourced), `checks` (recomputed by verify.py) or `allowed_numbers` (with a reason).

The year-by-year data is read from research/damodaran_histretSP.csv and research/cpi_december.csv
(typed in from the two source pages; research/analysis.py proves the typing and does the math).
"""
import csv
from pathlib import Path

HERE = Path(__file__).resolve().parent

NYU = "https://pages.stern.nyu.edu/~adamodar/New_Home_Page/datafile/histretSP.html"
NYU_SRC = ("Aswath Damodaran, NYU Stern School of Business, Historical Returns on Stocks, Bonds and Bills (annual data page, "
           "dated January 2026, updated January 5, 2026; opened December 21, 2026)")
FRED = "https://fred.stlouisfed.org/data/cpiaucns"
FRED_SRC = ("U.S. Bureau of Labor Statistics, Consumer Price Index for All Urban Consumers: All Items in U.S. City Average, not "
            "seasonally adjusted (series CPIAUCNS), retrieved from FRED, Federal Reserve Bank of St. Louis (opened December 21, 2026)")
CFA = "https://rpc.cfainstitute.org/research/foundation/2026/exponential-wealth-centuries-stocks-bond-returns"
CFA_S1 = ("https://rpc.cfainstitute.org/sites/default/files/docs/research-reports/"
          "rf_ibbotson_2026_exponentialwealth_section-1_online.pdf")
CFA_S3 = ("https://rpc.cfainstitute.org/sites/default/files/docs/research-reports/"
          "rf_ibbotson_2026_exponentialwealth_section-3_online.pdf")
IBB_SRC = ("Ibbotson, Siegel and Idzorek, Highlights of the Past 100 Years, chapter 2 of Exponential Wealth: Centuries of Stock "
           "and Bond Returns (Roger G. Ibbotson, primary editor), CFA Institute Research Foundation, published September 21, 2026")
MCQ_SRC = ("Edward McQuarrie, US Stocks and Bonds Before 1926, chapter 10 of Exponential Wealth: Centuries of Stock and Bond "
           "Returns, CFA Institute Research Foundation, published September 21, 2026")
DMS_SRC = ("Dimson, Marsh and Staunton, chapter 11 of Exponential Wealth: Centuries of Stock and Bond Returns, CFA Institute "
           "Research Foundation, published September 21, 2026")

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


def sub(text, y, t, size=29, **kw):
    """Small grey line under a headline: what is being measured."""
    return tx(text, y, size, t, color="dim", font="bold", stroke=0, **kw)


def span(o, t_in, t_out):
    """Give an overlay an in and an out time."""
    o["at"] = {"in": t_in, "out": t_out}
    return o


def load_data():
    rows = list(csv.DictReader((HERE / "research" / "damodaran_histretSP.csv").open()))
    cpi = {int(r["year"]): r["cpi_u_december"] for r in csv.DictReader((HERE / "research" / "cpi_december.csv").open())}
    return rows, cpi


def build(spec):
    S = spec["scenes"]
    data, cpi = load_data()
    years = [int(r["year"]) for r in data]
    s_ret = [float(r["sp500_return_pct"]) for r in data]
    b_ret = [float(r["tbond_return_pct"]) for r in data]
    s_val = {int(r["year"]): float(r["sp500_value"]) for r in data}
    b_val = {int(r["year"]): float(r["tbond_value"]) for r in data}

    TAG_NYU = "S&P 500 with dividends vs 10-year Treasury bonds · before fees and taxes"
    two = [{"label": "STOCKS", "value": s_val[2025], "color": "green"}, {"label": "BONDS", "value": b_val[2025], "color": "gold"}]

    # hook: both totals are on screen, to scale, from the first frame
    S.append({"id": "hook", "plate": "towers", "mode": "wide", "at": {"start": "0", "glow": "0:point-0.3"}, "drift": 0.045,
              "rows": two,
              "tag": "Source: NYU Stern (A. Damodaran), historical returns data, Jan. 2026 · to scale\n" + TAG_NYU,
              "overlays": [
                  tx("$100 INVESTED IN 1928", 286, 56, fx="settle"),
                  tx("[$1.16 MILLION]", 402, 132, fx="settle", hi="green", maxw=900),
                  tx("IN U.S. STOCKS BY THE END OF 2025", 508, 38, fx="settle", maxw=900),
                  tx("[$7,753]", None, 84, fx="settle", hi="gold", anchor="top_b", dy=-98),
                  tx("STOCKS", None, 36, None, "green", "settle", anchor="base_a", dy=22),
                  tx("BONDS", None, 36, None, "gold", "settle", anchor="base_b", dy=34),
              ]})

    # the bond total, close up: the same picture from beside the gold tile
    S.append({"id": "bonds", "plate": "towers", "mode": "close", "at": {"start": "1-0.08", "bump": "1:under-0.12"}, "drift": 0.04,
              "rows": two,
              "tag": "Source: NYU Stern (A. Damodaran), historical returns data, Jan. 2026 · to scale\n" + TAG_NYU,
              "overlays": [
                  tx("IN TREASURY BONDS", 300, 58, "1-0.04", x=640, maxw=760),
                  tx("[$7,753]", 452, 180, "1:under-0.1", fx="pop", hi="gold", x=640, maxw=760),
                  sub("SAME $100 · SAME 98 YEARS", 572, "1:under+0.1", 30, x=640),
                  chip("SO WHY OWN BONDS?", 770, 58, "2-0.22", fill="white", x=655, maxw=760),
                  tx("STOCKS", None, 34, "1+0.1", "white", "fade", anchor="wall", dx=40),
              ]})

    # the ride: both lines, year by year, on a log scale
    race = [{"at": "3+0.2", "year": 1932, "dur": 1.3}, {"at": "3:took-0.05", "year": 1936, "dur": 0.8},
            {"at": "3$-0.1", "year": 2007, "dur": 1.0}, {"at": "4:lost-0.1", "year": 2008, "dur": 0.35},
            {"at": "5-0.05", "year": 2025, "dur": 0.9}]
    rows = [{"series": "stocks", "label": "1927", "value": 100.0}] + \
           [{"series": "stocks", "label": str(y), "value": s_val[y]} for y in years] + \
           [{"series": "bonds", "label": "1927", "value": 100.0}] + \
           [{"series": "bonds", "label": str(y), "value": b_val[y]} for y in years]
    ov = [tx("GROWTH OF [$100]", 286, 58, "3-0.08"),
          sub("START OF 1928 TO END OF 2025 · EACH LINE IS 10× THE ONE BELOW", 344, "3-0.02", 26),
          {"t": "count", "count_from": 1928, "group": False, "ease": "io", "size": 118, "color": "white", "fx": "fade", "y": 446,
           "at": {"in": "3-0.08"}, "keys": [{"at": k["at"], "to": k["year"], "dur": k["dur"]} for k in race]},
          tx("STOCKS · S&P 500", 548, 30, "3-0.02", "green", "fade", x=300),
          tx("10-YEAR TREASURY BONDS", 548, 30, "3-0.02", "gold", "fade", x=745)]
    for name, lab in (("g100", "$100"), ("g1k", "$1K"), ("g10k", "$10K"), ("g100k", "$100K"), ("g1m", "$1M")):
        ov.append(tx(lab, None, 24, "3-0.05", "dim", "fade", anchor=name, dx=-12, align="right", font="bold", stroke=3))
    for y in (1928, 1950, 1975, 2000):
        ov.append(tx(str(y), None, 23, "3-0.05", "dim", "fade", anchor=f"t{y}", dy=27, font="bold", stroke=3))
    ov.append(tx("2025", None, 23, "3-0.05", "dim", "fade", anchor="t2025", dx=8, dy=27, align="right", font="bold", stroke=3))
    out1 = "4:lost-0.25"
    ov += [span({"t": "ring", "r": 20, "width": 6, "color": "red", "anchor": "s1932", "dur": 0.4}, "3:crashed-0.05", out1),
           span({"t": "line", "pts": [[176, 938], {"anchor": "s1932", "dx": 0, "dy": -26}], "color": "red", "width": 5,
                 "arrow": True, "dur": 0.4}, "3:sixty-five-0.1", out1),
           span(tx("[−65%]", 762, 124, fx="pop", hi="red", x=400), "3:sixty-five-0.1", out1),
           span(sub("YEAR-END 1928 TO YEAR-END 1932", 846, None, 26, x=400), "3:sixty-five+0.05", out1),
           span(tx("BACK BY THE END OF [1936]", 902, 34, x=400), "3:nineteen#2-0.05", out1)]
    out2 = "5:about-0.15"
    ov += [span({"t": "ring", "r": 20, "width": 6, "color": "red", "anchor": "s2008", "dur": 0.3}, "4:lost-0.05", out2),
           span({"t": "ring", "r": 20, "width": 6, "color": "gold", "anchor": "b2008", "dur": 0.3}, "4:bonds-0.05", out2),
           span(tx("2008", 716, 54, x=380), "4:lost-0.12", out2),
           span(tx("STOCKS [−37%]", 798, 60, fx="pop", hi="red", x=380), "4:lost-0.02", out2),
           span(tx("BONDS [+20%]", 878, 60, fx="pop", hi="gold", x=380), "4:bonds-0.05", out2)]
    ov += [tx("[$1.16 MILLION]", None, 46, "5:ended+0.35", fx="pop", hi="green", anchor="s_end", dx=-100, dy=42, align="right"),
           tx("[$7,753]", None, 46, "5:ended+0.45", fx="pop", hi="gold", anchor="b_end", dx=-10, dy=62, align="right"),
           tx("[≈150×]", 872, 66, "5:about-0.05", fx="pop", hi="white", x=835),
           tx("AS MUCH", 926, 28, "5:about-0.05", x=835)]
    S.append({"id": "ride", "plate": "ride", "at": {"start": "3-0.10"}, "rows": rows, "race": race, "overlays": ov,
              "tag": "Source: NYU Stern (A. Damodaran), Jan. 2026 · year-end values · log scale\n" + TAG_NYU})

    # one reason to hold bonds: the 26 years stocks lost money
    down = [i for i, r in enumerate(s_ret) if r < 0]
    rows = [{"label": str(years[i]), "value": abs(b_ret[i]), "up": b_ret[i] > 0} for i in down]
    ov = [tx("WHY PEOPLE HOLD [BONDS]", 290, 60, "6-0.02"),
          sub("EACH TILE: A YEAR U.S. STOCKS LOST MONEY · 1928 TO 2025", 356, "6+0.05", 27),
          tx("[21 OF 26]", 468, 112, "6:twenty-one-0.08", fx="pop"),
          tx("YEARS STOCKS FELL, BONDS [ROSE]", 566, 42, "6:years-0.05", maxw=940),
          tx("BOTH FELL IN [5]: 1931 · 1941 · 1969 · 2018 · 2022", None, 29, "6:twenty-six-0.1", hi="red", anchor="front", dy=46,
             maxw=900)]
    for k in range(len(rows)):
        ov.append(tx(rows[k]["label"], None, 22, "6+0.45", "white", "fade", anchor="tile_" + "abcdefghijklmnopqrstuvwxyz"[k], font="bold", stroke=3))
    S.append({"id": "cushion", "plate": "cushion", "rows": rows, "overlays": ov,
              "at": {"start": "6-0.08", "up": "6:twenty-one-0.1", "down": "6:twenty-six-0.1"},
              "tag": "Source: NYU Stern (A. Damodaran), Jan. 2026 · calendar-year total returns\n"
                     "S&P 500 with dividends vs 10-year Treasury bonds · gold = bonds rose that year"})

    # the bond risk: inflation. Buying power of bonds bought at the end of 1940, to the end of 1991
    base_b, base_c = data[years.index(1940)]["tbond_value"], cpi[1940]
    rows, under_checks = [], []
    for y in range(1940, 1992):
        expr = f"round(real_value({data[years.index(y)]['tbond_value']}, {cpi[y]}, {base_c}) / {base_b} * 100, 2)"
        v = round(float(data[years.index(y)]["tbond_value"]) / (float(cpi[y]) / float(base_c)) / float(base_b) * 100, 2)
        rows.append({"label": str(y), "value": v})
        under_checks.append({"expr": expr, "expect": v, "why": f"buying power at the end of {y} of bonds bought at the end of 1940 (1940 = 100)"})
    S.append({"id": "under", "plate": "under", "rows": rows, "race": [{"at": "7:bonds+0.2", "year": 1991, "dur": 2.0}],
              "at": {"start": "7-0.08"},
              "tag": "Sources: NYU Stern (A. Damodaran) returns · BLS CPI-U via FRED · MoneyScope math\n"
                     "10-year Treasury bonds, rolled over every year · year-end values · to scale",
              "overlays": [
                  tx("BONDS [AFTER INFLATION]", 290, 60, "7-0.02"),
                  sub("BUYING POWER OF BONDS BOUGHT AT THE END OF 1940", 356, "7+0.05", 27),
                  tx("[51 YEARS]", 472, 124, "7:took-0.05", fx="pop"),
                  tx("TO BREAK EVEN", 576, 48, "7:took-0.05"),
                  tx("1940 LEVEL", None, 25, "7+0.1", "white", "fade", anchor="level_l", dx=6, dy=-24, align="left", font="bold", stroke=3),
                  tx("1940", None, 24, "7+0.1", "dim", "fade", anchor="floor_l", dy=28, align="left", font="bold", stroke=3),
                  tx("1991", None, 24, "7+0.1", "dim", "fade", anchor="floor_r", dy=28, align="right", font="bold", stroke=3),
                  tx("BUYS LESS THAN IN 1940", 1166, 27, "7:bonds", "dim", "fade", x=400, font="bold", stroke=3),
                  tx("1981: [−55%]", None, 40, "7:forty-0.1", fx="pop", hi="red", anchor="low", dy=54),
              ]})

    # after inflation, all 98 years: about 4 times vs 618 times, counted in cubes
    S.append({"id": "real", "plate": "cubes", "at": {"start": "8-0.08", "bonds": "8:grew-0.1", "stocks": "8:stocks-0.1"},
              "rows": [{"label": "BONDS", "value": 4.14}, {"label": "STOCKS", "value": 618.0}],
              "tag": "Sources: NYU Stern (A. Damodaran) · BLS CPI-U via FRED · MoneyScope math\n"
                     "Prices rose 18.7× from Dec. 1927 to Dec. 2025 · cube counts to scale",
              "overlays": [
                  tx("AFTER INFLATION · [98 YEARS]", 290, 58, "8-0.02"),
                  sub("1 CUBE = WHAT THE $100 COULD BUY IN 1928", 356, "8+0.05", 27),
                  tx("[≈4×]", None, 84, "8:four-0.15", fx="pop", hi="gold", anchor="bond_top", dy=-58),
                  tx("BONDS", None, 34, "8+0.2", "gold", "fade", anchor="bond_base", dy=34),
                  tx("[618×]", None, 100, "8:stocks+0.15", fx="pop", hi="green", anchor="stock_top", dy=-70),
                  tx("STOCKS", None, 34, "8+0.2", "green", "fade", anchor="stock_base", dy=6),
              ]})

    # the last 100 years from a second source: Ibbotson and co-authors (CFA Institute Research Foundation, 2026)
    S.append({"id": "century", "plate": "towers", "mode": "grow", "mirror": True,
              "at": {"start": "9-0.08", "grow": "9:became-0.1"},
              "rows": [{"label": "STOCKS", "value": 14751, "color": "green"}, {"label": "BONDS", "value": 117, "color": "gold"}],
              "tag": "Source: Ibbotson et al., Exponential Wealth, CFA Institute Research Foundation\n"
                     "Sept. 2026 · large U.S. stocks vs long-term Treasury bonds · to scale",
              "overlays": [
                  tx("A NEW [100-YEAR] STUDY", 290, 60, "9-0.02"),
                  sub("1926 TO 2025 · CFA INSTITUTE RESEARCH FOUNDATION, 2026", 356, "9+0.1", 27),
                  tx("$1 BECAME", 452, 50, "9:one-0.1", x=300),
                  tx("[$14,751]", None, 84, "9:almost-0.05", fx="pop", hi="green", anchor="top_a", dy=-78),
                  tx("STOCKS", None, 36, "9:became", "green", "fade", anchor="base_a", dy=22),
                  tx("[$117]", None, 80, "9:stocks+0.3", fx="pop", hi="gold", anchor="top_b", dy=-76),
                  tx("BONDS", None, 36, "9:became", "gold", "fade", anchor="base_b", dy=34),
              ]})

    # the caveat: history before fees and taxes, and the 1800s looked different
    S.append({"id": "caveat", "plate_from": "ride", "at": {"start": "10-0.08"}, "bg": {"blur": 7, "dim": 0.62},
              "tag": "Sources: Exponential Wealth (CFA Institute Research Foundation, Sept. 2026)\n"
                     "Chapter 2 (Ibbotson, Siegel, Idzorek) and chapter 10 (McQuarrie)",
              "overlays": [
                  tx("THAT'S [HISTORY]", 400, 84, "10:history-0.1"),
                  chip("BEFORE FEES & TAXES", 520, 46, "10:before-0.05", fill="white"),
                  tx("[NOT A PROMISE]", 652, 98, "10:not-0.05", fx="pop", maxw=920),
                  tx("IN THE 1800s", 850, 52, "10:in-0.05"),
                  tx("STOCKS & BONDS RAN LIKE\n[A HORSE RACE]", 968, 60, "10:the#2-0.05", maxw=800),
                  sub("EDWARD McQUARRIE, IN THE SAME 2026 BOOK", 1100, "10:study-0.05", 27),
              ]})

    # comment question and follow
    S.append({"id": "end", "plate_from": "hook", "at": {"start": "11-0.14"}, "drift": 0.03,
              "tag": "Sources: NYU Stern (Damodaran, 2026) · BLS via FRED · CFA Institute RF (2026)",
              "overlays": [
                  {"t": "dim", "alpha": 0.76, "fx": "fade"},
                  tx("WHICH DO [YOU] HOLD?", 540, 84, "11-0.05", fx="pop", maxw=940),
                  tx("STOCKS", 690, 60, "11:stocks-0.05", "green", "pop", x=210),
                  tx("BONDS", 690, 60, "11:bonds-0.05", "gold", "pop", x=545),
                  tx("BOTH", 690, 60, "11:both-0.05", "white", "pop", x=860),
                  chip("COMMENT ONE WORD", 860, 56, "12-0.05", fill="gold"),
                  chip("FOLLOW MONEYSCOPE", 1040, 58, "12:follow-0.05", fill="white"),
                  tx("FOR MORE MONEY MATH", 1128, 34, "12:for-0.05"),
                  tx("Not financial advice.", 1262, 34, None, "dim", "fade", font="bold", stroke=0),
              ]})

    # ------------------------------------------------------------------ facts (all opened December 21, 2026)
    table = " | ".join(f"{r['year']}: {r['sp500_return_pct']}%, {r['tbill_return_pct']}%, {r['tbond_return_pct']}%; "
                       f"${r['sp500_value']}, ${r['tbill_value']}, ${r['tbond_value']}" for r in data)
    cpi_txt = ", ".join(f"{y}: {cpi[y]}" for y in sorted(cpi) if y >= 1927)
    spec["facts"] = [
        {"value": "1,157,598.95", "claim": "Columns used: 'S&P 500 (includes dividends)', '3-month T.Bill' and 'US T. Bond (10-year)', "
         "annual returns, and the value at each year-end of $100 invested at the start of 1928 in each. Year: S&P 500 return, "
         "T-bill return, T-bond return; S&P 500 value, T-bill value, T-bond value. " + table +
         ". Note: for 2025 the page prints a T-bond return of 7.80% and a T-bond value of $7,752.88; 7.80% on the 2024 value "
         "($7,159.45) gives $7,717.89, so that one pair of cells is not consistent (all other cells are)",
         "source": NYU_SRC, "url": NYU},
        {"value": "324.054", "claim": "Index 1982-84=100, December of each year. " + cpi_txt, "source": FRED_SRC, "url": FRED},
        {"value": "14,751", "claim": "Exhibit 2.1 (page 21), growth of $1 invested at the beginning of 1926 through 2025, with "
         "dividends and income reinvested: large-cap stocks $14,751 (10.1% a year), small-cap stocks $32,425 (10.9%), long-term "
         "U.S. Treasury bonds $117 (4.9%), 30-day Treasury bills $25 (3.3%), inflation $18 (2.9%). '$1 invested in 1926 grew to "
         "almost $15,000 over the 100-year period'. Footnote 4: 'This result assumes the investor incurred no costs, such as "
         "management fees, transaction fees, or taxes.' Page 22: 'Thus, in practice, one cannot earn exactly the exponential "
         "wealth numbers that we present.'; the fall around 2008 was 'a total return of almost -50% from peak to trough on a "
         "month-end basis'. Exhibit 2.4, after inflation: stocks 6.9% a year, bonds 1.9%, bills 0.3%. Page 25: 'After inflation "
         "over the last 100 years, we would have made less than eight times our original investment in long-term US Treasury bonds'",
         "source": IBB_SRC, "url": CFA_S1},
        {"value": "1793", "claim": "Chapter 10: in the nineteenth century the record of stocks and bonds 'resembled a horse race'; "
         "'Only after 1900 did stocks move into an apparently permanent lead'; page 189: 'For long periods, government bonds had "
         "higher returns than common stocks.'; the patterns that start in 1926 'may be unusual rather than typical'. Exhibit "
         "10.1: Stock and Bond Returns, January 1793 to December 2023", "source": MCQ_SRC, "url": CFA_S3},
        {"value": "6.6", "claim": "Chapter 11, United States, 1900 to 2025, after inflation: equities 6.6% a year, bonds 1.6%, bills "
         "0.5% (before inflation: 9.8%, 4.6%, 3.4%); equities in the world outside the United States: 4.5% a year after inflation; "
         "'We caution, however, about generalizing from the United States.'", "source": DMS_SRC, "url": CFA_S3},
    ]
    sl = "[" + ", ".join(r["sp500_return_pct"] for r in data) + "]"
    bl = "[" + ", ".join(r["tbond_return_pct"] for r in data) + "]"
    sv = "[100, " + ", ".join(r["sp500_value"] for r in data) + "]"
    bv = "[100, " + ", ".join(r["tbond_value"] for r in data) + "]"
    real40 = "[" + ", ".join(str(r["value"]) for r in rows_under(S)) + "]"
    s_raw = {int(r["year"]): r["sp500_value"] for r in data}  # year-end stock values exactly as printed in the table
    spec["checks"] = [
        {"expr": "round(1157598.95 / 1e6, 2)", "expect": 1.16, "why": "$1,157,598.95 in millions, two decimals"},
        {"expr": "round(7752.88)", "expect": 7753, "why": "the bond total, to the dollar"},
        {"expr": "int(7752.88 < 8000)", "expect": 1, "why": "'under eight thousand' holds"},
        {"expr": "2025 - 1928 + 1", "expect": 98, "why": "calendar years in the NYU table, 1928 through 2025"},
        {"expr": f"round(compound(100, {sl}) / 1157598.95, 3)", "expect": 1.0,
         "why": "the 98 printed stock returns compound to the printed end value (typing check)"},
        {"expr": "round((1 - 50.66 / 143.81) * 100)", "expect": 65, "why": "fall from the end of 1928 ($143.81) to the end of 1932 ($50.66), %"},
        {"expr": "int(145.38 > 143.81) + int(110.18 < 143.81)", "expect": 2,
         "why": "the end of 1936 ($145.38) is the first year-end above the end of 1928; the end of 1935 ($110.18) is still below"},
        {"expr": "round(36.55)", "expect": 37, "why": "S&P 500 in 2008: down 36.55%"},
        {"expr": "round(20.10)", "expect": 20, "why": "10-year Treasury bonds in 2008: up 20.10%"},
        {"expr": "round(1157598.95 / 7752.88, 1)", "expect": 149.3, "why": "stocks' end value divided by bonds' end value"},
        {"expr": "round(1157598.95 / 7752.88, -1)", "expect": 150.0, "why": "'about a hundred fifty times as much'"},
        {"expr": f"count_down({sl})", "expect": 26, "why": "years the S&P 500 lost money, 1928 to 2025"},
        {"expr": f"count_down_up({sl}, {bl})", "expect": 21, "why": "of those, years the 10-year Treasury bond rose"},
        {"expr": f"count_both_down({sl}, {bl})", "expect": 5, "why": "years both fell (1931, 1941, 1969, 2018, 2022)"},
        {"expr": "21 + 5", "expect": 26, "why": "the two groups add up to the 26 down years"},
        {"expr": "round(43.84)", "expect": 44, "why": "the S&P 500's worst calendar year, 1931: down 43.84%"},
        {"expr": "round(18.04)", "expect": 18, "why": "2022: stocks down 18.04%, about 18%"},
        {"expr": "round(17.83)", "expect": 18, "why": "2022: bonds down 17.83%, about 18%"},
        {"expr": "round(324.054 / 17.3, 1)", "expect": 18.7, "why": "consumer prices, December 2025 divided by December 1927"},
        {"expr": "round(real_value(7752.88, 324.054, 17.3) / 100, 2)", "expect": 4.14, "why": "bonds after inflation: times the starting buying power"},
        {"expr": "round(real_value(7752.88, 324.054, 17.3) / 100)", "expect": 4, "why": "'about four times'"},
        {"expr": "round(real_value(1157598.95, 324.054, 17.3) / 100, 1)", "expect": 618.0, "why": "stocks after inflation: times the starting buying power"},
        {"expr": "int(real_value(1157598.95, 324.054, 17.3) / 100 > 600)", "expect": 1, "why": "'over six hundred times' holds"},
        {"expr": f"years_under_water({real40})", "expect": 51, "why": "year-ends until bonds bought at the end of 1940 were back to their 1940 buying power"},
        {"expr": "1991 - 1940", "expect": 51, "why": "end of 1940 to end of 1991"},
        {"expr": f"round(100 - lowest({real40})[1])", "expect": 55, "why": "deepest loss of buying power on the way (end of 1981), %"},
        {"expr": f"lowest({real40})[0] + 1940", "expect": 1981, "why": "the year-end of that low"},
        {"expr": f"windows_behind({sv}, {bv}, 10)[0]", "expect": 13, "why": "ten-year periods in which bonds grew more than stocks"},
        {"expr": f"windows_behind({sv}, {bv}, 10)[1]", "expect": 89, "why": "number of ten-year periods, 1928-1937 to 2016-2025"},
        {"expr": f"windows_behind({sv}, {bv}, 20)[0]", "expect": 1, "why": "twenty-year periods in which bonds grew more (1929 to 1948)"},
        {"expr": f"windows_behind({sv}, {bv}, 20)[1]", "expect": 79, "why": "number of twenty-year periods"},
        {"expr": "round(cagr_pct(100, 1157598.95, 98), 1)", "expect": 10.0, "why": "stocks, growth per year, %"},
        {"expr": "round(cagr_pct(100, 7752.88, 98), 1)", "expect": 4.5, "why": "bonds, growth per year, %"},
        {"expr": "round(7159.45 * (1 + 7.80 / 100), 2)", "expect": 7717.89, "why": "the 2025 bond value implied by the printed 2025 return"},
        {"expr": "round(1157598.95 / 7717.89, -1)", "expect": 150.0, "why": "'about 150 times' also holds with that value"},
        {"expr": "round(real_value(7717.89, 324.054, 17.3) / 100)", "expect": 4, "why": "'about four times' also holds with that value"},
        # added after the independent fact-check (Dec 21, 2026): the description now names the figures that hold either way
        {"expr": "round(real_value(7717.89, 324.054, 17.3) / 100, 2)", "expect": 4.12, "why": "with that value, 4.14 times the starting buying power would be 4.12"},
        {"expr": "int(7717.89 < 8000)", "expect": 1, "why": "'under $8,000' also holds with that value"},
        {"expr": "round(cagr_pct(100, 7717.89, 98), 1)", "expect": 4.5, "why": "'about 4.5% a year' also holds with that value"},
        {"expr": " * ".join(f"int({s_raw[y]} < {s_raw[1928]})" for y in range(1937, 1944)), "expect": 1,
         "why": "stocks were below their end-of-1928 value ($143.81) again at every year-end from 1937 through 1943 "
                "($94.00, $121.53, $120.20, $107.37, $93.66, $111.61, $139.59)"},
        {"expr": f"int({s_raw[1944]} > {s_raw[1928]}) * int({s_raw[1936]} > {s_raw[1928]})", "expect": 1,
         "why": "the end of 1936 ($145.38) and the end of 1944 ($166.15) are above the end of 1928, so 1937 through 1943 is the whole second stretch"},
        {"expr": "round(14751 / 117)", "expect": 126, "why": "Ibbotson: stocks' end value divided by bonds' end value"},
        {"expr": "2025 - 1926 + 1", "expect": 100, "why": "calendar years in the Ibbotson study, 1926 through 2025"},
    ] + under_checks
    spec["allowed_numbers"] = [
        {"n": 8000, "why": "'under $8,000': the round number the bond total ($7,752.88) stays under (see checks)"},
        {"n": 600, "why": "'over 600 times': the round number the stock result (618 times) is above (see checks)"},
        {"n": 1800, "why": "the 1800s, the nineteenth century, the period McQuarrie's chapter calls a horse race"},
    ]

    # Vertical 9:16 cover for the Short: a plain question (Michael's preference) over a 3D still of the two lines.
    spec["thumbnail"] = {
        "image": "build/thumb_plate.png",
        "kicker": "$100 SINCE 1928",
        "lines": [["STOCKS", "green"], ["OR", "white", 120], ["BONDS?", "gold"]],
        "text_bottom": 955,
    }

    hashtags = ["#StocksVsBonds", "#Investing", "#StockMarket", "#Bonds", "#PersonalFinance", "#MoneyMath", "#Shorts"]
    description = (
        "$100 in U.S. stocks at the start of 1928 grew to about $1.16 million by the end of 2025. The same $100 in 10-year U.S. "
        "Treasury bonds grew to $7,753. So why does anyone own bonds? Both lines, side by side, with the crashes left in.\n\n"
        "• Stocks: $100 became $1,157,598.95, about 10.0% a year (S&P 500 with dividends reinvested; NYU Stern data, 98 calendar years)\n"
        "• Bonds: $100 became $7,752.88, about 4.5% a year (10-year U.S. Treasury bonds). Stocks ended with about 150 times as much\n"
        "• The ride: on year-end values, stocks fell 65% from 1928 to 1932 and were not back until the end of 1936 (and were "
        "below their end-of-1928 value again at every year-end from 1937 through 1943). In 2008 they "
        "lost 37% while bonds gained 20%. Stocks lost money in 26 of the 98 years; the worst was 1931, down 44%\n"
        "• One reason people hold bonds: in 21 of those 26 years, bonds rose. In the other 5 they fell too: 1931, 1941, 1969, 2018 "
        "and 2022 (in 2022 both lost about 18%)\n"
        "• Bonds have their own risk, inflation. Consumer prices rose 18.7 times from December 1927 to December 2025. In buying "
        "power, bonds bought at the end of 1940 were down 55% by the end of 1981 and took 51 years, until the end of 1991, to break even\n"
        "• After inflation, over all 98 years: bonds grew about 4 times (4.14), stocks about 618 times\n"
        "• Shorter stretches are far less one-sided: bonds beat stocks in 13 of the 89 ten-year periods and in 1 of the 79 "
        "twenty-year periods (1929 to 1948)\n"
        "• The last 100 years, from a second source: $1 at the start of 1926 grew to $14,751 in large U.S. stocks and $117 in "
        "long-term Treasury bonds by the end of 2025 (Ibbotson and co-authors, CFA Institute Research Foundation, September 2026)\n\n"
        "What this does and does not show: these are index returns before fees, taxes and trading costs, so no real investor "
        "earned exactly these numbers. Values are year-end; falls inside a year were deeper (the Ibbotson chapter puts the fall "
        "around 2008 at almost 50% from peak to trough on month-end data). The bond series is a 10-year Treasury bond rolled over "
        "every year, not one bond held to maturity. The NYU table prints a 2025 bond return of 7.80% and a 2025 bond value of "
        "$7,752.88; that return applied to the 2024 value gives $7,717.89. The video shows the printed value; the round figures "
        "(under $8,000, about 4.5% a year, about 150 times, about 4 times after inflation) hold either way, and 4.14 would be "
        "4.12. The past is not a forecast: in the same 2026 book, Edward McQuarrie writes that stocks and "
        "bonds in the 1800s \"resembled a horse race\" and that the pattern since 1926 may be unusual rather than typical, and "
        "Dimson, Marsh and Staunton caution against generalizing from the United States (1900 to 2025, after inflation: U.S. "
        "stocks 6.6% a year, U.S. bonds 1.6%, stocks outside the U.S. 4.5%). The data ends in 2025. No stock, bond or fund is "
        "recommended here. The cube and tile scenes are counts; the charts are drawn to scale (the long chart uses a log scale).\n\n"
        + " ".join(hashtags) + "\n\n"
        "Sources:\n"
        "NYU Stern School of Business, Aswath Damodaran, Historical Returns on Stocks, Bonds and Bills (data of January 2026): "
        + NYU + "\n"
        "U.S. Bureau of Labor Statistics, Consumer Price Index for All Urban Consumers (CPIAUCNS), via FRED, Federal Reserve "
        "Bank of St. Louis: " + FRED + "\n"
        "Roger G. Ibbotson (primary editor), Exponential Wealth: Centuries of Stock and Bond Returns, CFA Institute Research "
        "Foundation, September 21, 2026: " + CFA + "\n"
        "Chapter 2, Highlights of the Past 100 Years (Ibbotson, Siegel, Idzorek): " + CFA_S1 + "\n"
        "Chapter 10 (McQuarrie) and chapter 11 (Dimson, Marsh, Staunton): " + CFA_S3 + "\n"
        "All math is in code: research/analysis.py in the episode folder of the MoneyScope pipeline.\n\n"
        "Not financial advice."
    )
    tiktok = (
        "$100 in U.S. stocks in 1928 grew to $1.16 million by 2025. In Treasury bonds: under $8,000. So why does anyone own bonds?\n\n"
        "One reason: in 21 of the 26 years stocks lost money, bonds rose (2008: stocks down 37%, bonds up 20%). But bonds have "
        "their own risk, inflation: in buying power, bonds bought at the end of 1940 took 51 years to break even. After "
        "inflation, over all 98 years, bonds grew about 4 times and stocks about 618 times. A new 100-year study (1926 to 2025) "
        "shows a similar gap: $1 became $14,751 in stocks and $117 in bonds. That is history before fees and taxes, not a promise: "
        "the same book says that in the 1800s the two ran like a horse race.\n\n"
        "Which do YOU hold: stocks, bonds, or both?\n\n"
        "▶ More money math on YouTube: search \"MoneyScope\" \U0001F4B8\n\n"
        "#moneytok #personalfinance #moneyscope #investing #stocks #bonds\n\n"
        "Source: NYU Stern (Aswath Damodaran), Historical Returns on Stocks, Bonds and Bills, January 2026 data: S&P 500 with "
        "dividends and 10-year U.S. Treasury bonds, start of 1928 to end of 2025, year-end values. U.S. Bureau of Labor Statistics "
        "consumer prices via FRED. Exponential Wealth (Roger G. Ibbotson, primary editor), CFA Institute Research Foundation, "
        "September 2026. Index returns, before fees and taxes.\n\n"
        "Not financial advice."
    )
    spec["metadata"] = {
        "using_vidiq": ("Using vidIQ: no credits today (the balance was checked first and was zero; the plan renews tomorrow), so "
                        "no paid vidIQ lookups ran. Used instead: Metricool analytics for the MoneyScope brand (read-only) and "
                        "web research. Metricool, last five weeks: the Short with the best average view time by far was a "
                        "side-by-side investing comparison built on one big example number, and the most-viewed Shorts opened "
                        "on a single surprising number. So: a 'vs' comparison with both totals on the first frame and in the "
                        "title, a why-question as the cliffhanger, real charts instead of talk, and a one-word comment prompt. "
                        "The exact figures are in research.md."),
        "angle": ("$100 in U.S. stocks at the start of 1928 became $1.16 million by the end of 2025; in 10-year Treasury bonds, "
                  "$7,753 (NYU Stern data, 98 years). So why does anyone own bonds? The ride year by year on a log chart (stocks "
                  "down 65% by the end of 1932, down 37% in 2008 while bonds gained 20%); one reason to hold bonds (they rose in "
                  "21 of the 26 years stocks fell); the bond risk (after inflation, bonds bought at the end of 1940 took 51 years "
                  "to break even; over all 98 years bonds grew about 4 times in buying power, stocks about 618 times); a similar "
                  "gap in a new 100-year study (1926 to 2025: $1 became $14,751 or $117); and the caveat that this is history "
                  "before fees and taxes, not a promise (the same book says the 1800s looked like a horse race)."),
        "youtube_title": "Stocks vs Bonds Since 1928: $100 Became $1.16M or $7,753",
        "youtube_tags": ["stocks vs bonds", "stocks or bonds", "stock market history", "100 years of stock market returns",
                         "S&P 500 historical returns", "treasury bonds", "bonds vs stocks returns", "inflation and bonds",
                         "long term investing", "investing for beginners", "personal finance", "money math", "MoneyScope"],
        "hashtags": hashtags,
        "description": description,
        "tiktok_caption": tiktok,
        "pinned_comment": ("Which do you hold: stocks, bonds, or both? One word below. The data: $100 from the start of 1928 to "
                           "the end of 2025 became about $1.16 million in the S&P 500 with dividends and $7,753 in 10-year "
                           "Treasury bonds, before fees, taxes and inflation. Sources are in the description. Not financial advice."),
    }


def rows_under(scenes):
    return next(sc for sc in scenes if sc["id"] == "under")["rows"]
