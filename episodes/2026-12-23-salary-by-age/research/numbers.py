"""All derived numbers for the 2026-12-23 salary-by-age long-form, from the figures read in the sources
(see ../research.md). Run: python3 research/numbers.py  -> prints the table and writes research/numbers.json.
Nothing here is typed from memory: the inputs are the BLS / SSA / Census figures quoted in research.md."""
import json
from pathlib import Path

# BLS, Usual Weekly Earnings of Wage and Salary Workers, Third Quarter 2026 (USDL-26-1604, Oct. 21, 2026), Table 3:
# median usual weekly earnings of full-time wage and salary workers, not seasonally adjusted; workers in thousands.
AGES = ["16-19", "20-24", "25-34", "35-44", "45-54", "55-64", "65+"]
TOTAL = {"16-19": (1842, 682), "20-24": (9454, 802), "25-34": (30075, 1173), "35-44": (29874, 1414),
         "45-54": (25113, 1407), "55-64": (20013, 1376), "65+": (5818, 1165)}
MEN = {"16-19": 704, "20-24": 843, "25-34": 1228, "35-44": 1536, "45-54": 1563, "55-64": 1545, "65+": 1278}
WOMEN = {"16-19": 621, "20-24": 740, "25-34": 1103, "35-44": 1263, "45-54": 1230, "55-64": 1177, "65+": 1042}
ALL = (122190, 1232)            # 16 years and over
ALL_MEN, ALL_WOMEN = 1352, 1127
# Table 5 (same release): first decile, first quartile, median, third quartile, ninth decile, all full-time workers 16+
LADDER = [634, 849, 1232, 1908, 2919]
# Same release, text: full-time workers age 25 and over by education
EDU = {"no_diploma": 819, "high_school": 993, "some_college": 1140, "bachelors_plus": 1752}
# Third quarter 2025 release (USDL-25-1529, Dec. 4, 2025), Table 3, for the year-over-year check
TOTAL_Q3_2025 = {"all": 1214, "16-19": 622, "20-24": 796, "25-34": 1150, "35-44": 1385, "45-54": 1377, "55-64": 1322, "65+": 1193}
# SSA, Measures of central tendency for wage data (net compensation), 2025
SSA_AVG, SSA_MED = 69861.77, 46797.90
# Census Bureau, Income in the United States: 2025 (P60-289, Sept. 15, 2026): median earnings
CENSUS_FTYR, CENSUS_ALL = 66620, 52770
# The made-up example for "median vs average" (five paychecks; then the top one jumps). Not data: an illustration.
EX = [30000, 40000, 50000, 60000, 70000]
EX_JUMP = 170000

out = {"ages": {}, "ladder": [], "men": {}, "women": {}}
print(f"{'age':6} {'workers(k)':>10} {'weekly':>7} {'x52':>8} {'~100':>8} {'millions':>8}")
tot_workers = 0
for a in AGES:
    n, w = TOTAL[a]
    tot_workers += n
    out["ages"][a] = {"workers_k": n, "weekly": w, "annual": w * 52, "annual_100": round(w * 52, -2), "annual_1000": round(w * 52, -3),
                      "workers_m": round(n / 1000, 1)}
    print(f"{a:6} {n:10,} {w:7,} {w*52:8,} {round(w*52,-2):8,} {round(n/1000,1):8}")
print("sum of the seven age groups (thousands):", tot_workers, "vs 16+ total", ALL[0])
out["all"] = {"weekly": ALL[1], "annual": ALL[1] * 52, "annual_1000": round(ALL[1] * 52, -3), "workers_m": round(ALL[0] / 1000, 1)}
print("all 16+:", ALL[1], "x52 =", ALL[1] * 52, "~", round(ALL[1] * 52, -3), "| workers (millions)", round(ALL[0] / 1000, 1))
print("men 16+ x52:", ALL_MEN * 52, "women 16+ x52:", ALL_WOMEN * 52, "ratio", round(ALL_WOMEN / ALL_MEN * 100, 1))

print("\nsteps between age groups (weekly $, %):")
for a, b in zip(AGES, AGES[1:]):
    d = TOTAL[b][1] - TOTAL[a][1]
    print(f"  {a} -> {b}: {d:+d}  {d / TOTAL[a][1] * 100:+.1f}%")
