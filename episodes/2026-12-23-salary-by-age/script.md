# Script as recorded, with on-screen text (2026-12-23 long-form)

Voice: Kokoro `am_puck`, speed 1.0, one synth call per sentence (`pipeline/voice.py`), model files from the kokoro-onnx GitHub release. 854 words in 40 sentences, narration 307.88 s, final mix 310.68 s (5:10.68; music tail after the last word).

Written by `docs.py` from `spec.json`, `build/timings.json`, `build/words.json` and `build/phonemes.txt`, and from the same timeline `pipeline/compose.py` draws, so the times are the times in `video.mp4`.

How to read it: one block per scene, in order. **Said** = the text sent to the voice (numbers as words) with its start and end in seconds; **Caption** = what the caption pill shows for that sentence. **On screen** = every text, chip and counter drawn over the picture, with the seconds it is up (a counter is listed with its final value; a line with no end time stays to the end of the scene). **Source line** = the small line at the bottom of the frame for the whole scene. **3D chart** = the values the columns are built from (heights are computed from these numbers in `plates.py`).

## Scene `hook`: 0:00.00 to 0:21.84 (0.00 to 21.84 s)

*Chapter starts here (0:00): Salary by age: the full chart*

**0. Said** (0.00 to 14.80 s, hook): This is the typical full-time pay in America at every age: about thirty-five thousand five hundred dollars a year for teenagers, about seventy-three thousand five hundred for ages thirty-five to forty-four, and no older group earns more.
   Caption: This is the typical full-time pay in America at every age: about $35,500 a year for teenagers, about $73,500 for ages 35 to 44, and no older group earns more

**1. Said** (15.05 to 16.52 s, question): Where do you stand for your age?
   Caption: Where do you stand for your age?

**2. Said** (16.73 to 21.47 s, normal): Find your age group, and stay for the number that puts a paycheck in the top ten percent.
   Caption: Find your age group, and stay for the number that puts a paycheck in the top 10%

**3D chart** (median usual weekly earnings, $): 16–19 = 682; 20–24 = 802; 25–34 = 1,173; 35–44 = 1,414; 45–54 = 1,407; 55–64 = 1,376; 65+ = 1,165

**On screen**:
- 0.00 to 21.84 s (text): SALARY BY AGE IN AMERICA
- 0.00 to 21.84 s (text): median pay per year (weekly pay × 52) · full-time workers · July–September 2026
- 0.00 to 21.84 s (text): 16–19
- 0.00 to 21.84 s (text): 20–24
- 0.00 to 21.84 s (text): 25–34
- 0.00 to 21.84 s (text): 35–44
- 0.00 to 21.84 s (text): 45–54
- 0.00 to 21.84 s (text): 55–64
- 0.00 to 21.84 s (text): 65+
- 0.00 to 21.84 s (text): $35,500
- 0.00 to 21.84 s (text): $41,700
- 0.00 to 21.84 s (text): $61,000
- 0.00 to 21.84 s (text): $73,500
- 0.00 to 21.84 s (text): $73,200
- 0.00 to 21.84 s (text): $71,600
- 0.00 to 21.84 s (text): $60,600
- 7.09 to 14.95 s (chip): TEENAGERS
- 8.52 to 21.84 s (chip): HIGHEST
- 13.16 to 16.63 s (chip): NO OLDER GROUP EARNS MORE
- 15.00 to 21.84 s (text): WHERE DO YOU STAND?
- 16.73 to 21.84 s (chip): FIND YOUR AGE GROUP
- 17.72 to 21.84 s (chip): COMING UP: THE TOP 10% NUMBER
- plus 2 drawn shape(s): bars, boxes, brackets, arrows or lines (no text)

**Source line**: Source: U.S. Bureau of Labor Statistics, Usual Weekly Earnings, third quarter 2026 (USDL-26-1604), Table 3. Yearly = weekly × 52 (MoneyScope math).

## Scene `source`: 0:21.84 to 0:48.98 (21.84 to 48.98 s)

*Chapter starts here (0:21): What these numbers are (median vs. average)*

**3. Said** (21.92 to 32.21 s, normal): These numbers come from the Bureau of Labor Statistics, for July through September of twenty twenty-six, and they cover one hundred twenty-two million full-time wage and salary workers.
   Caption: These numbers come from the Bureau of Labor Statistics, for July through September of 2026, and they cover 122 million full-time wage and salary workers

**4. Said** (32.33 to 41.48 s, normal): It's their usual weekly pay before taxes, including the overtime, tips and commissions they usually get, and we multiply it by fifty-two weeks to show a year.
   Caption: It's their usual weekly pay before taxes, including the overtime, tips and commissions they usually get, and we multiply it by 52 weeks to show a year

**5. Said** (41.60 to 48.94 s, normal): Full-time means thirty-five hours a week or more, so part-time workers and the self-employed are not in these numbers.
   Caption: Full-time means 35 hours a week or more, so part-time workers and the self-employed are not in these numbers

**Picture**: the finished chart of scene `hook` held still (blurred and darkened behind the cards); everything else is 2D text and bars.

**On screen**:
- 21.84 to 48.98 s (text): WHAT THESE NUMBERS ARE
- 21.84 to 48.98 s (chip): THE SOURCE
- 23.31 to 48.98 s (text): U.S. BUREAU OF LABOR STATISTICS
- 25.00 to 48.98 s (text): JULY–SEPTEMBER 2026
- 28.38 to 48.98 s (counter): 122 MILLION
- 30.17 to 48.98 s (text): full-time wage and salary workers
- 32.33 to 48.98 s (chip): WHAT IS COUNTED
- 32.64 to 48.98 s (text): USUAL WEEKLY PAY, BEFORE TAXES
- 34.34 to 48.98 s (text): with the overtime, tips and commissions they usually get
- 38.60 to 48.98 s (text): WEEKLY × 52 = A YEAR
- 38.90 to 48.98 s (text): the × 52 is MoneyScope math
- 41.60 to 48.98 s (chip): FULL-TIME ONLY
- 42.55 to 48.98 s (text): 35+ HOURS A WEEK
- 44.66 to 48.98 s (text): NOT IN THESE NUMBERS:
- 44.83 to 48.98 s (chip): PART-TIME WORKERS
- 46.43 to 48.98 s (chip): THE SELF-EMPLOYED
- plus 3 drawn shape(s): bars, boxes, brackets, arrows or lines (no text)

**Source line**: Source: U.S. Bureau of Labor Statistics, Usual Weekly Earnings of Wage and Salary Workers, third quarter 2026 (USDL-26-1604), technical note

## Scene `median`: 0:48.98 to 1:14.13 (48.98 to 74.13 s)

**6. Said** (49.06 to 54.65 s, normal): And every figure is a median: line up all the workers by pay, and the median is the one in the middle.
   Caption: And every figure is a median: line up all the workers by pay, and the median is the one in the middle

**7. Said** (54.77 to 57.99 s, normal): An average is different, because the biggest paychecks pull it up.
   Caption: An average is different, because the biggest paychecks pull it up

**8. Said** (58.11 to 69.14 s, normal): Social Security's wage data for twenty twenty-five shows it: the average was about sixty-nine thousand nine hundred dollars, but the median was about forty-six thousand eight hundred.
   Caption: Social Security's wage data for 2025 shows it: the average was about $69,900, but the median was about $46,800

**9. Said** (69.26 to 73.76 s, normal): So most workers earn less than the average, and that's why we use the median here.
   Caption: So most workers earn less than the average, and that's why we use the median here

**3D chart** (made-up illustration values): made-up paycheck = 30,000; made-up paycheck = 40,000; made-up paycheck = 50,000; made-up paycheck = 60,000; made-up paycheck = 70,000; top paycheck after the jump = 170,000

