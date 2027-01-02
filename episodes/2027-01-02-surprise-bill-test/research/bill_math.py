#!/usr/bin/env python3
"""Every number in the video: Fed SHED 2025, Table 26 / question EF7A, and the $25-a-week plan."""
import json, math, os
H = os.path.dirname(os.path.abspath(__file__))
SHARE = {'under_100': 18, '100_499': 12, '500_999': 9, '1000_1999': 11, '2000_4999': 12, '5000_up': 38}   # percent of adults, largest emergency expense they could handle right now using only savings
assert sum(SHARE.values()) == 100
bills, out, left = [100, 500, 1000, 2000, 5000], [], []
n = 100
for k in list(SHARE)[:5]: n -= SHARE[k]; out.append(SHARE[k]); left.append(n)
assert left == [82, 70, 61, 50, 38], left            # the report itself: 70 percent at least $500; footnote 39: half $2,000 or more
WEEK = 25; weeks = {b: math.ceil(b / WEEK) for b in bills}
assert weeks[500] == 20 and weeks[1000] == 40 and weeks[2000] == 80 and round(80 / 52, 1) == 1.5
R = dict(bills=bills, out=out, left=left, week=WEEK, weeks=weeks, respondents=6481, unexpected=59, car=30, house=22, medical=21)
if __name__ == '__main__': json.dump(R, open(f'{H}/results.json', 'w'), indent=1); print(R)
