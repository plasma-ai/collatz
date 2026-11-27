"""Keep pair centers separate, then reoptimize against the complete graph.

All profiles have positive time. Spatial Laurent exponents are permitted;
h_0=1 is preserved. The signed affine-specialization balance is verified in
the same coefficient space, with no omitted rows or metric changes.
"""

from collections import defaultdict
from fractions import Fraction as Q
import json
from math import lcm
from pathlib import Path
import sys
import time

from source_tests import orbit, require
from affine_lift import lifted, mul, norm, evaluate
from coupled_returns import solve, source_spaces, integers


def add(f, g, a=1):
    out = defaultdict(Q, f)
    for k, v in g.items():
        out[k] += a * v
    return {k: v for k, v in out.items() if v}


def inner(f, g):
    if len(f) > len(g):
        f, g = g, f
    return sum(v * g.get(k, 0) for k, v in f.items())


def gram(F, profiles):
    products = [mul(p, F) for p in profiles]
    G = [
        [inner(p, q) + inner(products[i], products[j]) for j, q in enumerate(profiles)]
        for i, p in enumerate(profiles)
    ]
    return G, products


def minimum(G):
    alpha = solve([row[1:] for row in G[1:]], [row[0] for row in G[1:]])
    h = [Q(1)] + [-v for v in alpha]
    E = sum(v * w for v, w in zip(G[0], h))
    require(
        E == sum(h[i] * h[j] * G[i][j] for i in range(len(h)) for j in range(len(h))),
        'full coefficient minimum',
    )
    return E, h


def quadratic(G, x):
    return sum(x[i] * x[j] * G[i][j] for i in range(len(x)) for j in range(len(x)))


def combine(profiles, alpha):
    out = {}
    for p, c in zip(profiles, alpha):
        out = add(out, p, c)
    return out


def full_gradient(xs, h, profiles, before):
    F = {(t, x): 1 for t, x in enumerate(xs)}
    hh, denominator = integers(h)
    gg = mul(hh, F)
    r = defaultdict(int, hh)
    for (t, x), v in gg.items():
        for j, y in enumerate(xs):
            if t > j:
                r[t - j, x - y] += v
    r = {k: v for k, v in r.items() if k[0] > 0 and v}
    require(all(inner(r, p) == 0 for p in profiles[1:]), 'old profile normal equations')
    rr, rAr = norm(r), norm(r) + norm(mul(r, F))
    alpha = Q(rr, rAr)
    candidate = add(h, r, -alpha / denominator)
    product = mul(candidate, F)
    E = norm(candidate) + norm(product)
    require(
        E == before - Q(rr * rr, denominator * denominator * rAr),
        'entire new gradient saving',
    )
    require(candidate[(0, 0)] == 1, 'gradient normalization')
    return {
        'energy': E,
        'energy_decimal': float(E),
        'saving': before - E,
        'gradient_terms': len(r),
        'h_terms': len(candidate),
        'product_terms': len(product),
        'last_h_time': max(t for t, x in candidate),
        'last_product_time': max(t for t, x in product),
    }


def work(n, N, a=3, c=1):
    start = time.monotonic()
    xs = orbit(n, N, a, c)
    labels = lifted(xs, a, c)
    F = {(t, *label): 1 for t, label in enumerate(labels)}
    lifted_profiles = [{(0, 0, 0): 1}]
    for t, (A, B) in enumerate(labels[:-1]):
        lifted_profiles.append(
            {(j - t, AA - A, BB - B): 1 for j, (AA, BB) in enumerate(labels) if j > t}
        )
    actual_profiles = [evaluate(p, n) for p in lifted_profiles]
    actualF = evaluate(F, n)
    G0, _ = gram(F, lifted_profiles)
    G1, _ = gram(actualF, actual_profiles)
    E0, h0 = minimum(G0)
    E1, h1 = minimum(G1)
    deltaG = [[b - a for a, b in zip(r0, r1)] for r0, r1 in zip(G0, G1)]
    cost = quadratic(deltaG, h0)
    residual = [sum(v * w for v, w in zip(row, h0)) for row in deltaG[1:]]
    denominator = lcm(*(v.denominator for v in residual))
    displacement = [
        v / denominator
        for v in solve(
            [row[1:] for row in G1[1:]], [int(v * denominator) for v in residual]
        )
    ]
    saving = sum(v * w for v, w in zip(residual, displacement))
    require(E1 == E0 + cost - saving, 'full signed source specialization balance')
    require(
        h1[1:] == [u - v for u, v in zip(h0[1:], displacement)],
        'all newly induced source gradient retained',
    )
    H = combine(actual_profiles, h1)
    require(E1 == norm(H) + norm(mul(H, actualF)), 'complete actual products')
    # The formal independent mark model supplies a diagnostic, never a premise.
    free = [[0] * N for _ in range(N)]
    free[0][0] = N + 1
    for i in range(1, N):
        m = N - i
        free[0][i] = free[i][0] = m
        for j in range(1, N):
            ell = N - j
            free[i][j] = m * (N + m) if i == j else min(m, ell)
    free_matches = free == G0

    # New directions are admitted after specialization. Do not replace their
    # residual by deltaG*h0; the old source gradient in those rows is needed.
    scale = 1 << (N - 1)
    _, mixed = source_spaces(xs, a)
    # Center rows have distinct maximal time. Single monomials may be dependent;
    # retain independence by exact sparse elimination on their actual support.
    candidates = actual_profiles + [{(t, scale * d): 1} for t, d in mixed[1:]]
    pivots, selected = {}, []
    for original in candidates:
        p = {k: Q(v) for k, v in original.items()}
        while p:
            k = min(p)
            factor = p[k]
            if k not in pivots:
                pivots[k] = {ell: v / factor for ell, v in p.items()}
                selected.append(original)
                break
            p = add(p, pivots[k], -factor)
    G2, _ = gram(actualF, selected)
    E2, h2 = minimum(G2)
    HH = combine(selected, h2)
    require(E2 <= E1, 'center refinement includes prior profiles')
    require(
        E2 == norm(HH) + norm(mul(HH, actualF)), 'all refined terminal coefficients'
    )
    out = {
        'n': n,
        'N': N,
        'a': a,
        'c': c,
        'distinct': len(set(xs)) == N,
        'lift_energy': E0,
        'actual_center_energy': E1,
        'specialization_cost': cost,
        'source_reoptimization_saving': saving,
        'net_source_gain': E0 - E1,
        'free_comparison_matches': free_matches,
        'refined_dimensions': len(selected) - 1,
        'refined_energy': E2,
        'refinement_saving': E1 - E2,
        'refined_h_terms': len(HH),
        'last_h_time': max(k[0] for k in HH),
        'last_product_time': max(k[0] for k in mul(HH, actualF)),
        'h': [[t, str(x // scale), str(v)] for (t, x), v in HH.items()],
    }
    if n == 9:
        unscale = {(t, x // scale): v for (t, x), v in HH.items()}
        require(all(x % scale == 0 for t, x in HH), 'integer original exponents')
        unscaled_profiles = [
            {(t, x // scale): v for (t, x), v in p.items()} for p in selected
        ]
        out['full_gradient'] = full_gradient(xs, unscale, unscaled_profiles, E2)
    out['seconds'] = time.monotonic() - start
    return out


def encode(obj):
    if isinstance(obj, Q):
        return str(obj)
    raise TypeError(type(obj))
