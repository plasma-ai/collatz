"""Exact coupled record-refund tests, with bounded physical inverse paths.

The active set is finite. Outside it lambda=1. Retain both affine
coordinates and the complete actual path of every sibling donor. Unlike the
free supplier, a donor may have previous records. Its mass uses the same
lambdas as the incoming record cohorts. Solve in forward-orbit causal order,
which need not be numerical order. No endpoint or time cutoff discards a
term being asserted to pay an active demand.
"""
import sys, json, heapq
from fractions import Fraction as F
from pathlib import Path
from util.clipped_records import forest, step

def source_terms(z, Y):
    total = {(): F(1)}
    stack = [(2 * z, 0, 1, 0, (z, 2 * z))]
    seen = {z}
    witnesses = []
    while stack:
        y, o, m, b, path = stack.pop()
        if y > Y or y in seen:
            continue
        seen.add(y)
        if not (1 << m) * z == 3 ** o * y + b:
            raise ValueError('exact mathematical obligation failed')
        fpath = path[::-1]
        if not (fpath[0] == y and fpath[-1] == z):
            raise ValueError('exact mathematical obligation failed')
        if not all((step(a) == bb for a, bb in zip(fpath, fpath[1:]))):
            raise ValueError('exact mathematical obligation failed')
        peak, rec = (y, [])
        for x in fpath[1:]:
            if x > peak:
                peak = x
                rec.append(x)
        if not z not in rec:
            raise ValueError('exact mathematical obligation failed')
        key = tuple(rec)
        mass = F(3 ** (2 * o), 1 << 2 * m)
        total[key] = total.get(key, F(0)) + mass
        if key:
            witnesses.append((y, z, o, m, b, peak, key, mass))
        twice = 2 * y
        if twice <= Y:
            stack.append((twice, o, m + 1, 2 * b, path + (twice,)))
        if y % 3 == 2:
            odd = (2 * y - 1) // 3
            if odd > 0:
                stack.append((odd, o + 1, m + 1, 3 ** o + 2 * b, path + (odd,)))
    k = 0
    while (1 << k) * z <= Y:
        k += 1
    total[()] += F(4, 3) * F(1, 4 ** k)
    return (total, witnesses, len(seen))

