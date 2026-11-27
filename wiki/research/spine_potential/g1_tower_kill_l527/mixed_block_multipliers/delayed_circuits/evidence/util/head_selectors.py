"""Exact first tests of the three proposed repairs; no infinite-source claim.

All trajectory tables concern the individual displayed source. Smoothness
uses trial division only by the primes below 100. No factorization oracle,
statistical inference, or S-unit theorem is used.
"""
from collections import Counter, defaultdict
from fractions import Fraction
import json
from math import log2
from pathlib import Path

def step(x, a=3, c=1):
    return x // 2 if x % 2 == 0 else (a * x + c) // 2

def valuation(x, p):
    if x == 0:
        raise ValueError('valuation of zero')
    ans = 0
    while x % p == 0:
        x //= p
        ans += 1
    return ans

def trajectory(n):
    xs = [n]
    while xs[-1] != 1:
        if len(xs) > 100000:
            raise RuntimeError('finite computation cap reached')
        xs.append(step(xs[-1]))
    return xs + [2, 1, 2, 1]
PRIMES = [p for p in range(2, 100) if all((p % d for d in range(2, int(p ** 0.5) + 1)))]

def smooth(n):
    for p in PRIMES:
        while n % p == 0:
            n //= p
    return n == 1

def inspect_source(k):
    n = 2 ** k - 1
    xs = trajectory(n)
    end = len(xs) - 5
    ds = [valuation(x + 1, 2) for x in xs]
    sigmas = [3 * d - 2 * t for t, d in enumerate(ds)]
    future = [0] * len(xs)
    best = -10 ** 20
    for t in range(len(xs) - 1, -1, -1):
        best = max(best, sigmas[t])
        future[t] = best
    pd = [t for t in range(end + 1) if sigmas[t] == future[t]]
    hs = [0] + [t for t in range(1, end) if xs[t - 1] % 2 == 0]
    marks = [(xs[t] + 1) // 2 ** ds[t] for t in hs]
    sf = [smooth(m) for m in marks]
    smooth_pairs = [j for j in range(len(hs) - 1) if sf[j] and sf[j + 1]]
    deep_pairs = [j for j in range(len(hs) - 1) if ds[hs[j]] >= 4]
    checked = 0
    returns = []
    for j, h in enumerate(hs[:-1]):
        d = ds[h]
        if d < 1:
            continue
        q = hs[j + 1]
        if not q == h + d + 1:
            raise ValueError('Failed finite obligation: q == h + d + 1')
        v = valuation(2 * xs[q] + 1, 3)
        if not v == d + valuation(marks[j], 3):
            raise ValueError('Failed finite obligation: v == d + valuation(marks[j], 3)')
        if not valuation(2 * xs[q + 1] + 1, 3) == 0:
            raise ValueError('Failed finite obligation: valuation(2 * xs[q + 1] + 1, 3) == 0')
        checked += 1
        if h not in pd or d < 4:
            continue
        later = next((u for u in pd if u >= q and ds[u] >= 4), None)
        if later is None:
            continue
        returns.append({'head': h, 'depth': d, 'after_run_head': q, 'next_deep_pd': later, 'next_depth': ds[later], 'next_v3': valuation(2 * xs[later] + 1, 3), 'same_head': later == q})
    first_descent = next((t for t in range(1, end + 1) if xs[t] < n))
    interval = list(range(k, first_descent + 1))
    included_pd = [t for t in interval if sigmas[t] == future[t]]
    corrected_D = min((ds[t] for t in included_pd), default=None)
    if corrected_D is not None:
        for D in range(corrected_D + 2):
            test = all((ds[t] >= D or future[t + 1] > sigmas[t] for t in interval))
            if not test == (D <= corrected_D):
                raise ValueError('Failed finite obligation: test == (D <= corrected_D)')
    impossible_at = [t for t in interval if future[t + 1] < sigmas[t]]
    return {'k': k, 'first_one': end, 'heads_before_one': len(hs), 'smooth_heads': sum(sf), 'smooth_pairs': len(smooth_pairs), 'head_pairs': len(hs) - 1, 'smooth_pairs_after_deep': [sum((j in smooth_pairs for j in deep_pairs)), len(deep_pairs)], 'three_adic_one_step_erasure_checks': checked, 'next_deep_pd_count': len(returns), 'next_deep_pd_same_head': sum((r['same_head'] for r in returns)), 'later_deep_pd_v3_histogram': dict(sorted(Counter((r['next_v3'] for r in returns if not r['same_head'])).items())), 'three_adic_returns': returns, 'first_descent': first_descent, 'cone_interval': [k, first_descent], 'corrected_D': corrected_D, 'proposed_strict_future_failures': impossible_at, 'pd_in_interval': [[t, ds[t]] for t in included_pd]}

def controls():
    rows = []
    for n, a, c, p in [(1, 3, 1, 2), (5, 3, -1, 3), (17, 3, -1, 11), (13, 5, 1, 7)]:
        xs = [n]
        for _ in range(3 * p):
            xs.append(step(xs[-1], a, c))
        if not (xs[p] == n and n not in xs[1:p]):
            raise ValueError('Failed finite obligation: xs[p] == n and n not in xs[1:p]')
        energies = []
        for N in (p, 2 * p, 3 * p):
            product = defaultdict(int)
            for t, x in enumerate(xs[:N]):
                product[t, x] += 1
                product[t + p, x] -= 1
            energy = 2 + sum((c * c for c in product.values()))
            if not energy == 2 + 2 * p:
                raise ValueError('Failed finite obligation: energy == 2 + 2 * p')
            energies.append(energy)
        rows.append({'source': n, 'a': a, 'c': c, 'period': p, 'energy': energies})
    return rows

def staircase():
    for m in range(1, 101):
        t = (m * m + m - 2) // 2
        if not 3 * m - 2 * t == -m * m + 2 * m + 2:
            raise ValueError('Failed finite obligation: 3 * m - 2 * t == -m * m + 2 * m + 2')
        next_score = -(m + 1) ** 2 + 2 * (m + 1) + 2
        for r in range(m):
            pd = 3 * (m - r) - 2 * (t + r) >= next_score
            if not pd == (5 * r <= 2 * m - 1):
                raise ValueError('Failed finite obligation: pd == (5 * r <= 2 * m - 1)')
            if pd:
                if not 5 * (m - r) >= 3 * m + 1:
                    raise ValueError('Failed finite obligation: 5 * (m - r) >= 3 * m + 1')
    return {'checked_blocks': 100, 'formal_word': '1^1 0 1^2 0 ...', 'pd_depth_lower_bound': '(3m+1)/5', 'every_head_is_strict_future_record': True, 'integer_realizer_claimed': False}
