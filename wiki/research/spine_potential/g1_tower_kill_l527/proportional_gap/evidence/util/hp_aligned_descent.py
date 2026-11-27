"""Exact five-equation descent by six-column cofactors, without lattice reduction."""

from __future__ import annotations

import math

from flint import fmpz_mat

from util.core import bank, vp
from util.field_descent import monomial, mul, project, v20
from util.weighted_source import PI, E, field_data


def require(condition, message):
    if not condition:
        raise ValueError(message)


def run(h, a=3, eta=1):
    ell = 5
    m = max(2 * h + ell, 7 * h // 2 + 5)
    fd = field_data(h, ell, m, a, eta)
    rr = []
    outs = []
    for A, C in fd:
        for e in range(20):
            Ae = mul(monomial(e), A)
            Ce = mul(monomial(e), C)
            rr.append(
                [project(mul(monomial(f), Ae)) - PI[f] * project(Ae) for f in E[1:]]
            )
            outs.append([project(Ae), -project(Ce)])
    rows = []
    for j in range(5):
        dd = math.lcm(*(int(r[j].q) for r in rr))
        row = [int(r[j] * dd) for r in rr]
        gg = math.gcd(*row)
        rows.append([x // gg for x in row])
    D = math.lcm(*(int(x.q) for o in outs for x in o))
    out = [[int(x * D) for x in o] for o in outs]
    patterns = set()
    for start in range(len(rr) - 5):
        patterns.add(tuple(range(start, start + 6)))
    for e in range(20):
        patterns.add(tuple((20 * j + e for j in range(6))))
        patterns.add(tuple(sorted(((e + f) % 20 for f in E))))
        for e2 in [(e + 1) % 20, (e + 3) % 20, (e + 10) % 20]:
            patterns.add(
                tuple(sorted((20 * j + ee for j in range(3) for ee in [e, e2])))
            )
    for shift in range(20):
        patterns.add(
            tuple((20 * j + (-v20(A) + shift) % 20 for j, (A, C) in enumerate(fd)))
        )
    recs = []
    ranksmall = 0
    zeros = 0
    for cols in sorted(patterns):
        us = [
            (-1) ** i
            * int(
                fmpz_mat(
                    [[row[cols[j]] for j in range(6) if i != j] for row in rows]
                ).det()
            )
            for i in range(6)
        ]
        if not any(us):
            ranksmall += 1
            continue
        gg = math.gcd(*us)
        us = [x // gg for x in us]
        require(
            all((sum((row[c] * u for c, u in zip(cols, us))) == 0 for row in rows)),
            'all((sum((row[c] * u for c, u in zip(cols, us))) == 0 for row in rows))',
        )
        c1, c0 = [sum((out[c][j] * u for c, u in zip(cols, us))) for j in range(2)]
        if not (c1 or c0):
            zeros += 1
            continue
        cc = math.gcd(c1, c0)
        prim = [c0 // cc, c1 // cc]
        H = sum(map(abs, prim)).bit_length()
        deg = max((c // 20 for c in cols))
        k = m + h + 1
        L = 2 * h + deg
        bound20 = 26 * (k * (k - 1) // 2 - k * L) + 275 * (k - L) - 200
        K = vp(D, 2) + (bound20 - 3 + 19) // 20 - vp(cc, 2)
        recs.append(dict(H=H, K=K, lower_margin=K - H, cols=cols, coeff=us, p=prim))
    recs.sort(key=lambda o: o['lower_margin'], reverse=True)
    selected = recs[:5]
    prec = max([4096] + [2 * x['H'] + 200 for x in selected])
    rho = bank(a, eta, 10, prec)
    for rec in selected:
        ev = (rec['p'][0] + rho * rec['p'][1]) % (1 << prec)
        require(ev and vp(ev, 2) >= rec['K'], "ev and vp(ev, 2) >= rec['K']")
        rec['V'] = vp(ev, 2)
        rec['actual_margin'] = rec['V'] - rec['H']
    outdata = dict(
        h=h,
        m=m,
        a=a,
        eta=eta,
        patterns=len(patterns),
        ranksmall=ranksmall,
        zero_outputs=zeros,
        nonzero_outputs=len(recs),
        best=selected,
    )
    return outdata
