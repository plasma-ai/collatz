"""Exact first tests of quotient recovery and bounded phase-affine repairs.

Inputs are sixteen explicit nonperiodic words, each checked for the stated
repetition-factor cancellation; no completeness of their discovery is assumed. All cyclic rows, cancellation and recovery claims are recomputed.
"""
import itertools
import json
from fractions import Fraction
from math import gcd
from pathlib import Path


def require(p, why):
    if not p:
        raise ArithmeticError(why)


def carry(w, m=3):
    c, p = 0, 1
    for e in w:
        c = m * c + p
        p <<= e
    return c


def rots(w):
    return [w[i:] + w[:i] for i in range(len(w))]


def comps(a, k):
    for cs in itertools.combinations(range(1, a), k - 1):
        bs = (0,) + cs + (a,)
        yield tuple(bs[i + 1] - bs[i] for i in range(k))


def cycle(w, m=3, b=1):
    d = (1 << sum(w)) - m ** len(w)
    xs = [Fraction(b * carry(v, m), d) for v in rots(w)]
    for i, e in enumerate(w):
        require((1 << e) * xs[(i + 1) % len(w)] == m * xs[i] + b,
                'literal row or seam')
    return xs


def main():
    here = Path(__file__).resolve().parent
    data = json.loads((here.parent / 'assets' / 'quotient_sources.json').read_text())
    out = {'quotient_recovery': [], 'arithmetic_corrections': {}}
    for row in data['slices']:
        K, A = row['slice']
        k, a = K // 2, A // 2
        d = (1 << a) - 3 ** k
        E = (1 << a) + 3 ** k
        us = list(comps(a, k))
        residues = {}
        for u in us:
            residues.setdefault(carry(u) % d, []).append(u)
        for item in row['classes']:
            w = tuple(map(int, item['canon']))
            require(len(w) == K and sum(w) == A and min(w) >= 1,
                    'declared positive source counts')
            require(len(set(rots(w))) == K, 'primitive quotient input')
            cs = [carry(v) for v in rots(w)]
            require(all(c % E == 0 for c in cs), 'E cancellation')
            xs = cycle(w)
            lam = [c // E for c in cs]
            require(xs == [Fraction(t, d) for t in lam], 'quotient states')
            matches = []
            for i, c in enumerate(lam):
                for u in residues.get(c % d, []):
                    y = cycle(u)
                    shift = y[0] - xs[i]
                    require(shift.denominator == 1, 'integer translate')
                    matches.append({'source_phase': i, 'target': u,
                                    'shift': int(shift),
                                    'target_max': str(max(y))})
            # Full-support signed linear/affine transfer is distinct from
            # recovery by a single integer translate; record size comparisons.
            out['quotient_recovery'].append({
                'word': w, 'sub': [k, a], 'd': d, 'E': E,
                'lambda': lam, 'lambda_mod_d': [t % d for t in lam],
                'sub_residue_count': len(residues), 'sub_words': len(us),
                'matching_phases': sorted({r['source_phase'] for r in matches}),
                'matches': matches, 'source_max': str(max(xs)),
            })

    # gcd(D_small, E_d) is gcd(D_small, d), not always one.
    overlap = []
    for k in range(1, 13):
        for a in range(k, 2 * k + 1):
            small = (1 << a) - 3 ** k
            if small <= 0:
                continue
            for rep in range(2, 14):
                E = ((1 << (a * rep)) - 3 ** (k * rep)) // small
                require(gcd(small, E) == gcd(small, rep), 'factor gcd formula')
                if gcd(small, E) > 1:
                    overlap.append([k, a, rep, small, E, gcd(small, E)])
    out['arithmetic_corrections']['overlap_examples'] = overlap[:10]
    out['arithmetic_corrections']['overlap_count'] = len(overlap)
    # Distinct anchored words count primitive length, not presented length.
    out['arithmetic_corrections']['rotations_122122'] = sorted(set(rots((1, 2, 2) * 2)))
    print(json.dumps(out, indent=2))


if __name__ == '__main__':
    main()
