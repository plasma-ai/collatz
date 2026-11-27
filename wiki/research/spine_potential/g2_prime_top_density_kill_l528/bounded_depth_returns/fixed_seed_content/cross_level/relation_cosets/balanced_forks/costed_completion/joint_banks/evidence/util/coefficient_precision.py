"""Exact coefficient precision checks. Called by ../main.py; all failures survive python -O."""

from __future__ import annotations


def run():
    import sys
    from pathlib import Path

    util = Path(__file__).resolve().parents[3] / 'evidence' / 'util'
    sys.path.insert(0, str(util))
    import sys
    from fractions import Fraction
    from math import gcd
    from pathlib import Path

    from forks import fork_data, xgcd
    from histories import history, v2

    H = history(704, 3, 1000)
    R = fork_data(H, 3, 1, 13, 22, 46)
    F, G = (R['F'], R['G'])
    e1, e2 = R['evaluations']
    E, u0, v0 = xgcd(e1, e2)
    a, b = (e1 // E, e2 // E)
    lam = (F[0] * G[1] - F[1] * G[0]) // E
    A0 = u0 * F[0] + v0 * G[0]
    if not (lam % 2 and b * F[0] - a * G[0] == lam):
        raise AssertionError('Exact obligation: lam % 2 and b * F[0] - a * G[0] == lam')
    out = []
    for j in (1, 8, 32, 128):
        u, v = (2**j * u0 + b, 2**j * v0 - a)
        J = [u * f + v * g for f, g in zip(F, G)]
        e = 704 * J[0] + J[1]
        c = gcd(*J)
        if not (e == E * 2**j and J[0] == 2**j * A0 + lam):
            raise AssertionError(
                'Exact obligation: e == E * 2 ** j and J[0] == 2 ** j * A0 + lam'
            )
        if not (c % 2 and v2(e // c) == v2(E) + j):
            raise AssertionError('Exact obligation: c % 2 and v2(e // c) == v2(E) + j')
        out.append(
            dict(
                j=j,
                weights=[u, v],
                cost=abs(u) + abs(v),
                raw=J,
                content=c,
                precision=v2(e // c),
                primitive_height=sum(map(abs, J)) // c,
                Q=str(Fraction(2 ** v2(e // c), sum(map(abs, J)) // c)),
            )
        )
    return dict(E=E, kernel=lam, basis=[u0, v0], rows=out)
