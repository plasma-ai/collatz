"""Closed source-clock returns from integer floor forcing.

For source numerators n/q, set N_i=floor(u*n_i)+c*q, 1<=u<=2.
Accept only L N=b*q*2^h with all h integral, v=e+Delta h positive,
and strict original maximum descent. These are complete target circuits;
there is no bounded-transient surrogate for closure.
"""
import json
from fractions import Fraction as F

from quotient_recovery import cycle, require, rots
from band_seeds import band


def ceilf(x):
    return -((-x.numerator) // x.denominator)


def floorf(x):
    return x.numerator // x.denominator


def certificate(w, ns, q, m, b, N, maximum=None):
    K = len(w)
    if min(N) <= 0:
        return None
    hs = []
    for i, e in enumerate(w):
        value = (1 << e) * N[(i + 1) % K] - m * N[i]
        den = b * q
        if value % den:
            return None
        power = value // den
        if power <= 0 or power & (power - 1):
            return None
        hs.append(power.bit_length() - 1)
    v = tuple(w[i] + hs[(i + 1) % K] - hs[i] for i in range(K))
    if min(v) < 1:
        return None
    ys = [F(N[i], q << hs[i]) for i in range(K)]
    require(cycle(v, m, b) == ys, 'literal rows and full seam')
    require(all(q % y.denominator == 0 for y in ys), 'all dyadic factors cancel')
    original_M = maximum if maximum is not None else F(max(ns), q)
    if max(ys) >= original_M:
        return None
    primitive = next(k for k in range(1, K + 1) if K % k == 0 and v == v[:k] * (K // k))
    if primitive == 1:
        return None
    return {'target': v, 'primitive_word': v[:primitive],
            'primitive_period': primitive, 'height': hs, 'N': N,
            'target_cycle': list(map(str, ys[:primitive])),
            'target_q': ys[0].denominator, 'target_max': str(max(ys))}


def common_scale(name, w, m, b, offsets=range(-4, 5)):
    xs = cycle(w, m, b)
    q = xs[0].denominator
    ns = [int(q * x) for x in xs]
    require(max(ns) < 10000, 'exact breakpoint run bounded by explicit input')
    points = {F(k, n) for n in ns for k in range(n, 2 * n + 1)}
    found = {}
    for u in sorted(points):
        for c in offsets:
            N = [floorf(u * n) + c * q for n in ns]
            z = certificate(w, ns, q, m, b, N)
            if z:
                key = z['primitive_word']
                z.update({'u': str(u), 'offset': c})
                found.setdefault(key, z)
    return {'name': name, 'source': w, 'source_cycle': list(map(str, xs)),
            'breakpoints': len(points), 'offsets': list(offsets),
            'accepted': list(found.values())}


def cancellation_intervals(ns, p, residue=0):
    # Exact half-open intervals, with u=2 separately checked below.
    intervals = [(F(1), F(2))]
    stages = []
    for i in sorted(range(len(ns)), key=lambda j: ns[j]):
        n = ns[i]
        new = []
        for a, b in intervals:
            lo = floorf((a * n - residue) / p) - 1
            hi = ceilf((b * n - residue) / p) + 1
            for k in range(lo, hi + 1):
                val = k * p + residue
                left = max(a, F(val, n))
                right = min(b, F(val + 1, n))
                if left < right:
                    new.append((left, right))
        intervals = sorted(set(new))
        stages.append({'phase': i, 'remaining_intervals': len(intervals)})
        if not intervals:
            break
    endpoint = all((2 * n - residue) % p == 0 for n in ns)
    return {'intervals': [[str(a), str(b)] for a, b in intervals],
            'u2_admitted': endpoint, 'stages': stages}


def main():
    out = {'ordinary_common_scale': [], 'retained_full_interval_tests': []}
    for name, w, m, b in [
        ('five13', (1, 1, 5), 5, 1),
        ('five17', (1, 3, 3), 5, 1),
        ('five1', (1, 4), 5, 1),
        ('minus5', (1, 2), 3, -1),
        ('minus17', (1, 1, 1, 2, 1, 1, 4), 3, -1),
        ('offset59', (1, 2, 1, 2, 1, 3), 3, 59),
        ('offset281', (5, 1, 2, 3), 3, 281),
    ]:
        z = common_scale(name, w, m, b)
        if name.startswith('minus'):
            require(cycle(w, 3, 1) == [-x for x in cycle(w, 3, -1)],
                    'negative 3x+1 conjugate')
            z['negative_control_checked'] = True
        out['ordinary_common_scale'].append(z)
    w = (1,) * 12 + (2, 3, 7)
    for stage in range(2):
        xs = cycle(w)
        q = xs[0].denominator
        ns = [int(q * x) for x in xs]
        p = 186793
        require(q % p == 0, 'retained conductor contains p')
        r = cancellation_intervals(ns, p)
        require(not r['intervals'] and not r['u2_admitted'],
                'complete common-scale p-cancellation failure')
        r.update({'stage': stage, 'word': w, 'q': q, 'numerators': ns})
        out['retained_full_interval_tests'].append(r)
        w, _ = band(w, 3, 1)
    print(json.dumps(out, indent=2))


if __name__ == '__main__':
    main()
