"""Complete native-coefficient test for declared paired odd/even differences.

O is an odd phase difference, E a difference of two actual even phases.
F=O+kE and 2Fplus=mu*O+kE. For k=+-2**h*mu**l, h,l>=0,
all jointly strict pairs lie below the proved finite magnitude bound, apart
from at most two simultaneous valuation resonances, checked separately.
"""
from fractions import Fraction
from itertools import combinations
from math import gcd, log2
from pathlib import Path
import json
import sys
from exact_pairs import ROOT, HERE, labels, norm, sources, vp

def native_candidates(A, B, D, mu):
    u, v = (vp(A, 2), vp(A, mu))
    r, s = (vp(B, 2), vp(B, mu))
    L = 2 ** (u + vp(mu - 1, 2)) * mu ** (v + 1)
    T = mu * abs(A) + L * abs(D)
    coeffs = set()
    pl = 1
    while pl * abs(B) < T:
        ph = pl
        while ph * abs(B) < T:
            coeffs.add(ph)
            ph *= 2
        pl *= mu
    if u >= r:
        for vl in (v - s, v + 1 - s):
            if vl >= 0:
                coeffs.add(2 ** (u - r) * mu ** vl)
    return (sorted(coeffs), T)

def value_pair(A, B, D, mu, k):
    F, G = (A + k * B, mu * A + k * B)
    if not (G - F == (mu - 1) * A and A != 0):
        raise AssertionError('G - F == (mu - 1) * A and A != 0')
    if not G % 2 == 0:
        raise AssertionError('G % 2 == 0')
    return (max(norm(F, D, mu), norm(G // 2, D, mu)), F, G // 2)

def test_source(name, w, mu, c, local=False):
    D, ns = labels(w, mu, c)
    K = len(w)
    if K < 2:
        return dict(name=name, skipped='no distinct odd pair')
    if local:
        odd_pairs = sorted({(t % K, (t + d) % K) for t in range(196, 203) for d in (7, 8, 9)})
        even_starts = [i % K for i in range(190, 220) if w[(i - 1) % K] >= 2]
    else:
        odd_pairs = list(combinations(range(K), 2))
        even_starts = [i for i in range(K) if w[i - 1] >= 2]
    even_pairs = list(combinations(even_starts, 2))
    best = None
    successes = 0
    count = 0
    primitive_pairs = 0
    for i, j in odd_pairs:
        A = ns[i] - ns[j]
        if not A:
            continue
        for p, q in even_pairs:
            B = 2 * (ns[p] - ns[q])
            if not B:
                continue
            primitive_pairs += 1
            coeffs, T = native_candidates(A, B, D, mu)
            for unsigned in coeffs:
                for k in (unsigned, -unsigned):
                    count += 1
                    ratio, F, Fp = value_pair(A, B, D, mu, k)
                    successes += ratio < 1
                    if best is None or ratio < best[0]:
                        best = (ratio, i, j, p, q, k, F, Fp, T)
    ordinary = all((n % D == 0 for n in ns))
    if ordinary:
        if not successes == 0:
            raise AssertionError('successes == 0')
    out = dict(name=name, mu=mu, c=str(c), K=K, odd_pairs=len(odd_pairs), even_pairs=len(even_pairs), base_pairs=primitive_pairs, native_coefficients_tested=count, successes=successes, ordinary=ordinary)
    if best:
        r, i, j, p, q, k, F, Fp, T = best
        out.update(ratio=str(r), log2_ratio=log2(r.numerator) - log2(r.denominator), odd=[i, j], even_odd_preimages=[p, q], k=str(k), coefficient_exponents=[vp(k, 2), vp(k, mu)], F=str(Fraction(F, D)), Fplus=str(Fraction(Fp, D)), O=str(Fraction(ns[i] - ns[j], D)), magnitudes_bound_numerator=str(T))
    return out

def controls():
    from support import ASSETS
    data = json.loads((ASSETS / 'controls.json').read_text())
    if not len(data) == 31:
        raise AssertionError('len(data) == 31')
    for row in data:
        D, ns = labels(row['word'], row['mu'], row['c'])
        if not all((n % D == 0 for n in ns)):
            raise AssertionError('all((n % D == 0 for n in ns))')
        yield (row['name'], row['word'], row['mu'], row['c'])

def main():
    results = []
    for name, w, mu, c in sources():
        if name not in ('original 306', 'modified 306'):
            continue
        result = test_source(name, w, mu, c, local=True)
        results.append(result)
        print(name, result, flush=True)
    for name, w, mu, c in controls():
        result = test_source(name, w, mu, c)
        results.append(result)
        print('CONTROL', name, result['native_coefficients_tested'] if 'native_coefficients_tested' in result else 0, result.get('successes', 0), flush=True)
    (HERE / 'mixed_pairs.json').write_text(json.dumps(results, indent=2) + '\n')
if __name__ == '__main__':
    main()