**On screen**:
- 48.98 to 74.13 s (text): MEDIAN = THE ONE IN THE MIDDLE
- 48.98 to 74.13 s (text): illustration: 5 made-up paychecks, lowest to highest
- 52.59 to 74.13 s (text): MEDIAN
- 54.72 to 56.70 s (text): AVERAGE
- 56.40 to 61.77 s (chip): THE BIGGEST PAYCHECK
- 57.30 to 74.13 s (text): AVERAGE
- 58.06 to 74.13 s (chip): SOCIAL SECURITY WAGE DATA · 2025
- 58.29 to 61.97 s (text): NOW 4 OF 5 EARN LESS THAN THE AVERAGE
- 61.87 to 74.13 s (text): AVERAGE
- 62.27 to 74.13 s (text): everyone with wages in 2025, part-time and part-year workers included
- 62.87 to 74.13 s (counter): $69,862
- 65.65 to 74.13 s (text): MEDIAN
- 66.84 to 74.13 s (counter): $46,798
- 69.40 to 74.13 s (text): MOST WORKERS EARN LESS THAN THE AVERAGE

**Source line**: Illustration: made-up paychecks. Wage data: Social Security Administration, Measures of central tendency for wage data, 2025 (net compensation).

## Scene `ages`: 1:14.13 to 2:29.32 (74.13 to 149.32 s)

*Chapter starts here (1:14): Every age group, 16-19 to 65+*

**10. Said** (74.21 to 84.61 s, normal): Start with teenagers, sixteen to nineteen: six hundred eighty-two dollars a week, about thirty-five thousand five hundred a year. Fewer than two million of them work full-time.
   Caption: Start with teenagers, 16 to 19: $682 a week, about $35,500 a year. Fewer than 2 million of them work full-time

**11. Said** (84.73 to 91.27 s, normal): Ages twenty to twenty-four: eight hundred two dollars a week, about forty-one thousand seven hundred a year.
   Caption: Ages 20 to 24: $802 a week, about $41,700 a year

**12. Said** (91.39 to 103.39 s, normal): Twenty-five to thirty-four: one thousand one hundred seventy-three dollars a week, about sixty-one thousand a year. That's forty-six percent more than ages twenty to twenty-four, the biggest step on the chart.
   Caption: 25 to 34: $1,173 a week, about $61,000 a year. That's 46% more than ages 20 to 24, the biggest step on the chart

**13. Said** (103.51 to 112.78 s, reveal): Thirty-five to forty-four: one thousand four hundred fourteen dollars a week, about seventy-three thousand five hundred a year, the highest of any age group.
   Caption: 35 to 44: $1,414 a week, about $73,500 a year, the highest of any age group

**14. Said** (113.06 to 123.66 s, normal): Forty-five to fifty-four: one thousand four hundred seven dollars a week, about seventy-three thousand two hundred a year. That's seven dollars a week less, basically a tie.
   Caption: 45 to 54: $1,407 a week, about $73,200 a year. That's $7 a week less, basically a tie

**15. Said** (123.78 to 131.53 s, normal): Fifty-five to sixty-four: one thousand three hundred seventy-six dollars a week, about seventy-one thousand six hundred a year.
   Caption: 55 to 64: $1,376 a week, about $71,600 a year

**16. Said** (131.65 to 141.68 s, normal): And sixty-five and older, for the nearly six million still working full-time: one thousand one hundred sixty-five dollars a week, about sixty thousand six hundred a year.
   Caption: And 65 and older, for the nearly 6 million still working full-time: $1,165 a week, about $60,600 a year

**17. Said** (141.80 to 148.95 s, normal): If you work full-time and earn more than your group's number, you're in the top half for your age. Earn less, and you're in the bottom half.
   Caption: If you work full-time and earn more than your group's number, you're in the top half for your age. Earn less, and you're in the bottom half

**3D chart** (median usual weekly earnings, $): 16–19 = 682; 20–24 = 802; 25–34 = 1,173; 35–44 = 1,414; 45–54 = 1,407; 55–64 = 1,376; 65+ = 1,165

**On screen**:
- 74.13 to 149.32 s (text): EVERY AGE GROUP: MEDIAN FULL-TIME PAY
- 74.13 to 149.32 s (text): median pay per year (weekly pay × 52) · full-time workers · July–September 2026
- 74.13 to 149.32 s (text): 16–19
- 74.13 to 149.32 s (text): 20–24
- 74.13 to 149.32 s (text): 25–34
- 74.13 to 149.32 s (text): 35–44
- 74.13 to 149.32 s (text): 45–54
- 74.13 to 149.32 s (text): 55–64
- 74.13 to 149.32 s (text): 65+
- 76.55 to 149.32 s (text): $682 A WEEK
- 79.05 to 149.32 s (counter): $35,500
- 81.99 to 86.37 s (text): FEWER THAN 2 MILLION TEENS WORK FULL-TIME
- 86.37 to 149.32 s (text): $802 A WEEK
- 88.13 to 149.32 s (counter): $41,700
- 92.76 to 149.32 s (text): $1,173 A WEEK
- 95.78 to 149.32 s (counter): $61,000
- 97.82 to 103.41 s (text): +46% VS. AGES 20–24 THE BIGGEST STEP
- 104.96 to 149.32 s (text): $1,414 A WEEK
- 107.96 to 149.32 s (counter): $73,500
- 111.14 to 149.32 s (chip): HIGHEST
- 114.60 to 149.32 s (text): $1,407 A WEEK
- 117.55 to 149.32 s (counter): $73,200
- 120.58 to 123.68 s (text): $7 A WEEK LESS BASICALLY A TIE
- 125.24 to 149.32 s (text): $1,376 A WEEK
- 128.37 to 149.32 s (counter): $71,600
- 133.35 to 141.70 s (text): NEARLY 6 MILLION STILL WORK FULL-TIME
- 135.85 to 149.32 s (text): $1,165 A WEEK
- 139.06 to 149.32 s (counter): $60,600
- 143.18 to 149.32 s (text): MORE THAN YOUR GROUP'S NUMBER:
- 145.94 to 149.32 s (text): TOP HALF FOR YOUR AGE
- 146.92 to 149.32 s (text): LESS:
- 147.17 to 149.32 s (text): BOTTOM HALF
- plus 1 drawn shape(s): bars, boxes, brackets, arrows or lines (no text)

**Source line**: Source: U.S. Bureau of Labor Statistics, Usual Weekly Earnings, third quarter 2026 (USDL-26-1604), Table 3. Yearly = weekly × 52 (MoneyScope math).

## Scene `shape`: 2:29.32 to 2:51.76 (149.32 to 171.76 s)

*Chapter starts here (2:29): The shape, and one caution*

**18. Said** (149.40 to 155.65 s, normal): Look at the shape: a steep climb to the thirty-five to forty-four group, almost flat through fifty-four, then lower.
   Caption: Look at the shape: a steep climb to the 35 to 44 group, almost flat through 54, then lower

**19. Said** (155.77 to 161.53 s, normal): One caution: this is a snapshot of different people in the same three months, not a forecast of your own pay.
   Caption: One caution: this is a snapshot of different people in the same 3 months, not a forecast of your own pay

**20. Said** (161.65 to 171.72 s, normal): It doesn't say your pay stops rising at forty-five. It says the people who are forty-five to fifty-four today earn about the same as the group ten years younger.
   Caption: It doesn't say your pay stops rising at 45. It says the people who are 45 to 54 today earn about the same as the group 10 years younger

**Picture**: the finished chart of scene `ages` held still; everything else is 2D text and bars.

**On screen**:
- 149.32 to 171.76 s (text): EVERY AGE GROUP: MEDIAN FULL-TIME PAY
- 149.32 to 171.76 s (text): median pay per year (weekly pay × 52) · full-time workers · July–September 2026
- 149.32 to 171.76 s (text): 16–19
- 149.32 to 171.76 s (text): 20–24
- 149.32 to 171.76 s (text): 25–34
- 149.32 to 171.76 s (text): 35–44
- 149.32 to 171.76 s (text): 45–54
- 149.32 to 171.76 s (text): 55–64
- 149.32 to 171.76 s (text): 65+
- 149.32 to 171.76 s (text): $35,500
- 149.32 to 171.76 s (text): $41,700
- 149.32 to 171.76 s (text): $61,000
- 149.32 to 171.76 s (text): $73,500
- 149.32 to 171.76 s (text): $73,200
- 149.32 to 171.76 s (text): $71,600
- 149.32 to 171.76 s (text): $60,600
- 150.24 to 155.67 s (text): STEEP CLIMB TO AGES 35–44
- 152.97 to 161.55 s (chip): ALMOST FLAT
- 154.93 to 161.55 s (chip): LOWER
- 155.72 to 171.76 s (chip): ONE CAUTION
- 156.76 to 171.76 s (text): A SNAPSHOT, NOT A FORECAST
- 157.40 to 171.76 s (text): different people, same 3 months
- 165.53 to 171.76 s (chip): ABOUT THE SAME PAY, 10 YEARS APART
- plus 2 drawn shape(s): bars, boxes, brackets, arrows or lines (no text)

