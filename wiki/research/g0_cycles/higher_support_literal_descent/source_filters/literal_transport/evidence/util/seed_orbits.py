"""Exact all-height nearest-CRT selection and literal escape tests."""

from __future__ import annotations

import itertools
from collections import Counter
from fractions import Fraction as Q
from math import gcd

from .seed_probes import CONTROLS, literal, need


def v2(n):
    n = abs(n)
    return (n & -n).bit_length() - 1


def odd(n):
    return abs(n) >> v2(n)


def base_pairs(X):
    q = X[0].denominator
    ns = [int(x * q) for x in X]
    products = [
        (ns[i] * ns[j], (i, j)) for i in range(len(ns)) for j in range(i, len(ns))
    ]
    aa, bb = ({}, {})
    for i, (n, inds) in enumerate(products):
        for n0, inds0 in products[:i]:
            if n != n0 and (n - n0) % q == 0:
                aa.setdefault((n - n0) // q, (inds, inds0))
    for i in range(len(ns)):
        for j in range(i):
            if ns[i] != ns[j]:
                bb.setdefault(ns[i] - ns[j], (i, j))
    return (aa, bb)


def orbit_parameters(A, B, p):
    """All heights reduce to signed residues in one finite doubling orbit."""
    need(A and B and (p > 0) and (p % 2 == 1) and (gcd(B, p) == 1), 'domain')
    B = abs(B)
    t = v2(B)
    if v2(A) < t:
        r = A * pow(p, -1, B) % B
        return dict(kind='fixed', numerators=[p * r, p * (r - B)], modulus=B)
    a, b = (A >> t, B >> t)
    d = gcd(a, b)
    a, b = (a // d, b // d)
    r = a * pow(p, -1, b) % b if b > 1 else 0
    return dict(kind='orbit', d=d, modulus=b, residue=r)


def saturated_numerators(A, B, p):
    par = orbit_parameters(A, B, p)
    if par['kind'] == 'fixed':
        return ({odd(n) for n in par['numerators'] if n}, 1)
    d, b, r = (par['d'], par['modulus'], par['residue'])
    if b == 1:
        return ({p * d}, 1)
    start = r
    ns = set()
    count = 0
    inv2 = pow(2, -1, b)
    while True:
        ns.update((p * d * odd(r), p * d * odd(r - b)))
        count += 1
        r = r * inv2 % b
        if r == start:
            break
    return (ns, count)


def direct_numerators(A, B, p, heights):
    ns = set()
    for h in range(heights):
        t = v2(B)
        if A % 2 ** min(t, h):
            continue
        md = 2 ** max(0, h - t)
        rp = -A * pow(B, -1, p) % p if p > 1 else 0
        r2 = -A // 2**t * pow(B // 2**t, -1, md) % md if md > 1 else 0
        r = rp + p * ((r2 - rp) * pow(p, -1, md) % md) if md > 1 else rp
        step = p * md
        z = (-A - B * r) // (B * step)
        for j in (z, z + 1):
            n = A + B * (r + j * step)
            need(n % p == 0 and n % 2**h == 0, 'direct congruences')
            if n:
                ns.add(odd(n))
    return ns


def literal_step(x, m, b):
    z = m * x + b
    if z == 0 or z.numerator % 2:
        return None
    return z / 2 ** v2(z.numerator)


def classify(y, m, b, M, source_K):
    """Use a complete finite bound, not a 2K transient cutoff."""
    direction = 1 if y > 0 else -1
    seen = {}
    values = []
    z = y
    while z not in seen:
        if z == 0 or (z > 0) != (direction > 0):
            return dict(kind='sign', last=str(z), steps=len(values))
        if abs(z) >= M:
            return dict(kind='escape', last=str(z), steps=len(values))
        seen[z] = len(values)
        values.append(z)
        z = literal_step(z, m, b)
        if z is None:
            return dict(kind='undefined', steps=len(values))
    cycle = values[seen[z] :]
    down = (len(cycle), max(map(abs, cycle))) < (source_K, M)
    return dict(
        kind='lower_return' if len(cycle) > 1 and down else 'other_return',
        cycle=list(map(str, cycle)),
        period=len(cycle),
        steps=len(values),
        max=str(max(map(abs, cycle))),
    )


def inventory():
    results = []
    for name, w, m, b in CONTROLS:
        X = literal(w, m, b)
        aa, bb = base_pairs(X)
        p = 186793 if name == 'retained' else 233 if name == 'eight' else 1
        pars = {}
        for A, B in itertools.product(aa, bb):
            if gcd(B, p) > 1:
                continue
            par = orbit_parameters(A, B, p)
            pars.setdefault(
                tuple(sorted(par.items()))
                if par['kind'] == 'orbit'
                else ('fixed', tuple(par['numerators'])),
                par,
            )
        mods = Counter(
            (par['modulus'] for par in pars.values() if par['kind'] == 'orbit')
        )
        row = dict(
            name=name,
            pairs=len(aa) * len(bb),
            distinct_parameters=len(pars),
            max_modulus=max(mods, default=1),
            sum_moduli=sum((k * v for k, v in mods.items())),
            largest_moduli=mods.most_common(8),
        )
        results.append(row)
    return results


def selftest():
    count = 0
    for A, B, p in itertools.product(range(-19, 20), range(-24, 25), (1, 3, 5, 7)):
        if not A or not B or gcd(B, p) > 1:
            continue
        ns, length = saturated_numerators(A, B, p)
        direct = direct_numerators(A, B, p, length + max(v2(A), v2(B)) + 2)
        need(ns == direct, 'finite-orbit theorem with both signs and valuation regimes')
        if p == 1:
            need(all((n <= abs(B) for n in ns)), 'ordinary seed bound')
        if p == 1 and A % 2 == B % 2 == 0:
            need(
                all((n <= abs(B) // 2 for n in ns)),
                'even source data halve the gap bound',
            )
        count += 1
    return dict(exact_parameter_tests=count)


def run():
    results = []
    for name, w, m, b in CONTROLS:
        X = literal(w, m, b)
        aa, bb = base_pairs(X)
        q = X[0].denominator
        p = 186793 if name == 'retained' else 233 if name == 'eight' else 1
        M = max(map(abs, X))
        direction = 1 if X[0] > 0 else -1
        diameter = M - min(map(abs, X))
        gap_gcd = 0
        for B in bb:
            gap_gcd = gcd(gap_gcd, B)
        delta = odd(gap_gcd)
        seeds = {}
        stats = Counter()
        cache = {}
        for A, B in itertools.product(aa, bb):
            if gcd(B, p) > 1:
                continue
            par = orbit_parameters(A, B, p)
            if par['kind'] == 'orbit' and par['modulus'] > 100000:
                stats['large_modulus_pairs_not_saturated'] += 1
                continue
            key = (
                tuple(sorted(par.items()))
                if par['kind'] == 'orbit'
                else ('fixed', tuple(par['numerators']))
            )
            if key not in cache:
                cache[key] = saturated_numerators(A, B, p)
            ns, length = cache[key]
            stats['pairs'] += 1
            if length <= 100:
                need(
                    ns == direct_numerators(A, B, p, length + max(v2(A), v2(B)) + 2),
                    'all-height formula against original CRT',
                )
            for n in ns:
                y = direction * Q(n, q)
                if q == p == 1:
                    need(
                        abs(y) <= diameter / 2 < M,
                        'uniform half-diameter ordinary seed bound',
                    )
                    need(
                        n % delta == 0, 'odd common phase-gap divisor retained by seed'
                    )
                    if m == 3 and abs(b) == 1:
                        need(
                            abs(literal_step(y, m, b)) < M,
                            'first unit-forcing edge stays below source maximum',
                        )
                if abs(y) >= M:
                    continue
                seeds.setdefault(
                    y, dict(A=A, B=B, products=aa[A], gap=bb[B], orbit_length=length)
                )
        stats['distinct_seeds'] = len(seeds)
        outcome = {str(y): classify(y, m, b, M, len(w)) for y in sorted(seeds)}
        stats.update((z['kind'] for z in outcome.values()))
        outside = []
        for y in sorted(seeds):
            nxt = literal_step(y, m, b)
            if q == p == 1 and abs(b) == 1 and (delta > 1):
                need(
                    nxt.numerator % delta != 0 and nxt not in seeds,
                    'unit forcing exits the odd gap-divisor class',
                )
            if nxt not in seeds:
                outside.append((str(y), str(nxt)))
        stats['immediate_seed_set_exits'] = len(outside)
        row = dict(
            name=name,
            p=p,
            q=q,
            source=w,
            maximum=str(M),
            diameter=str(diameter),
            odd_gap_gcd=delta,
            statistics=dict(stats),
            seeds={str(y): seeds[y] for y in sorted(seeds)},
            outcomes=outcome,
            first_seed_set_exits=outside[:20],
        )
        results.append(row)
    return results
