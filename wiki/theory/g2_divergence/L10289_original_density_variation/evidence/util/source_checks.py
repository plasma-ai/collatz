"""Exact first tests of finite-horizon rarity and curvature absorption.

All reported decisive comparisons use integers or rational intervals.
"""
import json
from collections import defaultdict
from fractions import Fraction as Q
from math import isqrt
from pathlib import Path
BASE = Path(__file__).resolve().parent

def pd_probability(horizon, p):
    length = horizon + 1 + 2 * horizon // 3 + 1
    den = p.denominator
    one = p.numerator
    zero = den - one
    counts = {(-1, 0): one * zero}
    for t in range(2, length):
        nxt = defaultdict(int)
        for (start, run), weight in counts.items():
            nxt[-1, 0] += weight * zero
            j = t if run == 0 else start
            r = run + 1
            if j > horizon or r <= 1 + 2 * j // 3:
                nxt[j, r] += weight * one
        counts = nxt
    value = Q(sum(counts.values()), den ** length)
    j = horizon + 1
    tail = Q(0)
    while j % 3:
        tail += p ** (2 + 2 * j // 3)
        j += 1
    tail += (2 + p) * p ** (2 + 2 * (j // 3)) / (1 - p ** 2)
    err = p * (1 - p) * tail
    return dict(horizon=horizon, value=str(value), lower=str(value - err), upper=str(value), display=[float(value - err), float(value)])

def log_interval(q, terms=100):
    k = 0
    while q < 1:
        q *= 2
        k -= 1
    while q > 2:
        q /= 2
        k += 1

    def core(x):
        z = (x - 1) / (x + 1)
        s = 2 * sum((z ** (2 * j + 1) / (2 * j + 1) for j in range(terms)), Q(0))
        rem = 2 * z ** (2 * terms + 1) / ((2 * terms + 1) * (1 - z * z))
        return (s, s + rem)
    lo, hi = core(q)
    a, b = core(Q(2))
    return (lo + k * a, hi + k * b) if k >= 0 else (lo + k * b, hi + k * a)

def sqrt_interval(q, digits=60):
    scale = 10 ** digits
    a = isqrt(q.numerator * scale ** 2 // q.denominator)
    return (Q(a, scale), Q(a + 1, scale))

def absorption_test():
    sr, si = (Q(3, 5), Q(4, 5))
    zr, zi = (Q(1), Q(0))
    dr, di = (Q(0), Q(0))
    for n in range(1, 101):
        dr, di = (dr + zr, di + zi)
        zr, zi = (zr * sr - zi * si, zr * si + zi * sr)
        b = 1 + 2 * (dr * dr + di * di)
        bp = 1 + 2 * ((dr + zr) ** 2 + (di + zi) ** 2)
        r = bp / b
        if r >= 1:
            continue
        rootlo, roothi = sqrt_interval(1 / r)
        cloglo, cloghi = log_interval(r)
        lhslo = (1 - 1 / b) * (rootlo - 1) ** 2
        lhshi = (1 - 1 / b) * (roothi - 1) ** 2
        rhslo, rhshi = (r - 1 - cloghi, r - 1 - cloglo)
        if lhslo > rhshi:
            margin = Q(1, 10000)
            if not lhslo - rhshi > margin:
                raise ValueError('Failed: lhslo - rhshi > margin')
            return dict(N=n, s=['3/5', '4/5'], u=1, b=str(b), bp=str(bp), ratio=str(r), lhs_interval=[float(lhslo), float(lhshi)], rhs_interval=[float(rhslo), float(rhshi)], certified_margin=str(margin))
    raise AssertionError('No curvature absorption counterexample in search')

def collect():
    from orbits import collisions, complete, full_pd_flags, step
    if not 3 ** 306 < 2 ** 485:
        raise ValueError('Failed: 3 ** 306 < 2 ** 485')
    out = dict(horizon_constant_certificate=True, pd_probabilities={str(p): [pd_probability(h, p) for h in (3, 6, 12, 24, 48)] for p in (Q(1, 2), Q(2, 3))}, positive_lower_bounds={'1/2': '19/192', '2/3': '14/3645'}, absorption=absorption_test())
    dr, di, zr, zi = (Q(0), Q(0), Q(1), Q(0))
    densities = {}
    for t in range(1, 7):
        dr, di = (dr + zr, di + zi)
        zr, zi = ((3 * zr - 4 * zi) / 5, (4 * zr + 3 * zi) / 5)
        densities[t] = 1 + 2 * (dr * dr + di * di)
    b, bp = (densities[4], densities[6])
    if not (b, bp) == (Q(1277, 125), Q(6997, 3125)):
        raise ValueError('Failed: (b, bp) == (Q(1277, 125), Q(6997, 3125))')
    r = bp / b
    slo, shi = sqrt_interval(1 / r)
    llo, lhi = log_interval(r)
    lhslo = (1 - 1 / b) * (slo - 1) ** 2
    lhshi = (1 - 1 / b) * (shi - 1) ** 2
    rhslo, rhshi = (r - 1 - lhi, r - 1 - llo)
    if not lhslo - rhshi > Q(2, 5):
        raise ValueError('Failed: lhslo - rhshi > Q(2, 5)')
    out['full_pd_absorption'] = dict(source=1, A=4, B=6, s=['3/5', '4/5'], u=1, b=str(b), bp=str(bp), ratio=str(r), lhs_interval=[float(lhslo), float(lhshi)], rhs_interval=[float(rhslo), float(rhshi)], certified_margin='2/5')
    for p in (Q(1, 2), Q(2, 3)):
        bound = p * (1 - p) ** 2 * (1 - (2 + p) * p ** 4 / (1 - p * p))
        if not bound == Q(out['positive_lower_bounds'][str(p)]) > 0:
            raise ValueError("Failed: bound == Q(out['positive_lower_bounds'][str(p)]) > 0")
        for row in out['pd_probabilities'][str(p)]:
            if not Q(row['lower']) <= Q(row['upper']):
                raise ValueError("Failed: Q(row['lower']) <= Q(row['upper'])")
    original = [1, 2, 1, 2]
    lift = [17, 26, 13, 20]
    for xs in (original, lift):
        if not all((step(x) == y for x, y in zip(xs, xs[1:]))):
            raise ValueError('Failed: all((step(x) == y for x, y in zip(xs, xs[1:])))')
        full, cycle = complete(xs[0])
        ds, pd = full_pd_flags(full, cycle)
        if not (ds[0] == 1 and pd[0]):
            raise ValueError('Failed: ds[0] == 1 and pd[0]')
    if not [x % 2 for x in original] == [x % 2 for x in lift]:
        raise ValueError('Failed: [x % 2 for x in original] == [x % 2 for x in lift]')
    counts = lambda xs: [sum((x % 3 == r for x in xs)) for r in range(3)]
    c0, c1 = (counts(original), counts(lift))
    square = lambda c: sum((a * a for a in c)) - sum((c[i] * c[j] for i in range(3) for j in range(i + 1, 3)))
    if not (square(c0) == 4 and square(c1) == 7):
        raise ValueError('Failed: square(c0) == 4 and square(c1) == 7')
    out['lift_weights'] = dict(source=1, lift=17, source_density=5, lift_density=8, W_source_density=21, W_lift_density=24)
    full_lift, _ = complete(1 + 2 ** 64, cap=64)
    if not len(full_lift) == 64:
        raise ValueError('Failed: len(full_lift) == 64')
    if not [x % 2 for x in full_lift] == [1 - t % 2 for t in range(64)]:
        raise ValueError('Failed: [x % 2 for x in full_lift] == [1 - t % 2 for t in range(64)]')
    if not not collisions(full_lift):
        raise ValueError('Failed: not collisions(full_lift)')
    if not 128 ** 64 > 6 ** 127:
        raise ValueError('Failed: 128 ** 64 > 6 ** 127')
    out['long_lift'] = dict(source=1 + 2 ** 64, N=64, P=0, mass_lower_bound_exceeds_log6=True)
    from itertools import product
    for h in (3, 6):
        L = h + (1 + 2 * h // 3) + 1
        for p in (Q(1, 2), Q(2, 3)):
            prob = Q(0)
            for suffix in product((0, 1), repeat=L - 2):
                bits = (1, 0) + suffix
                good = True
                for t in range(1, h + 1):
                    run = 0
                    while t + run < L and bits[t + run]:
                        run += 1
                    if run > 1 + 2 * t // 3:
                        good = False
                        break
                if good:
                    ones = sum(bits)
                    prob += p ** ones * (1 - p) ** (L - ones)
            if not prob == Q(pd_probability(h, p)['value']):
                raise ValueError("Failed: prob == Q(pd_probability(h, p)['value'])")
    out['dp_bruteforce_checks'] = 4
    return out