def run(N=128, multiple=64):
    edges = forest(N)
    active = {z for z in range(3, N + 1) if z % 3 == 2}
    parents = [[] for _ in range(N + 1)]
    for n, e in enumerate(edges):
        if e and e[0] <= N:
            z, o, m, b = e
            parents[z].append((n, F(3 ** (2 * o), 1 << 2 * m)))
    terms = {}
    dependencies = {}
    references = {z: set() for z in active}
    all_witnesses = []
    visited = 0
    for z in sorted(active):
        terms[z], ws, count = source_terms(z, multiple * z)
        visited += count
        all_witnesses.extend(ws)
        deps = {n for n, _ in parents[z] if n in active}
        for rec in terms[z]:
            deps.update((r for r in rec if r in active))
        if not z not in deps:
            raise ValueError('exact mathematical obligation failed')
        dependencies[z] = deps
        for r in deps:
            references[r].add(z)
    queue = [z for z in active if not dependencies[z]]
    heapq.heapify(queue)
    residual = {z: set(ds) for z, ds in dependencies.items()}
    order = []
    while queue:
        z = heapq.heappop(queue)
        order.append(z)
        for v in references[z]:
            residual[v].remove(z)
            if not residual[v]:
                heapq.heappush(queue, v)
    if not len(order) == len(active):
        raise ValueError(('cyclic dependency', set(active) - set(order)))
    W = [F(1) for _ in range(N + 1)]
    lam = [F(1) for _ in range(N + 1)]
    if N >= 2:
        W[2] = F(13, 4)
    supplies = {}
    arrivals = {}
    for z in order:
        A = sum((k * W[n] for n, k in parents[z]), F(0))
        if not A >= F(9, 4):
            raise ValueError('exact mathematical obligation failed')
        R = F(0)
        for rec, mass in terms[z].items():
            q = F(1)
            for r in rec:
                if r in active:
                    q *= lam[r]
            R += mass * q
        g6 = F(2 * z - 1, 2 * z) ** 6
        lam[z] = max(F(0), g6 - R / A)
        W[z] = 1 + lam[z] * A
        if not 0 <= lam[z] <= 1:
            raise ValueError('exact mathematical obligation failed')
        if not (1 - lam[z]) * A <= R + (1 - g6) * A:
            raise ValueError('exact mathematical obligation failed')
        supplies[z], arrivals[z] = (R, A)
        if max(W[z].denominator.bit_length(), lam[z].denominator.bit_length()) > 2000000:
            raise RuntimeError('exact denominators exceed declared first-test budget')
    baseW = [F(1) for _ in range(N + 1)]
    baseL = [F(1) for _ in range(N + 1)]
    if N >= 2:
        baseW[2] = F(13, 4)
    for z in sorted(active):
        A = sum((k * baseW[n] for n, k in parents[z]), F(0))
        R = terms[z][()]
        g6 = F(2 * z - 1, 2 * z) ** 6
        baseL[z] = max(F(0), g6 - R / A)
        baseW[z] = 1 + baseL[z] * A
        if not W[z] <= baseW[z]:
            raise ValueError('exact mathematical obligation failed')
    marked = [F(1) for _ in range(N + 1)]
    for y in range(1, N + 1):
        n, h2, q = (y, F(1), F(1))
        while edges[n] and edges[n][0] <= N:
            z, o, m, b = edges[n]
            h2 *= F(3 ** (2 * o), 1 << 2 * m)
            if z in active:
                q *= lam[z]
            marked[z] += h2 * q
            n = z
    if not all((marked[z] == W[z] for z in range(1, N + 1))):
        raise ValueError('exact mathematical obligation failed')
    for y in range(1, min(N, 512) + 1):
        x, h2, q, peak, seen = (y, F(1), F(1), y, set())
        while x <= N and x not in seen:
            seen.add(x)
            h2 *= F(9 if x & 1 else 1, 4)
            x = step(x)
            if x > peak:
                peak = x
                if x in active:
                    q *= lam[x]
                if x <= N:
                    if not h2 * q <= W[x]:
                        raise ValueError('exact mathematical obligation failed')
    improvements = []
    for z in active:
        if W[z] < baseW[z]:
            improvements.append({'z': z, 'coupled': float(W[z] / (z * z)), 'free': float(baseW[z] / (z * z)), 'ratio': float(W[z] / baseW[z])})
    improvements.sort(key=lambda r: r['ratio'])
    fixture = []
    for y, z, o, m, b, peak, rec, mass in all_witnesses:
        if (y, z) in ((1053, 395), (19, 11), (56, 11)):
            q = F(1)
            for r in rec:
                if r in active:
                    q *= lam[r]
            fixture.append({'source': y, 'endpoint': z, 'odd': o, 'steps': m, 'carry': b, 'peak': peak, 'records': list(rec), 'q': str(q), 'h2': str(mass)})
    return {'N': N, 'multiple': multiple, 'active': len(active), 'inverse_states': visited, 'dependency_edges': sum(map(len, dependencies.values())), 'numeric_reversals': sum((r > z for z, ds in dependencies.items() for r in ds)), 'nonfree_donors': len(all_witnesses), 'topological_order': order, 'coupled_resets': [z for z in sorted(active) if lam[z] == 0], 'free_resets': [z for z in sorted(active) if baseL[z] == 0], 'improvement_count': len(improvements), 'largest_improvements': improvements[:12], 'denominator_bits': max((q.denominator.bit_length() for q in lam)), 'fixtures': fixture, 'watch': {str(z): {'W': str(W[z]), 'lambda': str(lam[z]), 'W_normalized': float(W[z] / (z * z)), 'free_normalized': float(baseW[z] / (z * z))} for z in (11, 59, 71, 107, 395, 890, 1079, 1580, 1619, 2429, 3644, 4616) if z <= N}}
