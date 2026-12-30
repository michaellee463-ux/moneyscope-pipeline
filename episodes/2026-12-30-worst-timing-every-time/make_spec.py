#!/usr/bin/env python3
"""Adds everything but the sentences to spec.json: scenes (every text on screen, read from build/text_audit.json), facts, checks, allowed numbers, titles and post text; writes copy.md.
Run after script.py, `render.js audit` and research/market_sim.py. Then: python3 pipeline/verify.py <episode>"""
import json, os, re
H = os.path.dirname(os.path.abspath(__file__)); spec = json.load(open(f'{H}/spec.json')); R = json.load(open(f'{H}/research/results.json')); TL = json.load(open(f'{H}/build/timeline.json')); F = R['final']
assert (F['otto'], F['penny'], F['walt'], F['cass']) == (1389073, 1191371, 660291, 159615)
spec.update(slug='2026-12-30-worst-timing-every-time', format='long', renderer='web3d (three.js + canvas, pipeline/web3d)', series='What If You Invested…', status='Built 2026-12-30 for the Wednesday long-form (Claude\'s pick; the queue was empty). Posting details are in posted.md and runs/.', post_at_et='2026-12-30T16:00:00-05:00',
  topic="What if you invested at the worst possible time, every time? (Claude's pick.) Angle: four made-up savers put in the same $200 a month for 40 years; one buys only at the top before each crash, one only at the bottom, one every month, one never. Real S&P 500 data, January 1987 to December 29, 2026.")
# ---------- every text on screen, by chapter
rows = json.load(open(f'{H}/build/text_audit.json')); seen = {}
for r in rows:
    for it in r['items']:
        if it['g'] != 'chrome': seen.setdefault((it['g'], re.sub(r'\d[\d,.]*', '#', it['s'])), {}).setdefault(it['s'], r['t'])
ch = TL['chapters']; spec['scenes'] = [{'id': c['title'], 't0': c['t'], 'texts': []} for c in ch]; run = 0
for (g, k), v in seen.items():
    l = list(v.items())
    if (g, k) in (('n', '# MONTHS'), ('yr', "Walt's cash: $#"), ('r', '# of # won')): run += len(l) - 1; l = [] if g == 'yr' else l[-1:]   # running counters (Walt's cash comes straight from results.json month by month): only the last value is text to check
    for s, t in l: spec['scenes'][max(i for i, c in enumerate(ch) if t >= c['t'] - .3 or i == 0)]['texts'].append(s)
