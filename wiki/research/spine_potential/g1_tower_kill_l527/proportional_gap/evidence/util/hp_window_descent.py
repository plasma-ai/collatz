"""Six-window Casoratian descent, normalized by each exact leading monomial."""

from __future__ import annotations

import math

from flint import fmpq, fmpz_mat

from util.core import bank, vp
from util.field_descent import monomial, mul, project
from util.weighted_source import PI, E, field_data


def require(condition, message):
    if not condition:
        raise ValueError(message)


def run(h, m, step, a=3):
    fd = []
    for j in range(6):
        mm = m + j * step
        A, C = field_data(h, 0, mm, a, 1)[0]
        invH0 = monomial(
            52 * h * mm + 26 * h * h + 596 * h, a ** (2 * h * mm + h * h + 22 * h)
        )
        A = mul(invH0, A)
        C = mul(invH0, C)
        fd.append((A, C))
    rows = []
    for f in E[1:]:
        vals = [project(mul(monomial(f), A)) - PI[f] * project(A) for A, C in fd]
        D = math.lcm(*(int(v.q) for v in vals))
        row = [int(D * v) for v in vals]
        g = math.gcd(*row)
        rows.append([v // g for v in row] if g else row)
    us = [
        (-1) ** i
        * int(fmpz_mat([[row[j] for j in range(6) if j != i] for row in rows]).det())
        for i in range(6)
    ]
    if not any(us):
        return
    g = math.gcd(*us)
    us = [u // g for u in us]
    require(
        all((sum((x * u for x, u in zip(row, us))) == 0 for row in rows)),
        'all((sum((x * u for x, u in zip(row, us))) == 0 for row in rows))',
    )
    c1 = sum((u * project(A) for u, (A, C) in zip(us, fd)), fmpq(0))
    c0 = -sum((u * project(C) for u, (A, C) in zip(us, fd)), fmpq(0))
    if not (c1 or c0):
        return
    D = math.lcm(int(c1.q), int(c0.q))
    p = [int(D * c0), int(D * c1)]
    ct = math.gcd(*p)
    p = [x // ct for x in p]
    H = sum(map(abs, p)).bit_length()
    prec = max(4096, 2 * H + 200)
    rho = bank(a, 1, 10, prec)
    ev = (p[0] + p[1] * rho) % (1 << prec)
    require(ev, 'ev')
    V = vp(ev, 2)
    rec = dict(
        h=h,
        m=m,
        step=step,
        a=a,
        V=V,
        H=H,
        margin=V - H,
        u_bits=max((abs(x) for x in us)).bit_length(),
    )
    rec.update(p=p, u=us)
    return rec
