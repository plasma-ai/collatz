"""Exact cylinder/residue and forced-offset tests; no asymptotic claim.

Depth first enumeration stores O(depth) data. All reported bounds are exact.
The enumeration uses exact integers and rational interval endpoints.
"""

from fractions import Fraction as F


def check(ok, message):
    if not ok:
        raise RuntimeError(message)


def scan(depth):
    stack = [(0, 1, 0, 0, 0, (0, 1), (3, 2), '')]
    rows = [
        {'N': n, 'count': 0, 'min_positive': None, 'word': None}
        for n in range(depth + 1)
    ]
    while stack:
        n, p, c, r, x, lo, hi, word = stack.pop()
        row = rows[n]
        row['count'] += 1
        if r > 0 and (row['min_positive'] is None or r < row['min_positive']):
            row['min_positive'], row['word'] = (r, word)
        if n == depth:
            continue
        for e in (0, 1):
            bit = (e - x) % 2
            r2 = r + (bit << n)
            xx = x + bit * p
            x2 = (3 * xx + 1) // 2 if e else xx // 2
            p2 = 3 * p if e else p
            c2 = 3 * c if e else c + (1 << n)
            ln, ld = (c2, p2)
            hn, hd = (c2 + 3 * (1 << n), p2)
            lo2 = (ln, ld) if ln * lo[1] > lo[0] * ld else lo
            hi2 = (hn, hd) if hn * hi[1] < hi[0] * hd else hi
            if lo2[0] * hi2[1] < hi2[0] * lo2[1]:
                stack.append((n + 1, p2, c2, r2, x2, lo2, hi2, word + str(e)))
    return rows


def finite_formula_checks():
    rows = scan(12)
    out = []
    for m in range(1, 1 << 12):
        x = m
        p, c = (1, 0)
        lo, hi = (F(0), F(3, 2))
        states = []
        for n in range(12):
            states.append(x)
            e = x % 2
            p, c = (3 * p, 3 * c) if e else (p, c + (1 << n))
            x = (3 * x + 1) // 2 if e else x // 2
            lo, hi = (max(lo, F(c, p)), min(hi, F(c + 3 * (1 << n), p)))
            if lo >= hi:
                break
        else:
            t = (lo + hi) / 2
            first_t = t
            for x in states[:-1]:
                e = x % 2
                y = x + 1 + t
                nn = y // 2
                frac = y / 2 - nn
                check(int(y) % 2 == 0 and 0 < frac < F(1, 2), 'OC4 floor')
                check(e == int(t < 1), 'OC1 forced itinerary')
                t2 = 3 * t / 2 if e else (t - 1) / 2
                x2 = (3 * x + 1) // 2 if e else x // 2
                n2 = (x2 + 1 + t2) // 2
                if e:
                    check(n2 == (3 * nn + 1) // 2, 'OC4 ceiling')
                    check((nn % 2 == 0) == (frac < F(1, 3)), 'OC4 parity')
                else:
                    check(nn % 2 == 0 and n2 == nn // 2, 'OC4 halving')
                    check(frac < F(1, 4), 'OC4 even fraction')
                cc = 1 + t
                check(1 + t2 == ((3 * cc - 1) / 2 if e else cc / 2), 'SK sign')
                t = t2
            out.append({'m': m, 't0': str(first_t)})
    check(len(out) == rows[12]['count'], 'finite residue completeness')
    return {'tested_sources': len(out), 'sources': out}