print('texts on screen:', sum(len(s['texts']) for s in spec['scenes']), '| running counter values not listed:', run)
# ---------- facts
SIM = 'MoneyScope calculation (research/market_sim.py) from Shiller, NYU Stern and FRED data'; SU = 'https://github.com/michaellee463-ux/moneyscope-pipeline/blob/main/episodes/2026-12-30-worst-timing-every-time/research/market_sim.py'
SH = 'Robert Shiller (Yale), monthly S&P 500 prices, dividends and CPI, via the public dataset s-and-p-500'; SHU = 'https://github.com/datasets/s-and-p-500'
f = lambda claim, value, source, url: dict(claim=claim, value=value, source=source, url=url)
spec['facts'] = [
 f('Value on December 29, 2026 of $200 a month from January 1987 to December 2026 (480 months, $96,000), dividends reinvested, before fees and taxes: every month (Otto), only at crash lows (Penny), only at the peak before each crash (Walt), cash at the T-bill rate (Cass)', '$1,389,073; $1,191,371; $660,291; $159,615 (about $1.39 million, $1.19 million, $660,000, $160,000)', SIM, SU),
 f("Walt's purchases", 'Aug 1987 $1,627; Aug 2000 $43,774 (about $44,000); Oct 2007 $19,286; Jan 2020 $30,886; Dec 2021 $4,605', SIM, SU),
 f('March 2009 after $53,400 of deposits (22 years)', 'Walt $45,303 (about $45,000), Cass $82,388 (about $82,000), Penny $80,626, Otto $90,779; deposits more than $53,000', SIM, SU),
 f('Walt sells everything in March 2009 and stays in cash', '$111,360 on December 29, 2026 (about $111,000)', SIM, SU),
 f('December 1987 to February 2003 (monthly averages, dividends reinvested)', '182 months, 4.95 times, almost 5x; the same $36,400 of deposits (1988 to Feb 2003) became $51,481 waiting in cash (about $51,000) and $69,287 invested every month (about $69,000); 15 years', SIM, SU),
 f('Lowest month of every year, 40 years in a row', '$1,439,472 (about $1,439,000), 3.6% more than $1,389,073 (about $1,389,000), less than 4%', SIM, SU),
 f('Every 40-year period from 1928-1967 to 1987-2026 (they overlap), crash = a fall of 19% or more in monthly averages', 'worst timing beat cash in 60 of 60; every month beat buying at crash lows in 34 of 60', SIM, SU),
 f('Every 30-year period from 1928-1957 to 1997-2026', 'worst timing beat cash in 65 of 70, lost 5 (starting 1945, 1948, 1949, 1950, 1952)', SIM, SU),
 f('Every 20-year period from 1928-1947 to 2007-2026', 'worst timing beat cash in 62 of 80, lost 18', SIM, SU),
 f('S&P 500 falls from record close to lowest close: 1987, 2000-2002, 2007-2009, 2020, 2022', '-33.5%, -49.1%, -56.8%, -33.9%, -25.4% (34%, 49%, 57%, 34%, 25%)', 'Yardeni Research, S&P 500 bear markets and corrections (daily closes)', 'https://archive.yardeni.com/pub/sp500corrbeartables.pdf'),
 f('Black Monday, October 19, 1987', 'Dow Jones Industrial Average fell 22.6% in one day (more than 22%)', 'Federal Reserve History, Stock Market Crash of 1987', 'https://www.federalreservehistory.org/essays/stock-market-crash-of-1987'),
 f('S&P 500 close on December 29, 2026', '7,393.40', 'Associated Press market table, Tuesday, December 29, 2026', 'https://www.lanacion.com.ar/agencias/how-major-us-stock-indexes-fared-tuesday-12292026-nid29122026/'),
 f('Nikkei 225 record close on December 29, 1989 and first higher close on February 22, 2024', '38,915.87 (38,916) and 39,098.68 (39,099); 34 years', 'Nippon.com Japan Data, February 22, 2024', 'https://www.nippon.com/en/japan-data/h01927/'),
 f('Consumer Price Index, all urban consumers, not seasonally adjusted', '111.2 in January 1987, 336.040 in November 2026: 3 times (3.02); all deposits equal $169,530 in November 2026 dollars (about $170,000)', 'U.S. Bureau of Labor Statistics, CPI release of December 10, 2026; MoneyScope calculation', 'https://www.bls.gov/news.release/cpi.nr0.htm'),
 f('Monthly S&P 500 prices and dividends, 1927 to 2026', 'Average of daily closes for each month; S&P 500 = about 500 large U.S. companies', SH, SHU),
 f('3-month Treasury bill returns by year, 1928 to 2025', 'yearly file, January 2026 update', 'Aswath Damodaran, NYU Stern, Historical Returns on Stocks, Bonds and Bills', 'https://pages.stern.nyu.edu/~adamodar/New_Home_Page/datafile/histretSP.html'),
 f('3-month Treasury bill rate, monthly, 2026', '3.57% in January to 4.12% in November 2026', 'Federal Reserve (H.15) via FRED, series TB3MS', 'https://fred.stlouisfed.org/series/TB3MS'),
 f('Thickness of a U.S. bill; stacks of $100 bills', '0.0043 in: $159,615 = 6.9 in (7 inches), $660,291 = 28.4 in, $1,191,371 = 51.2 in, $1,389,073 = 59.7 in (5 feet)', 'U.S. Bureau of Engraving and Printing (0.0043 inch), quoted by The Physics Factbook; MoneyScope calculation', 'https://hypertextbook.com/facts/1999/DeneneWilliams.shtml')]
