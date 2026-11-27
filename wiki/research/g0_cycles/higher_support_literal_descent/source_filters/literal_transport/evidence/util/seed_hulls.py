"""Literal finite-bound hulls and simultaneous genuine cubic correction."""

from __future__ import annotations

import itertools
from collections import Counter, defaultdict
from fractions import Fraction as Q
from math import gcd

from .seed_orbits import classify, literal_step, v2
from .seed_probes import CONTROLS, literal, need, prefixes


def trace(seed, m, b, M):
    values = []
    seen = {}
    z = seed
    direction = 1 if seed > 0 else -1
    while (
        z not in seen
        and z is not None
        and (z != 0)
        and ((z > 0) == (direction > 0))
        and (abs(z) < M)
    ):
        seen[z] = len(values)
        values.append(z)
        z = literal_step(z, m, b)
    if z in seen:
        return (values, values[seen[z] :], None)
    return (values, [], z)


def hull(seeds, m, b, M, K):
    vertices = set()
    cycles = {}
    escapes = set()
    stats = Counter()
    for seed in seeds:
        path, cycle, outside = trace(seed, m, b, M)
        vertices.update(path)
        if cycle:
            key = tuple(sorted(cycle))
            cycles[key] = dict(
                values=list(map(str, cycle)),
                period=len(cycle),
                max=str(max(map(abs, cycle))),
                lower=len(cycle) > 1 and (len(cycle), max(map(abs, cycle))) < (K, M),
            )
            stats['seeds_to_lower' if cycles[key]['lower'] else 'seeds_to_other'] += 1
        else:
            escapes.add(str(outside))
            stats['seeds_escaping'] += 1
    edges = {x: literal_step(x, m, b) for x in vertices}
    trapped = {x for x in vertices}
    while True:
        remove = {x for x in trapped if edges[x] not in trapped}
        if not remove:
            break
        trapped -= remove
    need(all((edges[x] in trapped for x in trapped)), 'literal closure of pruned hull')
    stats.update(
        vertices=len(vertices), trapped_vertices=len(trapped), cycles=len(cycles)
    )
    return dict(
        statistics=dict(stats),
        cycles=list(cycles.values()),
        first_escape_values=sorted(escapes)[:12],
    )


def original_seed_hulls(data):
    result = []
    for row in data:
        w = tuple(row['source'])
        m, b = (row['m'], row['b'])
        X = literal(w, m, b)
        M = max(map(abs, X))
        direction = 1 if X[0] > 0 else -1
        seeds = []
        for y, origin in row['seeds'].items():
            (i, j), (k, l) = origin['products']
            r, s = origin['gap']
            z = X[i] * X[j] - X[k] * X[l] + origin['coefficient'] * (X[r] - X[s])
            yy = direction * abs(z) / 2 ** origin['shift']
            need(yy == Q(y), 'reconstruct full source expression before hull test')
            seeds.append(yy)
        result.append(
            dict(name=row['name'], seeds=len(seeds), **hull(seeds, m, b, M, len(w)))
        )
    return result


def first_cubic(X, w, m):
    q = X[0].denominator
    ns = [int(x * q) for x in X]
    S = prefixes(w)
    buckets = defaultdict(list)
    for inds in itertools.combinations_with_replacement(range(len(w)), 3):
        n = ns[inds[0]] * ns[inds[1]] * ns[inds[2]]
        lead = Q(m) ** sum(inds) * Q(2) ** (-sum((S(i) for i in inds)))
        for n0, l0, i0 in buckets[n % q]:
            if lead != l0:
                return (n - n0, inds, i0, lead - l0)
        buckets[n % q].append((n, lead, inds))
    return None


def cubic():
    result = []
    for name, w, m, b in CONTROLS:
        X = literal(w, m, b)
        q = X[0].denominator
        ns = [int(x * q) for x in X]
        M = max(map(abs, X))
        direction = 1 if X[0] > 0 else -1
        K = len(w)
        p = 186793 if name == 'retained' else q
        P, inds, i0, lead = first_cubic(X, w, m)
        need(P % q == 0 and lead != 0, 'genuine cubic resonance')
        A = P // q
        C = ns[0] ** 2
        alpha0 = -A * pow(C, -1, q) % q if q > 1 else 0
        if 2 * alpha0 > q:
            alpha0 -= q
        a0 = (A + alpha0 * C) // q
        gaps = [(ns[i] - ns[j], i, j) for i in range(K) for j in range(i)]
        unit = next(((B, i, j) for B, i, j in gaps if B and gcd(C, B) == 1), None)
        if unit is None:
            result.append(dict(name=name, failure='no one-gap coprime correction'))
            continue
        B, i, j = unit
        limit = (M * q / p).__ceil__()
        seeds = []
        first_lower = None
        short_stats = Counter()
        full_stats = Counter()
        for r in range(1, limit, 2):
            modulus = abs(B)
            t = (p * r - a0) * pow(C, -1, modulus) % modulus
            if 2 * t > modulus:
                t -= modulus
            beta = (p * r - a0 - t * C) // B
            alpha = alpha0 + q * t
            need(a0 + t * C + beta * B == p * r, 'simultaneous affine lattice equation')
            y = direction * Q(p * r, q)
            value = (
                X[inds[0]] * X[inds[1]] * X[inds[2]]
                - X[i0[0]] * X[i0[1]] * X[i0[2]]
                + alpha * X[0] ** 2
                + beta * (X[i] - X[j])
            )
            need(
                direction * value == y and abs(y) < M,
                'genuine cubic source expression and bound',
            )
            seeds.append(y)
            outcome = classify(y, m, b, M, K)
            full_stats[outcome['kind']] += 1
            if r <= 2 * K - 1:
                short_stats[outcome['kind']] += 1
            if outcome['kind'] == 'lower_return' and first_lower is None:
                path, cycle, outside = trace(y, m, b, M)
                exponents = [v2((m * z + b).numerator) for z in cycle]
                need(
                    all(
                        (
                            literal_step(cycle[t], m, b) == cycle[(t + 1) % len(cycle)]
                            for t in range(len(cycle))
                        )
                    ),
                    'all target edges and seam',
                )
                first_lower = dict(
                    seed=str(y),
                    r=r,
                    alpha=alpha,
                    beta=beta,
                    transient=list(map(str, path[: -len(cycle)])),
                    cycle=list(map(str, cycle)),
                    word=exponents,
                    leading_coefficient=str(lead),
                )
        row = dict(
            name=name,
            m=m,
            b=b,
            q=q,
            p=p,
            source=w,
            source_max=str(M),
            positive_cubic=inds,
            negative_cubic=i0,
            quadratic_phase=0,
            gap=(i, j),
            correction_gcd=gcd(C, B),
            statistics=dict(full_stats),
            first_K_odd_numerators=dict(short_stats),
            first_lower=first_lower,
            full_bounded_graph=hull(seeds, m, b, M, K),
        )
        result.append(row)
    return result
