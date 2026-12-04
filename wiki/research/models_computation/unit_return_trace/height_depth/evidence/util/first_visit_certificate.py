"""Exact certificate that a moving-source-cut first-visit gradient fails."""
from collections import Counter
from fractions import Fraction as F
import json
from pathlib import Path
from checks import require
BASE = Path(__file__).resolve().parents[1] / 'output'
BASE.mkdir(exist_ok=True)
B, PAIR, BITS = (200001, (1079, 1619), 80)
SCALE = 1 << BITS
require(2 ** 19 < 3 ** 12 and 2 ** 46 > 3 ** 29, 'failed check at source line 11')

def root(n, q):
    if n == 0:
        return 0
    x = 1 << (n.bit_length() + q - 1) // q
    while True:
        y = ((q - 1) * x + n // x ** (q - 1)) // q
        if y >= x:
            require(x ** q <= n < (x + 1) ** q, 'failed check at source line 21')
            return x
        x = y

def power_floor(num, den, p, q):
    require(0 < num < den, 'failed check at source line 27')
    return root((num ** p << q * BITS) // den ** p, q)
profiles = {y: Counter() for y in PAIR}
for start in range(PAIR[0], B + 1, 2):
    n, k, A, seen = (start, 0, 0, set())
    while n not in seen:
        seen.add(n)
        if n in profiles and start >= n:
            profiles[n][k, A] += 1
        if n == 1:
            break
        z = 3 * n + 1
        a = (z & -z).bit_length() - 1
        n, k, A = (z >> a, k + 1, A + a)
    require(n == 1, 'failed check at source line 43')
intervals = {}
for y in PAIR:
    low = high = 0
    for (k, A), count in profiles[y].items():
        num, den = (3 ** (k + 1), 2 ** A * (3 * y + 1))
        low += count * power_floor(num, den, 46, 29)
        high += count * (power_floor(num, den, 19, 12) + 1)
    intervals[y] = (F(low, SCALE), F(high, SCALE))
tail_upper = F(6, 7 * root(B ** 7, 12))
margin = intervals[PAIR[0]][0] - intervals[PAIR[1]][1] - tail_upper
require(margin > F(1, 4000), 'failed check at source line 59')
out = dict(B=B, edge=list(PAIR), exponent_interval=['19/12', '46/29'], scaled_power_bits=BITS, tail_upper=str(tail_upper), rigorous_reversal_margin=str(margin), intervals={str(y): list(map(str, intervals[y])) for y in PAIR}, profiles={str(y): [[k, A, count] for (k, A), count in sorted(profiles[y].items())] for y in PAIR})
(BASE / 'first_visit_certificate.json').write_text(json.dumps(out, indent=2))
print('Exact moving-cut reversal:', PAIR, 'margin >', float(margin), 'finite intervals', {y: [float(t) for t in intervals[y]] for y in PAIR}, 'tail <', float(tail_upper), flush=True)
