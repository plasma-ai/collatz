"""Fixed-forcing run minimum and exact near-critical count restriction.

No arbitrary-run exclusion is claimed. The run product, 2/3-valuations,
and ordinary carry are cross-checked on the declared <=3-high-row domain.
Exact rational logarithm brackets certify the period lower bound from
the ordinary minimum. Changed forcing remains in its own literal rows.
"""

from __future__ import annotations

import json
from fractions import Fraction
from math import gcd
from pathlib import Path

from .common import canon, carry, comps, literal, need

HERE = Path(__file__).resolve().parents[1] / 'output'
H = 30
Q = 331
J = (2**H - 1) // Q


def valuation(x, p):
    n, d = x.numerator, x.denominator
    v = 0
    while n % p == 0:
        n //= p
        v += 1
    while d % p == 0:
        d //= p
        v -= 1
    return v


def log_bracket(z, N=120):
    lo = 2 * sum((z ** (2 * j + 1) / (2 * j + 1) for j in range(N)), Fraction())
    tail = 2 * z ** (2 * N + 1) / ((2 * N + 1) * (1 - z * z))
    return lo, lo + tail


def first_fraction_interval(lo, hi):
    # The endpoints stay Farey neighbors. Every rational strictly between
    # p/q and r/s has denominator at least q+s. The first mediant within
    # (lo,hi) therefore certifies the least possible denominator.
    L = (0, 1)
    R = (1, 0)
    steps = 0
    while True:
        steps += 1
        need(steps < 10000, 'finite Stern-Brocot search')
        p, q = L[0] + R[0], L[1] + R[1]
        mid = Fraction(p, q)
        if mid <= lo:
            L = (p, q)
        elif mid >= hi:
            R = (p, q)
        else:
            break
    need(R[0] * L[1] - L[0] * R[1] == 1, 'Farey neighbors')
    need(Fraction(*L) <= lo < hi <= Fraction(*R), 'whole interval enclosed')
    return dict(left=L, right=R, first=(p, q), steps=steps)


def main():
    need(
        pow(2 * pow(3, -1, Q) % Q, 11, Q) == 1 and 2 * pow(3, -1, Q) % Q != 1,
        'residual order is eleven',
    )
    w0 = (2**32 - Q) // 3
    need(3 * w0 + Q == 2**32 and 0 < w0 < 2**31 and w0 % 2, 'least high-state residue')
    need(3**51 < 2**81 and 3**52 > 2**82, 'critical low-run breakpoint')
    need(
        (2**81 - 3**51) * w0 > Q * 3**50,
        'all a<=50 decrease every positive integer high state',
    )
    w_min = (2**82 - Q) // 3
    need(3 * w_min + Q == 2**82, 'first residue at a>=51')
    m_min = 2**52 * J - 1
    need(2 * J * 2**51 - 1 == m_min, 'original minimum from all post-high states')

    l2, u2 = log_bracket(Fraction(1, 3))
    l3, u3 = log_bracket(Fraction(1, 2))
    alpha_lo, alpha_hi = l3 / u2, u3 / l2
    delta_hi = 1 / (3 * m_min * l2)
    unrestricted = first_fraction_interval(alpha_lo, alpha_hi + delta_hi)
    # A=K+30n and K=11h imply n/h near (11/30)*(alpha-1).
    beta_lo = Fraction(11, 30) * (alpha_lo - 1)
    beta_hi = Fraction(11, 30) * (alpha_hi + delta_hi - 1)
    lattice = first_fraction_interval(beta_lo, beta_hi)
    left = Fraction(11746225569, 54764468839)
    right = Fraction(118256120626, 551345927677)
    need(
        left < beta_lo < beta_hi < right,
        'displayed strict rational interval certificate',
    )
    need(
        right.numerator * left.denominator - left.numerator * right.denominator == 1,
        'displayed endpoints are Farey neighbors',
    )
    need(
        11 * (left.denominator + right.denominator) == 6667214361676,
        'displayed period lower bound',
    )

    rows = []
    for n in range(1, 4):
        stat = dict(
            n=n,
            words=0,
            integer_anchors=0,
            unit_at_331=0,
            minimum_below_ordinary_bound=0,
        )
        for s in range(29 * n + 1, 52 * n):
            K = n + s
            A = 31 * n + s
            D = 2**A - 3**K
            if D <= 0 or gcd(K, A) > 1 or K % 11:
                continue
            for c in comps(s + n, n):
                a = tuple(v - 1 for v in c)
                if canon(a) != a:
                    continue
                C = 0
                S = 0
                for v in a:
                    C = 3 ** (v + 1) * C + Q * 3**v * 2**S
                    S += 31 + v
                w = Fraction(C, D)
                start = w
                ws = []
                e = tuple(x for length in a for x in (31,) + (1,) * length)
                need(2 * J * w - 1 == Fraction(carry(e, 3), D), 'exact original anchor')
                product = Fraction(1)
                for v in a:
                    nxt = 3**v * (3 * w + Q) / 2 ** (31 + v)
                    need(valuation(w, 2) == 0, 'rational high state is 2-adically odd')
                    need(
                        valuation(3 * w + Q, 2) == 31 + v, 'full two-adic run condition'
                    )
                    need(valuation(nxt, 3) == v, 'full three-adic run condition')
                    product *= Fraction(3 ** (v + 1), 2 ** (31 + v)) * (1 + Q / (3 * w))
                    ws.append(w)
                    w = nxt
                need(w == start and product == 1, 'run closure and product identity')
                stat['words'] += 1
                stat['integer_anchors'] += start.denominator == 1
                stat['unit_at_331'] += all(valuation(w, Q) == 0 for w in ws)
                stat['minimum_below_ordinary_bound'] += min(ws) < w_min
        rows.append(stat)

    e = (31, 31) + (1,) * 75
    D = 2 ** sum(e) - 3 ** len(e)
    b = D // gcd(D, carry(e, 3))
    xs = literal(e, 3, b)
    z = [Fraction(x + b, 2 * J) for x in xs]
    need(all(v.denominator == 1 for v in z), 'changed-force normalization integral')
    for i, v in enumerate(e):
        j = (i + 1) % len(e)
        rhs = 3 * z[i] + (b * Q if v == 31 else 0)
        need(2**v * z[j] == rhs, 'full changed-forcing rows retained')
    out = dict(
        w_least_residue=w0,
        high_minimum=w_min,
        source_minimum=m_min,
        period_without_lattice=unrestricted,
        period_with_11_lattice=lattice,
        K_lower_bound=11 * lattice['first'][1],
        finite_rows=rows,
        control=dict(e=e, b=b, x_min=min(xs), x_max=max(xs)),
    )
    (HERE / 'residual.json').write_text(json.dumps(out, indent=1) + '\n')
    print(json.dumps(out, indent=1), flush=True)


if __name__ == '__main__':
    main()
