"""Restricted finite certificate test; it does not exclude actual ordinary source-dependent routes."""

from .checks import require
from fractions import Fraction as F
from pathlib import Path
import json
from .macro_test import source, decode, N, zstar, T, ZMIN


def make_row(mu, nu, pat):
    n, E, C = source(pat)
    mod = 2 ** (E + 1)
    r = -C * pow(3**n, -1, mod) % mod
    y = mu * r + nu
    yr = y.numerator * pow(y.denominator, -1, mod) % mod
    w = decode(yr, E, n)
    if w is None:
        return None
    nu2 = (3**n * nu + N(w) - mu * C) / 2**E
    if (nu2 + mu * zstar['Q']).denominator != 1 or not -150 <= nu2 <= 220:
        return None
    a, b = (mu, nu)
    lines = []
    for e in w:
        a, b = (3 * a, 3 * b + 1)
        lines.append((a, b))
        a, b = (a / 2**e, b / 2**e)
    return (nu2, lines, F(3**n, 2**E), F(C, 2**E))


def one(mu, depth=40):
    base = -mu * zstar['Q']
    initial = [
        base + k for k in range((-150 - base).__ceil__(), (220 - base).__floor__() + 1)
    ]
    if mu == F(93312, 13):
        initial.remove(F(319, 13))
    todo = [(nu, F(1), F(0), '') for nu in initial]
    cache = {}
    sizes = []
    witnesses = []
    for d in range(depth):
        new = []
        for nu, a, b, path in todo:
            for letter, pat in (('A', 'PPQ'), ('B', 'PQ')):
                key = (nu, letter)
                if key not in cache:
                    cache[key] = make_row(mu, nu, pat)
                r = cache[key]
                if r is None:
                    continue
                nu2, ls, m, c = r
                a2, b2 = (m * a, m * b + c)
                if a2 > 1 or (1 - a2) * ZMIN - b2 < 0:
                    continue
                if mu * (a * ZMIN + b) + nu <= 0:
                    continue
                if any(
                    (
                        p * a > T[0] or (T[0] - p * a) * ZMIN + T[1] - p * b - q <= 0
                        for p, q in ls
                    )
                ):
                    continue
                new.append((nu2, a2, b2, path + letter))
        todo = new
        sizes.append(len(todo))
        if not todo:
            break
        if len(todo) > 50000:
            break
    for nu, a, b, path in todo[:8]:
        witnesses.append(dict(path=path, nu=str(nu), rho=float(a)))
    return dict(mu=str(mu), depth=d + 1, frontier_sizes=sizes, witnesses=witnesses)


def main():
    rows = [
        one(mu)
        for mu in (
            F(3109588, 351),
            F(93312, 13),
            F(93312, 13) - F(1, 3159),
            F(93312, 13) + F(1, 3159),
        )
    ]
    require(
        all(row['frontier_sizes'][-1] == 0 and row['depth'] <= 2 for row in rows),
        'restricted four-slope routes end within two blocks',
    )
    print(json.dumps(rows, indent=2))
