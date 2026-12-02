import json, sys
EP = "/home/claude/moneyscope-pipeline/episodes/2026-12-02-social-security-62-vs-70"
sc = json.load(open(f"{EP}/script.json"))
SSA_FS = ("Social Security Administration, \"2027 Social Security Changes\" COLA fact sheet, Oct 14, 2026", "https://www.ssa.gov/news/en/cola/factsheets/2027.html")
SSA_PR = ("Social Security Administration press release \"Social Security Announces 3.6 Percent Benefit Increase for 2027\", Oct 14, 2026", "https://www.ssa.gov/news/en/press/releases/2026-10-14.html")
SSA_1960 = ("SSA Benefits Planner, \"Retirement Benefits By Year Of Birth: born in 1960 or later\"", "https://www.ssa.gov/benefits/retirement/planner/1960.html")
SSA_DRC = ("SSA Office of the Chief Actuary, \"Effect of Early or Delayed Retirement on Retirement Benefits\"", "https://www.ssa.gov/oact/ProgData/ar_drc.html")
SSA_DRCFS = ("SSA Press Office, \"Delayed Retirement Credits\" fact sheet", "https://www.ssa.gov/pressoffice/DlyRetCrdtFactSheet.html")
SSA_WORK = ("SSA Benefits Planner, \"Receiving Benefits While Working\"", "https://www.ssa.gov/benefits/retirement/planner/whileworking.html")
SSA_LIFE = ("SSA Office of the Chief Actuary, Actuarial Life Table (2023 period life table used in the 2026 Trustees Report)", "https://www.ssa.gov/oact/STATS/table4c6.html")
def F(claim, value, src): return {"claim": claim, "value": value, "source": src[0], "url": src[1]}
facts = [
 F("Social Security cost-of-living adjustment for 2027", "3.6% (starting January 2027)", SSA_PR),
 F("Average monthly benefit, all retired workers, before and after the 2027 COLA", "$2,095 before, $2,170 after (January 2027)", SSA_FS),
 F("Maximum benefit for a worker retiring at full retirement age, 2027", "$4,188 a month", SSA_FS),
 F("Earnings test annual exempt amount, under full retirement age, 2027", "$25,560 a year", SSA_FS),
 F("Earnings test withholding rule", "$1 withheld for every $2 earned above the limit; benefit recalculated at full retirement age", SSA_WORK),
 F("Full retirement age, born 1960 or later", "67 (100% of the full benefit)", SSA_1960),
 F("Benefit when claimed at 62, born 1960 or later (earliest age)", "70% of the full amount", SSA_1960),
 F("Benefit at 70, born 1960 or later; delayed retirement credit", "124% of the full amount; 8% per year", SSA_DRC),
 F("Earliest claiming age is 62; delayed credits stop at 70", "62; 70", SSA_DRCFS),
 F("Period life expectancy at exact age 62 (remaining years)", "male 20.29, female 23.08 (2023 period life table)", SSA_LIFE),
]
checks = [
 ("ss_monthly(2000, 70)", 1400, "example $2,000 full benefit claimed at 62"),
 ("ss_monthly(2000, 124)", 2480, "claimed at 70"),
 ("ss_monthly(2000, 124) - ss_monthly(2000, 70)", 1080, "monthly gap 70 vs 62"),
 ("round((ss_monthly(2000, 124) / ss_monthly(2000, 70) - 1) * 100)", 77, "% bigger check at 70 vs 62"),
 ("70 - 62", 8, "years of waiting 62 -> 70"),
 ("ss_total(1400, 62, 70)", 134400, "62 claimer collected by 70"),
 ("ss_total(2000, 67, 70)", 72000, "67 claimer collected by 70"),
 ("ss_total(2480, 70, 70)", 0, "70 claimer collected by 70"),
 ("int(ss_breakeven(1400, 62, 2000, 67))", 78, "break-even 67 vs 62, years"),
 ("round((ss_breakeven(1400, 62, 2000, 67) % 1) * 12)", 8, "break-even 67 vs 62, months"),
 ("int(ss_breakeven(1400, 62, 2480, 70))", 80, "break-even 70 vs 62, years"),
 ("round((ss_breakeven(1400, 62, 2480, 70) % 1) * 12)", 5, "months"),
 ("int(ss_breakeven(2000, 67, 2480, 70))", 82, "break-even 70 vs 67, years"),
 ("round((ss_breakeven(2000, 67, 2480, 70) % 1) * 12)", 6, "months"),
 ("ss_total(1400, 62, 90)", 470400, "62 claimer by 90"),
 ("ss_total(2000, 67, 90)", 552000, "67 claimer by 90"),
 ("ss_total(2480, 70, 90)", 595200, "70 claimer by 90"),
 ("round(ss_total(1400, 62, 90) / 1000)", 470, "$470K label"),
 ("round(ss_total(2000, 67, 90) / 1000)", 552, "$552K label"),
 ("round(ss_total(2480, 70, 90) / 1000)", 595, "$595K label"),
 ("round(62 + 20.29, 1)", 82.3, "male average age reached from 62"),
 ("round(62 + 23.08, 1)", 85.1, "female average age reached from 62"),
 ("int(ss_breakeven_invested(1400, 62, 2480, 70, 3))", 84, "invested at example 3%: years"),
 ("round((ss_breakeven_invested(1400, 62, 2480, 70, 3) % 1) * 12)", 6, "months"),
 ("int(ss_breakeven_invested(1400, 62, 2480, 70, 5))", 90, "invested at example 5%: years"),
 ("round((ss_breakeven_invested(1400, 62, 2480, 70, 5) % 1) * 12)", 4, "months"),
 ("round(ss_breakeven(1400, 62, 2000, 67), 2)", 78.67, "bar value"),
 ("round(ss_breakeven(1400, 62, 2480, 70), 2)", 80.42, "bar value"),
 ("round(ss_breakeven(2000, 67, 2480, 70), 2)", 82.5, "bar value"),
 ("round(ss_breakeven_invested(1400, 62, 2480, 70, 3), 2)", 84.5, "bar value"),
 ("round(ss_breakeven_invested(1400, 62, 2480, 70, 5), 2)", 90.33, "bar value"),
 ("2170 - 2095", 75, "average increase $75/mo (matches SSA press release)"),
]
checks = [{"expr": e, "expect": v, "why": w} for e, v, w in checks]
allowed = [(62,"claiming age"),(67,"full retirement age"),(70,"claiming age"),(1960,"birth year"),(2000,"example full benefit"),
 (2027,"benefit year"),(2026,"release year"),(2023,"life table year"),(3,"example return %"),(5,"example return %"),
 (100,"percent of full benefit at 67"),(75,"x-axis age / avg increase"),(80,"x-axis age"),(85,"x-axis age"),(90,"x-axis age"),
 (12,"months"),(1,"dollar per two dollars rule"),(2,"two dollars rule"),(14,"press release date Oct 14"),(4,"x-axis"),(22,"vidIQ credit reset date Dec 22"),(10,"press release URL month 2026-10-14")]