**Source line**: Source: U.S. Bureau of Labor Statistics, Usual Weekly Earnings, third quarter 2026 (USDL-26-1604), Table 3. Yearly = weekly × 52. A snapshot, not a forecast.

## Scene `edu`: 2:51.76 to 3:15.39 (171.76 to 195.39 s)

**21. Said** (171.84 to 186.75 s, normal): And age is not the biggest divider. Among full-time workers twenty-five and older, those with a bachelor's degree or more have a median of one thousand seven hundred fifty-two dollars a week, against nine hundred ninety-three for those with only a high school diploma.
   Caption: And age is not the biggest divider. Among full-time workers 25 and older, those with a bachelor's degree or more have a median of $1,752 a week, against $993 for those with only a high school diploma

**22. Said** (186.87 to 195.02 s, normal): That gap, seven hundred fifty-nine dollars a week, is about three times the widest gap between any two age groups over twenty-five.
   Caption: That gap, $759 a week, is about 3 times the widest gap between any two age groups over 25

**Picture**: the finished chart of scene `ages` held still (blurred and darkened behind the cards); everything else is 2D text and bars.

**On screen**:
- 171.76 to 195.39 s (text): AGE IS NOT THE BIGGEST DIVIDER
- 171.76 to 195.39 s (text): median weekly pay · full-time workers age 25 and older
- 176.51 to 195.39 s (text): BACHELOR'S DEGREE OR MORE
- 179.48 to 195.39 s (counter): $1,752 A WEEK
- 182.45 to 195.39 s (text): HIGH SCHOOL DIPLOMA ONLY
- 182.89 to 195.39 s (counter): $993 A WEEK
- 186.82 to 195.39 s (text): THE GAPS, SIDE BY SIDE
- 186.89 to 195.39 s (text): DEGREE VS. HIGH SCHOOL
- 187.01 to 195.39 s (counter): $759 A WEEK
- 190.57 to 195.39 s (chip): ABOUT 3× WIDER
- 191.38 to 195.39 s (text): WIDEST GAP BETWEEN AGE GROUPS OVER 25
- 191.68 to 195.39 s (text): $249 A WEEK
- plus 5 drawn shape(s): bars, boxes, brackets, arrows or lines (no text)

**Source line**: Source: U.S. Bureau of Labor Statistics, Usual Weekly Earnings, third quarter 2026 (USDL-26-1604), text and Table 3. The two gaps: MoneyScope math.

## Scene `sex`: 3:15.39 to 3:55.09 (195.39 to 235.09 s)

*Chapter starts here (3:15): Men and women by age*

**23. Said** (195.47 to 197.92 s, normal): Now split each age group into men and women.
   Caption: Now split each age group into men and women

**24. Said** (198.04 to 207.52 s, normal): Men's median is highest at forty-five to fifty-four: one thousand five hundred sixty-three dollars a week, about eighty-one thousand three hundred a year.
   Caption: Men's median is highest at 45 to 54: $1,563 a week, about $81,300 a year

**25. Said** (207.64 to 218.33 s, normal): Women's median is highest one group earlier, at thirty-five to forty-four: one thousand two hundred sixty-three dollars a week, about sixty-five thousand seven hundred a year.
   Caption: Women's median is highest one group earlier, at 35 to 44: $1,263 a week, about $65,700 a year

**26. Said** (218.45 to 229.75 s, normal): And the gap is wider in the older groups: women's median is about ninety percent of men's at twenty-five to thirty-four, and about seventy-six percent at fifty-five to sixty-four.
   Caption: And the gap is wider in the older groups: women's median is about 90% of men's at 25 to 34, and about 76% at 55 to 64

**27. Said** (229.87 to 234.72 s, normal): These are raw medians: they don't adjust for occupation, hours or experience.
   Caption: These are raw medians: they don't adjust for occupation, hours or experience

**3D chart** (median usual weekly earnings, $): men 16–19 = 704; women 16–19 = 621; men 20–24 = 843; women 20–24 = 740; men 25–34 = 1,228; women 25–34 = 1,103; men 35–44 = 1,536; women 35–44 = 1,263; men 45–54 = 1,563; women 45–54 = 1,230; men 55–64 = 1,545; women 55–64 = 1,177; men 65+ = 1,278; women 65+ = 1,042

**On screen**:
- 195.39 to 235.09 s (text): MEN AND WOMEN, BY AGE
- 195.39 to 235.09 s (text): median weekly pay · full-time workers · July–September 2026
- 195.39 to 235.09 s (chip): MEN
- 195.39 to 235.09 s (chip): WOMEN
- 195.39 to 235.09 s (text): 16–19
- 195.39 to 235.09 s (text): 20–24
- 195.39 to 235.09 s (text): 25–34
- 195.39 to 235.09 s (text): 35–44
- 195.39 to 235.09 s (text): 45–54
- 195.39 to 235.09 s (text): 55–64
- 195.39 to 235.09 s (text): 65+
- 196.47 to 220.62 s (text): $704
- 196.47 to 220.62 s (text): $621
- 196.53 to 220.62 s (text): $843
- 196.53 to 220.62 s (text): $740
- 196.59 to 220.62 s (text): $1,228
- 196.59 to 220.62 s (text): $1,103
- 196.65 to 220.62 s (text): $1,536
- 196.65 to 220.62 s (text): $1,263
- 196.71 to 220.62 s (text): $1,563
- 196.71 to 220.62 s (text): $1,230
- 196.77 to 220.62 s (text): $1,545
- 196.77 to 220.62 s (text): $1,177
- 196.83 to 220.62 s (text): $1,278
- 196.83 to 220.62 s (text): $1,042
- 199.05 to 220.62 s (chip): MEN: HIGHEST AT 45–54
- 201.54 to 220.62 s (counter): $1,563 A WEEK
- 204.65 to 220.62 s (counter): ABOUT $81,300 A YEAR
- 208.83 to 220.62 s (chip): WOMEN: HIGHEST AT 35–44
- 212.17 to 220.62 s (counter): $1,263 A WEEK
- 214.82 to 220.62 s (counter): ABOUT $65,700 A YEAR
- 220.77 to 235.09 s (text): WOMEN'S MEDIAN AS A SHARE OF MEN'S
- 221.17 to 235.09 s (counter): 88%
- 221.23 to 235.09 s (counter): 88%
- 221.35 to 235.09 s (counter): 82%
- 221.41 to 235.09 s (counter): 79%
- 221.53 to 235.09 s (counter): 82%
- 222.37 to 235.09 s (counter): 90%
- 226.53 to 235.09 s (counter): 76%
- 230.26 to 235.09 s (text): RAW MEDIANS: NOT ADJUSTED FOR OCCUPATION, HOURS OR EXPERIENCE
- plus 2 drawn shape(s): bars, boxes, brackets, arrows or lines (no text)

**Source line**: Source: U.S. Bureau of Labor Statistics, Usual Weekly Earnings, third quarter 2026 (USDL-26-1604), Table 3. Percentages: MoneyScope math. Raw medians.

## Scene `ladder`: 3:55.09 to 4:33.40 (235.09 to 273.40 s)

*Chapter starts here (3:55): Top 25% and top 10%: where the lines are*

**28. Said** (235.17 to 240.86 s, normal): Now forget age, and rank yourself against all one hundred twenty-two million full-time workers.
   Caption: Now forget age, and rank yourself against all 122 million full-time workers

**29. Said** (240.98 to 247.46 s, normal): The bottom ten percent earn less than six hundred thirty-four dollars a week, about thirty-three thousand a year.
   Caption: The bottom 10% earn less than $634 a week, about $33,000 a year

