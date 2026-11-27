"""Complete finite seed catalogs, with explicit loop and source-cut scopes."""

from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations
from math import gcd, lcm

from util.core import compose, decode, inputs, need, numerator, source, trace


def binary_numerators(k, e):
    """Enumerate every temporal binary word by its zero positions.

    Starting with all ones gives 3^k-2^e. A zero at t, with j earlier
    zeros, contributes 3^(k-t+j)2^t. This telescopes to the usual numerator.
    """
    threes = [3**i for i in range(k + 1)]
    twos = [2**i for i in range(e + 1)]
    for zeros in combinations(range(e), e - k):
        yield (
            threes[k]
            - twos[e]
            + sum(threes[k - (t - j)] * twos[t] for j, t in enumerate(zeros))
        )


def smooth_core(n):
    n = abs(n)
    need(n > 0, 'nonzero localization denominator')
    for p in (2, 3):
        while n % p == 0:
            n //= p
    return n


def candidates(first, second):
    """Solve lambda*C_i-mu*D_i=r_i for all literal loop numerators."""
    k1, e1, c1 = compose(first)
    k2, e2, c2 = compose(second)
    d1, d2 = 2**e1 - 3**k1, 2**e2 - 3**k2
    delta = c2 * d1 - c1 * d2
    modulus = smooth_core(delta)
    table = defaultdict(list)
    for r2 in binary_numerators(k2, e2):
        table[r2 * d1 % modulus].append(r2)
    for r1 in binary_numerators(k1, e1):
        for r2 in table[r1 * d2 % modulus]:
            ln = r2 * d1 - r1 * d2
            mn = r1 * c2 - r2 * c1
            if smooth_core(delta // gcd(delta, ln)) != 1:
                continue
            if smooth_core(delta // gcd(delta, mn)) != 1:
                continue
            yield ln, mn, delta


def source_probes(all_phases):
    probes = []
    for name, padding in inputs().items():
        if name not in ('coprime_contents_61', 'square_free_179', 'late_defect'):
            continue
        row = source(padding)
        if all_phases and name != 'late_defect':
            phases = range(len(padding))
        else:
            phases = [next(i for i, a in enumerate(padding) if a == 3)]
        points = []
        for phase in phases:
            x = row['anchors'][phase]
            c = x * row['D']
            need(c.denominator == 1, 'rotated canonical numerator')
            points.append((phase, int(c), x))
        probes.append((name, row['K'], row['E'], row['D'], points))
    return probes


def test_seed(seed, probe):
    ln, mn, den = seed
    name, k, e, d, points = probe
    integral = hits = 0
    for phase, c, x in points:
        target, rem = divmod(ln * c + mn * d, den)
        if rem:
            continue
        integral += 1
        bits = decode(target, k, e)
        if bits is None:
            continue
        y = (ln * x + mn) / den
        need(y > 2 and y.denominator % 2 == 1, 'positive seed target')
        values, native = trace(y, e)
        need(values[-1] == y and native == bits, 'native literal seed return')
        need(numerator(bits) == target, 'returned seed numerator')
        need(x.denominator % y.denominator == 0, 'same-source admission')
        hits += 1
    return integral, hits


def pair_catalog():
    """Positive localized charts with two distinct one-label loops in 0..6."""
    seeds = set()
    for a, b in combinations(range(7), 2):
        for ln, mn, delta in candidates([a], [b]):
            if ln * delta <= 0:
                continue
            lam, mu = F(ln, delta), F(mn, delta)
            if 131 * lam + mu <= 2:
                continue
            den = lcm(lam.denominator, mu.denominator)
            seeds.add((int(lam * den), int(mu * den), den))
    result = {}
    for probe in source_probes(all_phases=True):
        integral = hits = 0
        for seed in sorted(seeds):
            ni, nh = test_seed(seed, probe)
            integral += ni
            hits += nh
        result[probe[0]] = (len(probe[-1]), integral, hits)
    return len(seeds), result


def grouped_loop_catalog():
    """All localized 3/23 loop charts; test positive slopes at fixed cuts."""
    probes = source_probes(all_phases=False)
    counts = Counter()
    result = {p[0]: [p[-1][0][0], 0, 0] for p in probes}
    for seed in candidates([3], [2, 3]):
        ln, _, delta = seed
        counts['localized'] += 1
        if ln == 0:
            counts['constant'] += 1
            continue
        counts['nonconstant'] += 1
        if ln * delta <= 0:
            counts['negative_slope'] += 1
            continue
        counts['positive_slope'] += 1
        for probe in probes:
            ni, nh = test_seed(seed, probe)
            result[probe[0]][1] += ni
            result[probe[0]][2] += nh
    return dict(counts), result
