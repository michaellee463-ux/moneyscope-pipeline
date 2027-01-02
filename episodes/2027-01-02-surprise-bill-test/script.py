#!/usr/bin/env python3
"""The narration: (kind, spoken words, caption). Writes the "sentences" and "chapters" of spec.json."""
import json, os
H = os.path.dirname(os.path.abspath(__file__)); L = [
('hook', "Half of these one hundred Americans are about to be knocked out by one bill.", "Half of these 100 Americans are about to be knocked out by one bill."),
('normal', "The rule is simple: pay it right now, using only your savings.", None),
('normal', "Bill one: a hundred dollars, and eighteen people are already out.", "Bill one: $100, and 18 people are already out."),
('normal', "Five hundred dollars: twelve more go down, and seventy are still standing.", "$500: 12 more go down, and 70 are still standing."),
('normal', "One thousand dollars: sixty-one left.", "$1,000: 61 left."),
('reveal', "Two thousand dollars, and there it is: half the room is gone.", "$2,000, and there it is: half the room is gone."),
('normal', "One last bill: five thousand dollars.", "One last bill: $5,000."),
('reveal', "Only thirty-eight out of a hundred are still standing.", "Only 38 out of 100 are still standing."),
('question', "Which bill knocked you out?", None),
('normal', "This isn't a guess: the Federal Reserve asked about sixty-five hundred adults in October twenty twenty-five.", "This isn't a guess: the Federal Reserve asked about 6,500 adults in October 2025."),
('normal', "And surprise bills are normal: in one year, fifty-nine percent of adults got at least one big one.", "And surprise bills are normal: in one year, 59% of adults got at least one big one."),
('normal', "Most often, it was the car: a major repair, or a replacement.", None),
('normal', "So here's one way back up, with an example of twenty-five dollars a week.", "So here's one way back up, with an example of $25 a week."),
('normal', "After twenty weeks, you can take the five-hundred-dollar hit.", "After 20 weeks, you can take the $500 hit."),
('normal', "After forty, the thousand.", "After 40, the $1,000."),
('reveal', "And in about a year and a half, the two thousand, where half the room went down.", "And in about a year and a half, the $2,000, where half the room went down."),
('last', "Tell me the bill that knocked you out, just the number, and follow MoneyScope for money math you can see.", None),
]
CH = [('100 people, one rule', 0), ('The bills', 2), ('Which one got you?', 8), ('Where the numbers come from', 9), ('The way back up', 12), ('Your number', 16)]
if __name__ == '__main__':
    p = f'{H}/spec.json'; s = json.load(open(p)) if os.path.exists(p) else {}
    s['sentences'] = [{'say': a, 'caption': c or a, 'kind': 'normal' if k == 'last' else k} for k, a, c in L]; s['chapters'] = [{'title': t, 'start_sentence': i} for t, i in CH]
    json.dump(s, open(p, 'w'), indent=1, ensure_ascii=False); print(len(L), 'sentences,', sum(len(a.split()) for _, a, _ in L), 'words')
