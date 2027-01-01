#!/usr/bin/env python3
"""Adds everything but the sentences to spec.json: scenes (every text on screen, read from build/text_audit.json), facts, checks, allowed numbers, title and post text; writes copy.md and script_for_check.md.
Run after script.py, `render.js audit` and research/year_math.py. Then: python3 pipeline/verify.py <episode>"""
import importlib.util, json, os
H = os.path.dirname(os.path.abspath(__file__)); spec = json.load(open(f'{H}/spec.json')); TL = json.load(open(f'{H}/build/timeline.json'))
sp = importlib.util.spec_from_file_location('year_math', f'{H}/research/year_math.py'); M = importlib.util.module_from_spec(sp); sp.loader.exec_module(M); R = M.R   # runs the asserts again
assert json.load(open(f'{H}/research/results.json')) == json.loads(json.dumps(R))
spec.update(slug='2027-01-01-pick-one-2026', renderer='web3d (three.js + canvas, pipeline/web3d)', series='What If You Invested', status="Built 2027-01-01 for the Friday Short (Claude's pick; the queue was empty). Posting details are in posted.md and runs/.", post_at_et='2027-01-01T16:00:00-05:00',
  topic="What $1,000 became in 2026 in stocks, gold, bonds and the average savings account, and why the answer flips when you start one year earlier. (Claude's pick.) Angle: pick one before the answers come.")
# ---------- every text on screen, by chapter (numbers that count are kept at their first and last value only)
rows = json.load(open(f'{H}/build/text_audit.json')); seen = {}; runs = {}
for r in rows:
    for i in r['items']:
        if i['g'] in ('chrome', 'cap'): continue
        k = (i['g'], ''.join('#' if c.isdigit() else c for c in i['s'])); runs.setdefault(k, []).append((r['t'], i['s']))
keep = {'$171', '$1,000', '$1,004', '$985', '$829', '$1,074', '$1,037', '$1,362', '$1,644', '$1,179', '$1,072', '$1,266', '$1,056', '$1,008', '+$4', '+$74', '\u2212$15', '\u2212$171', '3', '2', '1', '4'}
for (g, _), v in runs.items():
    for t, s in v:
        if s.lstrip('+\u2212').startswith('$') and s not in keep: continue   # a value while the stack is still moving (always the stack's exact height)
        seen.setdefault((g, s), t)
