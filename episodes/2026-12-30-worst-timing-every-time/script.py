#!/usr/bin/env python3
"""The narration: (kind, spoken words, caption). Writes the "sentences" and "chapters" of spec.json."""
import json, os
H = os.path.dirname(os.path.abspath(__file__)); L = [
('hook', "Meet Walt, the unluckiest investor we could invent: in forty years he bought stocks only five times, each time right before a crash.", "Meet Walt, the unluckiest investor we could invent: in 40 years he bought stocks only 5 times, each time right before a crash."),
('reveal', "And he still turned ninety-six thousand dollars into about six hundred sixty thousand.", "And he still turned $96,000 into about $660,000."),
('question', "How is that possible, and how much did all that bad luck really cost him?", None),
# setup
('normal', "Walt is made up, but the prices are real: this is the S and P five hundred, about five hundred of America's biggest companies, from nineteen eighty-seven to today, with dividends.", "Walt is made up, but the prices are real: this is the S&P 500, about 500 of America's biggest companies, from 1987 to today, with dividends."),
('normal', "We gave four savers the same two hundred dollars a month for forty years: ninety-six thousand dollars each.", "We gave 4 savers the same $200 a month for 40 years: $96,000 each."),
('normal', "Cass never invests: her money stays in cash and earns the Treasury bill rate.", None),
('normal', "Walt saves in cash too, and buys stocks only at the top, in the very month the market peaks before each crash.", None),
('normal', "Penny can see the future: she waits as well, and buys only at the very bottom of each crash.", None),
('normal', "And Otto never thinks about it: two hundred dollars goes into stocks every single month, on autopilot.", "And Otto never thinks about it: $200 goes into stocks every single month, on autopilot."),
('question', "Who do you think ends up with the most money?", None),
# five crashes
('normal', "Walt's first purchase is August nineteen eighty-seven, two months before Black Monday, when the Dow lost more than twenty-two percent in a single day.", "Walt's first purchase is August 1987, two months before Black Monday, when the Dow lost more than 22% in a single day."),
('normal', "That scares him so much that he waits thirteen years, and comes back with forty-four thousand dollars in August two thousand, at the top of the dot-com bubble.", "That scares him so much that he waits 13 years, and comes back with $44,000 in August 2000, at the top of the dot-com bubble."),
('normal', "This time the market falls forty-nine percent.", "This time the market falls 49%."),
('normal', "He waits again, buys in October two thousand seven, and the financial crisis takes fifty-seven percent.", "He waits again, buys in October 2007, and the financial crisis takes 57%."),
('normal', "Then January twenty twenty, right before the pandemic crash, and December twenty twenty-one, right before the slide of twenty twenty-two.", "Then January 2020, right before the pandemic crash, and December 2021, right before the slide of 2022."),
# the low point
('normal', "His darkest month is March two thousand nine.", "His darkest month is March 2009."),
('normal', "After twenty-two years and more than fifty-three thousand dollars of deposits, Walt has forty-five thousand left, while Cass, who never took a risk, has eighty-two thousand.", "After 22 years and more than $53,000 of deposits, Walt has $45,000 left, while Cass, who never took a risk, has $82,000."),
('normal', "This is the moment that decides everything, and Walt does the hardest thing in investing: nothing.", None),
('reveal', "If he had sold it all that month and stayed in cash, he would have about one hundred eleven thousand dollars today.", "If he had sold it all that month and stayed in cash, he would have about $111,000 today."),
# results
('normal', "But he held on, so here are the results, stacked in hundred-dollar bills.", "But he held on, so here are the results, stacked in $100 bills."),
('normal', "Cass, who never invested, has about one hundred sixty thousand dollars: a stack seven inches tall.", "Cass, who never invested, has about $160,000: a stack 7 inches tall."),
('normal', "Walt, who got it wrong every single time, has about six hundred sixty thousand, more than four times as much.", "Walt, who got it wrong every single time, has about $660,000, more than 4 times as much."),
('normal', "Penny, who got it right every single time, has about one point one nine million.", "Penny, who got it right every single time, has about $1.19 million."),
('reveal', "And Otto, who never tried to time anything, beats them all: about one point three nine million dollars, a stack five feet tall.", "And Otto, who never tried to time anything, beats them all: about $1.39 million, a stack 5 feet tall."),
('question', "How does autopilot beat someone who can see the future?", None),
# why
('normal', "Because Penny spent most of those forty years waiting.", "Because Penny spent most of those 40 years waiting."),
('normal', "After the crash of nineteen eighty-seven, her next bottom did not come for fifteen years.", "After the crash of 1987, her next bottom did not come for 15 years."),
('normal', "In that time the market, with dividends, grew to almost five times its size, and that is measured at the bottom of the dot-com crash.", "In that time the market, with dividends, grew to almost 5 times its size, and that is measured at the bottom of the dot-com crash."),
('normal', "Her deposits waited in cash and became fifty-one thousand dollars, while the same deposits, invested every month by Otto, became sixty-nine thousand.", "Her deposits waited in cash and became $51,000, while the same deposits, invested every month by Otto, became $69,000."),
('question', "What if she had picked the cheapest month of every single year instead, forty years in a row?", "What if she had picked the cheapest month of every single year instead, 40 years in a row?"),
('reveal', "Forty perfect guesses would have beaten Otto by less than four percent.", "40 perfect guesses would have beaten Otto by less than 4%."),
# honest part
('normal', "Now the honest part: this was one country, in a very good forty years.", "Now the honest part: this was one country, in a very good 40 years."),
('normal', "In Japan, the main stock index peaked at the end of nineteen eighty-nine, and took thirty-four years to get back to that level.", "In Japan, the main stock index peaked at the end of 1989, and took 34 years to get back to that level."),
('normal', "So we ran the same test on every forty-year stretch of American history since nineteen twenty-eight, all sixty of them, and terrible timing beat cash every time.", "So we ran the same test on every 40-year stretch of American history since 1928, all 60 of them, and terrible timing beat cash every time."),
('normal', "Over thirty years, though, it lost to cash in five out of seventy.", "Over 30 years, though, it lost to cash in 5 out of 70."),
('normal', "Cash has a hidden cost too: after inflation, Cass can buy a little less today than the money she put in could buy.", None),
# recap
('normal', "So here is what each mistake cost, compared with Otto.", None),
('normal', "Buying at the top, five times in a row: about seven hundred thirty thousand dollars.", "Buying at the top, 5 times in a row: about $730,000."),
('reveal', "Never starting at all: more than one point two million.", "Never starting at all: more than $1.2 million."),
('normal', "That is history, not a promise: stocks can fall for years, and nobody knows the next forty.", "That is history, not a promise: stocks can fall for years, and nobody knows the next 40."),
('question', "Which one are you: Walt, Penny, Otto or Cass?", None),
('last', "Tell me in the comments, and follow MoneyScope for more money math you can see.", None),
]
CH = [('The worst timing ever', 0), ('Four savers, $200 a month', 3), ('Five crashes', 10), ('The darkest month', 15), ('Who ends up with the most?', 19), ('Why seeing the future lost', 24), ('The honest part', 31), ('What each mistake cost', 36)]
if __name__ == '__main__':
    p = f'{H}/spec.json'; s = json.load(open(p)) if os.path.exists(p) else {}
    s['sentences'] = [{'say': a, 'caption': c or a, 'kind': 'normal' if k == 'last' else k} for k, a, c in L]; s['chapters'] = [{'title': t, 'start_sentence': i} for t, i in CH]
    json.dump(s, open(p, 'w'), indent=1, ensure_ascii=False); print(len(L), 'sentences,', sum(len(a.split()) for _, a, _ in L), 'words')
