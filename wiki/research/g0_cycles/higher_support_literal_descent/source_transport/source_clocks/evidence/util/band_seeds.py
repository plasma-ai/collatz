"""Repair failed band admission by actual return from signed phase seeds.

The target word is not supplied. Intermediate rational bands may lose
integrality; the final first-repeat cycle must recover the original conductor
condition and decrease the original primitive-period/maximum rank.
"""
import itertools
import json
from fractions import Fraction
from math import gcd

from quotient_recovery import cycle, require
from signed_seeds import canon_cycle, oddpart, trace


def band(w, m, b):
    xs = cycle(w, m, b)
    M = max(xs)
    hs = []
    for x in xs:
        h = 0
        while x <= M * Fraction(1, 1 << (1 - h)):
            h -= 1
        hs.append(h)
    v = tuple(w[i] + hs[(i + 1) % len(w)] - hs[i] for i in range(len(w)))
    require(min(v) >= 1, 'positive target word')
    ys = cycle(v, m, b)
    if b > 0 and v != w:
        require(max(ys) < M, 'band comparison')
    for k in range(1, len(v) + 1):
        if len(v) % k == 0 and v == v[:k] * (len(v) // k):
            return v[:k], hs
    raise ArithmeticError('primitive period')


def test(name, source, m=3, b=1):
    original = cycle(source, m, b)
    K, M, original_q = len(source), max(original), original[0].denominator
    require(len(set(original)) == K, 'original primitive rank')
    w, stages, seen = source, [], {source}
    for stage in range(1, 5):
        v, hs = band(w, m, b)
        if v in seen:
            break
        seen.add(v)
        xs = cycle(v, m, b)
        q = xs[0].denominator
        ns = [int(x * q) for x in xs]
        k = len(v)
        size = min(k, 4)
        coeffs = [c for c in itertools.product((-3, -2, -1, 1, 2, 3), repeat=size)
                  if sum(c) == 1]
        seeds = {}
        for ids in itertools.combinations(range(k), size):
            for cs in coeffs:
                n = sum(c * ns[i] for c, i in zip(cs, ids))
                if n <= 0:
                    continue
                n = oddpart(n)
                if Fraction(n, q) >= M:
                    continue
                g = gcd(n, q)
                nn, qq = n // g, q // g
                if original_q % qq:
                    continue
                if name == 'retained' and qq % 186793 == 0:
                    continue
                seeds.setdefault((nn, qq), (ids, cs))
        accepted, trivial, failed = {}, 0, 0
        for (n, qq), (ids, cs) in seeds.items():
            result = trace(n, qq, m, b, 2 * K, int(M * qq))
            if result is None:
                failed += 1
                continue
            prefix, cyc, exps = result
            require(cycle(tuple(exps), m, b) == [Fraction(t, qq) for t in cyc],
                    'complete target rows and seam')
            if len(cyc) == 1:
                trivial += 1
                continue
            if len(cyc) < K or (len(cyc) == K and Fraction(max(cyc), qq) < M):
                key = (qq, tuple(canon_cycle(cyc)))
                accepted.setdefault(key, {
                    'seed': str(Fraction(n, qq)), 'indices': ids, 'coefficients': cs,
                    'transient': [str(Fraction(t, qq)) for t in prefix],
                    'cycle': [str(Fraction(t, qq)) for t in cyc],
                    'word': exps, 'rank': [len(cyc), str(Fraction(max(cyc), qq))],
                    'conductor': qq})
        stages.append({'stage': stage, 'band_word': v, 'band_max': str(max(xs)),
                       'band_conductor': q, 'source_height': hs,
                       'integral_or_native_seeds': len(seeds), 'trivial': trivial,
                       'failed_bound_or_time': failed, 'accepted': list(accepted.values())})
        w = v
    return {'name': name, 'source_word': source, 'm': m, 'b': b,
            'original_rank': [K, str(M)], 'original_conductor': original_q,
            'stages': stages}


if __name__ == '__main__':
    for args in [
        ('retained', (1,) * 12 + (2, 3, 7), 3, 1),
        ('five13', (1, 1, 5), 5, 1),
        ('five17', (1, 3, 3), 5, 1),
        ('five1', (1, 4), 5, 1),
        ('minus5', (1, 2), 3, -1),
        ('minus17', (1, 1, 1, 2, 1, 1, 4), 3, -1),
        ('offset59', (1, 2, 1, 2, 1, 3), 3, 59),
        ('offset281', (5, 1, 2, 3), 3, 281),
    ]:
        print(json.dumps(test(*args)), flush=True)
