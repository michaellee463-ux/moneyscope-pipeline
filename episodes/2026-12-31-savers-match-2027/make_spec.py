#!/usr/bin/env python3
"""Adds everything but the sentences to spec.json: scenes (every text on screen, read from build/text_audit.json), facts, checks, allowed numbers, title and post text; writes copy.md and script_for_check.md.
Run after script.py, `render.js audit` and research/match_math.py. Then: python3 pipeline/verify.py <episode>"""
import contextlib, importlib.util, io, json, os, re
H = os.path.dirname(os.path.abspath(__file__)); spec = json.load(open(f'{H}/spec.json')); TL = json.load(open(f'{H}/build/timeline.json'))
sp = importlib.util.spec_from_file_location('match_math', f'{H}/research/match_math.py'); M = importlib.util.module_from_spec(sp)
with contextlib.redirect_stdout(io.StringIO()): sp.loader.exec_module(M)   # recomputes results.json and re-checks the two IRS examples
R = json.load(open(f'{H}/research/results.json')); assert R['one_match_at_65'] == {'5%': 7040, '7%': 14974, '9%': 31409} and R['ten_matches_at_65'] == {'5%': 57079, '7%': 112537, '9%': 219717}
spec.update(slug='2026-12-31-savers-match-2027', renderer='web3d (three.js + canvas, pipeline/web3d)', series='Where Do You Rank?', status="Built 2026-12-31 for the Thursday Short (Claude's pick; the queue was empty). Posting details are in posted.md and runs/.", post_at_et='2026-12-31T16:00:00-05:00',
  topic="The federal Saver's Match that starts January 1, 2027: who gets the full $1,000 a year, who gets part, who gets zero? (Claude's pick.) Angle: place yourself on to-scale income gauges in one word.")
# ---------- every text on screen, by chapter; the income/match counter is checked against the IRS formula frame by frame
rows = json.load(open(f'{H}/build/text_audit.json')); seen = {}; pairs = 0; STOPS = {'$0', '$20,500', '$35,500', '$41,000', '$71,000', '$1,000'}
for r in rows:
    it = [i['s'] for i in r['items'] if i['g'] == 'p' and i['s'].startswith('$')]; pt = [i['s'] for i in r['items'] if i['g'].startswith('pt')]
    if len(it) == 2 and pt:
        inc, m = (float(x[1:].replace(',', '')) for x in it); assert round(M.match(inc, 2000, 'married filing jointly' if pt[0].startswith('MARRIED') else 'single')) == m, (r['t'], it); pairs += 1
    for i in r['items']:
        if i['g'] != 'chrome' and not (i['g'] == 'p' and i['s'].startswith('$') and i['s'] not in STOPS): seen.setdefault((i['g'], i['s']), r['t'])
