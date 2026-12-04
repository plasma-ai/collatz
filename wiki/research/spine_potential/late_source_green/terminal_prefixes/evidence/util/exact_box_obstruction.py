"""Exact counterexamples to independent upper-only terminal pricing.

At each cut and for each M, choose an artificial tail u supported on the
actual selected terminal states, with 0<=u_z<=g(z).  Hence it satisfies
EVERY valid nonnegative subset-mass upper bound.  Different M may use
different tails: an RC allowance must dominate the supremum for its row.
The sum of certified lower bounds on the required allowances exceeds 27/20.
This refutes those early-cut certificates, not an actual Collatz estimate.
"""
from __future__ import annotations

import json
from collections import defaultdict
from fractions import Fraction as F
from functools import lru_cache
from math import isqrt
from pathlib import Path

OUT = Path(__file__).resolve().parents[1] / 'output'
OUT.mkdir(exist_ok=True)
S = 10**30


def check(ok, why):
    if not ok:
        raise AssertionError(why)


def cdiv(x, y):
    return -(-x // y)


def root(v):
    z = isqrt(isqrt(v.numerator * S**4 // v.denominator))
    check(F(z, S) ** 4 <= v < F(z + 1, S) ** 4, 'fourth-root enclosure')
    return (z, z + 1)


al, au = root(F(1, 2))
bl, bu = root(F(3, 2))
g1 = (S * S * (S + bl) // (S * S - al * bl), cdiv(S * S * (S + bu), S * S - au * bu))


def T(x):
    return (3 * x + 1) // 2 if x & 1 else x // 2


@lru_cache(maxsize=None)
def green(x):
    path = []
    z = x
    while z != 1:
        check(len(path) < 20000, ('finite witness unfinished', x, z))
        path.append(z)
        z = T(z)
    lo, hi = g1
    for z in reversed(path):
        wl, wu = (bl, bu) if z & 1 else (al, au)
        lo, hi = (S + wl * lo // S, S + cdiv(wu * hi, S))
    return (lo, hi)


def ceil(x):
    return cdiv(x.numerator, x.denominator)


def groups(N):
    sel = defaultdict(list)
    for x in range(ceil(N - 1), ceil(2 * N - 1)):
        if not x & 1:
            continue
        M = (x + 1 & -(x + 1)).bit_length() - 1
        v = x + 1 >> M
        if 3**M * v % 4 == 3:
            sel[M].append((3**M * v - 1) // 2)
    ans = {}
    for M, A in sorted(sel.items()):
        NM = (F(3, 2) ** M * N + 1) / 2
        lo, hi = (ceil(NM - 1), ceil(2 * NM - 1))
        O = list(range(lo + (lo % 2 == 0), hi, 2))
        check(set(A) <= set(O), 'actual guarded subset')
        qlo, qhi = root(F(3**M, 2 ** (5 * M)))
        correction = 1 + F(2, 3) ** M / N
        ans[M] = (A, O, F(qlo, S) * correction, F(qhi, S) * correction)
    return ans


def exact_rows(N, h):
    data = groups(F(N))
    xs = set((x for A, O, ql, qh in data.values() for x in O))
    rows = {}
    for x in xs:
        z = x
        o = 0
        pl = pu = 0
        for t in range(h):
            wl, wu = root(F(3**o, 2**t))
            pl += wl
            pu += wu
            o += z & 1
            z = T(z)
        wl, wu = root(F(3**o, 2**h))
        rows[x] = (z, pl, pu, wl, wu)
    return (data, rows)


def certificate(N, h):
    data, rows = exact_rows(N, h)
    for z in {row[0] for row in rows.values()}:
        green(z)
    results = []
    total = F(0)
    for M, (A, O, ql, qh) in data.items():
        selected = {rows[x][0] for x in A}
        u = {z: green(z)[0] for z in selected}

        def hilo(x):
            z, pl, pu, wl, wu = rows[x]
            v = u.get(z, 0)
            return (pl + wl * v // S, pu + cdiv(wu * v, S))

        nlo = sum((hilo(x)[0] for x in A))
        dhi = sum((hilo(x)[1] for x in O))
        lower = ql * 3**M * F(nlo, dhi)
        total += lower
        results.append(
            {
                'M': M,
                'required_allowance_lower': str(lower),
                'decimal_lower': float(lower),
                'tail_coordinates_scaled': {str(z): str(v) for z, v in u.items()},
            }
        )
    check(total > F(27, 20), 'sum of necessary allowances exceeds 27/20')
    return {
        'N': N,
        'h': h,
        'total_required_lower': str(total),
        'decimal_lower': float(total),
        'rows': results,
    }


if __name__ == '__main__':
    witnesses = [certificate(615, h) for h in range(12, 21)]
    (OUT / 'box_obstruction.json').write_text(
        json.dumps({'scale': str(S), 'witnesses': witnesses}, indent=2) + '\n'
    )
    for row in witnesses:
        print(row['h'], row['decimal_lower'])
