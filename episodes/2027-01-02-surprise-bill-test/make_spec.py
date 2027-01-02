#!/usr/bin/env python3
"""Adds everything but the sentences to spec.json: scenes (every text on screen, read from build/text_audit.json), facts, checks, allowed numbers, title and post text; writes copy.md and script_for_check.md.
Run after script.py, `render.js audit` and research/bill_math.py. Then: python3 pipeline/verify.py <episode>"""
import importlib.util, json, os, re
H = os.path.dirname(os.path.abspath(__file__)); spec = json.load(open(f'{H}/spec.json')); TL = json.load(open(f'{H}/build/timeline.json'))
sp = importlib.util.spec_from_file_location('bill_math', f'{H}/research/bill_math.py'); M = importlib.util.module_from_spec(sp); sp.loader.exec_module(M); R = M.R   # runs the asserts again
assert json.load(open(f'{H}/research/results.json')) == json.loads(json.dumps(R))
spec.update(slug='2027-01-02-surprise-bill-test', renderer='web3d (three.js + canvas, pipeline/web3d)', series='One-off', status="Built 2027-01-02 for the Saturday Short (Claude's pick; the queue was empty). Posting details are in posted.md and runs/.", post_at_et='2027-01-02T16:00:00-05:00',
  topic="How many of 100 U.S. adults could pay a surprise bill of $100, $500, $1,000, $2,000 or $5,000 from savings alone, and how $25 a week gets you back up. (Claude's pick.) Angle: a knock-out game.")
# ---------- every text on screen, by chapter (numbers that count are kept at their first and last value only)
rows = json.load(open(f'{H}/build/text_audit.json')); seen = {}; runs = {}
for r in rows:
    for i in r['items']:
        if i['g'] in ('chrome', 'cap'): continue
        k = (i['g'], ''.join('#' if c.isdigit() else c for c in i['s'])); runs.setdefault(k, []).append((r['t'], i['s']))
keep = {'$100', '$500', '$1,000', '$2,000', '$5,000', '82', '70', '61', '50', '38', '59 OF 100', 'WEEK 20', 'WEEK 40', 'WEEK 80'}
for (g, _), v in runs.items():
    for t, s in v:
        if (re.fullmatch(r'\$[\d,]+|\d+|WEEK \d+|\d+ OF 100', s)) and s not in keep: continue   # a value while it is still counting
        seen.setdefault((g, s), t)
ch = TL['chapters']; spec['scenes'] = [{'id': c['title'], 't0': c['t'], 'texts': []} for c in ch]
for (g, s), t in seen.items(): spec['scenes'][max(i for i, c in enumerate(ch) if t >= c['t'] - .3 or i == 0)]['texts'].append(s)
print('texts on screen:', len(seen))
# ---------- facts
F1, U1 = 'Federal Reserve Board, Economic Well-Being of U.S. Households in 2025 (SHED, fielded October 17 to 28, 2025; published May 2026)', 'https://www.federalreserve.gov/publications/2026-economic-well-being-of-us-households-in-2025-savings-investments.htm'
U2, U3 = 'https://www.federalreserve.gov/publications/files/2025-report-economic-well-being-us-households-202605.pdf', 'https://www.federalreserve.gov/publications/files/2025-supplement-economic-well-being-us-households-202605.pdf'
f = lambda claim, value, source, url: dict(claim=claim, value=value, source=source, url=url)
spec['facts'] = [
 f('Largest emergency expense adults could handle right now using only savings (Table 26)', 'under $100: 18%; $100 to $499: 12%; $500 to $999: 9%; $1,000 to $1,999: 11%; $2,000 to $4,999: 12%; $5,000 or more: 38%', F1, U1),
 f('Respondents to that question (EF7A)', '6,481 adults, about 6,500', F1 + ', supplement', U3),
 f('At least one major unexpected expense in the prior 12 months', '59% of adults; major vehicle repair or replacement 30%, house or appliance repair 22%, medical 21%', F1, U2),
 f('Three months of expenses set aside', '55% of adults; 37% of ages 18 to 29, 71% of ages 60 and over', F1, U1),
 f('Hypothetical $400 expense', '63% would pay with cash or its equivalent, 12% could not pay by any means', F1, U1)]