**30. Said** (247.58 to 253.05 s, normal): A quarter earn less than eight hundred forty-nine dollars a week, about forty-four thousand a year.
   Caption: A quarter earn less than $849 a week, about $44,000 a year

**31. Said** (253.17 to 258.77 s, normal): The middle is one thousand two hundred thirty-two dollars a week, about sixty-four thousand a year.
   Caption: The middle is $1,232 a week, about $64,000 a year

**32. Said** (258.89 to 264.81 s, normal): Above one thousand nine hundred eight dollars a week, about ninety-nine thousand a year, you're in the top quarter.
   Caption: Above $1,908 a week, about $99,000 a year, you're in the top quarter

**33. Said** (264.93 to 272.98 s, reveal): And the top ten percent starts at two thousand nine hundred nineteen dollars a week: about one hundred fifty-two thousand dollars a year.
   Caption: And the top 10% starts at $2,919 a week: about $152,000 a year

**3D chart** (median usual weekly earnings, $): 10% EARN LESS = 634; 25% EARN LESS = 849; HALF EARN LESS = 1,232; TOP 25% STARTS = 1,908; TOP 10% STARTS = 2,919

**On screen**:
- 235.09 to 273.40 s (text): ALL 122 MILLION FULL-TIME WORKERS
- 235.09 to 273.40 s (text): usual weekly pay · per year = weekly pay × 52 · July–September 2026
- 235.91 to 241.06 s (text): 10% EARN LESS
- 236.06 to 247.56 s (text): 25% EARN LESS
- 236.22 to 253.22 s (text): HALF EARN LESS
- 236.29 to 273.40 s (text): FORGET AGE. WHERE DO YOU RANK?
- 236.36 to 258.79 s (text): TOP 25% STARTS
- 236.51 to 265.20 s (text): TOP 10% STARTS
- 241.06 to 273.40 s (text): 10% EARN LESS
- 243.00 to 273.40 s (text): $634 A WEEK
- 245.39 to 273.40 s (counter): $33,000
- 247.56 to 273.40 s (text): 25% EARN LESS
- 248.77 to 273.40 s (text): $849 A WEEK
- 251.02 to 273.40 s (counter): $44,000
- 253.22 to 273.40 s (text): HALF EARN LESS
- 253.22 to 273.40 s (chip): THE MEDIAN
- 253.74 to 273.40 s (text): $1,232 A WEEK
- 256.27 to 273.40 s (counter): $64,000
- 258.79 to 273.40 s (text): TOP 25% STARTS
- 259.07 to 273.40 s (text): $1,908 A WEEK
- 261.26 to 273.40 s (counter): $99,000
- 265.20 to 273.40 s (text): TOP 10% STARTS
- 265.20 to 273.40 s (chip): TOP 10%
- 266.68 to 273.40 s (text): $2,919 A WEEK
- 269.35 to 273.40 s (counter): $152,000

**Source line**: Source: U.S. Bureau of Labor Statistics, Usual Weekly Earnings, third quarter 2026 (USDL-26-1604), Table 5. Yearly = weekly × 52 (MoneyScope math).

## Scene `prices`: 4:33.40 to 4:44.96 (273.40 to 284.96 s)

*Chapter starts here (4:33): Pay vs. prices*

**34. Said** (273.48 to 281.90 s, normal): One more number: over the past year, that median paycheck grew one point five percent, while consumer prices rose three point five percent.
   Caption: One more number: over the past year, that median paycheck grew 1.5%, while consumer prices rose 3.5%

**35. Said** (282.02 to 284.59 s, normal): So the typical paycheck lost ground to prices.
   Caption: So the typical paycheck lost ground to prices

**Picture**: the finished chart of scene `ladder` held still (blurred and darkened behind the cards); everything else is 2D text and bars.

**On screen**:
- 273.40 to 284.96 s (text): ONE MORE NUMBER: PAY VS. PRICES
- 273.40 to 284.96 s (text): change from July–September 2025 to July–September 2026
- 273.40 to 284.96 s (text): MEDIAN WEEKLY PAY
- 273.40 to 284.96 s (text): CONSUMER PRICES (CPI-U)
- 276.97 to 284.96 s (counter): +1.5%
- 280.30 to 284.96 s (counter): +3.5%
- 281.92 to 284.96 s (text): THE TYPICAL PAYCHECK LOST GROUND TO PRICES
- plus 3 drawn shape(s): bars, boxes, brackets, arrows or lines (no text)

**Source line**: Source: U.S. Bureau of Labor Statistics, USDL-26-1604: median weekly earnings and the CPI-U, third quarter 2025 to third quarter 2026

## Scene `recap`: 4:44.96 to 4:56.15 (284.96 to 296.15 s)

*Chapter starts here (4:45): Recap*

**36. Said** (285.04 to 291.58 s, normal): So: find your age group's median, see which side of it you're on, and remember it measures a paycheck, not wealth.
   Caption: So: find your age group's median, see which side of it you're on, and remember it measures a paycheck, not wealth

**37. Said** (291.70 to 296.11 s, normal): A bigger paycheck only builds wealth when part of it gets saved and invested.
   Caption: A bigger paycheck only builds wealth when part of it gets saved and invested

**Picture**: the finished chart of scene `ages` held still (blurred and darkened behind the cards); everything else is 2D text and bars.

**On screen**:
- 284.96 to 296.15 s (text): THE RECAP
- 285.17 to 296.15 s (text): FIND YOUR AGE GROUP'S MEDIAN
- 286.95 to 296.15 s (text): SEE WHICH SIDE OF IT YOU'RE ON
- 288.70 to 296.15 s (text): IT MEASURES A PAYCHECK, NOT WEALTH
- 291.70 to 296.15 s (text): A BIGGER PAYCHECK ONLY BUILDS WEALTH
- 293.61 to 296.15 s (text): WHEN PART OF IT GETS SAVED AND INVESTED
- plus 5 drawn shape(s): bars, boxes, brackets, arrows or lines (no text)

**Source line**: Educational content from U.S. Bureau of Labor Statistics data for July–September 2026. Not financial advice.

## Scene `cta`: 4:56.15 to 5:10.68 (296.15 to 310.68 s)

**38. Said** (296.23 to 299.57 s, question): Where do you stand: above or below the median for your age?
   Caption: Where do you stand: above or below the median for your age?

**39. Said** (299.79 to 307.88 s, normal): Comment your age group and above or below, send this to someone who's about to ask for a raise, and follow MoneyScope for more money math.
   Caption: Comment your age group and ABOVE or BELOW, send this to someone who's about to ask for a raise, and follow MoneyScope for more money math

**Picture**: the finished chart of scene `ages` held still; everything else is 2D text and bars.

**On screen**:
- 296.15 to 310.68 s (text): WHERE DO YOU STAND?
- 296.15 to 310.68 s (text): median pay per year (weekly pay × 52) · full-time workers · July–September 2026
- 296.15 to 310.68 s (text): 16–19
- 296.15 to 310.68 s (text): 20–24
- 296.15 to 310.68 s (text): 25–34
- 296.15 to 310.68 s (text): 35–44
- 296.15 to 310.68 s (text): 45–54
- 296.15 to 310.68 s (text): 55–64
- 296.15 to 310.68 s (text): 65+
- 296.15 to 310.68 s (text): $35,500
- 296.15 to 310.68 s (text): $41,700
- 296.15 to 310.68 s (text): $61,000
- 296.15 to 310.68 s (text): $73,500
- 296.15 to 310.68 s (text): $73,200
- 296.15 to 310.68 s (text): $71,600
- 296.15 to 310.68 s (text): $60,600
- 296.98 to 310.68 s (chip): ABOVE
- 297.50 to 310.68 s (chip): BELOW
- 299.69 to 310.68 s (text): COMMENT YOUR AGE GROUP + ABOVE OR BELOW
- 302.41 to 310.68 s (chip): SEND THIS TO SOMEONE ABOUT TO ASK FOR A RAISE
- 306.19 to 310.68 s (text): FOLLOW MONEYSCOPE
- 306.59 to 310.68 s (text): for more money math

**Source line**: Source: U.S. Bureau of Labor Statistics, Usual Weekly Earnings, third quarter 2026 (USDL-26-1604), Table 3. Yearly = weekly × 52. Not financial advice.