allowed = [{"n": n, "why": w} for n, w in allowed]
S = sc["sentences"]
TAG_EX = "EXAMPLE: $2,000 full benefit at 67, born 1960+, today's dollars · SSA rules"
scenes = [
 {"at":0,"type":"big_number","label":"EXAMPLE: CLAIM AT 70 INSTEAD OF 62","count_to":77,"decimals":0,"suffix":"% BIGGER","prefix":"","color":"green",
  "sub":"+$1,080 every month","tag":TAG_EX},
 {"at":1,"type":"title","badge":"SOCIAL SECURITY · 62 vs 67 vs 70","lines":["WHEN DOES","WAITING","PAY OFF?"],"color":"gold"},
 {"at":3,"type":"big_number","label":"2027 COST-OF-LIVING ADJUSTMENT","count_to":3.6,"decimals":1,"suffix":"%","prefix":"","color":"gold",
  "sub":"starts January 2027","tag":"Social Security Administration · Oct 14, 2026"},
 {"at":4,"type":"compare","left":{"value":"$2,095","label":"BEFORE","color":"dim"},"right":{"value":"$2,170","label":"JAN 2027","color":"green"},
  "tag":"Average retired worker, monthly · SSA 2027 COLA fact sheet"},
 {"at":5,"type":"big_number","label":"2027 MAX AT FULL RETIREMENT AGE","count_to":4188,"decimals":0,"prefix":"$","suffix":"","color":"gold",
  "sub":"a month","tag":"SSA 2027 COLA fact sheet"},
 {"at":6,"type":"ladder","title":"YOUR CHECK BY CLAIMING AGE · BORN 1960 OR LATER","rows":[
   {"label":"AT 62 (EARLIEST)","detail":"cut to 70% of the full amount","value":70,"value_text":"70%","color":"red","reveal_at":7},
   {"label":"AT 67 (FULL AGE)","detail":"100% of the full amount","value":100,"value_text":"100%","color":"gold","reveal_at":6},
   {"label":"AT 70 (MAX)","detail":"+8% a year after 67, stops at 70","value":124,"value_text":"124%","color":"green","reveal_at":8}],
  "tag":"SSA Benefits Planner & Office of the Chief Actuary"},
 {"at":9,"type":"statement","lines":["EXAMPLE:","$2,000 A MONTH","AT 67"],"color":"gold"},
 {"at":10,"type":"bar_chart","title":"MONTHLY CHECK · EXAMPLE $2,000 FULL AMOUNT","note":"today's dollars","rows":[
   {"label":"AT 62","value":1400,"value_text":"$1,400","color":"red","reveal_at":10,"reveal_frac":0.0},
   {"label":"AT 67","value":2000,"value_text":"$2,000","color":"gold","reveal_at":10,"reveal_frac":0.3},
   {"label":"AT 70","value":2480,"value_text":"$2,480","color":"green","reveal_at":10,"reveal_frac":0.55,
    "badge":"+77% vs 62","badge_color":"green","badge_at":10,"badge_frac":0.85}],
  "tag":TAG_EX},
 {"at":12,"type":"growth","title":"TOTAL CHECKS COLLECTED, BY AGE","subtitle":"EXAMPLE $2,000 FULL AMOUNT · TODAY'S DOLLARS",
  "x0":62,"years":28,"ymax":620000,
  "x_labels":[[0,"62"],[5,"67"],[8,"70"],[13,"75"],[18,"80"],[23,"85"],[28,"90"]],
  "draw_at":12,"draw_dur":26.0,
  "lines":[{"ss":[1400,62],"color":"red","end_text":"62: $470K"},
           {"ss":[2000,67],"color":"gold","end_text":"67: $552K"},
           {"ss":[2480,70],"color":"green","main":True,"end_text":"70: $595K"}],
  "callouts":[{"text":"BY 70: $134,400 · $72,000 · $0","at":13,"frac":0.0,"color":"white","x":-2.15,"y":2.3},
              ],
  "vmarks":[{"x":16.67,"label":"78y 8m","at":14,"frac":0.6,"color":"gold"},
            {"x":18.42,"label":"80y 5m","at":15,"frac":0.2,"color":"green"},
            {"x":20.5,"label":"82y 6m","at":15,"frac":0.7,"color":"white"}],
  "tag":"Example math: running totals, no COLA (it raises every age equally) · SSA claiming rules"},
 {"at":17,"type":"ladder","title":"AVERAGE AGE REACHED, FROM AGE 62","rows":[
   {"label":"MEN","detail":"62 + 20.29 years","value":82.3,"value_text":"~82.3","color":"gold","reveal_at":17,"reveal_frac":0.5},
   {"label":"WOMEN","detail":"62 + 23.08 years","value":85.1,"value_text":"~85.1","color":"gold","reveal_at":17,"reveal_frac":0.6},
   {"label":"70 OVERTAKES 62","detail":"example break-even age","value":80.42,"value_text":"80y 5m","color":"green","reveal_at":19}],
  "tag":"SSA 2023 period life table (2026 Trustees Report) · averages, not forecasts"},
 {"at":20,"type":"statement","lines":["AVERAGES","ARE NOT","FORECASTS"],"color":"gold"},
 {"at":21,"type":"title","badge":"THE INVESTING TWIST","lines":["WHAT IF","EVERY CHECK","IS INVESTED?"],"color":"green"},
 {"at":22,"type":"ladder","title":"WHEN 70 CATCHES 62 · EXAMPLE RETURNS","rows":[
   {"label":"CHECKS SPENT","detail":"no growth","value":80.42,"value_text":"80y 5m","color":"white","reveal_at":22},
   {"label":"INVESTED AT 3%","detail":"example, above inflation, not guaranteed","value":84.5,"value_text":"84y 6m","color":"gold","reveal_at":22},
   {"label":"INVESTED AT 5%","detail":"example, above inflation, not guaranteed","value":90.33,"value_text":"90y 4m","color":"green","reveal_at":23}],
  "tag":"Example math: every check invested monthly at the same example rate · before taxes · not guaranteed"},
 {"at":24,"type":"statement","lines":["ONLY IF","EVERY CHECK","IS INVESTED"],"color":"gold"},
 {"at":25,"type":"big_number","label":"2027 EARNINGS LIMIT · UNDER FULL RETIREMENT AGE","count_to":25560,"decimals":0,"prefix":"$","suffix":"","color":"gold",
  "sub":"a year · above it: $1 withheld per $2 earned","tag":"SSA 2027 COLA fact sheet · SSA Benefits Planner"},
 {"at":27,"type":"statement","lines":["NOT LOST:","RECALCULATED AT","FULL RETIREMENT AGE"],"color":"green"},
 {"at":28,"type":"compare","left":{"value":"$1,400","label":"AT 62 · MORE YEARS","color":"red"},"right":{"value":"$2,480","label":"AT 70 · FEWER YEARS","color":"green"},
  "tag":"Example: break-even 80 years 5 months · today's dollars"},
 {"at":30,"type":"statement","lines":["WHICH AGE","ARE YOU","LEANING TOWARD?"],"color":"gold"},
 {"at":31,"type":"end_card","lines":["FOLLOW","MONEYSCOPE"],"sub":"money math you can see"},
]
spec = {"slug":"2026-12-02-social-security-62-vs-70","format":"long","series":"One-off",
 "topic":"Social Security at 62 vs 67 vs 70: 2027 COLA numbers, claiming rules, break-even ages, life expectancy, invested-checks twist, earnings test",
 "post_at_et":"2026-12-02T16:00:00-05:00","chapters":sc["chapters"],"sentences":S,"scenes":scenes,"facts":facts,"checks":checks,
 "allowed_numbers":allowed,
 "thumbnail":{"kicker":"SOCIAL SECURITY · 62 vs 67 vs 70","bars":[["62",1400,"$1,400","red"],["67",2000,"",""],["70",2480,"$2,480","green"]],
   "headline":"WHEN DOES WAITING PAY?","footer":"Example: $2,000 full benefit · SSA rules"},
 "metadata":{"youtube_title":sc["youtube_title"],"pinned_comment":sc["pinned_comment"]}}