c = lambda expr, expect, why: dict(expr=expr, expect=expect, why=why)
spec['checks'] = [c('100 - 18', 82, 'left after $100'), c('100 - 18 - 12', 70, 'left after $500'), c('100 - 18 - 12 - 9', 61, 'left after $1,000'), c('100 - 18 - 12 - 9 - 11', 50, 'left after $2,000'), c('100 - 18 - 12 - 9 - 11 - 12', 38, 'left after $5,000'), c('500 / 25', 20, 'weeks to $500'), c('1000 / 25', 40, 'weeks to $1,000'), c('2000 / 25', 80, 'weeks to $2,000'), c('round(80 / 52, 1)', 1.5, 'years')]
spec['allowed_numbers'] = [dict(n=n, why=w) for n, w in [(25, 'example dollars a week'), (1, 'coin; No. 1'), (100, '100 adults'), (2025, 'year'), (2026, 'year'), (2027, 'year'), (202605, 'part of a source link'), (400, 'Fed question'), (17, 'October 17'), (28, 'October 28'), (13, 'May 13'), (3, 'three months'), (344567, 'vidIQ searches'), (114, 'vidIQ growth'), (64, 'vidIQ competition'), (41210, 'vidIQ searches'), (37, 'vidIQ competition'), (5, 'vidIQ credits used; January 5'), (31, 'December 31'), (43, 'vidIQ credits after')]]
spec['thumbnail'] = {'image': 'drawn by scene/main.js thumb(): 100 game pieces, half of them knocked over, under a $2,000 surprise bill', 'lines': ['HALF ARE OUT', 'AT $2,000', 'WHERE ARE YOU?'], 'size': 'vertical cover'}
# ---------- post text
desc = """100 Americans get a surprise bill. The rule: pay it right now, using only your savings. Which bill knocks you out?

STILL STANDING OUT OF 100 U.S. ADULTS
• $100 bill: 82
• $500 bill: 70
• $1,000 bill: 61
• $2,000 bill: 50
• $5,000 bill: 38
Each bill is its own test; they are not added together.

WHERE THE NUMBERS COME FROM
The Federal Reserve asked adults in October 2025 for the largest emergency expense they could handle right now using only their savings. 6,481 people answered this version of the question. 18% said under $100, 12% said $100 to $499, 9% $500 to $999, 11% $1,000 to $1,999, 12% $2,000 to $4,999 and 38% $5,000 or more. Each piece in the video is 1 percent of adults.

SAVINGS ONLY
Being "out" here does not mean someone could not pay at all. Many people would use a credit card, a loan or family. In the same survey, 63% said they would cover a $400 expense with cash or its equivalent, and 12% could not pay it by any means. And 55% said they had three months of expenses set aside. That is more than the 50% who could handle $2,000 "right now", and the report suggests those two words may explain the gap. These are people's own answers, not their bank records.

SURPRISES ARE NORMAL
59% of adults had at least one major unexpected expense in the prior 12 months: major vehicle repair or replacement (30%), major house or appliance repair (22%), major medical expense (21%).

ONE WAY BACK UP (an example, not a recommendation)
$25 a week, no interest counted: $500 after 20 weeks, $1,000 after 40 weeks, $2,000 after 80 weeks, about a year and a half. Each coin in the stack is $25, and the stack is drawn to scale.

Which bill got you? Just the number 👇

#EmergencyFund #Savings #PersonalFinance #MoneyTips #MoneyScope

Sources (Federal Reserve Board, Economic Well-Being of U.S. Households in 2025, published May 2026):
Savings and the five bills, Table 26: """ + U1 + """
Unexpected expenses: """ + U2 + """
Question wording and number of answers: """ + U3 + """

Not financial advice."""
tik = """100 Americans get a surprise bill. Savings only. Which one knocks you out? 💸

Half are out at $2,000, and only 38 are still standing at $5,000 (Federal Reserve survey, October 2025).

Which bill got you? Just the number 👇

▶ More money math on YouTube: search "MoneyScope" 💸

#moneytok #personalfinance #moneyscope #emergencyfund #savings

Source: Federal Reserve, Economic Well-Being of U.S. Households in 2025.

Not financial advice."""
vid = '"emergency fund" gets 344,567 searches a month (competition 64) and jumped 114% on December 31; "how much emergency fund" 41,210 (37). One lookup, 5 credits, about 43 left. So the title starts with "Emergency Fund Test".'
spec['metadata'] = dict(youtube_title='Emergency Fund Test: Half of Us Are Out at $2,000. Are You?', pinned_comment='Which bill knocked you out: $100, $500, $1,000, $2,000 or $5,000? Or are you still standing? 👇', using_vidiq=vid,
  youtube_tags=['emergency fund', 'how much emergency fund', 'build emergency fund', 'savings', 'how to save money', 'average savings', 'emergency savings', 'personal finance', 'money tips', 'federal reserve survey', 'unexpected expenses', 'saving money 2027', 'budgeting', 'financial literacy', 'moneyscope'],
  hashtags='#EmergencyFund #Savings #PersonalFinance #MoneyTips #MoneyScope', description=desc, tiktok_caption=tik)
md = spec['metadata']; assert len(md['youtube_title']) <= 70 and len(desc.encode()) <= 4900 and len(tik) <= 2200, (len(md['youtube_title']), len(desc.encode()), len(tik)); assert sum(len(t) + 1 for t in md['youtube_tags']) <= 480; assert desc.endswith('Not financial advice.') and tik.endswith('Not financial advice.')
json.dump(spec, open(f'{H}/spec.json', 'w'), indent=1, ensure_ascii=False)
open(f'{H}/copy.md', 'w').write(f"# Post text, 2027-01-02\n\n## YouTube title ({len(md['youtube_title'])} characters)\n{md['youtube_title']}\n\n## YouTube tags\n{', '.join(md['youtube_tags'])}\n\n## YouTube description ({len(desc.encode())} bytes)\n```\n{desc}\n```\n\n## TikTok caption ({len(tik)} characters)\n```\n{tik}\n```\n\n## Pinned comment (Michael posts and pins it by hand)\n{md['pinned_comment']}\n\n## Thumbnail\n`thumbnail.jpg`, 1080x1920: 100 game pieces, half of them knocked over, under a $2,000 surprise bill; HALF ARE OUT / AT $2,000 / WHERE ARE YOU?\n")
ph = [l for l in open(f'{H}/build/phonemes.txt').read().split('\n')]; tm = lambda t: f'{int(t) // 60}:{t % 60:05.2f}'
o = ['# Script for the fact-check: every spoken line, its caption and its start time', '']
for i, (s, l) in enumerate(zip(spec['sentences'], TL['lines'])): o += [f"**{i}. {tm(l['start'])}** {s['say']}", f"- caption: {s['caption']}", '']
open(f'{H}/script_for_check.md', 'w').write('\n'.join(o) + '\nPhonemes (what the voice engine was told to say), one line per sentence:\n```\n' + '\n'.join(ph).strip() + '\n```\n')
print('title', len(md['youtube_title']), '| description bytes', len(desc.encode()), '| TikTok', len(tik), '| tags', sum(len(t) + 1 for t in md['youtube_tags']))
