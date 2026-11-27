"""Couple all odd carry cycles with actual repeated-difference directions.

The space is source-conditioned, grows with N, and keeps signed spatial
differences. Thus h_0(u)=1 in the time-Hardy parameter class. Nothing here
identifies that class with origin-normalized bidisk polynomials.
Every full product coefficient, including times beyond the cut, is retained.
"""

from collections import Counter, defaultdict
from fractions import Fraction as Q
import importlib.util
import json
from math import gcd, lcm
from pathlib import Path
import sys
import time

from source_tests import orbit, require

from checks import solve


def mul(f, g):
    out = defaultdict(int)
    for (t, x), v in f.items():
        for (s, y), w in g.items():
            out[t + s, x + y] += v * w
    return {k: v for k, v in out.items() if v}


def norm(f):
    return sum(v * v for v in f.values())


def inner(f, g):
    if len(f) > len(g):
        f, g = g, f
    return sum(v * g.get(k, 0) for k, v in f.items())


def correlations(xs):
    return Counter((j - i, y - x) for i, x in enumerate(xs) for j, y in enumerate(xs))


def source_spaces(xs, a):
    auto = correlations(xs)
    cycles = {(0, 0)}
    for start in range(len(xs) - 4):
        if not all(x % 2 for x in xs[start : start + 4]):
            continue
        yy = xs[start : start + 5]
        t, d = 0, 0
        for j, i in [(1, 0)] * a + [(4, 3)] * 2 + [(2, 3)] * (a - 2) + [(1, 3)] * 2:
            t += j - i
            d += yy[j] - yy[i]
            if t:
                cycles.add((t, d))
        require((t, d) == (0, 0), 'actual carry-cycle closure')
    mixed = cycles | {k for k, count in auto.items() if k[0] > 0 and count >= 2}
    return sorted(cycles), sorted(mixed)


def fit(xs, keys):
    N = len(xs)
    if len(keys) == 1:
        return {(0, 0): Q(1)}, Q(N + 1)
    auto = correlations(xs)
    tangent = keys[1:]
    G = [
        [
            N + 1 if i == j else auto.get((t - v, x - y), 0)
            for j, (v, y) in enumerate(tangent)
        ]
        for i, (t, x) in enumerate(tangent)
    ]
    b = [auto.get(k, 0) for k in tangent]
    alpha = solve(G, b)
    h = {(0, 0): Q(1)} | {k: -v for k, v in zip(tangent, alpha) if v}
    F = {(t, x): 1 for t, x in enumerate(xs)}
    E = Q(N + 1) - sum(v * w for v, w in zip(b, alpha))
    require(E == norm(h) + norm(mul(h, F)), 'full Schur energy')
    return h, E


def integers(h):
    D = lcm(*(v.denominator for v in h.values()))
    return {k: int(v * D) for k, v in h.items()}, D


def gradient_repair(xs, h, before):
    F = {(t, x): 1 for t, x in enumerate(xs)}
    hh, D = integers(h)
    gg = mul(hh, F)
    r = defaultdict(int, hh)
    for (t, x), v in gg.items():
        for j, y in enumerate(xs):
            if t > j:
                r[t - j, x - y] += v
    # Fix the entire time-zero row, not just the (0,0) monomial.
    r = {k: v for k, v in r.items() if k[0] > 0 and v}
    require(
        all(r.get(k, 0) == 0 for k in h if k != (0, 0)), 'old tangent gradient is zero'
    )
    if not r:
        return {
            'energy': str(before),
            'energy_decimal': float(before),
            'stationary': True,
        }
    rg = mul(r, F)
    rr, rAr = norm(r), norm(r) + norm(rg)
    candidate = {k: rAr * v for k, v in hh.items()}
    for k, v in r.items():
        candidate[k] = candidate.get(k, 0) - rr * v
    candidate = {k: v for k, v in candidate.items() if v}
    DD = D * rAr
    content = gcd(DD, *candidate.values())
    DD //= content
    candidate = {k: v // content for k, v in candidate.items()}
    product = mul(candidate, F)
    E = Q(norm(candidate) + norm(product), DD * DD)
    require(E == before - Q(rr * rr, D * D * rAr), 'complete gradient saving')
    require(candidate[(0, 0)] == DD, 'retained normalization')
    return {
        'energy': str(E),
        'energy_decimal': float(E),
        'saving': str(before - E),
        'gradient_terms': len(r),
        'h_terms': len(candidate),
        'product_terms': len(product),
        'multiplier_norm': str(Q(norm(candidate), DD * DD)),
        'product_norm': str(Q(norm(product), DD * DD)),
        'last_h_time': max(t for t, x in candidate),
        'last_product_time': max(t for t, x in product),
        'old_gradient_outside_space_norm': str(Q(rr, D * D)),
        'stationary': False,
    }


def block_transport(xs, keys):
    # Complete maximal odd blocks plus complete following even returns.
    # Include the next odd state; disjoint appended slices still telescope.
    cuts = [0]
    for t in range(1, len(xs)):
        if xs[t] % 2 and not xs[t - 1] % 2:
            cuts.append(t + 1)
    if cuts[-1] != len(xs):
        cuts.append(len(xs))
    h, E, rows = {(0, 0): Q(1)}, Q(1), []
    for K, N in zip(cuts, cuts[1:]):
        oldF = {(t, x): 1 for t, x in enumerate(xs[:K])}
        B = {(t, xs[t]): 1 for t in range(K, N)}
        fullF = oldF | B
        hB, oldg = mul(h, B), mul(h, oldF)
        cost = norm(hB) + 2 * inner(oldg, hB)
        newh, newE = fit(xs[:N], keys)
        displacement = defaultdict(Q, newh)
        for k, v in h.items():
            displacement[k] -= v
        displacement = {k: v for k, v in displacement.items() if v}
        saving = norm(displacement) + norm(mul(displacement, fullF))
        require(newE == E + cost - saving, 'block transport with terminal cost')
        rows.append(
            {
                'old_cut': K,
                'cut': N,
                'cost': str(cost),
                'saving': str(saving),
                'cost_decimal': float(cost),
                'saving_decimal': float(saving),
                'energy': str(newE),
                'energy_decimal': float(newE),
                'net_decimal': float(newE - E),
            }
        )
        h, E = newh, newE
    return rows


def work(n, N, a, c):
    begun = time.monotonic()
    xs = orbit(n, N, a, c)
    local, mixed = source_spaces(xs, a)
    lh, le = fit(xs, local)
    mh, me = fit(xs, mixed)
    require(me <= le, 'nested space improvement')
    result = {
        'n': n,
        'N': N,
        'a': a,
        'c': c,
        'distinct': len(set(xs)) == N,
        'cycle_directions': len(local) - 1,
        'mixed_directions': len(mixed) - 1,
        'cycle_energy': str(le),
        'cycle_energy_decimal': float(le),
        'mixed_energy': str(me),
        'mixed_energy_decimal': float(me),
        'mixed_gain': str(le - me),
        'mixed_gain_decimal': float(le - me),
        'keys': [[t, str(x)] for t, x in mixed],
        'h': [[t, str(x), str(v)] for (t, x), v in mh.items()],
    }
    if (n, a, c) in [(27, 3, 1), (65535, 3, 1)]:
        result['gradient'] = gradient_repair(xs, mh, me)
        result['transport'] = block_transport(xs, mixed)
    result['seconds'] = time.monotonic() - begun
    return result
