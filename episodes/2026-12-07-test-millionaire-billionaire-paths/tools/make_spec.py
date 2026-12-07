"""Writes spec.json for this episode (script, on-screen text, facts, checks, upload copy).
Kept as code so every string is in one place and the JSON stays valid.
Usage: python tools/make_spec.py   (from the episode folder or anywhere)
"""
import json
from pathlib import Path

EP = Path(__file__).resolve().parent.parent

U = {
 "fid_pr": "https://newsroom.fidelity.com/pressreleases/fidelity-q3-2026-retirement-analysis--long-term-retirement-savings-remain-strong-amid-market-shifts/s/e5e18448-b69c-463d-8652-4e0e00374cdd",
 "money_q3": "https://money.com/retirement-savings-401k-millionaires-drop-market-volatility/",
 "money_q2": "https://money.com/401k-millionaires-fidelity-retirement-savings/",
 "ramsey": "https://www.ramseysolutions.com/retirement/the-national-study-of-millionaires-research",
 "ramsey_inh": "https://www.ramseysolutions.com/retirement/how-many-millionaires-actually-inherited-their-wealth",
 "bofa": "https://mlaem.fs.ml.com/content/dam/ML/Articles/pdf/Study_of_Wealthy_Americans_WhitePaper.pdf",
 "ubs_pr": "https://www.ubs.com/global/en/media/display-page-ndp/en-20261203-bar26.html",
 "ubs_pdf": "https://www.ubs.com/content/dam/assets/wm/static/bar/billionaire-ambitions-report-en-2026.pdf",
 "altrata": "https://altrata.com/wp-content/uploads/2026/08/Altrata_BillionaireCensus-2026_FINAL-1.pdf",
 "forbes400": "https://www.forbes.com.au/?p=206612",
 "forbes_world": "https://www.forbespt.com/?p=182285",
 "scf": "https://www.federalreserve.gov/publications/files/scf26.pdf",
}

