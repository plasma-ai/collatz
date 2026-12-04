from tools import Checker
CHECKER = Checker(quiet=True)
def require(condition, label):
    if not CHECKER.check(label, bool(condition)):
        raise ValueError(label)
from fractions import Fraction
from itertools import product
from math import gcd
from pathlib import Path
import json

def closed(H, gaps):
    word = tuple((e for g in gaps for e in (1,) * (g - 1) + (H + 1,)))
    A = B = 1
    N = 0
    for e in word:
        N = 3 * N + B * (e != 1)
        A *= 3
        B *= 2 ** e
    require(B > A, 'B > A')
    divisor = gcd(B - A, N)
    d, u = ((B - A) // divisor, N // divisor)
    require(gcd(d, 6) == 1, 'gcd(d, 6) == 1')
    start = u
    boundary = []
    states = []
    for g in gaps:
        require(u % 2 ** (g - 1) == 0, 'u % 2 ** (g - 1) == 0')
        w = u // 2 ** (g - 1)
        require(w % 2 == 1, 'w % 2 == 1')
        boundary.append((w, 3 ** g * w))
        for e in (1,) * (g - 1) + (H + 1,):
            states.append(u)
            nxt = 3 * u + d * (e != 1)
            require(nxt % 2 ** e == 0, 'nxt % 2 ** e == 0')
            u = nxt // 2 ** e
    require(u == start, 'u == start')
    for i, g in enumerate(gaps):
        j = (i + 1) % len(gaps)
        require(2 ** (H + gaps[j]) * boundary[j][0] == boundary[i][1] + d, '2 ** (H + gaps[j]) * boundary[j][0] == boundary[i][1] + d')
    gmax = max(gaps)
    Dmax = 2 ** (H + gmax) - 3 ** gmax
    if Dmax > 0:
        require(d >= Dmax, 'd >= Dmax')
        if len(set(gaps)) > 1:
            require(d > Dmax, 'd > Dmax')
        for _, z in boundary:
            require(Dmax * z <= d * 3 ** gmax, 'Dmax * z <= d * 3 ** gmax')
    minimum = Fraction(2 * (2 ** H - 1) * min(states), d) - 1
    return (d, minimum)

def tiled(gaps):
    """Whether some cyclic boundary gives one big letter per equal block."""
    K, m = (sum(gaps), len(gaps))
    if K % m:
        return False
    k = K // m
    big = []
    p = 0
    for g in gaps:
        p += g
        big.append(p - 1)
    direct = any((all((sum(((p - a) % K // k == j for p in big)) == 1 for j in range(m))) for a in range(k)))
    offsets = [p - j * k for j, p in enumerate(big)]
    criterion = max(offsets) - min(offsets) < k
    require(criterion == direct, 'criterion == direct')
    return direct
rows = []
for H in range(2, 7):
    gmax = 1
    while 3 ** (gmax + 1) < 2 ** (H + gmax + 1):
        gmax += 1
    counts = [0, 0]
    for m in range(1, 5):
        for gaps in product(range(1, gmax + 1), repeat=m):
            d, minimum = closed(H, gaps)
            require(d >= 2 ** H - 1, 'd >= 2 ** H - 1')
            counts[minimum > 1] += 1
    rows.append(dict(H=H, gmax=gmax, minimum_at_most_one=counts[0], minimum_above_one=counts[1]))
cover_cases = []
for gaps in ((4, 4, 4, 4, 5), (3, 3, 3, 7, 7, 7), (3, 3, 7, 7), (4, 5), (3, 5)):
    d, minimum = closed(3, gaps)
    cover_cases.append(dict(H=3, gaps=gaps, d=d, minimum=str(minimum), rotation_cover=tiled(gaps)))
require(not cover_cases[0]['rotation_cover'], "not cover_cases[0]['rotation_cover']")
require(not cover_cases[1]['rotation_cover'], "not cover_cases[1]['rotation_cover']")
require(all((Fraction(row['minimum']) > 1 for row in cover_cases)), "all((Fraction(row['minimum']) > 1 for row in cover_cases))")
cover_tests = 0
for m in range(1, 5):
    for gaps in product(range(1, 8), repeat=m):
        tiled(gaps)
        cover_tests += 1
out = dict(contracting_tests=rows, coverage_controls=cover_cases, block_cover_tests=cover_tests)
(Path(__file__).resolve().parents[1] / 'output' / 'coasts.json').write_text(json.dumps(out, indent=2) + '\n')
print(json.dumps(out, indent=2))
