from proof_checks import require
"""Exact comparison of every potentially competitive head-minor placement.
A proved displacement lower bound prunes all more distant placements.
"""
import argparse, json, math
from pathlib import Path
from minors import heads, detval, headlower, eta0

def partitions(s, n, cap):
    if s == 0:
        yield ((0,) * n)
        return
    if not n:
        return
    for x in range(min(s, cap), 0, -1):
        for tail in partitions(s - x, n - 1, x):
            yield ((x,) + tail)

def F(N, r, a):
    d = N - r
    b = a + 2 * r
    return 3 * r + 32 * r * math.comb(a + r - 1, 2) - 53 * d * (b + d - 1) + eta0(d, b)

def nominal(a, I, J, N):
    d = len(I)
    R = sorted(set(range(N)) - set(I))
    C = sorted(set(range(N)) - set(J))
    r = N - d
    slope = sum((3 + 32 * math.comb(a + i + j, 2) for i, j in zip(R, reversed(C))))
    base = -53 * (d * a + sum(I) + sum(J))
    return (slope + base + headlower(a, I, J), slope + base)

def run(N, r, a, P):
    d = N - r
    b = a + 2 * r
    h = heads(a + 2 * N, P)
    canonical = tuple(range(r, N))
    eta = detval([[h[a + i + j] for j in canonical] for i in canonical], 3, P)
    require(eta is not None, 'eta is not None')
    tau = eta - eta0(d, b)
    base = F(N, r, a)
    target = base + tau
    step = 32 * a + 16 * r + 21
    maxmass = tau // step
    parts = {s: list(partitions(s, d, r)) for s in range(maxmass + 1)}
    rows = []
    reject = 0
    for mass in range(1, maxmass + 1):
        for sm in range(mass + 1):
            for pi in parts[sm]:
                I = tuple((r + k - pi[k] for k in range(d)))
                for pj in parts[mass - sm]:
                    J = tuple((r + k - pj[k] for k in range(d)))
                    lower, offset = nominal(a, I, J, N)
                    require(lower >= base + mass * step, 'lower >= base + mass * step')
                    if lower > target:
                        reject += 1
                        continue
                    e = detval([[h[a + i + j] for j in J] for i in I], 3, P)
                    require(e is not None, 'e is not None')
                    rows.append(dict(I=I, J=J, mass=mass, nominal_gap=lower - base, extra=e - headlower(a, I, J), actual_gap=offset + e - target))
    result = dict(N=N, r=r, d=d, a=a, tau=tau, canonical_val=target, displacement_price=step, maxmass=maxmass, pruned=reject, competitors=rows, min_gap=min((x['actual_gap'] for x in rows), default=None), canonical_strict=all((x['actual_gap'] > 0 for x in rows)))
    print(json.dumps(result), flush=True)
    return result