sentences = [
 {"say": "Which path has made the most millionaires, and which one makes billionaires?",
  "caption": "Which path has made the most MILLIONAIRES, and which one makes BILLIONAIRES?", "kind": "hook",
  "chunks": [["Which path has made the most", 0.0], ["MILLIONAIRES,", "millionaires"], ["and which one makes", "and"], ["BILLIONAIRES?", "billionaires"]]},
 {"say": "At Fidelity alone, seven hundred fifty-five thousand workplace retirement accounts hold a million dollars or more.",
  "caption": "At Fidelity alone, 755,000 workplace retirement accounts hold $1 million or more", "kind": "reveal",
  "chunks": [["At Fidelity alone,", 0.0], ["755,000 workplace", "after:alone"], ["retirement accounts", "retirement"], ["hold $1 million or more", "hold"]]},
 {"say": "Their average owner is fifty-eight, has been saving for twenty-five years, and puts in about seventeen percent of pay.",
  "caption": "Their average owner is 58, has been saving for 25 years, and puts in about 17% of pay", "kind": "normal",
  "chunks": [["Their average owner", 0.0], ["is 58,", "is"], ["has been saving", "has"], ["for 25 years,", "for"], ["and puts in about", "and"], ["17% of pay", "after:about"]]},
 {"say": "In Ramsey Solutions' survey of ten thousand millionaires, seventy-nine percent inherited nothing, and eight in ten invested in their company four oh one k plan.",
  "caption": "In Ramsey Solutions' survey of 10,000 millionaires, 79% inherited nothing, and 8 in 10 invested in their company 401(k) plan", "kind": "reveal",
  "chunks": [["In Ramsey Solutions' survey", 0.0], ["of 10,000 millionaires,", "of"], ["79% inherited nothing,", "after:millionaires"], ["and 8 in 10 invested", "and"], ["in their company 401(k) plan", "after:invested"]]},
 {"say": "Their top careers: engineer, accountant, teacher, management, attorney.",
  "caption": "Their top careers: engineer, accountant, teacher, management, attorney", "kind": "normal",
  "chunks": [["Their top careers:", 0.0], ["engineer,", "engineer"], ["accountant,", "accountant"], ["teacher,", "teacher"], ["management,", "management"], ["attorney", "attorney"]]},
 {"say": "Caution: that survey is self-reported, and a Bank of America study found only one in four multimillionaires started middle class or poor, with no inheritance.",
  "caption": "CAUTION: that survey is self-reported, and a Bank of America study found only 1 in 4 multimillionaires started middle class or poor, with no inheritance", "kind": "normal",
  "chunks": [["CAUTION:", 0.0], ["that survey is self-reported,", "that"], ["and a Bank of America study", "and"], ["found only 1 in 4", "found"], ["multimillionaires", "multimillionaires"], ["started middle class or poor,", "started"], ["with no inheritance", "with"]]},
 {"say": "How do billionaires get there?",
  "caption": "How do BILLIONAIRES get there?", "kind": "question",
  "chunks": [["How do BILLIONAIRES", 0.0], ["get there?", "get"]]},
 {"say": "A billion is a thousand millions.",
  "caption": "A billion is 1,000 millions", "kind": "normal",
  "chunks": [["A billion is", 0.0], ["1,000 millions", "after:is"]]},
 {"say": "UBS counts three thousand three hundred two billionaires: about seven in ten self-made, three in ten from family fortunes.",
  "caption": "UBS counts 3,302 billionaires: about 7 in 10 self-made, 3 in 10 from family fortunes", "kind": "reveal",
  "chunks": [["UBS counts", 0.0], ["3,302 billionaires:", "after:counts"], ["about 7 in 10 self-made,", "about"], ["3 in 10 from", "after:selfmade"], ["family fortunes", "family"]]},
 {"say": "And roughly seventy-three percent of the average billionaire's wealth is stakes in companies.",
  "caption": "And roughly 73% of the average billionaire's wealth is stakes in companies", "kind": "normal",
  "chunks": [["And roughly 73%", 0.0], ["of the average", "of"], ["billionaire's wealth", "billionaire's"], ["is stakes in companies", "is"]]},
 {"say": "So the common millionaire path is steady investing for decades; the billionaire path is owning a business. Neither is guaranteed.",
  "caption": "So the common millionaire path is steady investing for decades; the billionaire path is owning a business. Neither is guaranteed.", "kind": "reveal",
  "chunks": [["So the common", 0.0], ["millionaire path is", "millionaire"], ["steady investing", "steady"], ["for decades;", "for"], ["the billionaire path is", "after:decades"], ["owning a business.", "owning"], ["Neither is guaranteed.", "neither"]]},
 {"say": "Which path are you on?",
  "caption": "Which path are YOU on?", "kind": "question",
  "chunks": [["Which path", 0.0], ["are YOU on?", "are"]]},
 {"say": "Follow MoneyScope for more money math.",
  "caption": "Follow MONEYSCOPE for more money math", "kind": "normal",
  "chunks": [["Follow MONEYSCOPE", 0.0], ["for more money math", "for"]]},
]