ch = TL['chapters']; spec['scenes'] = [{'id': c['title'], 't0': c['t'], 'texts': []} for c in ch]
for (g, s), t in seen.items(): spec['scenes'][max(i for i, c in enumerate(ch) if t >= c['t'] - .3 or i == 0)]['texts'].append(s)
print('texts on screen:', len(seen), '| income/match counter pairs checked against the IRS formula:', pairs)
# ---------- facts
IR, IU = "IRS, Saver's Match page (read Dec 31, 2026)", 'https://www.irs.gov/credits-deductions/savers-match'; NO, NU = 'IRS Notice 2026-48, Internal Revenue Bulletin 2026-35', 'https://www.irs.gov/irb/2026-35_IRB'
MS, MU = 'MoneyScope calculation (research/match_math.py)', 'https://github.com/michaellee463-ux/moneyscope-pipeline/blob/main/episodes/2026-12-31-savers-match-2027/research/match_math.py'
f = lambda claim, value, source, url: dict(claim=claim, value=value, source=source, url=url)
spec['facts'] = [
 f("Saver's Match: size", '50% of up to $2,000 of retirement savings a year, so up to $1,000 per person per year (50 cents for every dollar); starts with contributions made from January 1, 2027', IR, IU),
 f('2027 income limits (modified adjusted gross income)', 'single or married filing separately: full up to $20,500, zero from $35,500; head of household: full up to $30,750, zero from $53,250; married filing jointly or surviving spouse: full up to $41,000, zero from $71,000', IR, IU),
 f('Who is out', 'anyone under 18 at the end of the year, full-time students, people claimed as a dependent, nonresident aliens', IR, IU),
 f('It is paid even if you owe no income tax', 'you can qualify even if you owe $0 in tax', IR, IU),
 f('How to claim it', 'with the 2027 tax return, filed in 2028, on Form 8880-A; it is paid into a retirement plan or IRA that accepts it', IR, IU),
 f('Phase-out between the limits', '50% falls in whole percentage points; IRS examples: single, $30,000 income, $1,500 saved = 19% = $285; married filing jointly, $63,000, one spouse saves $1,000 and the other $2,000 = 14% = $140 and $280', NO, NU),
 f('Small print', "a match under $100 can be taken as a refundable credit; Roth IRA savings count but the match can't be paid directly into a Roth IRA; withdrawals can shrink the match; plans choose whether to accept it", NO, NU),
 f('Workers who would qualify for the full match, and how many of them have an account that can take it', '15.1 million and 3.5 million (about 15 million; 23%); SIPP 2024 survey, which covers 2023, incomes not adjusted to 2027', 'Economic Innovation Group (Benjamin Glasner), April 30, 2026, from the Census survey SIPP 2024', 'https://agglomerations.eig.org/p/fixing-the-us-retirement-system-a'),
 f('One $1,000 match at 25, value at 65 (40 years), before inflation, taxes and fees', 'at 5%: $7,040; at 7%: $14,974 (about $15,000); at 9%: $31,409; at 7% by age 35, 45, 55, 65: $1,967, $3,870, $7,612, $14,974', MS, MU),
 f('Ten $1,000 matches at ages 25 to 34, value at 65', 'at 5%: $57,079; at 7%: $112,537 (about $112,000); at 9%: $219,717; $112,537 in 40 years at 3% inflation buys what $34,499 buys today', MS, MU)]
c = lambda expr, expect, why: dict(expr=expr, expect=expect, why=why)
spec['checks'] = [c('2000 * 50 / 100', 1000, 'the full match'), c('round(1000 * 1.07 ** 40)', 14974, 'one match, 40 years at 7%'), c('round(1000 * 1.05 ** 40)', 7040, 'at 5%'), c('round(1000 * 1.09 ** 40)', 31409, 'at 9%'),
 c('round(1000 * 1.07 ** 31 * (1.07 ** 10 - 1) / .07)', 112537, 'ten matches at ages 25 to 34, value at 65, 7%'), c('round(1000 * 1.05 ** 31 * (1.05 ** 10 - 1) / .05)', 57079, 'at 5%'), c('round(1000 * 1.09 ** 31 * (1.09 ** 10 - 1) / .09)', 219717, 'at 9%'),
 c('round(1000 * 1.07 ** 10)', 1967, 'one match at 35'), c('round(1000 * 1.07 ** 20)', 3870, 'at 45'), c('round(1000 * 1.07 ** 30)', 7612, 'at 55'), c('round(112537 / 1.03 ** 40)', 34499, "in today's money at 3% inflation"),
 c('50 - int(50 * (28000 - 20500) / 15000)', 25, 'single, $28,000: percent'), c('2000 * 25 / 100', 500, 'single, $28,000, saves $2,000'), c('round(35 / 151 * 100)', 23, '35 of 151 figures lit'), c('round(3.5 / 15.1 * 100)', 23, '3.5 of 15.1 million'), c('100 * 20', 2000, '20 gold coins of $100'), c('100 * 10', 1000, '10 green coins of $100'), c('151 * 100000 / 1000000', 15.1, '151 figures of 100,000 workers')]
