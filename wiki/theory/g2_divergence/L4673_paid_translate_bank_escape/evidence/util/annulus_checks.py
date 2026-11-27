"""Exact first tests of the negative-carry annulus renewal consumer.

The inequalities checked on finite windows are explicitly not complete-future
renewal certificates. Full D is computed separately for the actual fixtures.
"""

from support import require, OUTPUT, ASSETS
from bisect import bisect_left
from fractions import Fraction as F
from pathlib import Path
import json
import sys
from core import T, d, D, depthword, Jless
from families import inverse_word, lift, signed_quinary
from periodic_tails import PREFIX, cycle_source, shadow_states


def trace(n, a, b, length):
    yq = a * (n + 1) + b - 1
    require(yq.denominator == 1 and yq > 0, 'annulus_checks: check 20')
    y0 = int(yq)
    require(Jless(y0, n), 'annulus_checks: check 22')
    x, y, de, bt = (n, y0, 0, b)
    rows = []
    for t in range(length + 1):
        require(y + 1 == a * F(3) ** de * (x + 1) + bt, 'annulus_checks: check 26')
        rows.append((de, bt, d(y), x, y))
        ex, ey = (x % 2, y % 2)
        an = a * F(3) ** (de + ey - ex)
        bt = (F(3) ** ey * bt + 1 - ey - an * (1 - ex)) / 2
        x, y, de = (T(x), T(y), de + ey - ex)
    return (y0, rows)


def finite_renewal(rows, start, beta, bound):
    length = 1
    while F(3, 2) ** length * beta <= bound:
        length += 1
    last = len(rows) - 1
    for row in rows[start:]:
        require(-bound <= row[1] <= -beta, 'annulus_checks: check 41')
    checks = 0
    patterns = [
        list(range(start, last + 1)),
        list(range(start, last + 1, 5)),
        [start + j * j for j in range(last + 1) if start + j * j <= last],
    ]
    for cuts in patterns:
        if len(cuts) < 3:
            continue
        for i in sorted(set([0, len(cuts) // 4, len(cuts) // 2])):
            base = cuts[i]
            env = max(
                (
                    8 * (cuts[j + 1] - cuts[j]) - 2 * (cuts[j] - base)
                    for j in range(i, len(cuts) - 1)
                )
            )
            for u in range(base, cuts[-1] + 1):
                ai = bisect_left(cuts, u)
                if ai == len(cuts):
                    continue
                bi = bisect_left(cuts, cuts[ai] + length)
                if bi == len(cuts):
                    continue
                require(rows[u][2] <= cuts[bi] - u, 'annulus_checks: check 58')
                require(
                    3 * rows[u][2] - 2 * (u - base)
                    <= F(15, 4) * length + F(27, 32) * env,
                    'annulus_checks: check 59',
                )
                checks += 1
    return dict(
        beta=str(beta), bound=str(bound), run_length=length, finite_inequalities=checks
    )


def main():
    prefix = depthword([(v, 1) for v in PREFIX])
    a, b = (F(43, 64), F(-1325, 4))
    results = []
    for tail, start, beta, bound in [(2, 27, F(15), F(136)), (3, 40, F(1, 2), F(3))]:
        block = depthword([(tail, 1)])
        ns = inverse_word(cycle_source(block), prefix)
        shadow = shadow_states(ns, a, b, 160)
        if tail == 2:
            for t in range(27, 60):
                s, t1 = (shadow[t], shadow[t + 33])
                require(
                    s['x'] == t1['x'] and s['y'] == t1['y'], 'annulus_checks: check 78'
                )
                require(t1['delta'] == s['delta'] - 1, 'annulus_checks: check 79')
                require(s['delta'] <= -4, 'annulus_checks: check 80')
                require(
                    F(s['x']) + 1 < 0 and -135 <= F(s['y']) + 1 <= -16,
                    'annulus_checks: check 81',
                )
                require(-136 <= F(s['b']) <= -15, 'annulus_checks: check 82')
        for rr in (16, 48, 128):
            w = prefix + block * rr
            for mod3 in (0, 1):
                n = lift(w, mod3)
                m, rows = trace(n, a, b, len(w) - 6)
                require(D(n) == 12 and d(m) == 5, 'annulus_checks: check 90')
                require(
                    all((not Jless(row[3], n) for row in rows)),
                    'annulus_checks: check 91',
                )
                check = finite_renewal(rows, start, beta, bound)
                results.append(
                    dict(
                        tail=tail,
                        repetitions=rr,
                        mod3=mod3,
                        n=str(n),
                        m=str(m),
                        Dn=D(n),
                        Dm=D(m),
                        delta_min=min((r[0] for r in rows)),
                        delta_last=rows[-1][0],
                        renewal=check,
                    )
                )
    xc = yc = 1
    for _ in range(12):
        bp = (1 - F(129, 64)) * (xc + 1)
        require(
            yc + 1 == F(129, 64) * (xc + 1) + bp and bp < 0, 'annulus_checks: check 103'
        )
        xc, yc = (T(xc), T(yc))
    require(T(1) == 2 and T(2) == 1 and (3 < 4), 'annulus_checks: check 105')
    controls = signed_quinary()
    for row in controls:
        vals = [F(v) for v in row['cycle']]
        bits = list(map(int, row['bits']))
        p, c = (row['p'], row['c'])
        z = [v - 1 for v in vals] if c == -1 else [3 * v + 1 for v in vals]
        if c == 1:
            require(
                all((v > 0 for v in z)) and p ** sum(bits) < 2 ** len(bits),
                'annulus_checks: check 113',
            )
        else:
            require(p == 3 and all((v >= 0 for v in z)), 'annulus_checks: check 119')
            require(p ** sum(bits) > 2 ** len(bits), 'annulus_checks: check 120')
    out = dict(fixtures=results, controls=controls)
    (OUTPUT / 'annulus_checks.json').write_text(json.dumps(out, indent=2) + '\n')
    print(
        'fixtures',
        len(results),
        'finite inequalities',
        sum((v['renewal']['finite_inequalities'] for v in results)),
    )
    print(
        'tail,r,delta min,last,full Dm',
        [
            (v['tail'], v['repetitions'], v['delta_min'], v['delta_last'], v['Dm'])
            for v in results
        ],
    )


if __name__ == '__main__':
    main()