# On-screen text of every scene (the 3D layout lives in tools/scene3d.py, the typography in tools/overlay.py).
scenes = [
 {"at": 0, "id": "hook", "type": "x3d",
  "title": "WHICH PATH?", "kicker": "MILLIONAIRES vs BILLIONAIRES · THE DATA",
  "left_num": "755,000", "left_lab": "401(k) MILLIONAIRE ACCOUNTS", "left_sub": "AT ONE U.S. FIRM",
  "right_num": "3,302", "right_lab": "BILLIONAIRES", "right_sub": "WORLDWIDE · UBS COUNT",
  "tag": "Fidelity, Sept 30, 2026 (count reported by Money) · UBS Billionaire Ambitions Report 2026"},
 {"at": 1, "id": "accounts", "type": "x3d", "count_to": 755000,
  "label": "401(k) ACCOUNTS HOLDING $1 MILLION+", "sub": "AT FIDELITY ALONE · SEPT 30, 2026",
  "note": "ACCOUNTS AT ONE PROVIDER, NOT ALL U.S. MILLIONAIRES", "unit": "1 GOLD BAR = 1,000 ACCOUNTS",
  "tag": "Fidelity Investments Q3 2026 retirement analysis · count reported by Money, Nov 23, 2026"},
 {"at": 2, "id": "stairs", "type": "x3d",
  "title": "THE AVERAGE 401(k) MILLIONAIRE", "chip_age": "AGE 58", "chip_years": "25 YEARS OF SAVING",
  "chip_rate": "PUTS IN ~17% OF PAY", "chip_rate2": "~26% WITH EMPLOYER MONEY", "year_word": "YEAR", "goal": "$1 MILLION",
  "tag": "Fidelity data reported by Money · age and savings rate: Q3 2026 · years of saving: Q2 2026"},
 {"at": 3, "id": "survey", "type": "x3d",
  "title": "10,000 MILLIONAIRES SURVEYED", "big1": "79%", "lab1": "INHERITED NOTHING",
  "big2": "8 IN 10", "lab2": "INVESTED IN THEIR COMPANY 401(k)", "note": "100 FIGURES = 100% OF THOSE SURVEYED",
  "tag": "Ramsey Solutions, National Study of Millionaires · surveyed Nov 2017 to Jan 2018 · self-reported"},
 {"at": 4, "id": "careers", "type": "x3d",
  "title": "THEIR TOP 5 CAREERS", "items": ["ENGINEER", "ACCOUNTANT", "TEACHER", "MANAGEMENT", "ATTORNEY"],
  "tag": "Ramsey Solutions, National Study of Millionaires · self-reported survey, 2017 to 2018"},
 {"at": 5, "id": "caution", "type": "x3d",
  "stamp": "CAUTION", "c1": "SELF-REPORTED SURVEY", "c2": "FROM A COMPANY THAT SELLS FINANCIAL COURSES",
  "title2": "BANK OF AMERICA STUDY", "sub2": "PEOPLE WITH $3 MILLION+ TO INVEST",
  "g1": "25%", "l1": "SELF-MADE", "d1": "MIDDLE CLASS OR POOR START, NO INHERITANCE",
  "g2": "43%", "l2": "HEAD START", "d2": "WEALTHY UPBRINGING OR SOME INHERITANCE",
  "g3": "32%", "l3": "LEGACY WEALTH", "d3": "WEALTHY UPBRINGING AND AN INHERITANCE",
  "big": "ONLY 1 IN 4",
  "tag": "Bank of America Private Bank, Study of Wealthy Americans 2024 · 1,007 people with $3M+ in investable assets"},
 {"at": 6, "id": "question", "type": "x3d",
  "lines": ["HOW DO", "BILLIONAIRES", "GET THERE?"], "goal": "$1 MILLION",
  "tag": ""},
 {"at": 7, "id": "scale", "type": "x3d", "count_to": 1000,
  "eq1": "$1 BILLION", "eq2": "= 1,000 × $1 MILLION", "unit": "CUBES OF $1 MILLION",
  "num": "3,302", "num_lab": "BILLIONAIRES WORLDWIDE", "num_sub": "UBS COUNT, 2026",
  "tag": "Scale model: each small cube = $1 million · count: UBS Billionaire Ambitions Report 2026"},
 {"at": 8, "id": "ubs", "type": "x3d", "at_key": "about",
  "title": "3,302 BILLIONAIRES · UBS, 2026",
  "left_num": "2,301", "left_lab": "SELF-MADE", "left_sub": "ABOUT 7 IN 10",
  "right_num": "1,001", "right_lab": "FAMILY FORTUNES", "right_sub": "ABOUT 3 IN 10",
  "note": "SELF-MADE SHARE BY SOURCE: 62% ALTRATA · 70% UBS · 71% FORBES 400",
  "tag": "UBS Billionaire Ambitions Report 2026 (Dec 3, 2026) · family fortunes = UBS “multi-generational” · definitions differ"},
 {"at": 9, "id": "stakes", "type": "x3d",
  "title": "THE AVERAGE BILLIONAIRE'S WEALTH",
  "seg1": "38.0%", "seg1_lab": "PUBLIC COMPANY STAKES", "seg2": "34.5%", "seg2_lab": "PRIVATE COMPANY STAKES",
  "seg3": "25.8%", "seg3_lab": "LIQUID ASSETS", "seg4": "1.7%", "seg4_lab": "REAL ESTATE & LUXURY",
  "big": "ABOUT 73%", "big_lab": "STAKES IN COMPANIES",
  "tag": "Altrata Billionaire Census 2026 (2025 data) · share of assets per billionaire"},
 {"at": 10, "id": "paths", "type": "x3d",
  "left_title": "MILLIONAIRE PATH", "left_body": "STEADY INVESTING FOR DECADES",
  "right_title": "BILLIONAIRE PATH", "right_body": "OWNING A BUSINESS",
  "banner": "NEITHER IS GUARANTEED",
  "ex_title": "EXAMPLE, NOT GUARANTEED: $500 A MONTH FOR 40 YEARS",
  "ex_body": "5% → $763K · 7% → $1.31M · 9% → $2.34M",
  "tag": "What the studies show people did, not a guarantee · example: our math, before fees, taxes and inflation"},
 {"at": 11, "id": "end", "type": "x3d",
  "q": ["WHICH PATH", "ARE YOU ON?"], "follow": "FOLLOW MONEYSCOPE", "sub": "MONEY MATH YOU CAN SEE",
  "tag": "Not financial advice."},
]