al = lambda n, why: dict(n=n, why=why); spec['allowed_numbers'] = [al(n, w) for n, w in [(401, '401(k)'), (403, '403(b)'), (457, '457(b)'), (8880, 'Form 8880-A'), (1, 'January 1; step 1; 1 coin; 1 figure'), (2, 'step 2'), (3, 'step 3; 3% inflation example'), (18, 'age 18'), (25, 'age 25'), (34, 'age 34'), (35, 'age 35'), (45, 'age 45'), (55, 'age 55'), (65, 'age 65'), (100000, 'workers per figure'), (100, 'dollars per coin; $100 rule'), (2026, 'year'), (2027, 'year'), (2028, 'year'), (48, 'Notice 2026-48'), (2023, 'survey year'), (2024, 'SIPP survey'), (28000, 'example income'), (40, 'years from 25 to 65'),
 (24154, 'vidIQ searches'), (15772, 'vidIQ searches'), (40628, 'vidIQ searches'), (19, 'vidIQ competition'), (71, 'vidIQ overall score'), (15, 'vidIQ competition'), (90, 'vidIQ credits'), (85, 'vidIQ credits'), (5, 'vidIQ credits used'), (70.5, 'vidIQ growth')]]
spec['thumbnail'] = {'image': 'drawn by scene/main.js thumb(): the Treasury feeding a glass piggy bank', 'lines': ['WHO GETS', '$1,000', 'A YEAR?', 'NEW: STARTS JAN 1, 2027'], 'size': 'vertical cover'}
# ---------- post text
desc = """Starting January 1, 2027, the federal Saver's Match adds up to $1,000 a year to your retirement savings: 50 cents for every dollar you save, on up to $2,000. Who gets the FULL $1,000, who gets PART, and who gets ZERO?

2027 income limits (modified adjusted gross income):
• Single, or married filing separately: full match up to $20,500, less above that, zero from $35,500
• Head of household: full match up to $30,750, zero from $53,250
• Married filing jointly, or qualifying surviving spouse: full match up to $41,000, zero from $71,000. Each spouse can get up to $1,000 on their own savings.
In between, the 50% shrinks step by step. Example: single, $28,000 income, $2,000 saved = 25% = $500.

Who can't get it: anyone under 18 at the end of the year, full-time students (full-time in any 5 months of the year), people claimed as a dependent, and most nonresident aliens.

How to get it:
1. Save in 2027, in a 401(k), a 403(b), a governmental 457(b), a traditional IRA or a Roth IRA. Savings for 2026 don't count, so tell your IRA company that money you add in early 2027 is for 2027.
2. File your 2027 tax return in 2028 with Form 8880-A, even if you owe no income tax.
3. After you file, the Treasury pays the match into a retirement account that accepts it, not to you in cash. So the first matches arrive in 2028.

The small print:
• Workplace plans and IRA companies can choose whether to accept the match, so ask yours. If yours says no, your savings there still count: the match can go to another account that accepts it.
• Roth IRA savings count, but the match can't be paid directly into a Roth IRA.
• A match under $100 can be taken as a tax credit instead.
• Taking money out of retirement accounts can shrink the match.
• It replaces the old Saver's Credit for retirement savings from 2027.

15.1 million and 3.5 million: Economic Innovation Group estimate for U.S. workers 18 and older who are not dependents or full-time students, from the Census Bureau's 2024 SIPP survey, which covers 2023 (incomes not adjusted to 2027; the author gives reasons the counts could be too high or too low). "An account that can take it" = a 401(k), 403(b), Thrift Savings Plan, traditional IRA or Keogh.

The growth examples: one $1,000 match at 25 grows to $14,974 at 65 at 7% a year ($7,040 at 5%, $31,409 at 9%). Ten matches at ages 25 to 34 grow to $112,537 ($57,079 at 5%, $219,717 at 9%). These rates are examples, not guaranteed, and before inflation, taxes and fees. With 3% inflation, $112,537 in 40 years buys what about $34,499 buys today.

Where do you land: FULL, PART or ZERO? Comment one word 👇

#SaversMatch #PersonalFinance #Retirement #401k #MoneyScope

Sources:
IRS, Saver's Match: https://www.irs.gov/credits-deductions/savers-match
IRS Notice 2026-48: https://www.irs.gov/irb/2026-35_IRB
IRS, December 3, 2026: https://www.irs.gov/newsroom/irs-reminder-savers-match-begins-in-2027
Economic Innovation Group, April 30, 2026: https://agglomerations.eig.org/p/fixing-the-us-retirement-system-a
Growth: MoneyScope calculation.

Not financial advice."""
spec['allowed_numbers'] += [al(30, 'April 30, 2026')]
tik = """Starting January 1, 2027, the government will add up to $1,000 a year to your retirement savings 💸 It's called the Saver's Match: 50 cents for every dollar you save in a 401(k) or an IRA, on up to $2,000.

Where do you land? (2027 income)
🟢 FULL: single up to $20,500, head of household up to $30,750, married filing jointly up to $41,000
🟡 PART: anything in between
🔴 ZERO: single from $35,500, head of household from $53,250, married filing jointly from $71,000

Comment one word: FULL, PART or ZERO 👇

▶ More money math on YouTube: search "MoneyScope" 💸

#moneytok #personalfinance #moneyscope #saversmatch #retirement #401k

You claim it with your 2027 tax return, so the first matches arrive in 2028. Full-time students, dependents and anyone under 18 can't get it. Growth rates in the video are examples, not guaranteed.

Source: IRS.gov (Saver's Match page, Notice 2026-48) and Economic Innovation Group (April 2026).

Not financial advice."""
vid = "vidIQ had 90 credits before this video's one keyword lookup and 85 after it. \"Saver's match\" gets 24,154 U.S. searches a month with a competition score of only 19 out of 100 (overall 71), \"saver's match 2027\" gets 15,772 (competition 15), and \"401k match\" gets 40,628 and is up 70.5%. So the title starts with \"Saver's Match 2027\", and the same phrase is in the first line of the description, the tags and the first seconds of the video."
spec['metadata'] = dict(youtube_title="Saver's Match 2027: Who Gets $1,000 a Year From the Government?", pinned_comment='Where do you land: FULL, PART or ZERO? One word 👇', using_vidiq=vid,
  youtube_tags=["saver's match", "saver's match 2027", 'savers match 2027', '401k match', 'government match', 'retirement savings', 'roth ira', 'ira', '401k', 'personal finance', 'retirement planning', "saver's credit", 'tax changes 2027', 'money 2027', 'moneyscope'],
  hashtags='#SaversMatch #PersonalFinance #Retirement #401k #MoneyScope', description=desc, tiktok_caption=tik)
