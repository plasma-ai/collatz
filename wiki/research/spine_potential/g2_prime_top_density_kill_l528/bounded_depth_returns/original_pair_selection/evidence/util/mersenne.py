"""Exact all-weight optimum after a simultaneous odd advance on Mersenne sources.

The infinite-family formula is checked directly. Full pd labels in the finite
panel use a proved finite future horizon, without assuming eventual convergence.
"""

import importlib.util
from fractions import Fraction
from pathlib import Path

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("free_pair", HERE / "pairs.py")
base = importlib.util.module_from_spec(spec)
spec.loader.exec_module(base)


def need(x, msg):
    if not x:
        raise ArithmeticError(msg)


def step(x):
    return (3 * x + 1) // 2 if x % 2 else x // 2


def depth(x):
    return ((x + 1) & -(x + 1)).bit_length() - 1


def full_D(x):
    # (27/32)^5 < 1/2, and x+1 <= 2^h for h=bit_length(x).
    # For u>=15h, 3*d(T^u x)-2u < 0 by the universal growth bound.
    need(2 * 27**5 < 32**5, "uniform finite horizon inequality")
    h = x.bit_length()
    horizon = 15 * h
    y = x
    best = -1
    at = -1
    for t in range(horizon):
        score = 3 * depth(y) - 2 * t
        if score > best:
            best = score
            at = t
        y = step(y)
    need(best >= 3 * depth(x), "present envelope")
    return dict(depth=depth(x), D=best, max_at=at, horizon=horizon)


def source_rows(m):
    need(m >= 6 and m % 16 == 6, "family parameter")
    n = 2**m - 1
    c = (3**m - 1) // 8
    need(3**m - 1 == 8 * c and c % 8 == 3, "right odd endpoint congruence")
    u = dict(N=m - 1, s=m - 1, C=3 ** (m - 1) - 2 ** (m - 1), X=2 * 3 ** (m - 1) - 1)
    v = dict(N=m + 3, s=m, C=3**m - 2**m, X=c)
    uu = dict(N=m, s=m, C=3**m - 2**m, X=3**m - 1)
    vv = dict(N=m + 4, s=m + 1, C=3 ** (m + 1) + 5 * 2**m, X=(3 ** (m + 1) + 5) // 16)
    by = {z["N"]: z for z in (u, v, uu, vv)}
    x = n
    s = 0
    deposit = 0
    minimum = n
    for t in range(m + 5):
        need(x >= n, "whole prefix source floor")
        minimum = min(minimum, x)
        if t in by:
            z = by[t]
            need((x, s, deposit) == (z["X"], z["s"], z["C"]), "actual original prefix")
        if x % 2:
            deposit = 3 * deposit + 2**t
            s += 1
        x = step(x)
    return n, u, v, uu, vv


def fixture(m):
    n, u, v, uu, vv = source_rows(m)
    old = base.data(u, v, 1)
    need(old[:4] == (-1, -1, m, Fraction(2**m, 2)), "old primitive row")
    neg, pos = base.bounds(uu, vv)
    best = None
    best_d = []
    checks = 0
    predicted = Fraction(2 ** (m + 4), 2 * 3 ** (m - 2) - 2**m)
    for d in range(1 - neg, pos):
        row = base.data(uu, vv, d)
        need(row[3] <= predicted, "all-weight family optimum")
        if best is None or row[3] > best:
            best = row[3]
            best_d = [d]
        elif row[3] == best:
            best_d.append(d)
        checks += 1
    need(best == predicted and best_d == [2], "unique attaining weight")
    optimum = base.data(uu, vv, 2)
    need(
        optimum == (3 ** (m - 2), 3 ** (m - 2) - 2**m, m + 4, predicted, 9),
        "attaining primitive row",
    )
    need(best < Fraction(144 * 2**m, 3**m), "uniform decaying upper bound")
    if m >= 22:
        need(best < 1, "no useful advanced pair for m>=22")
    labels = [full_D(z["X"]) for z in (u, v, uu, vv)]
    return dict(
        m=m,
        n=n,
        N=[u["N"], v["N"], uu["N"], vv["N"]],
        old_Q=str(old[3]),
        best_Q=str(best),
        best_d=best_d,
        primitive=[str(z) for z in optimum],
        interval=[1 - neg, pos - 1],
        weights=checks,
        labels=labels,
        old_pair_full_pd=all(z["D"] == 3 * z["depth"] for z in labels[:2]),
        new_pair_full_pd=all(z["D"] == 3 * z["depth"] for z in labels[2:]),
    )