facts = [
 {"claim": "Fidelity 401(k) accounts with a balance of $1 million or more as of September 30, 2026 (Q3 2026)", "value": "755,000",
  "source": "Fidelity Investments Q3 2026 retirement analysis (released November 23, 2026); the count is not in the press-release text, Fidelity gave it to Money (article of November 23, 2026)", "url": U["money_q3"]},
 {"claim": "Previous quarter (June 30, 2026) record count of Fidelity 401(k) millionaire accounts", "value": "769,000",
  "source": "Money, September 9, 2026 (confirmed to Money by a Fidelity spokesperson); also Bloomberg, September 3, 2026", "url": U["money_q2"]},
 {"claim": "Typical Fidelity 401(k) millionaire: age", "value": "58",
  "source": "Money, November 23, 2026 (Q3 2026, Fidelity spokesperson) and Money, September 9, 2026 (Q2 2026)", "url": U["money_q3"]},
 {"claim": "Average Fidelity 401(k) millionaire: years of saving (Q2 2026)", "value": "25",
  "source": "Money, September 9, 2026 (Fidelity data as of June 30, 2026)", "url": U["money_q2"]},
 {"claim": "Average savings rate of Fidelity 401(k) millionaires: about 17 percent of pay by the employee (17.3 in Q2 2026), about 26 percent including employer contributions (25.8 in Q2 2026)", "value": "17 percent; 26 percent; 17.3; 25.8",
  "source": "Money, November 23, 2026 (Q3 2026: about 17%, about 26% with employer matching) and Money, September 9, 2026 (Q2 2026: 17.3%, 25.8%)", "url": U["money_q3"]},
 {"claim": "Fidelity Q3 2026 analysis base: 27,722 corporate defined contribution plans and 26.2 million participants", "value": "27,722; 26.2",
  "source": "Fidelity Investments press release, November 23, 2026, footnote 2", "url": U["fid_pr"]},
 {"claim": "Ramsey Solutions National Study of Millionaires: over 10,000 U.S. millionaires surveyed; fielded November 17, 2017, to January 31, 2018", "value": "10,000; 17; 2017; 31; 2018",
  "source": "Ramsey Solutions, The National Study of Millionaires (research page, updated October 3, 2024)", "url": U["ramsey"]},
 {"claim": "Ramsey: share of millionaires who received no inheritance at all (21 percent received any; 3 percent received $1 million or more)", "value": "79 percent; 21 percent; 3 percent",
  "source": "Ramsey Solutions, The National Study of Millionaires", "url": U["ramsey"]},
 {"claim": "Ramsey: 8 out of 10 millionaires invested in their company's 401(k) plan; 3 out of 4 also invested outside company plans; reaching $1 million took an average of 28 years", "value": "8 out of 10; 3 out of 4; 28",
  "source": "Ramsey Solutions, The National Study of Millionaires", "url": U["ramsey"]},
 {"claim": "Ramsey: the top five careers for millionaires include engineer, accountant, teacher, management and attorney", "value": "5",
  "source": "Ramsey Solutions, The National Study of Millionaires", "url": U["ramsey"]},
 {"claim": "Bank of America Private Bank 2024 Study of Wealthy Americans (1,007 respondents with at least $3 million in investable assets; fielded January to February 2024): 25 percent self-made (middle-class or poor upbringing and no inheritance), 43 percent head start, 32 percent legacy wealth", "value": "25; 43; 32; 1,007; 3; 2024",
  "source": "Bank of America Private Bank, 2024 Study of Wealthy Americans (white paper, August 2024), survey by Escalent", "url": U["bofa"]},
 {"claim": "UBS Billionaire Ambitions Report 2026: 3,302 billionaires in 47 markets; self-made 2,301 (2,059 in 2025); multi-generational 1,001 (860 in 2025); total wealth USD 19.7 trillion", "value": "3,302; 2,301; 2,059; 1,001; 860; 47; 19.7",
  "source": "UBS Billionaire Ambitions Report 2026 (published December 3, 2026), with PwC", "url": U["ubs_pdf"]},
 {"claim": "Altrata Billionaire Census 2026 (data for 2025): 3,795 billionaires; source of wealth: self-made 62.0 percent, inherited/self-made 30.2 percent, fully inherited 7.8 percent (8 percent in the text)", "value": "3,795; 62.0; 30.2; 7.8; 8",
  "source": "Altrata, Billionaire Census 2026 (August 2026)", "url": U["altrata"]},
 {"claim": "Altrata: share of assets per billionaire: publicly owned holdings 38.0 percent, privately owned holdings 34.5 percent, liquid assets 25.8 percent, real estate and luxury assets 1.7 percent; 'Some 73% of the average billionaire portfolio comprises stakes in listed or privately owned companies'", "value": "38.0; 34.5; 25.8; 1.7; 73",
  "source": "Altrata, Billionaire Census 2026 (August 2026)", "url": U["altrata"]},
 {"claim": "Forbes 400 (2026): 71 percent of members are self-made; minimum net worth $4.4 billion", "value": "71; 400; 4.4",
  "source": "Forbes, The Forbes 400 list of wealthiest Americans: facts and figures (September 2026; Forbes Australia edition)", "url": U["forbes400"]},
 {"claim": "Forbes World's Billionaires list 2026: 3,428 billionaires", "value": "3,428",
  "source": "Forbes, 2026 World's Billionaires list facts and figures (March 2026; Forbes Portugal edition)", "url": U["forbes_world"]},
 {"claim": "Federal Reserve SCF 2025, Table 2: median net worth of families in the 75th to 89.9th percentile of net worth, thousands of 2025 dollars", "value": "1,267.5; 75; 89.9; 90",
  "source": "Federal Reserve Board, Changes in U.S. Family Finances from 2022 to 2025: Evidence from the Survey of Consumer Finances (October 2026), Table 2", "url": U["scf"]},
]

