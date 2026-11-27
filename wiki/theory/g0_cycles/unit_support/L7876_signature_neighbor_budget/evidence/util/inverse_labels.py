"""Conditional complete reconstruction in the weight-one ratio coset.

Uses the existing L7856 finite-index argument conditionally, not as an
independently certified premise. Fast Pell construction avoids quadratic
big-integer norm tests at every continued-fraction convergent.
"""

from __future__ import annotations

import json
import time
from fractions import Fraction
from itertools import product
from math import gcd, isqrt, prod
from pathlib import Path

from sympy import Matrix

from .checks import factor, literal, need, valuation
from .pell_interface import local_data, pell_step, smooth

ROOT = Path(__file__).resolve().parents[1] / 'output'


def multiply(A, B):
    a, b, c, d = A
    e, f, g, h = B
    return a * e + b * g, a * f + b * h, c * e + d * g, c * f + d * h


def continuant(values):
    if not values:
        return 1, 0, 0, 1
    if len(values) == 1:
        return values[0], 1, 1, 0
    j = len(values) // 2
    return multiply(continuant(values[:j]), continuant(values[j:]))


def fundamental(D):
    a0 = isqrt(D)
    need(a0 * a0 != D, (D, 'nonsquare'))
    m, d, a = 0, 1, a0
    period = []
    while True:
        m = d * a - m
        d, rem = divmod(D - m * m, d)
        need(rem == 0 and d > 0, (D, 'CF recurrence'))
        a = (a0 + m) // d
        period.append(a)
        if a == 2 * a0:
            break
        need(len(period) < 2000000, (D, 'explicit safety cap'))
    values = [a0] + (period if len(period) % 2 == 0 else period * 2)[:-1]
    x, _, y, _ = continuant(values)
    need(x * x - D * y * y == 1, (D, 'norm one'))
    return x, y, len(period)


def supported_vector(z, S):
    out = []
    for p in S:
        a, b = valuation(z.numerator, p), valuation(z.denominator, p)
        out.append(a - b)
    need(
        prod((Fraction(p) ** v for p, v in zip(S, out)), start=Fraction(1)) == z,
        'full support',
    )
    return Matrix(out)