c = lambda expr, expect, why: dict(expr=expr, expect=expect, why=why)
spec['checks'] = [c('200 * 480', 96000, '$200 a month for 480 months'), c('200 * 267', 53400, 'deposits January 1987 to March 2009 (267 months)'), c('200 * 182', 36400, 'deposits January 1988 to February 2003'), c('round(1389073 - 660291, -4)', 730000, 'cost of buying at the top, to $10,000'), c('round((1389073 - 159615) / 1000000, 2)', 1.23, 'cost of never starting, $ million'), c('int((1389073 - 159615) / 100000) / 10', 1.2, 'more than $1.2 million'), c('int(660291 / 159615)', 4, 'Walt has more than 4 times as much as Cass'), c('round(660291, -4)', 660000, 'Walt, to $10,000'), c('round(159615, -4)', 160000, 'Cass, to $10,000'), c('round(100 * (1439472 / 1389073 - 1), 1)', 3.6, 'forty perfect guesses vs every month'), c('round(169530, -4)', 170000, 'deposits in November 2026 dollars'), c('round(336.040 / 111.2, 2)', 3.02, 'prices since January 1987'), c('round(1389073 / 100 * 0.0043 / 12, 1)', 5.0, 'stack height of $1,389,073 in feet'), c('round(159615 / 100 * 0.0043)', 7, 'stack height of $159,615 in inches'), c('round(111360, -3)', 111000, 'sold in March 2009'), c('70 - 5', 65, '30-year periods won')]
al = lambda n, why: dict(n=n, why=why); spec['allowed_numbers'] = [al(n, w) for n, w in [(200, 'monthly deposit'), (4, 'four savers; 4 times'), (40, '40 years'), (5, 'five purchases / crashes; 5 ft'), (100, '$100 bills'), (500, 'S&P 500; about 500 companies'), (225, 'Nikkei 225'), (13, 'August 1987 to August 2000'), (1, 'ruler, ordinals'), (2, 'ruler, axis'), (3, 'ruler, 3-month bill'), (0, 'ruler, chapter times'), (8, 'axis 8x'), (16, 'axis 16x'), (32, 'axis 32x'), (9, '5 ft 9 in person, for scale'), (10, 'Hong Kong style date parts'), (19, 'October 19; 19% rule'), (29, 'December 29'), (22, 'February 22'), (24, 'March 24, 2000, the S&P 500 record close day (Yardeni table)'), (30, '30-year periods'), (60, 'forty-year periods'), (480, 'months'), (1928, 'first year of the return data'), (26, '60 periods - 34'), (105, 'vidIQ credits'), (750, 'vidIQ searches'), (574000, 'vidIQ searches'), (51, 'vidIQ competition score'), (4.8, 'vidIQ searches, million')] + [(int(c['t']) % 60, 'chapter time') for c in TL['chapters']] + [(y, 'calendar year (axis, start year or date)') for y in range(1927, 2028)]]
for x in spec['allowed_numbers']:
    if x['n'] == 10: x['why'] = 'December 10 (release date)'