checks = [
 {"expr": "2301 + 1001", "expect": 3302, "why": "UBS self-made + multi-generational = total"},
 {"expr": "round(2301 / 3302 * 100, 1)", "expect": 69.7, "why": "UBS self-made share"},
 {"expr": "round(2301 / 3302 * 100)", "expect": 70, "why": "UBS self-made share, rounded"},
 {"expr": "round(1001 / 3302 * 100, 1)", "expect": 30.3, "why": "UBS multi-generational share"},
 {"expr": "round(1001 / 3302 * 100)", "expect": 30, "why": "UBS multi-generational share, rounded"},
 {"expr": "round(2301 / 3302 * 10)", "expect": 7, "why": "about 7 in 10"},
 {"expr": "round(1001 / 3302 * 10)", "expect": 3, "why": "about 3 in 10"},
 {"expr": "round((1001 / 860 - 1) * 100)", "expect": 16, "why": "multi-generational billionaires grew about 16% in a year"},
 {"expr": "round(38.0 + 34.5, 1)", "expect": 72.5, "why": "Altrata public + private company holdings (Altrata rounds this to 73%)"},
 {"expr": "round(62.0 + 30.2 + 7.8, 1)", "expect": 100.0, "why": "Altrata source-of-wealth shares sum to 100"},
 {"expr": "100 - 79", "expect": 21, "why": "Ramsey: share who received any inheritance"},
 {"expr": "25 + 43 + 32", "expect": 100, "why": "Bank of America groups sum to 100"},
 {"expr": "round(100 / 25)", "expect": 4, "why": "25% = 1 in 4"},
 {"expr": "int(1000000000 / 1000000)", "expect": 1000, "why": "a billion is 1,000 millions"},
 {"expr": "int(755000 / 1000)", "expect": 755, "why": "the 3D field shows 755 gold bars, one per 1,000 accounts"},
 {"expr": "500 * 12 * 40", "expect": 240000, "why": "example: total paid in"},
 {"expr": "round(fv_monthly(6000, 5, 40) / 1000)", "expect": 763, "why": "example $500/mo, 40 yrs, 5% ($ thousands)"},
 {"expr": "round(fv_monthly(6000, 7, 40) / 1000000, 2)", "expect": 1.31, "why": "example $500/mo, 40 yrs, 7% ($ millions)"},
 {"expr": "round(fv_monthly(6000, 9, 40) / 1000000, 2)", "expect": 2.34, "why": "example $500/mo, 40 yrs, 9% ($ millions)"},
 {"expr": "round((755000 / 769000 - 1) * 100, 1)", "expect": -1.8, "why": "Q3 vs Q2 2026 count of Fidelity 401(k) millionaire accounts"},
 {"expr": "(75 + 90) / 2", "expect": 82.5, "why": "the median of the 75-89.9 percentile group is the 82.5th percentile of all families"},
 {"expr": "100 - (75 + 90) / 2", "expect": 17.5, "why": "share of families above that level"},
 {"expr": "round(1267.5 * 1000)", "expect": 1267500, "why": "Fed SCF 2025: net worth at the 82.5th percentile, dollars"},
 {"expr": "round(100 / 17.5, 1)", "expect": 5.7, "why": "17.5% is more than 1 in 6"},
]

