"""All the math behind the 2026-12-21 Short "stocks vs bonds since 1928".

Inputs (both read from the source pages on 2026-12-21, see ../research.md):
  damodaran_histretSP.csv  NYU Stern (Aswath Damodaran), "Historical Returns on Stocks, Bonds and Bills",
                           page updated January 5, 2026: annual returns 1928-2025 and the page's own
                           "value of $100 invested at the start of 1928" columns.
  cpi_december.csv         U.S. Bureau of Labor Statistics CPI-U, all items, not seasonally adjusted
                           (FRED series CPIAUCNS), December of each year.

Usage: python3 analysis.py      (prints a report and writes analysis_results.json next to this file)
The script first proves the table was copied correctly: compounding the printed yearly returns must
reproduce the page's own printed dollar values for every one of the 98 years.
"""
import csv
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent


def load():
    rows = list(csv.DictReader((HERE / "damodaran_histretSP.csv").open()))
    cpi = {int(r["year"]): float(r["cpi_u_december"]) for r in csv.DictReader((HERE / "cpi_december.csv").open())}
    years = [int(r["year"]) for r in rows]
    ret = {k: [float(r[k + "_return_pct"]) for r in rows] for k in ("sp500", "tbill", "tbond")}
    val = {k: [float(r[k + "_value"]) for r in rows] for k in ("sp500", "tbill", "tbond")}
    return years, ret, val, cpi


def cagr(end, start, n):
    return ((end / start) ** (1.0 / n) - 1) * 100


