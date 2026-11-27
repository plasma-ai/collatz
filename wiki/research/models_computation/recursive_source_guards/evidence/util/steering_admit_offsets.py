"""First test of admitting new original offsets on the certified hard shadow.

The stopping rule is a genuine finite cycle certificate for each companion,
not a fixed depth nonmeeting claim. A cap is separately recorded if reached.
"""
import json
from pathlib import Path
from util.steering_core import word_map
HERE = globals().get('WORK', Path(__file__).resolve().parent.parent / 'output')
prefix = ('11110000' * 41)[:326] + '101' * 100 + '0000100000000'
a, c, h = word_map(map(int, prefix))
if not (len(prefix) == 639 and a == 3 ** 365):
    raise ArithmeticError('len(prefix) == 639 and a == 3 ** 365')
N = -50425 * h - c + 10 * a
R0 = 365
while N % 3 == 0:
    N //= 3
    R0 -= 1
if not (N < 0 and N % 3):
    raise ArithmeticError('N < 0 and N % 3')
LIMIT = 20000
P3 = [1]
for _ in range(4000):
    P3.append(P3[-1] * 3)

def nxt(a, r):
    p = a & 1
    if not p:
        return (a // 2, r, p)
    if r:
        return ((a + P3[r - 1]) // 2, r - 1, p)
    return ((3 * a + 1) // 2, 0, p)
source = []
av, rv, o = (N - 10 * P3[R0], R0, 0)
for t in range(LIMIT + 1):
    source.append((av, rv, o))
    av, rv, p = nxt(av, rv)
    o += p
if not source[639][0:2] == (-50425, 0):
    raise ArithmeticError('source[639][0:2] == (-50425, 0)')
if not source[639][2] == 365:
    raise ArithmeticError('source[639][2] == 365')
if not ''.join((str(aa & 1) for aa, rr, oo in source[:639])) == prefix:
    raise ArithmeticError("''.join((str(aa & 1) for aa, rr, oo in source[:639])) == prefix")
cyc5 = {-5, -7, -10}
other = {-1, 1, 2, -17, -25, -37, -55, -82, -41, -61, -91, -136, -68, -34}

def test(d):
    if d <= R0:
        r = R0 - d
        a = N - P3[r]
    else:
        r = 0
        a = N * P3[d - R0] - 1
    p = 0
    for t, (ax, rx, o) in enumerate(source):
        if d + p == o and a == ax and (r == rx):
            return dict(d=d, verdict='merge', clock=t, after_return=t - 639)
        if t >= 767 and r == 0 and (a in other):
            return dict(d=d, verdict='other_cycle', clock=t)
        if t >= 767 and r == 0 and (a in cyc5):
            for _ in range(3):
                a, r, pp = nxt(a, r)
                p += pp
                t += 1
                ax, rx, o = source[t]
                if d + p == o and a == ax and (r == rx):
                    return dict(d=d, verdict='merge', clock=t, after_return=t - 639)
            return dict(d=d, verdict='same_cycle_nonmerger', clock=t, defect=d + p - o)
        a, r, pp = nxt(a, r)
        p += pp
    return dict(d=d, verdict='cap', clock=LIMIT)
out = []
for m in range(640, 2401):
    for d in (m, -m):
        row = test(d)
        out.append(row)
        if row['verdict'] == 'merge':
            print(json.dumps(row), flush=True)
            (HERE / 'admit_offsets.json').write_text(json.dumps(out, indent=2) + '\n')
            raise ArithmeticError('unexpected formal merger')
    if m % 200 == 0:
        print('tested through', m, flush=True)
from collections import Counter
print('summary', dict(Counter((row['verdict'] for row in out))), flush=True)
(HERE / 'admit_offsets.json').write_text(json.dumps(out, indent=2) + '\n')