allowed = [
 {"n": 401, "why": "401(k) plan name"}, {"n": 1, "why": "$1 million / 1 in 4 / $1 billion"}, {"n": 10, "why": "x in 10"},
 {"n": 4, "why": "1 in 4"}, {"n": 6, "why": "1 in 6"}, {"n": 5, "why": "example rate % / top 5 careers"}, {"n": 7, "why": "example rate %"}, {"n": 9, "why": "example rate % / Sept 9"},
 {"n": 40, "why": "example years"}, {"n": 500, "why": "example monthly amount"}, {"n": 100, "why": "100 figures = 100%"},
 {"n": 2026, "why": "year"}, {"n": 2025, "why": "year"}, {"n": 2024, "why": "year"}, {"n": 2017, "why": "year"}, {"n": 2018, "why": "year"}, {"n": 2022, "why": "year in the Fed report title"},
 {"n": 30, "why": "Sept 30 / June 30"}, {"n": 23, "why": "Nov 23"}, {"n": 3, "why": "Q3 / Dec 3 / $3M"}, {"n": 2, "why": "Q2 / Table 2"},
 {"n": 20261203, "why": "in UBS press-release URL"}, {"n": 26, "why": "in source URLs (bar26, scf26)"},
 {"n": 8, "why": "in Altrata URL (2026/08) / 8 in 10"}, {"n": 206612, "why": "in Forbes URL"}, {"n": 182285, "why": "in Forbes URL"},
 {"n": 8652, "why": "in Fidelity URL"}, {"n": 0, "why": "in URLs / 0 vidIQ credits"}, {"n": 18448, "why": "in Fidelity URL"}, {"n": 69, "why": "in Fidelity URL"},
 {"n": 463, "why": "in Fidelity URL"}, {"n": 374, "why": "in Fidelity URL"},
 {"n": 22, "why": "vidIQ reset date Dec 22 (using_vidiq note)"}, {"n": 1029, "why": "Metricool: views of the channel's best Short (using_vidiq note)"},
 {"n": 39, "why": "Metricool: its average view seconds (using_vidiq note)"}, {"n": 29, "why": "Nov 29 (using_vidiq note)"},
 {"n": 48, "why": "Metricool: top of the 25-48 view range (using_vidiq note)"}, {"n": 27, "why": "Metricool: top of the 15-27 s average-view range (using_vidiq note)"},
 {"n": 15, "why": "Metricool: bottom of the 15-27 s average-view range (using_vidiq note)"},
]