ch = TL['chapters']; spec['scenes'] = [{'id': c['title'], 't0': c['t'], 'texts': []} for c in ch]
for (g, s), t in seen.items(): spec['scenes'][max(i for i, c in enumerate(ch) if t >= c['t'] - .3 or i == 0)]['texts'].append(s)
print('texts on screen:', len(seen))
# ---------- facts
MS, MU = 'MoneyScope calculation (research/year_math.py)', 'https://github.com/michaellee463-ux/moneyscope-pipeline/blob/main/episodes/2027-01-01-pick-one-2026/research/year_math.py'
f = lambda claim, value, source, url: dict(claim=claim, value=value, source=source, url=url)
spec['facts'] = [
 f('S&P 500 total return (dividends included)', '2026: 7.38%; 2025: 17.88%', 'Slickcharts, S&P 500 total returns by year (read Jan 1, 2027)', 'https://www.slickcharts.com/sp500/returns'),
 f('S&P 500 close and price change, 2026', '7,265.61 on December 31, 2026; up 6.1% for the year before dividends', 'Yahoo Finance, December 31, 2026', 'https://finance.yahoo.com/markets/live/stock-market-today-dow-sp-500-nasdaq-notch-single-digit-gains-in-2026-despite-late-year-slump-210149147.html'),
 f('Gold, Comex nearby futures, end of 2025', '$4,341.10 an ounce on December 31, 2025, up 64.37% in 2025', 'Yahoo Finance / Barchart, Precious Metals in Q4 and 2025', 'https://finance.yahoo.com/news/precious-metals-q4-2025-prospects-200002623.html'),
 f('Gold, Comex, end of 2026', '$3,596.70 an ounce on December 31, 2026, down 17.14% in 2026; 17.1% by our division of the two closes', 'El Fondo, Gold closes at $3,596.70 but ends 2026 down 17.14%', 'https://www.el-fondo.com/en/news/gold-closes-at-359670-but-ends-2026-down-1714'),
 f("Gold's worst year since", '2013; gold lost over 17% in 2026', 'BullionVault, December 31, 2026; Share Talk', 'https://www.bullionvault.com/gold-news/gold-price-news/gold-silver-price-2026-123120261'),
 f('Total U.S. bond market, a fund that tracks the Bloomberg U.S. Aggregate Bond Index, interest reinvested', '2026: down 1.47% (1.5%); 2025: up 7.19% (7.2%); two similar funds: down 1.38% and 1.59% in 2026, up 7.08% and 7.24% in 2025', 'TotalRealReturns (fund prices with dividends reinvested, not adjusted for inflation, through December 31, 2026)', 'https://totalrealreturns.com/n/AGG,BIL,SGOV,GLD,IAU,GLDM,SPY,VOO'),
 f('10-year Treasury yield', '4.18% (4.2%) at the end of 2025; 5.21% (5.2%) at the end of 2026', 'StockTitan, December 31, 2026; Yahoo Finance: up 104 basis points in 2026', 'https://www.stocktitan.net/articles/stock-market-today-live-december-31-2026'),
 f('National average savings account rate', 'monthly 0.37% to 0.43% in 2026, average 0.39% a year; 2025 average 0.40%', 'FDIC national rate via FRED, series SNDR', 'https://fred.stlouisfed.org/series/SNDR'),
 f('Consumer prices', 'up 3.7% in the 12 months to November 2026 (released December 10, 2026); December figure due January 13, 2027', 'U.S. Bureau of Labor Statistics, CPI-U', 'https://www.bls.gov/news.release/cpi.nr0.htm'),
 f('Short-term Treasury bills, 2026', 'about 3.74% to 3.80%: $1,037 to $1,038', 'TotalRealReturns (two Treasury bill funds)', 'https://totalrealreturns.com/n/AGG,BIL,SGOV,GLD,IAU,GLDM,SPY,VOO'),
 f('Gold funds and S&P 500 funds after their fees, 2026', 'gold funds down 17.52%, 17.37% and 17.31%; S&P 500 funds up 7.26% and 7.29%', 'TotalRealReturns (three gold funds, two S&P 500 funds)', 'https://totalrealreturns.com/n/AGG,BIL,SGOV,GLD,IAU,GLDM,SPY,VOO'),
 f('High-yield savings accounts, 2026', 'at least 4.00% (December 21, 2026); up to 4.20% (August 20, 2026)', 'FinanceBuzz; Kiplinger, Are High-Yield Savings Accounts Still Outpacing Inflation', 'https://financebuzz.com/news/fed-raised-rates-twice-national-average-savings'),
 f('Why people hold more than one kind', 'People invest in various asset classes in the hope that if one is losing money, the others make up for those losses', 'Investor.gov (U.S. Securities and Exchange Commission), Asset Allocation', 'https://www.investor.gov/index.php/introduction-investing/getting-started/asset-allocation')]
c = lambda expr, expect, why: dict(expr=expr, expect=expect, why=why)
spec['checks'] = [c('round(1000 * 1.0738)', 1074, 'stocks, 2026'), c('round(1000 * .9853)', 985, 'bonds, 2026'), c('round(1000 * 3596.70 / 4341.10)', 829, 'gold, 2026'), c('round(1000 - 1000 * 3596.70 / 4341.10)', 171, 'gold lost'), c('round(1000 * (1 + .003867))', 1004, 'savings, 2026 (average of the 12 monthly rates)'), c('round(1000 * 1.037)', 1037, 'to stand still'),
 c('round(1000 * 1.0738) - 1000', 74, 'stocks gained'), c('1000 - round(1000 * .9853)', 15, 'bonds lost'), c('round(1000 * (1 + .003867)) - 1000', 4, 'savings gained'),
 c('round(1000 * 1.6437)', 1644, 'gold, end of 2025'), c('round(1000 * 1.1788)', 1179, 'stocks, end of 2025'), c('round(1000 * 1.0719)', 1072, 'bonds, end of 2025'), c('round(1000 * 1.6437 * 3596.70 / 4341.10)', 1362, 'gold, two years'), c('round(1000 * 1.6437 * 3596.70 / 4341.10 / 10) * 10', 1360, 'gold, two years, as spoken'), c('round(1000 * 1.1788 * 1.0738)', 1266, 'stocks, two years'), c('round(1000 * 1.0719 * .9853)', 1056, 'bonds, two years'), c('round(1000 * 1.00401 * 1.003867)', 1008, 'savings, two years'),
 c('round((1073.8 + 828.52 + 985.3 + 1003.87) / 4)', 973, 'even mix, 2026'), c('round((1265.8 + 1361.84 + 1056.14 + 1007.9) / 4)', 1173, 'even mix, two years'), c('round(1000 * (1 - .1752))', 825, 'gold fund A, 2026'), c('round(1000 * (1 - .1737))', 826, 'gold fund B, 2026'), c('round(1000 * (1 - .1731))', 827, 'gold fund C, 2026'), c('round(1000 * 1.04)', 1040, 'high-yield savings at 4% all year'), c('round(1000 * 1.0374)', 1037, 'Treasury bill fund A'), c('round(1000 * 1.0380)', 1038, 'Treasury bill fund B'), c('round(1000 * 1.0726)', 1073, 'S&P 500 fund, 2026'), c('round(64.37)', 64, 'gold, 2025, as spoken'), c('round(64.37 * 10) / 10', 64.4, 'gold, 2025'), c('round(17.88 * 10) / 10', 17.9, 'stocks, 2025'), c('round(7.38 * 10) / 10', 7.4, 'stocks, 2026'), c('round(.387 * 10) / 10', .4, 'savings, 2025 and 2026'), c('round(1 * 3596.70 / 4341.10 * 10000) / 10000', .8285, 'gold factor, 2026')]