def main():
    years, ret, val, cpi = load()
    n = len(years)
    out = {"years": [years[0], years[-1]], "n_years": n}
    assert years == list(range(1928, 2026)) and n == 98

    # ---- 1. transcription check: compound the yearly returns, compare with the page's printed values
    worst, compounded, odd = {}, {}, []
    for k in ret:
        v, dev = 100.0, 0.0
        for i in range(n):
            v *= 1 + ret[k][i] / 100
            dev = max(dev, abs(v / val[k][i] - 1))
            # also: each printed value must follow from the previous printed value and this year's return
            prev = 100.0 if i == 0 else val[k][i - 1]
            step = abs(prev * (1 + ret[k][i] / 100) / val[k][i] - 1)
            if step >= 0.0006:
                odd.append({"series": k, "year": years[i], "previous_value": prev, "printed_return_pct": ret[k][i],
                            "printed_value": val[k][i], "value_from_printed_return": round(prev * (1 + ret[k][i] / 100), 2),
                            "return_implied_by_printed_values_pct": round((val[k][i] / prev - 1) * 100, 2),
                            "gap_pct": round(step * 100, 2)})
        worst[k] = dev
        compounded[k] = v
        assert dev < 0.006, (k, dev)
    # The source page disagrees with itself in exactly one cell pair: the 2025 row of the 10-year T. Bond
    # (printed return 7.80%, printed value $7,752.88; 7,159.45 x 1.0780 = 7,717.89). Everything else is consistent.
    assert [(o["series"], o["year"]) for o in odd] == [("tbond", 2025)], odd
    out["transcription_check"] = {"max_relative_gap_compounded_vs_printed": {k: round(v, 5) for k, v in worst.items()},
                                  "rows_where_printed_return_and_printed_value_disagree": odd,
                                  "end_value_compounded_from_printed_returns": {k: round(v, 2) for k, v in compounded.items()}}

    # ---- 2. the headline: what $100 became (the page's own printed values for 2025)
    end = {k: val[k][-1] for k in val}
    out["end_value_of_100"] = end
    out["multiple"] = {k: round(end[k] / 100, 2) for k in end}
    out["stocks_vs_bonds_ratio"] = round(end["sp500"] / end["tbond"], 1)
    out["cagr_pct"] = {k: round(cagr(end[k], 100, n), 2) for k in end}

    # ---- 3. inflation (CPI-U, December 1927 to December 2025)
    infl = cpi[2025] / cpi[1927]
    out["cpi"] = {"dec_1927": cpi[1927], "dec_2025": cpi[2025], "price_level_multiple": round(infl, 3),
                  "inflation_cagr_pct": round(cagr(cpi[2025], cpi[1927], n), 2)}
    real_end = {k: end[k] / infl for k in end}
    out["real_end_value_of_100"] = {k: round(v, 2) for k, v in real_end.items()}
    out["real_multiple"] = {k: round(v / 100, 2) for k, v in real_end.items()}
    out["real_cagr_pct"] = {k: round(cagr(real_end[k], 100, n), 2) for k in real_end}

    # ---- 4. losing years, worst and best years
    for k, name in (("sp500", "stocks"), ("tbond", "bonds"), ("tbill", "bills")):
        neg = [years[i] for i in range(n) if ret[k][i] < 0]
        wi = min(range(n), key=lambda i: ret[k][i])
        bi = max(range(n), key=lambda i: ret[k][i])
        out[name] = {"down_years": len(neg), "down_year_share_pct": round(100 * len(neg) / n, 1), "down_year_list": neg,
                     "worst_year": [years[wi], ret[k][wi]], "best_year": [years[bi], ret[k][bi]]}
    both_down = [years[i] for i in range(n) if ret["sp500"][i] < 0 and ret["tbond"][i] < 0]
    stocks_down_bonds_up = [years[i] for i in range(n) if ret["sp500"][i] < 0 and ret["tbond"][i] > 0]
    out["years_both_down"] = both_down
    out["years_stocks_down_bonds_up"] = len(stocks_down_bonds_up)
    out["stocks_beat_bonds_years"] = sum(1 for i in range(n) if ret["sp500"][i] > ret["tbond"][i])

    # ---- 5. the Great Depression and 2008 (year-end values, dividends included)
    v1928, v1932 = val["sp500"][years.index(1928)], val["sp500"][years.index(1932)]
    out["crash_1929_1932"] = {"value_end_1928": v1928, "value_end_1932": v1932,
                              "loss_pct_from_end_1928": round((v1932 / v1928 - 1) * 100, 1),
                              "compounded_from_returns_pct": round(((1 - .0830) * (1 - .2512) * (1 - .4384) * (1 - .0864) - 1) * 100, 1),
                              "first_year_end_back_above_end_1928": next(y for y, v in zip(years, val["sp500"]) if y > 1928 and v >= v1928),
                              "bonds_change_pct_same_years": round((val["tbond"][years.index(1932)] / val["tbond"][years.index(1928)] - 1) * 100, 1)}
    i08 = years.index(2008)
    out["year_2008"] = {"stocks_pct": ret["sp500"][i08], "bonds_pct": ret["tbond"][i08]}
    i22 = years.index(2022)
    out["year_2022"] = {"stocks_pct": ret["sp500"][i22], "bonds_pct": ret["tbond"][i22]}

    # ---- 6. year-end drawdowns (deepest fall from an earlier year-end high), nominal and after inflation
    def drawdowns(series, start=100.0):
        peak, peak_y, deepest, spans = start, years[0] - 1, (0.0, None, None), []
        under_since = None
        for y, v in zip(years, series):
            if v >= peak:
                if under_since is not None:
                    spans.append((under_since, y, y - under_since))
                    under_since = None
                peak, peak_y = v, y
            else:
                if under_since is None:
                    under_since = peak_y
                dd = v / peak - 1
                if dd < deepest[0]:
                    deepest = (dd, peak_y, y)
        if under_since is not None:
            spans.append((under_since, None, years[-1] - under_since))
        return deepest, spans

    real = {k: [val[k][i] / (cpi[years[i]] / cpi[1927]) for i in range(n)] for k in val}
    for k, name in (("sp500", "stocks"), ("tbond", "bonds")):
        d, spans = drawdowns(val[k])
        out[name]["deepest_year_end_drawdown_nominal"] = {"pct": round(d[0] * 100, 1), "from_year_end": d[1], "to_year_end": d[2]}
        out[name]["longest_underwater_nominal_years"] = max(spans, key=lambda s: s[2]) if spans else None
        d, spans = drawdowns(real[k])
        out[name]["deepest_year_end_drawdown_real"] = {"pct": round(d[0] * 100, 1), "from_year_end": d[1], "to_year_end": d[2]}
        longest = max(spans, key=lambda s: s[2])
        out[name]["longest_underwater_real"] = {"from_year_end": longest[0], "back_above_at_year_end": longest[1], "years": longest[2]}
        out[name]["underwater_spans_real_10y_plus"] = [s for s in spans if s[2] >= 10]
    out["real_value_by_year_end"] = {k: {str(y): round(v, 2) for y, v in zip(years, real[k]) if y in (1940, 1981, 1985, 1990, 1991, 1992, 2020, 2025)} for k in ("tbond",)}

    # ---- 7. rolling windows: how often did bonds finish ahead of stocks, and did stocks ever finish down?
    def rolling(w):
        res = {"windows": 0, "bonds_ahead": 0, "bonds_ahead_windows": [], "stocks_down_nominal": 0, "stocks_down_real": 0,
               "bonds_down_real": 0, "worst_stock_window": None, "worst_stock_cagr_pct": None}
        worst_c = None
        for s in range(0, n - w + 1):
            e = s + w - 1
            s0 = 100.0 if s == 0 else val["sp500"][s - 1]
            b0 = 100.0 if s == 0 else val["tbond"][s - 1]
            c0 = cpi[years[s] - 1]
            gs, gb = val["sp500"][e] / s0, val["tbond"][e] / b0
            gi = cpi[years[e]] / c0
            res["windows"] += 1
            if gb > gs:
                res["bonds_ahead"] += 1
                res["bonds_ahead_windows"].append(f"{years[s]}-{years[e]}")
            res["stocks_down_nominal"] += gs < 1
            res["stocks_down_real"] += gs / gi < 1
            res["bonds_down_real"] += gb / gi < 1
            c = (gs ** (1 / w) - 1) * 100
            if worst_c is None or c < worst_c:
                worst_c, res["worst_stock_window"], res["worst_stock_cagr_pct"] = c, f"{years[s]}-{years[e]}", round(c, 2)
        res["bonds_ahead_share_pct"] = round(100 * res["bonds_ahead"] / res["windows"], 1)
        return res
    out["rolling"] = {str(w): rolling(w) for w in (1, 5, 10, 20, 30)}

    # ---- 8. chart checkpoints used on screen (the page's printed values)
    out["checkpoints"] = {str(y): {"stocks": val["sp500"][years.index(y)], "bonds": val["tbond"][years.index(y)]}
                          for y in (1928, 1932, 1936, 1950, 1975, 2000, 2007, 2008, 2025)}

    # ---- 9. added after the independent fact-check (Dec 21, 2026): two notes in the YouTube description
    # 9a. the one inconsistent cell pair (2025 T-bond): the rounded bond figures with the printed 2025 value and with the
    #     value that the printed 2025 return implies (7,159.45 x 1.0780 = 7,717.89)
    implied = round(val["tbond"][-2] * (1 + ret["tbond"][-1] / 100), 2)
    assert implied == 7717.89, implied

    def rounded_bond_figures(b_end):
        return {"bond_end_value": b_end, "under_8000": b_end < 8000,
                "bond_cagr_pct_1_decimal": round(cagr(b_end, 100, n), 1),
                "stocks_vs_bonds_to_nearest_10": round(end["sp500"] / b_end, -1),
                "bond_real_multiple_whole": round(b_end / infl / 100),
                "bond_real_multiple_2_decimals": round(b_end / infl / 100, 2)}
    printed_f, implied_f = rounded_bond_figures(end["tbond"]), rounded_bond_figures(implied)
    same = [k for k in printed_f if k != "bond_end_value" and printed_f[k] == implied_f[k]]
    assert same == ["under_8000", "bond_cagr_pct_1_decimal", "stocks_vs_bonds_to_nearest_10", "bond_real_multiple_whole"], same
    assert (printed_f["bond_real_multiple_2_decimals"], implied_f["bond_real_multiple_2_decimals"]) == (4.14, 4.12)
    out["bond_2025_printed_vs_implied"] = {"printed_value": printed_f, "value_implied_by_printed_return": implied_f,
                                           "figures_that_are_the_same_either_way": same}
    # 9b. the 1936 recovery did not last: year-ends after 1936 at which stocks were below their end-of-1928 value again
    below_again = [y for y, v in zip(years, val["sp500"]) if y > 1936 and v < v1928]
    assert below_again == list(range(1937, 1944)), below_again
    out["stocks_below_end_1928_value_again_after_1936"] = {
        "value_end_1928": v1928, "value_end_1936": val["sp500"][years.index(1936)],
        "year_ends_below": {str(y): val["sp500"][years.index(y)] for y in below_again},
        "first_year_end_back_above": [below_again[-1] + 1, val["sp500"][years.index(below_again[-1] + 1)]]}

    (HERE / "analysis_results.json").write_text(json.dumps(out, indent=1) + "\n")
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