json.dump(spec, open(f"{EP}/spec.json","w"), indent=1, ensure_ascii=False)
print("ok")
tim = json.load(open(f"{EP}/build/timings.json"))["sentences"]
chap_lines, stamp_nums = [], set()
for c in sc["chapters"]:
    t = int(tim[c["start_sentence"]]["start"])
    m, s_ = divmod(t, 60)
    chap_lines.append(f"{m}:{s_:02d} {c['title']}")
    stamp_nums.update([m, s_])
desc = f"""Claim Social Security at 62, 67 or 70? Here's the break-even math with the new 2027 numbers, an example you can follow, and what changes if the checks are invested.

Chapters:
""" + "\n".join(chap_lines) + """

New for 2027 (Social Security Administration):
• Cost-of-living adjustment: 3.6%, starting January 2027
• Average retired worker: $2,095 → $2,170 a month
• Maximum at full retirement age: $4,188 a month
• Earnings limit before full retirement age: $25,560 a year; above it, $1 is withheld for every $2 earned (the benefit is recalculated at full retirement age to credit those months)

The rules (born 1960 or later): full retirement age is 67 (100% of your full amount). The earliest claim, at 62, pays 70%. Each year you wait past 67 adds 8%, up to 124% at 70, where the increase stops.

The money math (EXAMPLE: a $2,000 full amount at 67, today's dollars; not anyone's real benefit):
• Monthly check: 62 → $1,400 · 67 → $2,000 · 70 → $2,480 (+$1,080 a month, 77% bigger than at 62)
• Collected by 70: $134,400 (claimed at 62) · $72,000 (67) · $0 (70)
• Break-even ages: 67 catches 62 at 78 years 8 months · 70 catches 62 at 80 years 5 months · 70 catches 67 at 82 years 6 months
• Collected by 90: $470,400 (62) · $552,000 (67) · $595,200 (70)
• Average age reached by people who make it to 62 (SSA 2023 period life table): men about 82.3, women about 85.1. Averages, not forecasts.
• If every check is invested at an example return above inflation (not guaranteed), 70 catches 62 at 84 years 6 months (3%) or 90 years 4 months (5%).

How the math works: running totals of monthly checks from each claiming age. Cost-of-living adjustments raise every claiming age by the same percentage, so the example uses today's dollars and they don't move the break-even age. The invested version adds each check at the end of the month and grows the balance each month at one-twelfth of the example yearly rate. Taxes, Medicare premiums, spousal and survivor benefits are left out. It's a trade-off: health, other savings and the need for income all matter.

Which age are you leaning toward, 62, 67 or 70, and what's driving that choice? 👇

#SocialSecurity #Retirement #PersonalFinance #RetirementPlanning #MoneyMath

Sources:
Social Security Administration, "Social Security Announces 3.6 Percent Benefit Increase for 2027," Oct 14, 2026. https://www.ssa.gov/news/en/press/releases/2026-10-14.html
SSA, 2027 COLA fact sheet (average benefits, maximum at full retirement age, earnings test). https://www.ssa.gov/news/en/cola/factsheets/2027.html
SSA Benefits Planner, born 1960 or later (full retirement age 67; 70% at 62). https://www.ssa.gov/benefits/retirement/planner/1960.html
SSA Office of the Chief Actuary, early or delayed retirement (124% at 70; 8% a year). https://www.ssa.gov/oact/ProgData/ar_drc.html
SSA, Delayed Retirement Credits fact sheet (earliest age 62; increase stops at 70). https://www.ssa.gov/pressoffice/DlyRetCrdtFactSheet.html
SSA Benefits Planner, Receiving Benefits While Working ($1 for every $2). https://www.ssa.gov/benefits/retirement/planner/whileworking.html
SSA Office of the Chief Actuary, Actuarial Life Table (2023 period life table, 2026 Trustees Report). https://www.ssa.gov/oact/STATS/table4c6.html
Example math: MoneyScope calculation.

Not financial advice."""
tt = """Social Security at 62 vs 70 📊 In our example ($2,000 full amount at 67), waiting until 70 means a check 77% bigger: $2,480 a month vs $1,400.

Break-even: 80 years 5 months. People who reach 62 live, on average, to about 82.3 (men) and 85.1 (women) (SSA 2023 period life table). Averages, not forecasts.

Which age are you leaning toward, 62, 67 or 70? 👇

▶ More money math on YouTube: search "MoneyScope" 💸

#moneytok #personalfinance #socialsecurity #retirement #moneyscope

Source: Social Security Administration (2027 COLA fact sheet, Oct 2026; claiming rules; 2023 period life table).

Not financial advice."""
spec["metadata"].update({
 "using_vidiq": "Using vidIQ: credits are 0 until Dec 22, 2026 (no paid lookups) and Metricool has no MoneyScope analytics rows yet. Web trend search: SSA's 2027 COLA (3.6%, Oct 14, 2026) is still widely covered and 'when to claim Social Security / 62 vs 70' is an evergreen high-search retirement-timing question, so the Wednesday long-form is a step-by-step break-even explainer with 'Social Security at 62 vs 67 vs 70' in the title.",
 "youtube_tags": ["social security at 62 vs 67 vs 70","when to claim social security","social security break even age","social security 2027","social security cola 2027","full retirement age","delayed retirement credits","retirement planning","personal finance","money math"],
 "hashtags": ["#SocialSecurity","#Retirement","#PersonalFinance","#RetirementPlanning","#MoneyMath"],
 "description": desc, "tiktok_caption": tt})
spec["allowed_numbers"] += [{"n": n, "why": "chapter timestamp"} for n in sorted(stamp_nums)]
json.dump(spec, open(f"{EP}/spec.json","w"), indent=1, ensure_ascii=False)
print("\n".join(chap_lines), len(desc), len(tt))