spec['allowed_numbers'] = [dict(n=n, why=w) for n, w in [(20, 'dollars per coin'), (250, '$1,000 split four ways'), (1, 'rank; January 1; countdown'), (2, 'rank; countdown'), (3, 'rank; countdown'), (4, 'rank'), (10, '10-year yield'), (12, '12 months'), (13, 'January 13'), (31, 'December 31'), (2024, 'year'), (2025, 'year'), (2026, 'year'), (2027, 'year'), (2013, 'year'), (500, 'S&P 500'), (18882, 'vidIQ searches'), (52, 'vidIQ competition'), (51, 'vidIQ competition'), (3.96, 'vidIQ searches, millions'), (75, 'vidIQ credits before'), (70, 'vidIQ credits after'), (5, 'vidIQ credits used'), (1.6437, 'gold factor, 2025'), (0.39, 'savings rate'), (1000, 'start'), (100, 'vidIQ competition scale'), (200002623, 'part of a source link'), (359670, 'part of a source link'), (1714, 'part of a source link'), (123120261, 'part of a source link'), (7, 'part of a source link: prices up 3-7 percent'), (0, 'part of a source link (nr0)')]]
spec['thumbnail'] = {'image': 'drawn by scene/main.js thumb(): four worried game pieces on four equal stacks, a red arrow above them', 'lines': ['WHICH ONE', 'LOST $171', 'IN 2026?', 'STOCKS', 'GOLD', 'BONDS', 'SAVINGS'], 'size': 'vertical cover'}
# ---------- post text
desc = """Stocks, gold, bonds or savings: one of these turned $1,000 into $829 in 2026. Pick one before the answers come.

WHAT $1,000 BECAME IN 2026 (December 31, 2025 to December 31, 2026)
• Stocks: $1,074 (S&P 500 with dividends, +7.4%)
• Average savings account: $1,004 (FDIC national average, about 0.39% a year)
• Bonds: about $985 (a fund that tracks the Bloomberg U.S. Aggregate Bond Index, interest included, -1.5%)
• Gold: $829 (Comex futures, -17.1%), its worst year since 2013
• To stand still: about $1,037. Consumer prices rose 3.7% in the 12 months to November 2026. The December number comes out on January 13, 2027.
Of these four, only stocks cleared that line. Not in the video: high-yield savings accounts paid around 4%, which is about $1,040 if the rate held all year, and short-term Treasury bills made about $1,037 to $1,038, roughly level with prices.

START ONE YEAR EARLIER (December 31, 2024 to December 31, 2026)
• Gold: $1,362 (+64.4% in 2025, then -17.1%)
• Stocks: $1,266 (+17.9%, then +7.4%)
• Bonds: $1,056 (+7.2%, then -1.5%)
• Average savings account: $1,008
The winner of 2025 came in last in 2026. That is history, not a forecast, and two years is still a short time.

HOW THE MATH WORKS
Multiply $1,000 by 1 plus each year's return. Gold: 1,000 x 1.6437 x 0.8285 = $1,362. Nothing is taken off for taxes, trading costs or, for stocks and gold, fund fees. After their fees, gold funds ended 2026 at about $825 to $827 and S&P 500 funds at about $1,073. An even $250 in each of the four ended 2026 at about $973. Started one year earlier and left alone, it ended at about $1,173: never the best, never the worst.

WHY BONDS FELL
When interest rates rise, older bonds that pay less are worth less. The 10-year Treasury yield went from about 4.2% at the end of 2025 to about 5.2% at the end of 2026.

TO SCALE: every coin is $20, and within each scene the stacks have their exact heights. In the two-year part the coins are drawn thinner so the tall stacks fit.

What did you pick? One word 👇

#Investing #StockMarket #Gold #PersonalFinance #MoneyScope

Sources:
S&P 500 total returns: https://www.slickcharts.com/sp500/returns
Gold, end of 2025: https://finance.yahoo.com/news/precious-metals-q4-2025-prospects-200002623.html
Gold, end of 2026: https://www.el-fondo.com/en/news/gold-closes-at-359670-but-ends-2026-down-1714 and https://www.bullionvault.com/gold-news/gold-price-news/gold-silver-price-2026-123120261
Bond, Treasury bill, gold and S&P 500 funds, payouts reinvested, not adjusted for inflation: https://totalrealreturns.com/n/AGG,BIL,SGOV,GLD,IAU,GLDM,SPY,VOO
Average savings rate: FDIC via https://fred.stlouisfed.org/series/SNDR
High-yield savings rates: https://financebuzz.com/news/fed-raised-rates-twice-national-average-savings
Prices: U.S. Bureau of Labor Statistics, https://www.bls.gov/opub/ted/2026/consumer-prices-up-3-7-percent-over-the-year-ended-november-2026.htm
10-year yield: https://www.stocktitan.net/articles/stock-market-today-live-december-31-2026
Why many people own more than one kind: https://www.investor.gov/index.php/introduction-investing/getting-started/asset-allocation

Past results do not tell you future results. Not financial advice."""
tik = """One of these lost $171 in 2026: stocks, gold, bonds or savings 💸 Pick one before the answers come.

Each started the year with $1,000. Only one of them beat prices (up 3.7% in the 12 months to November 2026, BLS). Then start the clock one year earlier, and the loser finishes first.

What did you pick? One word 👇

▶ More money math on YouTube: search "MoneyScope" 💸

#moneytok #personalfinance #moneyscope #investing #gold

Sources: S&P 500 with dividends, Comex gold futures, a U.S. bond index fund and the FDIC average savings rate, 2025 and 2026. Past results, not a forecast.

Not financial advice."""
vid = "one lookup, 5 credits, about 70 left. \"Best investments for 2027\" gets 18,882 U.S. searches a month (competition 52 of 100) and \"stock market\" 3.96 million (51), so people are looking for exactly this at New Year, but a forecast is off limits here. The video answers it with what already happened and says nobody knows 2027."
spec['metadata'] = dict(youtube_title='Stocks, Gold, Bonds or Savings: Which One LOST $171 in 2026?', pinned_comment='What did you pick: STOCKS, GOLD, BONDS or SAVINGS? One word 👇', using_vidiq=vid,
  youtube_tags=['stock market 2026', 'gold price 2026', 'stocks vs gold', 'stocks vs bonds', 'investment returns 2026', 'investing for beginners', 'how to invest money', 'savings account', 'inflation', 'personal finance', 's&p 500', 'bonds explained', 'diversification', 'investing 2027', 'moneyscope'],
  hashtags='#Investing #StockMarket #Gold #PersonalFinance #MoneyScope', description=desc, tiktok_caption=tik)