## Listen-check: the phonemes Kokoro produced, sentence by sentence

Read in full before the build (this machine has no speakers): amounts, years, "Bureau", "median", "bachelor's" and "MoneyScope" are pronounced as written.

0. `ðɪs ɪz ðə tˈɪpɪkəl fˈʊltˈaɪm pˈeɪ ɪn ɐmˈɛɹɪkə æɾ ˈɛvɹi ˈeɪdʒ: ɐbˌaʊt θˈɜːɾifˈaɪv θˈaʊzənd fˈaɪv hˈʌndɹɪd dˈɑːlɚz ɐ jˈɪɹ fɔːɹ tˈiːneɪdʒɚz, ɐbˌaʊt sˈɛvəntiθɹˈiː θˈaʊzənd fˈaɪv hˈʌndɹɪd fɔːɹ ˈeɪdʒᵻz θˈɜːɾifˈaɪv tə fˈɔːɹɾifˈɔːɹ, ænd nˈoʊ ˈoʊldɚ ɡɹˈuːp ˈɜːnz mˈɔːɹ.`
1. `wˌɛɹ dˈuː juː stˈænd fɔːɹ jʊɹ ˈeɪdʒ?`
2. `fˈaɪnd jʊɹ ˈeɪdʒ ɡɹˈuːp, ænd stˈeɪ fɚðə nˈʌmbɚ ðæt pˌʊts ɐ pˈeɪtʃɛk ɪnðə tˈɑːp tˈɛn pɚsˈɛnt.`
3. `ðiːz nˈʌmbɚz kˈʌm fɹʌmðə bjˈʊɹɹoʊ ʌv lˈeɪbɚ stɐtˈɪstɪks, fɔːɹ dʒuːlˈaɪ θɹuː sɛptˈɛmbɚɹ ʌv twˈɛnti twˈɛntisˈɪks, ænd ðeɪ kˈʌvɚ wˈʌn hˈʌndɹɪd twˈɛntitˈuː mˈɪliən fˈʊltˈaɪm wˈeɪdʒ ænd sˈælɚɹi wˈɜːkɚz.`
4. `ɪts ðɛɹ jˈuːʒuːəl wˈiːkli pˈeɪ bᵻfˌɔːɹ tˈæksᵻz, ɪŋklˈuːdɪŋ ðɪ ˈoʊvɚtˌaɪm, tˈɪps ænd kəmˈɪʃənz ðeɪ jˈuːʒuːəli ɡˈɛt, ænd wiː mˌʌltɪplˈaɪ ɪt baɪ fˈɪftitˈuː wˈiːks tə ʃˈoʊ ɐ jˈɪɹ.`
5. `fˈʊltˈaɪm mˈiːnz θˈɜːɾifˈaɪv ˈaʊɚz ɐ wˈiːk ɔːɹ mˈɔːɹ, sˌoʊ pˈɑːɹttˈaɪm wˈɜːkɚz ænd ðə sˈɛlfɛmplˈɔɪd ɑːɹ nˌɑːt ɪn ðiːz nˈʌmbɚz.`
6. `ænd ˈɛvɹi fˈɪɡjɚɹ ɪz ɐ mˈiːdiːən: lˈaɪn ˌʌp ˈɔːl ðə wˈɜːkɚz baɪ pˈeɪ, ænd ðə mˈiːdiːən ɪz ðə wˈʌn ɪnðə mˈɪdəl.`
7. `ɐn ˈævɹɪdʒ ɪz dˈɪfɹənt, bɪkˈʌz ðə bˈɪɡɪst pˈeɪtʃɛks pˈʊl ɪɾ ˈʌp.`
8. `sˈoʊʃəl sᵻkjˈʊɹɹᵻɾiz wˈeɪdʒ dˈeɪɾə fɔːɹ twˈɛnti twˈɛntifˈaɪv ʃˈoʊz ɪt: ðɪ ˈævɹɪdʒ wʌz ɐbˌaʊt sˈɪkstinˈaɪn θˈaʊzənd nˈaɪn hˈʌndɹɪd dˈɑːlɚz, bˌʌt ðə mˈiːdiːən wʌz ɐbˌaʊt fˈɔːɹɾisˈɪks θˈaʊzənd ˈeɪt hˈʌndɹɪd.`
9. `sˌoʊ mˈoʊst wˈɜːkɚz ˈɜːn lˈɛs ðɐn ðɪ ˈævɹɪdʒ, ænd ðæts wˌaɪ wiː jˈuːz ðə mˈiːdiːən hˈɪɹ.`
10. `stˈɑːɹt wɪð tˈiːneɪdʒɚz, sˈɪkstiːn tə nˈaɪntiːn: sˈɪks hˈʌndɹɪd ˈeɪɾitˈuː dˈɑːlɚz ɐ wˈiːk, ɐbˌaʊt θˈɜːɾifˈaɪv θˈaʊzənd fˈaɪv hˈʌndɹɪd ɐ jˈɪɹ. fjˈuːɚ ðɐn tˈuː mˈɪliən ʌv ðˌɛm wˈɜːk fˈʊltˈaɪm.`
11. `ˈeɪdʒᵻz twˈɛnti tə twˈɛntifˈɔːɹ: ˈeɪt hˈʌndɹɪd tˈuː dˈɑːlɚz ɐ wˈiːk, ɐbˌaʊt fˈɔːɹɾiwˈʌn θˈaʊzənd sˈɛvən hˈʌndɹɪd ɐ jˈɪɹ.`
12. `twˈɛntifˈaɪv tə θˈɜːɾifˈɔːɹ: wˈʌn θˈaʊzənd wˈʌn hˈʌndɹɪd sˈɛvəntiθɹˈiː dˈɑːlɚz ɐ wˈiːk, ɐbˌaʊt sˈɪkstiwˈʌn θˈaʊzənd ɐ jˈɪɹ. ðæts fˈɔːɹɾisˈɪks pɚsˈɛnt mˈɔːɹ ðɐn ˈeɪdʒᵻz twˈɛnti tə twˈɛntifˈɔːɹ, ðə bˈɪɡɪst stˈɛp ɔnðə tʃˈɑːɹt.`
13. `θˈɜːɾifˈaɪv tə fˈɔːɹɾifˈɔːɹ: wˈʌn θˈaʊzənd fˈɔːɹ hˈʌndɹɪd fˈɔːɹtiːn dˈɑːlɚz ɐ wˈiːk, ɐbˌaʊt sˈɛvəntiθɹˈiː θˈaʊzənd fˈaɪv hˈʌndɹɪd ɐ jˈɪɹ, ðə hˈaɪɪst ʌv ˌɛni ˈeɪdʒ ɡɹˈuːp.`
14. `fˈɔːɹɾifˈaɪv tə fˈɪftifˈɔːɹ: wˈʌn θˈaʊzənd fˈɔːɹ hˈʌndɹɪd sˈɛvən dˈɑːlɚz ɐ wˈiːk, ɐbˌaʊt sˈɛvəntiθɹˈiː θˈaʊzənd tˈuː hˈʌndɹɪd ɐ jˈɪɹ. ðæts sˈɛvən dˈɑːlɚz ɐ wˈiːk lˈɛs, bˈeɪsɪkli ɐ tˈaɪ.`
15. `fˈɪftifˈaɪv tə sˈɪkstifˈɔːɹ: wˈʌn θˈaʊzənd θɹˈiː hˈʌndɹɪd sˈɛvəntisˈɪks dˈɑːlɚz ɐ wˈiːk, ɐbˌaʊt sˈɛvəntiwˈʌn θˈaʊzənd sˈɪks hˈʌndɹɪd ɐ jˈɪɹ.`
16. `ænd sˈɪkstifˈaɪv ænd ˈoʊldɚ, fɚðə nˌɪɹli sˈɪks mˈɪliən stˈɪl wˈɜːkɪŋ fˈʊltˈaɪm: wˈʌn θˈaʊzənd wˈʌn hˈʌndɹɪd sˈɪkstifˈaɪv dˈɑːlɚz ɐ wˈiːk, ɐbˌaʊt sˈɪksti θˈaʊzənd sˈɪks hˈʌndɹɪd ɐ jˈɪɹ.`
17. `ɪf juː wˈɜːk fˈʊltˈaɪm ænd ˈɜːn mˈɔːɹ ðɐn jʊɹ ɡɹˈuːps nˈʌmbɚ, jʊɹ ɪnðə tˈɑːp hˈæf fɔːɹ jʊɹ ˈeɪdʒ. ˈɜːn lˈɛs, ænd jʊɹ ɪnðə bˈɑːɾəm hˈæf.`
18. `lˈʊk æt ðə ʃˈeɪp: ɐ stˈiːp klˈaɪm tə ðə θˈɜːɾifˈaɪv tə fˈɔːɹɾifˈɔːɹ ɡɹˈuːp, ˈɔːlmoʊst flˈæt θɹuː fˈɪftifˈɔːɹ, ðˈɛn lˈoʊɚ.`
19. `wˈʌn kˈɔːʃən: ðɪs ɪz ɐ snˈæpʃɑːt ʌv dˈɪfɹənt pˈiːpəl ɪnðə sˈeɪm θɹˈiː mˈʌnθs, nˌɑːɾə fˈɔːɹkæst ʌv jʊɹ ˈoʊn pˈeɪ.`
20. `ɪt dˈʌzənt sˈeɪ jʊɹ pˈeɪ stˈɑːps ɹˈaɪzɪŋ æt fˈɔːɹɾifˈaɪv. ɪt sˈɛz ðə pˈiːpəl hˌuː ɑːɹ fˈɔːɹɾifˈaɪv tə fˈɪftifˈɔːɹ tədˈeɪ ˈɜːn ɐbˌaʊt ðə sˈeɪm æz ðə ɡɹˈuːp tˈɛn jˈɪɹz jˈʌŋɡɚ.`
21. `ænd ˈeɪdʒ ɪz nˌɑːt ðə bˈɪɡɪst dᵻvˈaɪdɚ. ɐmˌʌŋ fˈʊltˈaɪm wˈɜːkɚz twˈɛntifˈaɪv ænd ˈoʊldɚ, ðoʊz wɪð ɐ bˈætʃəlɚz dᵻɡɹˈiː ɔːɹ mˈɔːɹ hæv ɐ mˈiːdiːən ʌv wˈʌn θˈaʊzənd sˈɛvən hˈʌndɹɪd fˈɪftitˈuː dˈɑːlɚz ɐ wˈiːk, ɐɡˈɛnst nˈaɪn hˈʌndɹɪd nˈaɪntiθɹˈiː fɔːɹ ðoʊz wɪð ˈoʊnli ɐ hˈaɪ skˈuːl dɪplˈoʊmə.`
22. `ðæt ɡˈæp, sˈɛvən hˈʌndɹɪd fˈɪftinˈaɪn dˈɑːlɚz ɐ wˈiːk, ɪz ɐbˌaʊt θɹˈiː tˈaɪmz ðə wˈaɪdɪst ɡˈæp bᵻtwˌiːn ˌɛni tˈuː ˈeɪdʒ ɡɹˈuːps ˌoʊvɚ twˈɛntifˈaɪv.`
23. `nˈaʊ splˈɪt ˈiːtʃ ˈeɪdʒ ɡɹˈuːp ˌɪntʊ mˈɛn ænd wˈɪmɪn.`
24. `mˈɛnz mˈiːdiːən ɪz hˈaɪɪst æt fˈɔːɹɾifˈaɪv tə fˈɪftifˈɔːɹ: wˈʌn θˈaʊzənd fˈaɪv hˈʌndɹɪd sˈɪkstiθɹˈiː dˈɑːlɚz ɐ wˈiːk, ɐbˌaʊt ˈeɪɾiwˈʌn θˈaʊzənd θɹˈiː hˈʌndɹɪd ɐ jˈɪɹ.`
25. `wˈɪmɪnz mˈiːdiːən ɪz hˈaɪɪst wˈʌn ɡɹˈuːp ˈɜːlɪɚ, æt θˈɜːɾifˈaɪv tə fˈɔːɹɾifˈɔːɹ: wˈʌn θˈaʊzənd tˈuː hˈʌndɹɪd sˈɪkstiθɹˈiː dˈɑːlɚz ɐ wˈiːk, ɐbˌaʊt sˈɪkstifˈaɪv θˈaʊzənd sˈɛvən hˈʌndɹɪd ɐ jˈɪɹ.`
26. `ænd ðə ɡˈæp ɪz wˈaɪdɚɹ ɪnðɪ ˈoʊldɚ ɡɹˈuːps: wˈɪmɪnz mˈiːdiːən ɪz ɐbˌaʊt nˈaɪnti pɚsˈɛnt ʌv mˈɛnz æt twˈɛntifˈaɪv tə θˈɜːɾifˈɔːɹ, ænd ɐbˌaʊt sˈɛvəntisˈɪks pɚsˈɛnt æt fˈɪftifˈaɪv tə sˈɪkstifˈɔːɹ.`
27. `ðiːz ɑːɹ ɹˈɔː mˈiːdiːənz: ðeɪ dˈoʊnt ɐdʒˈʌst fɔːɹ ˌɑːkjʊpˈeɪʃən, ˈaʊɚz ɔːɹ ɛkspˈiəɹɪəns.`
28. `nˈaʊ fɚɡˈɛt ˈeɪdʒ, ænd ɹˈæŋk jɔːɹsˈɛlf ɐɡˈɛnst ˈɔːl wˈʌn hˈʌndɹɪd twˈɛntitˈuː mˈɪliən fˈʊltˈaɪm wˈɜːkɚz.`
29. `ðə bˈɑːɾəm tˈɛn pɚsˈɛnt ˈɜːn lˈɛs ðɐn sˈɪks hˈʌndɹɪd θˈɜːɾifˈɔːɹ dˈɑːlɚz ɐ wˈiːk, ɐbˌaʊt θˈɜːɾiθɹˈiː θˈaʊzənd ɐ jˈɪɹ.`
30. `ɐ kwˈɔːɹɾɚɹ ˈɜːn lˈɛs ðɐn ˈeɪt hˈʌndɹɪd fˈɔːɹtinˈaɪn dˈɑːlɚz ɐ wˈiːk, ɐbˌaʊt fˈɔːɹɾifˈɔːɹ θˈaʊzənd ɐ jˈɪɹ.`
31. `ðə mˈɪdəl ɪz wˈʌn θˈaʊzənd tˈuː hˈʌndɹɪd θˈɜːɾitˈuː dˈɑːlɚz ɐ wˈiːk, ɐbˌaʊt sˈɪkstifˈɔːɹ θˈaʊzənd ɐ jˈɪɹ.`
32. `əbˌʌv wˈʌn θˈaʊzənd nˈaɪn hˈʌndɹɪd ˈeɪt dˈɑːlɚz ɐ wˈiːk, ɐbˌaʊt nˈaɪntinˈaɪn θˈaʊzənd ɐ jˈɪɹ, jʊɹ ɪnðə tˈɑːp kwˈɔːɹɾɚ.`
33. `ænd ðə tˈɑːp tˈɛn pɚsˈɛnt stˈɑːɹts æt tˈuː θˈaʊzənd nˈaɪn hˈʌndɹɪd nˈaɪntiːn dˈɑːlɚz ɐ wˈiːk: ɐbˌaʊt wˈʌn hˈʌndɹɪd fˈɪftitˈuː θˈaʊzənd dˈɑːlɚz ɐ jˈɪɹ.`
34. `wˈʌn mˈɔːɹ nˈʌmbɚ: ˌoʊvɚ ðə pˈæst jˈɪɹ, ðæt mˈiːdiːən pˈeɪtʃɛk ɡɹˈuː wˈʌn pˈɔɪnt fˈaɪv pɚsˈɛnt, wˌaɪl kənsˈuːmɚ pɹˈaɪsᵻz ɹˈoʊz θɹˈiː pˈɔɪnt fˈaɪv pɚsˈɛnt.`
35. `sˌoʊ ðə tˈɪpɪkəl pˈeɪtʃɛk lˈɔst ɡɹˈaʊnd tə pɹˈaɪsᵻz.`
36. `sˈoʊ: fˈaɪnd jʊɹ ˈeɪdʒ ɡɹˈuːps mˈiːdiːən, sˈiː wˌɪtʃ sˈaɪd ʌv ɪt jʊɹ ˈɔn, ænd ɹᵻmˈɛmbɚɹ ɪt mˈɛʒɚz ɐ pˈeɪtʃɛk, nˌɑːt wˈɛlθ.`
37. `ɐ bˈɪɡɚ pˈeɪtʃɛk ˈoʊnli bˈɪldz wˈɛlθ wɛn pˈɑːɹt ʌv ɪt ɡˈɛts sˈeɪvd ænd ɪnvˈɛstᵻd.`
38. `wˌɛɹ dˈuː juː stˈænd: əbˌʌv ɔːɹ bᵻlˌoʊ ðə mˈiːdiːən fɔːɹ jʊɹ ˈeɪdʒ?`
39. `kˈɑːmɛnt jʊɹ ˈeɪdʒ ɡɹˈuːp ænd əbˌʌv ɔːɹ bᵻlˈoʊ, sˈɛnd ðɪs tə sˈʌmwʌn hˌuːz ɐbˌaʊt tʊ ˈæsk fɚɹɚ ɹˈeɪz, ænd fˈɑːloʊ mˈʌni skˈoʊp fɔːɹ mˈɔːɹ mˈʌni mˈæθ.`