title = "Which Path Made the Most Millionaires? (Billionaires Took Another)"
hashtags = ["#Millionaire", "#Billionaire", "#401k", "#Investing", "#PersonalFinance", "#MoneyMath", "#Shorts"]
description = (
 "Which path has actually made the most millionaires, and which one makes billionaires? Here is what the latest data says, and where the studies disagree.\n\n"
 "MILLIONAIRES\n"
 "• At Fidelity alone, 755,000 401(k) accounts held $1 million or more on Sept 30, 2026 (the record was 769,000 on June 30, 2026). Those are accounts at one provider, not all U.S. millionaires.\n"
 "• The average Fidelity 401(k) millionaire is 58, has been saving for 25 years, and puts in about 17% of pay (about 26% counting employer money).\n"
 "• Ramsey Solutions surveyed 10,000 U.S. millionaires (Nov 2017 to Jan 2018): 79% said they inherited nothing, 8 in 10 invested in their company 401(k), and it took 28 years on average. Their top careers: engineer, accountant, teacher, management, attorney.\n"
 "• Caution: that survey is self-reported and comes from a company that sells financial courses. A Bank of America Private Bank study (2024, 1,007 people with $3 million+ to invest) used a stricter test: only 25% were \"self-made\" (middle-class or poor upbringing and no inheritance), 43% had a head start, 32% had legacy wealth.\n"
 "• For scale: the Federal Reserve's 2025 survey puts the 82.5th percentile of family net worth at $1,267,500, so more than 1 in 6 U.S. families is a millionaire household (net worth includes home equity).\n\n"
 "BILLIONAIRES\n"
 "• A billion is 1,000 millions.\n"
 "• UBS counts 3,302 billionaires in 2026: 2,301 self-made (about 7 in 10) and 1,001 \"multi-generational\" (about 3 in 10, the faster-growing group).\n"
 "• Sources define \"self-made\" differently: 62% at Altrata (plus 30.2% mixed and 7.8% fully inherited), 70% at UBS, 71% of the Forbes 400. Counts differ too: 3,302 (UBS), 3,428 (Forbes), 3,795 (Altrata, 2025 data).\n"
 "• Altrata: about 73% of the average billionaire's wealth is stakes in companies (38.0% public + 34.5% private); 25.8% is liquid assets and 1.7% real estate and luxury.\n\n"
 "How the math works: 2,301 ÷ 3,302 = 69.7% and 1,001 ÷ 3,302 = 30.3%. The Fed's 75th to 89.9th percentile group has a median net worth of $1,267,500; the median of that group is the 82.5th percentile of all families, so 17.5% of families have more. Example on screen, not guaranteed: $500 at the end of every month for 40 years ($240,000 put in), compounded monthly, grows to about $763K at 5%, $1.31M at 7% and $2.34M at 9%, before fees, taxes and inflation. Those rates are examples only: real returns vary, can be negative, and investments can lose value.\n\n"
 "What this is not: surveys show what millionaires and billionaires did, not what causes wealth. People who tried the same thing and did not get there are not in these numbers, and nothing here is a promise.\n\n"
 + " ".join(hashtags) + "\n\n"
 "Sources:\n"
 "Fidelity Investments, Q3 2026 retirement analysis (press release, Nov 23, 2026): " + U["fid_pr"] + "\n"
 "Money (Nov 23, 2026), Fidelity's count of 755,000 401(k) millionaire accounts, age 58, savings rate: " + U["money_q3"] + "\n"
 "Money (Sept 9, 2026), 769,000 on June 30, 2026, 25 years of saving: " + U["money_q2"] + "\n"
 "Ramsey Solutions, The National Study of Millionaires: " + U["ramsey"] + "\n"
 "Bank of America Private Bank, 2024 Study of Wealthy Americans: " + U["bofa"] + "\n"
 "UBS Billionaire Ambitions Report 2026 (Dec 3, 2026): " + U["ubs_pdf"] + "\n"
 "Altrata, Billionaire Census 2026: " + U["altrata"] + "\n"
 "Forbes 400 (2026) facts and figures: " + U["forbes400"] + "\n"
 "Forbes World's Billionaires 2026 facts and figures: " + U["forbes_world"] + "\n"
 "Federal Reserve Board, Survey of Consumer Finances 2025 report (Oct 2026), Table 2: " + U["scf"] + "\n"
 "MoneyScope calculation (shares and the monthly-investing example).\n\n"
 "Not financial advice."
)
tiktok = (
 "Which path has made the most millionaires, and which one makes billionaires?\n\n"
 "At Fidelity alone, 755,000 401(k) accounts held $1 million or more (Sept 30, 2026). Their average owner is 58 and has been saving for 25 years. UBS counts 3,302 billionaires in 2026: about 7 in 10 self-made, 3 in 10 from family fortunes, and about 73% of the average billionaire's wealth is stakes in companies (Altrata).\n\n"
 "Which path are YOU on?\n\n"
 "▶ More money math on YouTube: search \"MoneyScope\" 💸\n\n"
 "#moneytok #personalfinance #moneyscope #millionaire #401k #investing\n\n"
 "Sources: Fidelity Q3 2026 (count via Money), Ramsey Solutions National Study of Millionaires (self-reported survey), Bank of America Private Bank 2024, UBS Billionaire Ambitions Report 2026, Altrata Billionaire Census 2026. Surveys show what people did, not a guarantee.\n\n"
 "Not financial advice."
)