md = spec['metadata']; assert len(md['youtube_title']) <= 70 and len(desc.encode()) <= 4900 and len(tik) <= 2200, (len(md['youtube_title']), len(desc.encode()), len(tik)); assert sum(len(t) + 1 for t in md['youtube_tags']) <= 480; assert desc.endswith('Not financial advice.') and tik.endswith('Not financial advice.')
json.dump(spec, open(f'{H}/spec.json', 'w'), indent=1, ensure_ascii=False)
open(f'{H}/copy.md', 'w').write(f"# Post text, 2027-01-01\n\n## YouTube title ({len(md['youtube_title'])} characters)\n{md['youtube_title']}\n\n## YouTube tags\n{', '.join(md['youtube_tags'])}\n\n## YouTube description ({len(desc.encode())} bytes)\n```\n{desc}\n```\n\n## TikTok caption ({len(tik)} characters)\n```\n{tik}\n```\n\n## Pinned comment (Michael posts and pins it by hand)\n{md['pinned_comment']}\n\n## Thumbnail\n`thumbnail.jpg`, 1080x1920: four worried game pieces on four equal stacks of coins under a red arrow; WHICH ONE / LOST $171 / IN 2026?\n")
ph = [l for l in open(f'{H}/build/phonemes.txt').read().split('\n')]; tm = lambda t: f'{int(t) // 60}:{t % 60:05.2f}'
o = ['# Script for the fact-check: every spoken line, its caption and its start time', '']
for i, (s, l) in enumerate(zip(spec['sentences'], TL['lines'])): o += [f"**{i}. {tm(l['start'])}** {s['say']}", f"- caption: {s['caption']}", '']
open(f'{H}/script_for_check.md', 'w').write('\n'.join(o) + '\nPhonemes (what the voice engine was told to say), one line per sentence:\n```\n' + '\n'.join(ph).strip() + '\n```\n')
print('title', len(md['youtube_title']), '| description bytes', len(desc.encode()), '| TikTok', len(tik), '| tags', sum(len(t) + 1 for t in md['youtube_tags']))