def classify(name, ns, aa, endpoint, m=3, c=1):
    start = time.monotonic()
    rs = [Fraction(m * n + c, m * n) for n in ns]
    fs = [(factor(x.numerator), factor(x.denominator)) for x in rs]
    S = sorted(set().union(*(set(a) | set(b) for a, b in fs)))
    A = Matrix([[a.get(p, 0) - b.get(p, 0) for a, b in fs] for p in S])
    need(A.rank() == len(rs), (name, 'independent source ratios'))
    # Reachable parity coset; every integer h of weight one occurs here mod 2.
    Ds = set()
    for h in product((0, 1), repeat=len(rs)):
        if sum(h) % 2 == 1:
            parity = A * Matrix(h)
            Ds.add(prod(p for p, z in zip(S, parity) if int(z) % 2))
    need(1 not in Ds, (name, 'fixed odd multiplier valuation'))
    records, candidates = [], set()
    for D in sorted(Ds):
        u, v, period = fundamental(D)
        record = dict(
            D=D, period=period, fundamental_bits=[u.bit_length(), v.bit_length()]
        )
        if not smooth(v, S):
            rest = v
            for p in S:
                while rest % p == 0:
                    rest //= p
            record.update(excluded=True, outside_remainder_bits=rest.bit_length())
            records.append(record)
            continue
        local = {p: local_data(D, u, v, p) for p in S}
        K = prod(p**z for p, (_, z) in local.items())
        limit = max(3, 2 * (K - 1).bit_length() + 2)
        x, y = 1, 0
        hits = []
        for j in range(1, limit + 1):
            x, y = pell_step(x, y, u, v, D)
            for p, (r, b) in local.items():
                need(
                    valuation(y, p) == (b + valuation(j, p) if j % r == 0 else 0),
                    (name, D, j, p, 'local valuation'),
                )
            if smooth(y, S) and x % 2:
                t = (x - 1) // 2
                need(smooth(t, S) and smooth(t + 1, S), 'integer neighbor')
                candidates.add(t)
                hits.append([j, t])
        need(2**limit > K * (limit + 1), 'end of finite index bound')
        record.update(
            excluded=False, u=u, v=v, local=local, K=K, limit=limit, hits=hits
        )
        records.append(record)
    # Full source columns have full rank here, so rational coordinates unique.
    accepted = {1: [], -1: []}
    rational_only = {1: [], -1: []}
    for t in sorted(candidates):
        for sign in (1, -1):
            denominator = t if sign == 1 else t + 1
            numerator = denominator + sign
            if denominator % m or denominator % 2 == 0 or denominator % (m * m) == 0:
                continue
            z = Fraction(numerator, denominator)
            try:
                h, free = A.gauss_jordan_solve(supported_vector(z, S))
            except ValueError:
                continue
            need(free.rows == 0, 'unique coordinates')
            if sum(h) != 1:
                continue
            E = sum(a * b for a, b in zip(aa, h))
            need(E > 0 and E.q == 1, 'eligible dyadic weight')
            n = denominator // m
            y = numerator // 2 ** int(E)
            row = dict(n=n, exponent=int(E), next=y, h=[str(x) for x in h], neighbor=t)
            need(
                m * n + sign == 2 ** int(E) * y and n % 2 and y % 2 and gcd(n, m) == 1,
                (name, sign, row, 'literal unit equation'),
            )
            if any(z.q != 1 for z in h):
                rational_only[sign].append(row)
                continue
            need(
                prod((z ** int(e) for z, e in zip(rs, h)), start=Fraction(1))
                == Fraction(numerator, denominator),
                'literal generated ratio',
            )
            row['h'] = [int(x) for x in h]
            accepted[sign].append(row)
    ans = dict(
        name=name,
        states=ns,
        exponents=aa,
        endpoint=endpoint,
        multiplier=m,
        offset=c,
        ratios=list(map(str, rs)),
        support=S,
        source_rank=A.rank(),
        parity_classes=len(Ds),
        candidate_neighbors=sorted(candidates),
        accepted=accepted,
        nonintegral_coordinates_among_candidates=rational_only,
        certificates=records,
        elapsed_seconds=time.monotonic() - start,
    )
    (ROOT / (name + '.json')).write_text(json.dumps(ans, indent=2) + '\n')
    print(
        name,
        'parity classes',
        len(Ds),
        'neighbors',
        len(candidates),
        'positive',
        len(accepted[1]),
        'negative',
        len(accepted[-1]),
        'rational only',
        list(map(len, rational_only.values())),
        'seconds',
        round(time.monotonic() - start, 3),
        flush=True,
    )
    return ans


def main():
    results = {}
    for name, n, m, c, length in [
        ('T1', 1, 3, 1, None),
        ('M5', 5, 3, -1, None),
        ('M17', 17, 3, -1, None),
        ('F13', 13, 5, 1, None),
        ('F17', 17, 5, 1, None),
        ('R47', 65, 3, 47, None),
        ('P7', 7, 3, 1, 3),
        ('P7_four', 7, 3, 1, 4),
        ('P7_full', 7, 3, 1, None),
        ('P31', 31, 3, 1, 3),
        ('P143', 143, 3, 1, 5),
    ]:
        ns, aa, end = literal(n, m, c, length)
        result = classify(name, ns, aa, end, m, c)
        results[name] = {
            key: result[key]
            for key in (
                'parity_classes',
                'accepted',
                'nonintegral_coordinates_among_candidates',
                'elapsed_seconds',
            )
        }
    (ROOT / 'inverse_summary.json').write_text(json.dumps(results, indent=2) + '\n')


if __name__ == '__main__':
    main()