## Word start times (s)

0. This 0.00, is 0.27, the 0.44, typical 0.62, full-time 1.25, pay 1.87, in 2.13, America 2.31, at 2.93, every 3.11, age: 3.47, about 3.82, thirty-five 4.21, thousand 4.84, five 5.39, hundred 5.70, dollars 6.25, a 6.64, year 6.72, for 6.96, teenagers, 7.19, about 7.89, seventy-three 8.32, thousand 9.17, five 9.77, hundred 10.11, for 10.71, ages 10.96, thirty-five 11.47, to 12.15, forty-four, 12.33, and 13.01, no 13.26, older 13.52, group 13.95, earns 14.29, more. 14.54
1. Where 15.05, do 15.25, you 15.38, stand 15.51, for 15.85, your 16.05, age? 16.25
2. Find 16.73, your 16.93, age 17.12, group, 17.26, and 17.50, stay 17.72, for 18.02, the 18.23, number 18.46, that 18.90, puts 19.19, a 19.48, paycheck 19.56, in 20.15, the 20.29, top 20.52, ten 20.74, percent. 20.96
3. These 21.92, numbers 22.24, come 22.70, from 22.95, the 23.21, Bureau 23.41, of 23.79, Labor 23.92, Statistics, 24.25, for 24.89, July 25.10, through 25.37, September 25.86, of 26.48, twenty 26.61, twenty-six, 27.03, and 27.65, they 27.85, cover 28.13, one 28.48, hundred 28.68, twenty-two 29.17, million 29.79, full-time 30.27, wage 30.83, and 31.10, salary 31.31, workers. 31.73
4. It's 32.33, their 32.53, usual 32.74, weekly 33.15, pay 33.49, before 33.69, taxes, 34.03, including 34.44, the 35.21, overtime, 35.40, tips 36.17, and 36.47, commissions 36.70, they 37.30, usually 37.53, get, 38.06, and 38.29, we 38.54, multiply 38.70, it 39.44, by 39.60, fifty-two 39.84, weeks 40.42, to 40.74, show 40.91, a 41.15, year. 41.24
5. Full-time 41.60, means 42.27, thirty-five 42.65, hours 43.42, a 43.80, week 43.90, or 44.19, more, 44.38, so 44.66, part-time 44.93, workers 45.64, and 46.09, the 46.36, self-employed 46.53, are 47.51, not 47.69, in 47.96, these 48.14, numbers. 48.41
6. And 49.06, every 49.27, figure 49.63, is 50.06, a 50.20, median: 50.28, line 50.70, up 50.96, all 51.08, the 51.27, workers 51.46, by 51.91, pay, 52.03, and 52.22, the 52.46, median 52.69, is 53.16, the 53.32, one 53.55, in 53.79, the 53.95, middle. 54.18
7. An 54.77, average 54.91, is 55.35, different, 55.49, because 56.00, the 56.36, biggest 56.50, paychecks 56.93, pull 57.49, it 57.71, up. 57.85
8. Social 58.11, Security's 58.54, wage 59.33, data 59.68, for 60.04, twenty 60.26, twenty-five 60.68, shows 61.40, it: 61.68, the 61.83, average 61.97, was 62.40, about 62.61, sixty-nine 62.97, thousand 63.68, nine 64.18, hundred 64.47, dollars, 64.97, but 65.33, the 65.58, median 65.75, was 66.26, about 66.52, forty-six 66.94, thousand 67.70, eight 68.29, hundred. 68.55
9. So 69.26, most 69.50, workers 69.89, earn 70.28, less 70.44, than 70.68, the 70.91, average, 71.07, and 71.54, that's 71.80, why 72.14, we 72.39, use 72.57, the 72.82, median 72.99, here. 73.51
10. Start 74.21, with 74.58, teenagers, 74.80, sixteen 75.47, to 75.98, nineteen: 76.13, six 76.64, hundred 77.03, eighty-two 77.70, dollars 78.28, a 78.76, week, 78.86, about 79.15, thirty-five 79.57, thousand 80.24, five 80.83, hundred 81.17, a 81.75, year. 81.84, Fewer 82.09, than 82.42, two 82.68, million 82.84, of 83.35, them 83.52, work 83.77, full-time. 84.02
11. Ages 84.73, twenty 85.18, to 85.64, twenty-four: 85.79, eight 86.47, hundred 86.72, two 87.31, dollars 87.48, a 87.90, week, 87.98, about 88.23, forty-one 88.65, thousand 89.33, seven 89.92, hundred 90.34, a 90.93, year. 91.02
12. Twenty-five 91.39, to 92.06, thirty-four: 92.19, one 92.86, thousand 93.06, one 93.60, hundred 93.80, seventy-three 94.27, dollars 95.07, a 95.54, week, 95.61, about 95.88, sixty-one 96.27, thousand 96.90, a 97.53, year. 97.61, That's 97.92, forty-six 98.39, percent 99.02, more 99.57, than 99.89, ages 100.20, twenty 100.51, to 100.99, twenty-four, 101.14, the 101.93, biggest 102.11, step 102.54, on 102.78, the 102.90, chart. 103.09
13. Thirty-five 103.51, to 104.20, forty-four: 104.37, one 105.06, thousand 105.31, four 105.92, hundred 106.17, fourteen 106.78, dollars 107.29, a 107.72, week, 107.81, about 108.06, seventy-three 108.47, thousand 109.28, five 109.85, hundred 110.18, a 110.75, year, 110.83, the 111.07, highest 111.23, of 111.72, any 111.89, age 112.13, group. 112.45
14. Forty-five 113.06, to 113.84, fifty-four: 114.01, one 114.70, thousand 114.96, four 115.57, hundred 115.83, seven 116.44, dollars 116.87, a 117.30, week, 117.39, about 117.65, seventy-three 118.08, thousand 118.94, two 119.55, hundred 119.72, a 120.33, year. 120.42, That's 120.67, seven 121.02, dollars 121.45, a 121.89, week 121.97, less, 122.23, basically 122.49, a 123.27, tie. 123.37
15. Fifty-five 123.78, to 124.48, sixty-four: 124.64, one 125.34, thousand 125.58, three 126.12, hundred 126.36, seventy-six 126.91, dollars 127.77, a 128.16, week, 128.24, about 128.47, seventy-one 128.88, thousand 129.71, six 130.29, hundred 130.62, a 131.20, year. 131.28
16. And 131.65, sixty-five 131.85, and 132.48, older, 132.69, for 133.04, the 133.24, nearly 133.45, six 133.87, million 134.08, still 134.56, working 134.91, full-time: 135.40, one 135.95, thousand 136.18, one 136.79, hundred 137.02, sixty-five 137.56, dollars 138.25, a 138.78, week, 138.86, about 139.16, sixty 139.54, thousand 139.93, six 140.54, hundred 140.77, a 141.30, year. 141.38
17. If 141.80, you 141.95, work 142.17, full-time 142.47, and 143.06, earn 143.28, more 143.57, than 143.87, your 144.16, group's 144.46, number, 144.97, you're 145.41, in 145.76, the 145.87, top 146.04, half 146.22, for 146.44, your 146.62, age. 146.85, Earn 147.02, less, 147.25, and 147.48, you're 147.66, in 148.03, the 148.15, bottom 148.34, half. 148.71
18. Look 149.40, at 149.63, the 149.79, shape: 149.95, a 150.26, steep 150.34, climb 150.65, to 151.04, the 151.19, thirty-five 151.35, to 151.97, forty-four 152.13, group, 152.75, almost 153.07, flat 153.69, through 154.05, fifty-four, 154.31, then 155.03, lower. 155.30
19. One 155.77, caution: 155.97, this 156.41, is 156.67, a 156.80, snapshot 156.86, of 157.38, different 157.50, people 158.08, in 158.46, the 158.59, same 158.78, three 159.04, months, 159.36, not 159.75, a 159.97, forecast 160.04, of 160.63, your 160.78, own 161.08, pay. 161.30
20. It 161.65, doesn't 161.82, say 162.37, your 162.63, pay 162.90, stops 163.17, rising 163.62, at 164.16, forty-five. 164.34, It 165.15, says 165.33, the 165.60, people 165.78, who 166.23, are 166.41, forty-five 166.59, to 167.40, fifty-four 167.58, today 168.30, earn 168.75, about 168.93, the 169.38, same 169.56, as 169.92, the 170.10, group 170.28, ten 170.64, years 170.91, younger. 171.27
21. And 171.84, age 172.07, is 172.39, not 172.54, the 172.78, biggest 172.93, divider. 173.40, Among 173.95, full-time 174.26, workers 174.81, twenty-five 175.20, and 175.98, older, 176.22, those 176.61, with 176.92, a 177.16, bachelor's 177.23, degree 177.86, or 178.25, more 178.41, have 178.64, a 178.88, median 178.95, of 179.42, one 179.58, thousand 179.81, seven 180.36, hundred 180.75, fifty-two 181.30, dollars 181.84, a 182.24, week, 182.31, against 182.55, nine 182.99, hundred 183.28, ninety-three 183.80, for 184.46, those 184.68, with 184.98, only 185.20, a 185.57, high 185.64, school 185.86, diploma. 186.16
22. That 186.87, gap, 186.99, seven 187.11, hundred 187.61, fifty-nine 188.31, dollars 189.21, a 189.71, week, 189.81, is 190.11, about 190.27, three 190.67, times 190.91, the 191.32, widest 191.48, gap 192.04, between 192.28, any 192.77, two 193.01, age 193.17, groups 193.49, over 193.89, twenty-five. 194.22
23. Now 195.47, split 195.69, each 196.05, age 196.26, group 196.55, into 196.84, men 197.13, and 197.34, women. 197.56
24. Men's 198.04, median 198.41, is 198.97, highest 199.15, at 199.70, forty-five 199.89, to 200.72, fifty-four: 200.91, one 201.64, thousand 201.88, five 202.44, hundred 202.76, sixty-three 203.31, dollars 204.03, a 204.43, week, 204.51, about 204.75, eighty-one 205.17, thousand 205.76, three 206.34, hundred 206.59, a 207.18, year. 207.27
25. Women's 207.64, median 208.19, is 208.75, highest 208.93, one 209.49, group 209.77, earlier, 210.14, at 210.51, thirty-five 210.68, to 211.39, forty-four: 211.56, one 212.27, thousand 212.48, two 212.98, hundred 213.12, sixty-three 213.63, dollars 214.27, a 214.63, week, 214.70, about 214.92, sixty-five 215.37, thousand 216.26, seven 216.89, hundred 217.34, a 217.97, year. 218.06
26. And 218.45, the 218.68, gap 218.90, is 219.13, wider 219.28, in 219.66, the 219.81, older 220.04, groups: 220.41, women's 220.87, median 221.43, is 221.91, about 222.07, ninety 222.47, percent 222.95, of 223.51, men's 223.67, at 224.07, twenty-five 224.23, to 225.03, thirty-four, 225.19, and 225.99, about 226.23, seventy-six 226.63, percent 227.43, at 227.99, fifty-five 228.15, to 228.87, sixty-four. 229.03
27. These 229.87, are 230.16, raw 230.36, medians: 230.56, they 231.26, don't 231.44, adjust 231.75, for 232.11, occupation, 232.30, hours 232.91, or 233.33, experience. 233.55
28. Now 235.17, forget 235.41, age, 235.82, and 236.15, rank 236.39, yourself 236.72, against 237.28, all 237.77, one 237.93, hundred 238.18, twenty-two 238.75, million 239.40, full-time 239.88, workers. 240.45
29. The 240.98, bottom 241.16, ten 241.60, percent 241.86, earn 242.39, less 242.57, than 242.83, six 243.10, hundred 243.45, thirty-four 244.07, dollars 244.69, a 245.13, week, 245.22, about 245.49, thirty-three 245.91, thousand 246.52, a 247.12, year. 247.20
30. A 247.58, quarter 247.66, earn 248.22, less 248.38, than 248.62, eight 248.87, hundred 249.11, forty-nine 249.67, dollars 250.39, a 250.79, week, 250.87, about 251.12, forty-four 251.52, thousand 252.16, a 252.73, year. 252.81
31. The 253.17, middle 253.32, is 253.69, one 253.84, thousand 254.06, two 254.59, hundred 254.73, thirty-two 255.26, dollars 255.70, a 256.08, week, 256.15, about 256.37, sixty-four 256.85, thousand 257.71, a 258.39, year. 258.48
32. Above 258.89, one 259.17, thousand 259.34, nine 259.79, hundred 260.01, eight 260.41, dollars 260.69, a 261.08, week, 261.14, about 261.36, ninety-nine 261.73, thousand 262.46, a 263.05, year, 263.13, you're 263.42, in 263.82, the 263.95, top 264.15, quarter. 264.34
33. And 264.93, the 265.15, top 265.30, ten 265.52, percent 265.74, starts 266.19, at 266.63, two 266.78, thousand 266.93, nine 267.45, hundred 267.75, nineteen 268.26, dollars 268.79, a 269.16, week: 269.23, about 269.45, one 269.92, hundred 270.19, fifty-two 270.85, thousand 271.49, dollars 272.14, a 272.61, year. 272.70
34. One 273.48, more 273.73, number: 273.98, over 274.40, the 274.73, past 274.90, year, 275.23, that 275.49, median 275.74, paycheck 276.24, grew 276.82, one 277.07, point 277.32, five 277.74, percent, 278.07, while 278.58, consumer 278.91, prices 279.49, rose 280.07, three 280.40, point 280.65, five 281.07, percent. 281.40
35. So 282.02, the 282.22, typical 282.36, paycheck 282.83, lost 283.30, ground 283.57, to 283.98, prices. 284.11
36. So: 285.04, find 285.27, your 285.66, age 285.89, group's 286.20, median, 286.59, see 287.05, which 287.21, side 287.52, of 287.83, it 287.98, you're 288.14, on, 288.37, and 288.52, remember 288.80, it 289.54, measures 289.73, a 290.19, paycheck, 290.28, not 290.93, wealth. 291.21
37. A 291.70, bigger 291.77, paycheck 292.08, only 292.63, builds 293.01, wealth 293.40, when 293.71, part 293.94, of 294.25, it 294.41, gets 294.56, saved 294.87, and 295.26, invested. 295.49
38. Where 296.23, do 296.44, you 296.58, stand: 296.73, above 297.08, or 297.42, below 297.60, the 298.02, median 298.19, for 298.71, your 298.97, age? 299.22
39. Comment 299.79, your 300.31, age 300.58, group 300.93, and 301.28, above 301.54, or 301.89, below, 302.07, send 302.51, this 302.86, to 303.12, someone 303.30, who's 303.82, about 304.09, to 304.52, ask 304.70, for 304.96, a 305.31, raise, 305.67, and 305.93, follow 306.29, MoneyScope 306.58, for 306.94, more 307.16, money 307.38, math. 307.67
