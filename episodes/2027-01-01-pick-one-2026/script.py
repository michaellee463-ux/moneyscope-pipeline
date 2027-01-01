#!/usr/bin/env python3
"""The narration: (kind, spoken words, caption). Writes the "sentences" and "chapters" of spec.json."""
import json, os
H = os.path.dirname(os.path.abspath(__file__)); L = [
('hook', "One of these four lost a hundred and seventy-one dollars in twenty twenty-six.", "One of these four lost $171 in 2026."),
('question', "Which one was it: stocks, gold, bonds, or savings?", None),
('normal', "Pick one now: each started the year with a thousand dollars.", "Pick one now: each started the year with $1,000."),
('normal', "The average savings account barely moved: one thousand and four dollars.", "The average savings account barely moved: $1,004."),
('normal', "Bonds slipped to about nine hundred eighty-five, because interest rates went up.", "Bonds slipped to about $985, because interest rates went up."),
('normal', "That leaves two: stocks and gold.", None),
('reveal', "It was gold: down to eight hundred twenty-nine dollars, its worst year since twenty thirteen.", "It was gold: down to $829, its worst year since 2013."),
('normal', "Stocks came in first, at one thousand seventy-four.", "Stocks came in first, at $1,074."),
('normal', "But prices rose too, so you needed about one thousand thirty-seven just to stand still, and only stocks cleared that line.", "But prices rose too, so you needed about $1,037 just to stand still, and only stocks cleared that line."),
('reveal', "Now watch what happens when the clock starts one year earlier.", None),
('normal', "In twenty twenty-five, gold jumped sixty-four percent.", "In 2025, gold jumped 64%."),
('normal', "So even after that terrible year, it finishes first over two years, at about thirteen hundred sixty dollars.", "So even after that terrible year, it finishes first over two years, at about $1,360."),
('normal', "The winner of one year came in last the next, and nobody knows who is first in twenty twenty-seven.", "The winner of one year came in last the next, and nobody knows who is first in 2027."),
('normal', "That is why many people own more than one.", None),
('question', "What did you pick?", None),
('last', "Tell me in one word, and follow MoneyScope for money math you can see.", None),
]
CH = [('Pick one', 0), ('What each one did in 2026', 3), ('The line you had to clear', 8), ('One year earlier', 9), ('Nobody knows 2027', 12), ('What did you pick?', 14)]
if __name__ == '__main__':
    p = f'{H}/spec.json'; s = json.load(open(p)) if os.path.exists(p) else {}
    s['sentences'] = [{'say': a, 'caption': c or a, 'kind': 'normal' if k == 'last' else k} for k, a, c in L]; s['chapters'] = [{'title': t, 'start_sentence': i} for t, i in CH]
    json.dump(s, open(p, 'w'), indent=1, ensure_ascii=False); print(len(L), 'sentences,', sum(len(a.split()) for _, a, _ in L), 'words')
