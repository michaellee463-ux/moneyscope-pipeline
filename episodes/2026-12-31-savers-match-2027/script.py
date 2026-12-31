#!/usr/bin/env python3
"""The narration: (kind, spoken words, caption). Writes the "sentences" and "chapters" of spec.json."""
import json, os
H = os.path.dirname(os.path.abspath(__file__)); L = [
('hook', "Starting January first, the government will add up to one thousand dollars a year to your retirement savings.", "Starting January 1, the government will add up to $1,000 a year to your retirement savings."),
('question', "Who gets the full thousand, and who gets zero?", "Who gets the full $1,000, and who gets zero?"),
('normal', "It's called the Saver's Match: for every dollar you put into a four oh one k or an IRA, you get fifty cents.", "It's called the Saver's Match: for every dollar you put into a 401(k) or an IRA, you get 50 cents."),
('normal', "Save two thousand, and the match is one thousand, even if you owe no income tax.", "Save $2,000, and the match is $1,000, even if you owe no income tax."),
('question', "Where do you land?", None),
('normal', "Single people get all of it up to twenty thousand five hundred dollars of income, and nothing from thirty-five thousand five hundred.", "Single people get all of it up to $20,500 of income, and nothing from $35,500."),
('normal', "Married couples get all of it up to forty-one thousand, and nothing from seventy-one thousand.", "Married couples get all of it up to $41,000, and nothing from $71,000."),
('normal', "Full-time students, dependents, and anyone under eighteen are out.", "Full-time students, dependents, and anyone under 18 are out."),
('reveal', "About fifteen million workers would qualify for all of it, but only three and a half million have an account that can take it.", "About 15 million workers would qualify for all of it, but only 3.5 million have an account that can take it."),
('normal', "One match at age twenty-five, growing seven percent a year, is about fifteen thousand dollars at sixty-five.", "One match at age 25, growing 7% a year, is about $15,000 at 65."),
('reveal', "Ten of them in a row: about one hundred twelve thousand.", "Ten of them in a row: about $112,000."),
('normal', "To get it, save in twenty twenty-seven, and file Form eight eight eight zero eh with your taxes in twenty twenty-eight.", "To get it, save in 2027, and file Form 8880-A with your taxes in 2028."),
('question', "Where do you land: full, part, or zero?", None),
('last', "Tell me below, and follow MoneyScope for money math you can see.", None),
]
CH = [('The new $1,000 match', 0), ('How it works', 2), ('Where do you land?', 4), ('The catch', 8), ('What it can grow to', 9), ('How to get it', 11)]
if __name__ == '__main__':
    p = f'{H}/spec.json'; s = json.load(open(p)) if os.path.exists(p) else {}
    s['sentences'] = [{'say': a, 'caption': c or a, 'kind': 'normal' if k == 'last' else k} for k, a, c in L]; s['chapters'] = [{'title': t, 'start_sentence': i} for t, i in CH]
    json.dump(s, open(p, 'w'), indent=1, ensure_ascii=False); print(len(L), 'sentences,', sum(len(a.split()) for _, a, _ in L), 'words')
