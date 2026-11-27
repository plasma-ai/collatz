"""First test: source-polynomial row reduction, before evaluating multiplier a.

Rows are primitive-in-Q[a] maximal minors, viewed as vectors in powers of M.
Weak Popov reduction uses only exact rational polynomials, no bank digits.
Its integer specialization is normalized in full and tested at the bank.
"""

from __future__ import annotations

import itertools
import json
from math import gcd, lcm

from flint import fmpq, fmpq_poly

from .core import bank, evalmod, vp
from .exact import require


def mul_bank(p, q):
    out = [fmpq_poly() for _ in range(len(p) + len(q) - 1)]
    for i, x in enumerate(p):
        for j, y in enumerate(q):
            out[i + j] += x * y
    return out


def gens(n):
    size = n - 1 + 10 * (2 * n - 1)
    a = fmpq_poly([0, 1])
    A, B = ([fmpq_poly([1024])], [fmpq_poly()])
    for t in range(size):
        g = (3 * (11 + t) + 9) // 10
        fac = a ** (10 + t) * fmpq(1, 2 ** (10 + t + g))
        A.append(fac * A[-1])
        B.append(fac * B[-1] + fmpq(2**g - 1, 2**g))
    out = []
    for J in itertools.combinations(range(2 * n), n):
        p = [fmpq_poly() for _ in range(n + 1)]
        for perm in itertools.permutations(range(n)):
            sign = (-1) ** sum(
                (perm[i] > perm[j] for i in range(n) for j in range(i + 1, n))
            )
            term = [fmpq_poly([sign])]
            for i in range(n):
                ix = i + 10 * J[perm[i]]
                term = mul_bank(term, [B[ix], A[ix]])
            p = [x + y for x, y in zip(p, term)]
        common = fmpq_poly()
        for c in p:
            common = common.gcd(c)
        p = [c // common for c in p]
        out.append(p)
    return out


def lead(row):
    return max(((int(p.degree()), i) for i, p in enumerate(row)))


def popov(rows, samples=None):
    rows = [r[:] for r in rows]
    a = fmpq_poly([0, 1])
    count = 0
    while True:
        groups = {}
        changed = False
        for i, row in enumerate(rows):
            d, pos = lead(row)
            if d < 0:
                continue
            if pos not in groups:
                groups[pos] = i
                continue
            j = groups[pos]
            dj, _ = lead(rows[j])
            if d < dj:
                i, j = (j, i)
                d, dj = (dj, d)
            old = lead(rows[i])
            factor = a ** (d - dj) * (rows[i][pos][d] / rows[j][pos][dj])
            rows[i] = [x - factor * y for x, y in zip(rows[i], rows[j])]
            require(lead(rows[i]) < old, 'exact obligation: lead(rows[i]) < old')
            count += 1
            if samples is not None and (count <= 10 or count % 100 == 0):
                rr = inspect(rows[i])
                rr['reduction'] = count
                samples.append(rr)
            changed = True
            if count % 250 == 0:
                print(
                    json.dumps(dict(reductions=count, leading=[lead(r) for r in rows])),
                    flush=True,
                )
            break
        if not changed:
            return ([r for r in rows if lead(r)[0] >= 0], count)
        if count > 30000:
            raise RuntimeError('First-test reduction cap')


def inspect(row, a=3, eta=1):
    vals = [p(a) * eta ** (len(row) - 1 - i) for i, p in enumerate(row)]
    den = lcm(*(int(v.denominator) for v in vals))
    ints = [int(v * den) for v in vals]
    con = gcd(*ints)
    prim = [x // con for x in ints]
    while len(prim) > 1 and prim[-1] == 0:
        prim.pop()
    H = sum((abs(c) for c in prim)).bit_length()
    prec = 2 * H + 256
    value = evalmod(prim, bank(a, eta, 10, prec), 1 << prec)
    require(value, 'exact obligation: value')
    V = vp(value, 2)
    return dict(
        a=a,
        eta=eta,
        V=V,
        H=H,
        margin=V - H,
        degree=len(prim) - 1,
        rawV=V + vp(con, 2) - vp(den, 2),
        primitive=prim if H < 100 else None,
        formal_degrees=[int(p.degree()) for p in row],
    )