out["jump_25_34_pct"] = round((TOTAL["25-34"][1] / TOTAL["20-24"][1] - 1) * 100)
out["flat_diff"] = TOTAL["35-44"][1] - TOTAL["45-54"][1]
over25 = [TOTAL[a][1] for a in AGES[2:]]
out["max_age_gap_over25"] = max(over25) - min(over25)
out["edu_gap"] = EDU["bachelors_plus"] - EDU["high_school"]
print("25-34 vs 20-24: +%d%%" % out["jump_25_34_pct"], "| 35-44 minus 45-54:", out["flat_diff"],
      "| widest gap between age groups over 25:", out["max_age_gap_over25"], "| bachelor's+ minus high school:", out["edu_gap"])
print("peak vs 20-24: %.1f%% more" % ((TOTAL["35-44"][1] / TOTAL["20-24"][1] - 1) * 100),
      "| 55-64 vs peak: %.1f%%" % ((TOTAL["55-64"][1] / TOTAL["35-44"][1] - 1) * 100),
      "| 65+ vs peak: %.1f%%" % ((TOTAL["65+"][1] / TOTAL["35-44"][1] - 1) * 100))

print("\nmen / women by age: weekly, x52, women as % of men")
for a in AGES:
    m, w = MEN[a], WOMEN[a]
    out["men"][a] = {"weekly": m, "annual": m * 52, "annual_100": round(m * 52, -2)}
    out["women"][a] = {"weekly": w, "annual": w * 52, "annual_100": round(w * 52, -2), "pct_of_men": round(w / m * 100)}
    print(f"  {a:6} men {m:5,} ({m*52:6,})  women {w:5,} ({w*52:6,})  {w / m * 100:5.1f}%")
print("men's peak:", max(MEN, key=MEN.get), "women's peak:", max(WOMEN, key=WOMEN.get))

print("\nladder (all full-time workers 16+): weekly, x52, ~1000")
for name, v in zip(["first decile", "first quartile", "median", "third quartile", "ninth decile"], LADDER):
    out["ladder"].append({"name": name, "weekly": v, "annual": v * 52, "annual_1000": round(v * 52, -3)})
    print(f"  {name:15} {v:6,} {v*52:8,} {round(v*52,-3):8,}")

print("\nSSA 2025: average", SSA_AVG, "median", SSA_MED, "| rounded", round(SSA_AVG), round(SSA_MED), "| ~100:", round(SSA_AVG, -2), round(SSA_MED, -2),
      "| median/average %.3f%%" % (SSA_MED / SSA_AVG * 100), "| average is %.1f%% above the median" % ((SSA_AVG / SSA_MED - 1) * 100))
out["ssa"] = {"avg": round(SSA_AVG), "med": round(SSA_MED), "avg_100": int(round(SSA_AVG, -2)), "med_100": int(round(SSA_MED, -2)),
              "ratio_pct": round(SSA_MED / SSA_AVG * 100)}
print("Census 2025 medians: full-time year-round", CENSUS_FTYR, "| all workers", CENSUS_ALL, "| BLS weekly x52:", ALL[1] * 52,
      "| difference %.1f%%" % ((CENSUS_FTYR / (ALL[1] * 52) - 1) * 100))

N_EX = len(EX)
print(f"\nexample: {N_EX} made-up paychecks", EX, "mean", sum(EX) / N_EX, "median", sorted(EX)[N_EX // 2])
ex2 = EX[:-1] + [EX_JUMP]
print("after the top one jumps to", EX_JUMP, ": mean", sum(ex2) / N_EX, "median", sorted(ex2)[N_EX // 2], "| below the mean:",
      sum(1 for v in ex2 if v < sum(ex2) / N_EX), "of", N_EX)
out["example"] = {"paychecks": EX, "top_after_jump": EX_JUMP, "mean0": sum(EX) / N_EX, "mean1": sum(ex2) / N_EX,
                  "median": sorted(ex2)[N_EX // 2], "below_mean": sum(1 for v in ex2 if v < sum(ex2) / N_EX), "of": N_EX}

print("\nyear over year, Q3 2025 -> Q3 2026 (BLS says overall +1.5%, CPI-U +3.5%):")
print("  all: %+.1f%%" % ((ALL[1] / TOTAL_Q3_2025["all"] - 1) * 100))
for a in AGES:
    print(f"  {a:6} {TOTAL_Q3_2025[a]:5,} -> {TOTAL[a][1]:5,}  {(TOTAL[a][1] / TOTAL_Q3_2025[a] - 1) * 100:+.1f}%")
out["yoy_all_pct"] = round((ALL[1] / TOTAL_Q3_2025["all"] - 1) * 100, 1)
Path(__file__).with_name("numbers.json").write_text(json.dumps(out, indent=1) + "\n")
