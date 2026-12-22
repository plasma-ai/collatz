"""Replay a coarse lift with a stronger entrance density."""

from bisect import bisect_left, bisect_right
from functools import lru_cache
from fractions import Fraction as F
from pathlib import Path

U = 65536
root = 4503551994910841
scale = 1 << 52
if not (root**U < 2 ** (52 * U - 1) < (root + 1) ** U):
    raise ArithmeticError('root**U < 2**(52*U-1) < (root+1)**U')
upper, lower = [scale], [scale]
for _ in range(U - 1):
    lower.append(lower[-1] * root >> 52)
    upper.append((upper[-1] * (root + 1) + scale - 1) >> 52)


def up(x):
    return ((upper[x % U] - 1) >> (x // U)) + 1


def lo(x):
    return lower[x % U] >> (x // U)


def at_most(p):
    """Least found y with 2^(-y/U) <= p/scale, or an invalid marker."""
    a, b = -1, 20 * U + 1
    while b - a > 1:
        m = (a + b) // 2
        if up(m) <= p:
            b = m
        else:
            a = m
    return b


def at_least(p):
    """Largest found y with 2^(-y/U) >= p/scale."""
    a, b = 0, 20 * U + 1
    if not (0 <= p <= scale):
        raise ArithmeticError('0 <= p <= scale')
    while b - a > 1:
        m = (a + b) // 2
        if lo(m) >= p:
            a = m
        else:
            b = m
    return a


def unpack():
    assets = Path(__file__).resolve().parents[1] / 'assets'
    mesh = [
        tuple(map(int, line.split()))
        for line in (assets / 'mesh.txt').read_text().splitlines()
    ]
    L, H = map(list, zip(*mesh, strict=True))
    if not (len(L) == 15325 and L[0] == 0 and sorted(L) == L and sorted(H) == H):
        raise ArithmeticError(
            'len(L)==15325 and L[0]==0 and sorted(L)==L and sorted(H)==H'
        )
    if not (all(0 <= x <= y < 2**28 for x, y in mesh)):
        raise ArithmeticError('all(0<=x<=y<2**28 for x,y in mesh)')
    profiles = []
    for row in (assets / 'profiles.txt').read_text().splitlines():
        w, d, j, r, *v = map(int, row.split())
        if not (w in (0, 1) and j in (3, 4) and 0 <= d < 8192 and 0 <= r < 8192):
            raise ArithmeticError(
                'w in (0,1) and j in (3,4) and 0<=d<8192 and 0<=r<8192'
            )
        if not (len(v) == 8 and all(0 <= i < 128 for i in v)):
            raise ArithmeticError('len(v)==8 and all(0<=i<128 for i in v)')
        profiles.append((w, d, j, r, v[:4], v[4:]))
    if not (len(profiles) == 1160):
        raise ArithmeticError('len(profiles)==1160')
    return profiles, L, H


def entrance(b):
    if not (1 <= b <= 10):
        raise ArithmeticError('1 <= b <= 10')
    mean = F('.885') * (F('8.2') - F('1e-9'))
    cap = F('.886') * F('.376') * 136
    threshold = F('5.765')
    sqroot = 2 ** (b // 2) * (F('1.414214') if b % 2 else 1)
    if not (sqroot**2 >= 2**b):
        raise ArithmeticError('sqroot**2 >= 2**b')
    coverage = (mean - threshold - F('.041750169') * sqroot - F('1e-9') * 2**b) / (
        cap - threshold
    )
    marks = 2086940214426410879076929400667441140213802487494862683991484086987190612
    p = coverage * marks / 3**154
    if not (0 < p < 1):
        raise ArithmeticError('0 < p < 1')
    return at_least(scale - int(scale * p))


def coarse(profiles, L, H, seed, kmax=65, amax=300):
    @lru_cache(None)
    def to_success(x):
        return at_most(scale - up(x))

    @lru_cache(None)
    def to_failure(x):
        return at_least(scale - lo(x))

    rows = {5: [0] * (amax + 1)}
    for k in range(6, kmax + 1):
        row = [seed] * (amax + 1)
        for wide, width, short, shift, mult, lag in profiles:
            j = k - 1 - wide
            if j < 6:
                continue
            slack = 200 * width - 317 * (636 + 13 * j) - 6000
            if slack < 0 or slack > 200 * 100:
                continue
            prev = rows[j]
            M = short + sum(mult)
            if not (M >= 2):
                raise ArithmeticError('M >= 2')
            # The output budget index is a+wide.
            for a in range(max(lag), amax + 1 - wide):
                S = (
                    short * prev[a]
                    + mult[0] * prev[a - lag[0]]
                    + mult[1] * prev[a - lag[1]]
                    + mult[2] * prev[a - lag[2]]
                    + mult[3] * prev[a - lag[3]]
                )
                x = S // M
                for _ in range(3):
                    i = bisect_right(L, x) - 1
                    if not (i >= 0):
                        raise ArithmeticError('i >= 0')
                    y = (S + max(0, L[i] - H[max(i - shift, 0)] - 2)) // M
                    if y <= x:
                        break
                    x = y
                # Only these profiles have the separate success estimate.
                if sum(mult[1:]) == 0:
                    V = to_success(prev[a - lag[0]])
                    h = bisect_left(H, V - 1) - 1
                    if V <= 20 * U and h >= 0:
                        gain = max(0, L[h] - H[max(h - shift, 0)] - 2)
                        if not (H[h] + 1 < V and 0 <= gain < V):
                            raise ArithmeticError('H[h]+1 < V and 0 <= gain < V')
                        x = max(x, to_failure(V - gain // M))
                row[a + wide] = max(row[a + wide], x)
        for a in range(amax + 1):
            row[a] = max(row[a], row[a - 1] if a else 0, rows[k - 1][a])
        rows[k] = row
        for a, x in enumerate(row):
            if not a or row[a - 1] < x:
                yield 636 + 13 * k, 187 * k - 276 + 107 * a, x


B = 10


def combine(tables):
    totals = {}
    for b, table in enumerate(tables, 1):
        for n, C, x in table:
            row = totals.setdefault((n, C), {})
            row[b] = x
    prev = {}
    for (n, C), row in sorted(totals.items()):
        if n != prev.get('n'):
            prev = {'n': n}
            last = 0
        prev.update(row)
        failures = scale + sum(up(prev.get(b, 0)) << (B - b) for b in range(1, B + 1))
        y = at_least((failures + (1 << B) - 1) >> B)
        if y > last:
            yield n + 1800, C, y
            last = y


if __name__ == '__main__':
    data = unpack()
    starts = [entrance(b) for b in range(1, B + 1)]
    if not (starts == [238, 234, 229, 220, 209, 193, 169, 137, 91, 25]):
        raise ArithmeticError('starts==[238,234,229,220,209,193,169,137,91,25]')
    entries = list(combine(coarse(*data, v) for v in starts))
    if not (len(entries) == 13218 and (3138, 34539, 524639) in entries):
        raise ArithmeticError('len(entries)==13218 and (3138,34539,524639) in entries')
    for row in entries:
        print(*row)
