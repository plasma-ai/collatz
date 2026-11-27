from .model import profile, numerator, replay, valuation2, legal_heights
from .selection_support import need

"""Exact endpoint cylinders, integer intervals, and full target residue check.

This is a finite decision/construction tool. Source-conditioned nonemptiness
is not assumed or proved. Prefix/suffix intervals use every known phase.
"""
from fractions import Fraction as F
from math import gcd

def ceil_fraction(x):
    return -(-x.numerator // x.denominator)

def crt(r, m, s, n):
    need(gcd(m, n) == 1, 'endpoint_join: gcd(m, n) == 1')
    return ((r + m * ((s - r) * pow(m, -1, n) % n)) % (m * n), m * n)

def prefixes(p, end, q0):

    def extend(q):
        i = len(q)
        if i == end + 1:
            yield tuple(q)
            return
        for v in range(max(0, q[-1] + 1 - p['alpha'][i - 1]), p['H'][i] + 1):
            yield from extend(q + [v])
    yield from extend([q0])

def suffixes(p, start, q0):
    t = p['t']

    def prepend(q, i):
        if i < start:
            yield tuple(q[:-1])
            return
        upper = min(p['H'][i], p['alpha'][i] + q[0] - 1)
        for v in range(upper + 1):
            yield from prepend([v] + q, i - 1)
    yield from prepend([q0], t - 1)

def prefix_cylinder(p, q, f):
    power, total, force = (1, 0, 0)
    lower, upper = (F(0), f * p['S'][0])
    residue, modulus = (0, 1)
    for j, h in enumerate(q):
        lower = max(lower, F(-f * force, power))
        upper = min(upper, F(2 ** total * f * p['S'][j] - f * force, power))
        mod = 2 ** (total + h + 1)
        res = (2 ** (total + h) - f * force) * pow(power, -1, mod) % mod
        need((res - residue) % min(mod, modulus) == 0, 'endpoint_join: (res - residue) % min(mod, modulus) == 0')
        if mod > modulus:
            residue, modulus = (res, mod)
        if j < len(q) - 1:
            force = 3 * force + 2 ** (total + h)
            total += p['alpha'][j]
            power *= 3
    return (residue, modulus, lower, upper)

def suffix_cylinder(p, start, q, f):
    lower, upper = (F(0), f * p['S'][0])
    total, force, length = (0, 0, 0)
    for j in range(p['t'] - 1, start - 1, -1):
        force = 2 ** p['alpha'][j] * force + 3 ** length * 2 ** q[j - start]
        total += p['alpha'][j]
        length += 1
        lower = max(lower, F(f * force, 2 ** total))
        upper = min(upper, F(3 ** length * f * p['S'][j] + f * force, 2 ** total))
    modulus = 3 ** length
    residue = f * force * pow(2 ** total, -1, modulus) % modulus
    return (residue, modulus, lower, upper)

def middle_bounds(p, start, end, left, right):
    dp = {left: (0, 0)}
    for i in range(start + 1, end):
        new = {}
        for q in range(p['H'][i] + 1):
            ranges = [(lo + p['c'][i] * 2 ** q, hi + p['c'][i] * 2 ** q) for prev, (lo, hi) in dp.items() if p['alpha'][i - 1] + q - prev >= 1]
            if ranges:
                new[q] = (min((lo for lo, hi in ranges)), max((hi for lo, hi in ranges)))
        dp = new
    ranges = [v for prev, v in dp.items() if p['alpha'][end - 1] + right - prev >= 1]
    return None if not ranges else (min((lo for lo, hi in ranges)), max((hi for lo, hi in ranges)))

def solve(p, f, complete=False):
    t = p['t']
    if t < 3:
        raise ValueError('this endpoint split requires t >= 3')
    a = p['a']
    D = p['D']
    need(gcd(f, 6) == 1, 'endpoint_join: gcd(f, 6) == 1')
    word = p['w']
    need(all((word != word[:period] * (len(word) // period) for period in range(1, len(word)) if len(word) % period == 0)), 'endpoint_join: all((word != word[:period] * (len(word) // period) for period in range(1, len(word)) if len(word) % period == 0))')
    S = [f * s for s in p['S']]
    U = [f * u for u in p['U']]
    need(all((z.denominator == 1 for z in S + U)), 'endpoint_join: all((z.denominator == 1 for z in S + U))')
    P = [(s + u) / 2 for s, u in zip(S, U)]
    Q = [(s - u) / 2 for s, u in zip(S, U)]
    need(all((z.denominator == 1 for z in P + Q)), 'endpoint_join: all((z.denominator == 1 for z in P + Q))')
    P = list(map(int, P))
    Q = list(map(int, Q))
    need(all((f * x == int(f * x) and int(f * x) % 2 == 1 for x in p['x'])), "endpoint_join: all((f * x == int(f * x) and int(f * x) % 2 == 1 for x in p['x']))")
    delta = f // gcd(f, D)
    m = max(0, (t - 3) // 2)
    n = min(t - 1, m + 3)
    counts = dict(pairs=0, empty_language=0, empty_interval=0, empty_crt=0, source_states=0, seeds=0, middle_range_reject=0, accepted=0)
    targets = {}
    first_prune = None
    for q0 in range(p['H'][0] + 1):
        right_words = list(suffixes(p, n, q0))
        for left in prefixes(p, m, q0):
            rp, mp, lp, up = prefix_cylinder(p, left, f)
            for right in right_words:
                counts['pairs'] += 1
                bounds = middle_bounds(p, m, n, left[-1], right[0])
                if bounds is None:
                    counts['empty_language'] += 1
                    continue
                rs, ms, ls, us = suffix_cylinder(p, n, right, f)
                r, mod = crt(rp, mp, rs, ms)
                r, mod = crt(r, mod, 0, delta)
                low = max(lp, ls, F(0))
                high = min(up, us, S[0])
                smallest = low.numerator // low.denominator + 1
                largest = ceil_fraction(high) - 1
                if smallest > largest:
                    counts['empty_interval'] += 1
                    continue
                first = r + (smallest - r + mod - 1) // mod * mod
                if first > largest:
                    counts['empty_crt'] += 1
                    if first_prune is None:
                        first_prune = dict(left=left, right=right, modulus=mod, residue=r, lower=str(low), upper=str(high), next_candidate=first)
                    continue
                known = sum((p['c'][j] * 2 ** q for j, q in enumerate(left)))
                known += sum((p['c'][n + j] * 2 ** q for j, q in enumerate(right)))
                for R in range(first, largest + 1, mod):
                    if R in (P[0], Q[0]):
                        counts['source_states'] += 1
                        continue
                    counts['seeds'] += 1
                    need(D * R % f == 0, 'endpoint_join: D * R % f == 0')
                    needed = D * R // f - known
                    if not bounds[0] <= needed <= bounds[1]:
                        counts['middle_range_reject'] += 1
                        continue
                    path = replay(p, R, f)
                    if not path or path[-1] != R:
                        continue
                    q = tuple((valuation2(v) for v in path[:-1]))
                    if q[:m + 1] != left or q[n:] != right:
                        continue
                    need(numerator(p['c'], q) == D * R // f, "endpoint_join: numerator(p['c'], q) == D * R // f")
                    need(f * numerator(p['c'], q) % D == 0, "endpoint_join: f * numerator(p['c'], q) % D == 0")
                    need(all((path[i] not in (P[i], Q[i]) for i in range(t))), 'endpoint_join: all((path[i] not in (P[i], Q[i]) for i in range(t)))')
                    k = [P[i] - path[i] for i in range(t)] + [Q[0] - path[-1]]
                    need(k[-1] == k[0] - int(U[0]), 'endpoint_join: k[-1] == k[0] - int(U[0])')
                    for i in range(t):
                        need(2 ** p['alpha'][i] * k[i + 1] == 3 * k[i] + f * (2 ** p['ell'][i] - 2 ** q[i]), "endpoint_join: 2 ** p['alpha'][i] * k[i + 1] == 3 * k[i] + f * (2 ** p['ell'][i] - 2 ** q[i])")
                    targets[R] = dict(q=q, R=R, k0=k[0], kt=k[-1])
                    counts['accepted'] = len(targets)
                    if not complete:
                        return dict(m=m, n=n, counts=counts, targets=list(targets.values()), first_prune=first_prune)
    return dict(m=m, n=n, counts=counts, targets=list(targets.values()), first_prune=first_prune)