md = spec['metadata']; assert len(md['youtube_title']) <= 70 and len(desc.encode()) <= 4900 and len(tik) <= 2200, (len(md['youtube_title']), len(desc.encode()), len(tik)); assert sum(len(t) + 1 for t in md['youtube_tags']) <= 480
json.dump(spec, open(f'{H}/spec.json', 'w'), indent=1, ensure_ascii=False)
open(f'{H}/copy.md', 'w').write(f"# Post text, 2026-12-31\n\n## YouTube title ({len(md['youtube_title'])} characters)\n{md['youtube_title']}\n\n## YouTube tags\n{', '.join(md['youtube_tags'])}\n\n## YouTube description ({len(desc.encode())} bytes)\n```\n{desc}\n```\n\n## TikTok caption ({len(tik)} characters)\n```\n{tik}\n```\n\n## Pinned comment (Michael posts and pins it by hand)\n{md['pinned_comment']}\n\n## Thumbnail\n`thumbnail.jpg`, 1080x1920: the Treasury feeding a glass piggy bank; WHO GETS / $1,000 / A YEAR? / NEW: STARTS JAN 1, 2027.\n")
ph = [l for l in open(f'{H}/build/phonemes.txt').read().split('\n')]; tm = lambda t: f'{int(t) // 60}:{t % 60:05.2f}'
out = ['# Script for the fact-check: every spoken line, its caption and its start time', '']
for i, (s, l) in enumerate(zip(spec['sentences'], TL['lines'])): out += [f"**{i}. {tm(l['start'])}** {s['say']}", f"- caption: {s['caption']}", '']
open(f'{H}/script_for_check.md', 'w').write('\n'.join(out) + '\nPhonemes (what the voice engine was told to say), one line per sentence:\n```\n' + '\n'.join(ph).strip() + '\n```\n')
print('title', len(md['youtube_title']), '| description bytes', len(desc.encode()), '| TikTok', len(tik), '| tags', sum(len(t) + 1 for t in md['youtube_tags']))