spec = {
 "slug": EP.name,
 "series": "One-off (TEST, not posted)",
 "test": True,
 "test_note": "Unposted test run for Michael's approval (Dec 7, 2026). Not scheduled anywhere, no posted.md row.",
 "topic": "Which path made the most millionaires per real data (Fidelity 401(k) millionaires, Ramsey survey, Bank of America), then billionaires (UBS 2026, Altrata 2026, Forbes 400)",
 "sentences": sentences,
 "scenes": scenes,
 "facts": facts,
 "checks": checks,
 "allowed_numbers": allowed,
 "thumbnail": {"kicker": "MILLIONAIRES vs BILLIONAIRES", "title": "WHICH PATH?",
               "left_num": "755,000", "left_lab": "401(k) MILLIONAIRE ACCOUNTS", "right_num": "3,302", "right_lab": "BILLIONAIRES",
               "footer": "THE DATA · FIDELITY 2026 · UBS 2026"},
 "metadata": {
  "using_vidiq": "Using vidIQ: balance is 0 credits (free plan, resets Dec 22, 2026), so no paid lookups ran. Instead: Metricool YouTube analytics (read-only) and web trend searches. Metricool: the only breakout is still the myth-style 'Average American Income Is a Lie (Where Do You Rank?)' (1,029 views, 39 s average view); the five Shorts posted Nov 29 to Dec 3 sit at 25 to 48 views and 15 to 27 s average view (the earlier millionaire Short, 'How Long to Become a Millionaire?', 38 views and 21 s), so the first seconds decide everything. Web: '401(k) millionaires' (Fidelity's 755,000 / record 769,000) and Ramsey's '79% inherited nothing' are the most-covered hooks on this topic. Chosen because of that: a wh-question hook with the 755,000 number on screen from the first frame and spoken in the second sentence, the billionaire question planted in the first sentence to hold viewers to the end, 'where studies disagree' as the honest twist, and a comment question ('Which path are you on?').",
  "youtube_title": title,
  "youtube_tags": ["how millionaires got rich", "401k millionaire", "how to become a millionaire", "self made millionaire", "how billionaires got rich", "millionaire vs billionaire", "inheritance", "retirement accounts", "investing", "personal finance", "money math", "shorts"],
  "hashtags": hashtags,
  "description": description,
  "tiktok_caption": tiktok,
  "pinned_comment": "Which path are you on: steady investing, building a business, or both?",
 },
}
(EP / "spec.json").write_text(json.dumps(spec, indent=1, ensure_ascii=False) + "\n")
print("spec.json written;", sum(len(s["say"].split()) for s in sentences), "spoken words; title", len(title), "chars; tiktok", len(tiktok), "chars; description", len(description), "chars")