spec['thumbnail'] = {'image': 'drawn by scene/main.js thumb(): Walt on the October 2007 peak', 'lines': ['HE BOUGHT', 'EVERY TOP', '$96,000 became', '$660,000'], 'size': 'long-form, 16:9'}
# ---------- post text
tm = lambda t: f'{int(t) // 60}:{int(t) % 60:02d}'; CH = '\n'.join(f"{tm(x['t'])} {x['title']}" for x in ch)
desc = f"""Meet Walt, the unluckiest investor we could invent. In 40 years he buys stocks only 5 times, each time right before a crash, and still turns $96,000 into about $660,000. Four made-up savers, real S&P 500 prices from January 1987 to December 29, 2026.

Chapters:
{CH}

Same deposits for everyone: $200 a month for 480 months = $96,000. Value on December 29, 2026:
• CASS never invests and earns the 3-month Treasury bill rate: $159,615
• WALT buys only at the top, in the month the market peaks before each crash: $660,291
• PENNY buys only at the bottom of each crash: $1,191,371
• OTTO invests $200 every month, whatever the price: $1,389,073

Walt's 5 purchases: Aug 1987 ($1,627), Aug 2000 ($43,774), Oct 2007 ($19,286), Jan 2020 ($30,886), Dec 2021 ($4,605). From record close to lowest close, the S&P 500 then fell 34%, 49%, 57%, 34% and 25%.

More numbers behind the video:
• March 2009: after $53,400 of deposits, Walt had $45,303 and Cass $82,388. If he had sold everything that month and stayed in cash, he would have $111,360 today.
• December 1987 to February 2003: the market with dividends grew 4.95 times. The same $36,400 of deposits became $51,481 waiting in cash and $69,287 invested every month.
• The cheapest month of every year, 40 years in a row: $1,439,472, only 3.6% more than Otto.
• All 60 forty-year periods since 1928 (January to December; they overlap): the worst timing beat cash in every one. Perfect crash timing does win sometimes: it beat investing every month in 26 of the 60.
• All 70 thirty-year periods: cash beat the worst timing in 5, starting in 1945, 1948, 1949, 1950 and 1952. Over 20 years cash won more often: 18 of 80.
• Prices are 3 times as high as in January 1987. Cass's deposits equal about $170,000 in today's money, and she has about $160,000.

How the math works: Shiller's monthly S&P 500 prices (averages of daily closes) with dividends reinvested, ending at the close of 7,393.40 on December 29, 2026. Money that waits earns the T-bill rate. No fees or taxes, which would lower every result. A crash here is a fall of 19% or more in the monthly averages; smaller drops (1990, 1998, 2011, 2018, 2025) are not counted. October to December 2026 dividends are assumed equal to September's. Tops and bottoms are the months with the highest and lowest average price, so the 2000 top is August, not the record day of March 24, 2000. After inflation, U.S. stocks did unusually well in these 40 years: Japan's Nikkei 225 needed 34 years to get back to its 1989 record (prices only).

This is history, not a promise. Stocks can fall for years, and nobody knows the next 40.

Which one are you: WALT, PENNY, OTTO or CASS? Tell me in the comments 👇

#Investing #StockMarket #PersonalFinance #InvestingForBeginners #MoneyMath

Sources:
Robert Shiller (Yale), monthly S&P 500 prices and dividends: https://github.com/datasets/s-and-p-500
S&P 500 close, Dec 29, 2026: Associated Press
Aswath Damodaran (NYU Stern), yearly stock and T-bill returns: https://pages.stern.nyu.edu/~adamodar/New_Home_Page/datafile/histretSP.html
Federal Reserve (FRED), 3-month T-bill rate 2026: https://fred.stlouisfed.org/series/TB3MS
Yardeni Research, S&P 500 bear markets: https://archive.yardeni.com/pub/sp500corrbeartables.pdf
Federal Reserve History, crash of 1987: https://www.federalreservehistory.org/essays/stock-market-crash-of-1987
Bureau of Labor Statistics, CPI, Nov 2026: https://www.bls.gov/news.release/cpi.nr0.htm
Nikkei 225: https://www.nippon.com/en/japan-data/h01927/
Bill thickness (0.0043 inch, Bureau of Engraving and Printing): https://hypertextbook.com/facts/1999/DeneneWilliams.shtml
All results: MoneyScope calculation.

Not financial advice."""
tik = """He bought stocks only 5 times in 40 years, each time right before a crash. He still turned $96,000 into about $660,000 📉📈

Four made-up savers, the same $200 a month, real S&P 500 prices with dividends (January 1987 to December 29, 2026):
CASS, only cash: about $160,000
WALT, only at the top: about $660,000
PENNY, only at the bottom: about $1.19 million
OTTO, every month on autopilot: about $1.39 million

Which one are you? 👇

▶ More money math on YouTube: search "MoneyScope" 💸

#moneytok #personalfinance #investing #stockmarket #moneyscope

History, not a promise. Before fees and taxes.

Source: MoneyScope calculation from Robert Shiller's monthly S&P 500 data (Yale), NYU Stern and Federal Reserve T-bill rates.

Not financial advice."""
vid = "vidIQ had 105 credits and 5 were used (one keyword lookup). 'Timing the market' and every market-timing phrase get under 750 U.S. searches a month, while 'investing for beginners' gets about 574,000 (competition 51 of 100), 'personal finance' about 3.0 million, 'stock market' about 4.0 million and 'investing' about 4.8 million. So the title sells the story and the curiosity, and the big phrases go into the tags, the hashtags and the description."
spec['metadata'] = dict(youtube_title='What If You Invested at the WORST Possible Time, Every Time?', pinned_comment="Which one are you? Comment WALT (buys at the top), PENNY (waits for the crash), OTTO (every month, on autopilot) or CASS (cash only) 👇", using_vidiq=vid,
  youtube_tags=['investing for beginners', 'investing', 'stock market', 'personal finance', 'timing the market', 'time in the market', 'dollar cost averaging', 'what if you invested', 's&p 500', 'stock market crash', 'invest every month', 'long term investing', 'stock market history', 'buy the dip', 'moneyscope'],
  hashtags='#Investing #StockMarket #PersonalFinance #InvestingForBeginners #MoneyMath', description=desc, tiktok_caption=tik)
md = spec['metadata']; assert len(md['youtube_title']) <= 70 and len(desc.encode()) <= 5000 and len(tik) <= 2200, (len(md['youtube_title']), len(desc.encode()), len(tik)); assert sum(len(t) + 1 for t in md['youtube_tags']) <= 480
json.dump(spec, open(f'{H}/spec.json', 'w'), indent=1, ensure_ascii=False)
open(f'{H}/copy.md', 'w').write(f"# Post text, 2026-12-30\n\n## YouTube title ({len(md['youtube_title'])} characters)\n{md['youtube_title']}\n\n## YouTube tags\n{', '.join(md['youtube_tags'])}\n\n## YouTube description ({len(desc.encode())} bytes)\n```\n{desc}\n```\n\n## TikTok caption ({len(tik)} characters)\n```\n{tik}\n```\n\n## Pinned comment (Michael posts and pins it by hand)\n{md['pinned_comment']}\n\n## Thumbnail\n`thumbnail.jpg`, 1280x720: Walt on the October 2007 peak; HE BOUGHT / EVERY TOP / $96,000 became / $660,000.\n")
print('title', len(md['youtube_title']), '| description bytes', len(desc.encode()), '| TikTok', len(tik))
