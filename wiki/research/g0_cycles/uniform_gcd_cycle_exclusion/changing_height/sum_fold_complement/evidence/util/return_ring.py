"""Exact compressed return-ring construction, with its inverse lift retained."""
from exact_tools import Q, rho, source, primitive
from math import gcd, lcm
import random

def ring(alpha, rev, H):
    w, signs, xs, ys, D, M = source(alpha, rev, H)
    B = 1 << H
    C = B * B - 1
    Delta = D * M
    G = gcd(B + 1, D) * gcd(B - 1, M)
    F = C // G
    starts = sorted(((p + 1) % len(alpha) for p in rev))
    rows = []
    for i in starts:
        j = i
        letters = []
        while True:
            letters.append(alpha[j % len(alpha)])
            if j % len(alpha) in rev:
                break
            j += 1
        A = sum(letters)
        E = A - H
        l, s = (xs[i], ys[i]) if signs[i] > 0 else (ys[i], xs[i])
        c = Q(l - s, Delta * (1 << E) * F)
        if not (c > 0 and c.numerator % 2 and c.denominator % 2):
            raise RuntimeError('Failed obligation: c > 0 and c.numerator % 2 and c.denominator % 2')
        rows.append(dict(q=len(letters), A=A, E=E, R=rho(letters), c=c, small=Q(s, Delta), large=Q(l, Delta)))
    for k, row in enumerate(rows):
        prev, nxt = (rows[k - 1], rows[(k + 1) % len(rows)])
        if not (1 << row['A'] + nxt['A']) * nxt['c'] == 3 ** (prev['q'] + row['q']) * prev['c'] + G * row['R']:
            raise RuntimeError("Failed obligation: (1 << row['A'] + nxt['A']) * nxt['c'] == 3 ** (prev['q'] + row['q']) * prev['c'] + G * row['R']")
        if not row['small'] == ((1 << row['E']) * row['c'] + 3 ** prev['q'] * prev['c']) / G:
            raise RuntimeError("Failed obligation: row['small'] == ((1 << row['E']) * row['c'] + 3 ** prev['q'] * prev['c']) / G")
    return (w, G, F, rows)
if __name__ == '__main__':
    w, G, F, rows = ring([1, 1, 3], {2}, 2)
    if not (G, F, rows[0]['c']) == (5, 3, Q(19, 59)):
        raise RuntimeError("Failed obligation: (G, F, rows[0]['c']) == (5, 3, Q(19, 59))")
    if not (59 * rows[0]['small'] == 133 and 59 * rows[0]['large'] == 589):
        raise RuntimeError("Failed obligation: 59 * rows[0]['small'] == 133 and 59 * rows[0]['large'] == 589")
    print('forcing-59 control: G=5 F=3 c=19; forcing-one c=19/59')
    random.seed(21603)
    count = 0
    nontrivial_G = 0
    for trial in range(4000):
        H = random.randrange(2, 9)
        t = random.randrange(4, 13)
        r = random.choice([1, 3])
        rev = set(random.sample(range(t), r))
        alpha = [random.randrange(1, 4) + (H if i in rev else 0) for i in range(t)]
        if 1 << sum(alpha) <= 3 ** t:
            continue
        w, G, F, rows = ring(alpha, rev, H)
        count += 1
        d = lcm(*(row['c'].denominator for row in rows))
        if not all(((d * row['small']).denominator == 1 and (d * row['large']).denominator == 1 for row in rows)):
            raise RuntimeError("Failed obligation: all(((d * row['small']).denominator == 1 and (d * row['large']).denominator == 1 for row in rows))")
        if not len({row['c'].denominator for row in rows}) == 1:
            raise RuntimeError("Failed obligation: len({row['c'].denominator for row in rows}) == 1")
        if G > 1:
            nontrivial_G += 1
    print('exact compressed ring checks', count)
    print('nontrivial G cases', nontrivial_G)
    print('integral-c to full ordinary source implication passed in every case')
