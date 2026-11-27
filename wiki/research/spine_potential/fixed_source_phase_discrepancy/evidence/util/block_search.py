"""Repair unit-circle charges with exact evaluation/derivative budgets.

For a binary odd-core polynomial B of degree L-1, e=v_(t+1)(B),
  sum v_P(B) log P(1) <= log L,
  sum_{P!=t+1} v_P(B) log |P(-1)| /(e+1) <= log L,
over any factors with indicated integer absolute value greater than one.
The second inequality retains the removed zero multiplicity in its denominator.
Thus negative charges in either channel cost at most gamma*log L.
"""

import math

import numpy as np

from . import digit_search as base

LOG2 = math.log(2)
Q = base.Q


def feature_data(xs):
    fs = [base.factor_state(x) for x in xs]
    names = sorted(set().union(*(f.keys() for k, n, f in fs)))
    kinds = []
    info = []
    for p in names:
        data = base.bound_factor(p)
        at1 = sum(p)
        atminus = abs(sum(c * (-1) ** j for j, c in enumerate(p)))
        if not data["cyclotomic"]:
            kind, scale = "bounded", 2
        elif at1 > 1:
            kind, scale = "plus", at1
        elif atminus > 1:
            kind, scale = "minus", atminus
        else:
            kind, scale = "positive", 2
        kinds.append(kind)
        info.append({"kind": kind, "scale": scale, "bound": data})
    exact = []
    vec = []
    for k, n, f in fs:
        e = f.get((1, 1), 0)
        counts = [
            Q(f.get(p, 0), e + 1 if kind == "minus" else 1)
            for p, kind in zip(names, kinds)
        ]
        exact.append((k, n, counts))
        vec.append(
            [math.log(n), k * LOG2]
            + [float(v) * math.log(d["scale"]) for v, d in zip(counts, info)]
        )
        # Independent exact integer budgets at +1 and after removing -1.
        L = n.bit_length()
        plus = math.prod(
            d["scale"] ** f.get(p, 0)
            for p, d in zip(names, info)
            if d["kind"] == "plus"
        )
        minus = math.prod(
            d["scale"] ** f.get(p, 0)
            for p, d in zip(names, info)
            if d["kind"] == "minus"
        )
        base.require(plus <= n.bit_count() <= L, "+1 multiplicity budget")
        base.require(minus <= L ** (e + 1), "-1 derivative multiplicity budget")
    return names, kinds, info, exact, np.array(vec)


def verify(xs, co, gammas, den, info, exact, mult, stride=1):
    # Every proposed coefficient is rational. The exact edge inequality is a
    # product of powers of positive integers after a common denominator clears.
    for u in range(0, len(xs) - stride, stride):
        v = u + stride
        x, nx = xs[u], xs[v]
        k, n, values = exact[u]
        nk, nn, nvalues = exact[v]
        exponent = {2: Q(-stride) + Q(co[1], den) * (nk - k)}
        exponent[mult] = exponent.get(mult, Q(0)) + sum(xx & 1 for xx in xs[u:v])
        exponent[nn] = exponent.get(nn, Q(0)) + Q(co[0], den)
        exponent[n] = exponent.get(n, Q(0)) - Q(co[0], den)
        for c, d, before, after in zip(co[2:], info, values, nvalues):
            p = d["scale"]
            exponent[p] = exponent.get(p, Q(0)) + Q(c, den) * (after - before)
        theta = 1 - Q(sum(gammas), den)
        exponent[u + 1] = exponent.get(u + 1, Q(0)) + theta
        exponent[v + 1] = exponent.get(v + 1, Q(0)) - theta
        common = math.lcm(*(v.denominator for v in exponent.values()))
        left = right = 1
        for p, e in exponent.items():
            power = int(e * common)
            if power > 0:
                left *= pow(p, power)
            elif power < 0:
                right *= pow(p, -power)
        if left > right:
            return False, u
    return True, None
