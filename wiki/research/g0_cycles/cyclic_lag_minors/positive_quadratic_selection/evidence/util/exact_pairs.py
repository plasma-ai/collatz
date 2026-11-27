"""Exact native valuations versus the structural valuation lower bounds.

Input words are retained corpus data. All pairs and native/cleared controls
are checked, using a single integral numerator vector and exact comparisons.
No uniform selection conclusion follows from the finite results.
"""
from collections import Counter
from fractions import Fraction
from math import gcd, log2
from pathlib import Path
import json
from support import OUTPUT as HERE, ROOT, ASSETS

def vp(n, p):
    if n == 0:
        raise ValueError('zero valuation')
    n = abs(n)
    if p == 2:
        return (n & -n).bit_length() - 1
    v = 0
    while n % p == 0:
        n //= p
        v += 1
    return v

def labels(w, mu=3, c=1):
    D = 2 ** sum(w) - mu ** len(w)
    S = 0
    B = 0
    for a in w:
        S = mu * S + 2 ** B
        B += a
    n = c * S
    out = []
    for a in w:
        out.append(n)
        if not (mu * n + c * D) % 2 ** a == 0:
            raise AssertionError('(mu * n + c * D) % 2 ** a == 0')
        n = (mu * n + c * D) // 2 ** a
    if not n == out[0]:
        raise AssertionError('n == out[0]')
    if not gcd(D, 2 * mu) == 1:
        raise AssertionError('gcd(D, 2 * mu) == 1')
    return (D, out)

def norm(n, D, mu=3):
    if n == 0:
        return Fraction(0)
    return Fraction(abs(n) // (2 ** vp(n, 2) * mu ** vp(n, mu)), abs(D))

def sources():
    for row in json.loads((ASSETS / 'sources.json').read_text()):
        yield (row['name'], row['word'], row['mu'], row['c'])

def check(name, w, mu, c):
    K = len(w)
    D, ns = labels(w, mu, c)
    best = None
    for i in range(K):
        for j in range(i + 1, K):
            diff = ns[i] - ns[j]
            if not diff != 0:
                raise AssertionError('diff != 0')
            r = norm(diff, D, mu)
            if best is None or r < best[0]:
                best = (r, i, j, vp(diff, 2), vp(diff, mu), diff)
    r, i, j, u, g, diff = best
    ordinary = all((n % D == 0 for n in ns))
    if ordinary:
        if not r >= 1:
            raise AssertionError('r >= 1')
    result = dict(name=name, K=K, A=sum(w), mu=mu, c=str(c), exponent_counts=dict(Counter(w)), ordinary=ordinary, pair_count=K * (K - 1) // 2, ratio=str(r), log2_ratio=log2(r.numerator) - log2(r.denominator), i=i, j=j, u=u, g=g, numerator=str(diff), D=str(D))
    if mu == 3:
        losses = 0
        structural_best = None
        for d in range(1, K):
            mismatch = [w[t] != w[(t + d) % K] for t in range(K)]
            g0 = [0] * K
            for _ in range(2):
                for t in range(K):
                    p = (t - 1) % K
                    k = abs(w[p] - w[(p + d) % K])
                    g0[t] = min(1 + g0[p], vp(2 ** k - 1, 3)) if k else 1 + g0[p]
            for t in range(K):
                delta = ns[t] - ns[(t + d) % K]
                exact3 = vp(delta, 3)
                if not g0[t] <= exact3:
                    raise AssertionError('g0[t] <= exact3')
                losses += g0[t] < exact3
                sr = Fraction(abs(delta), abs(D) * 2 ** vp(delta, 2) * 3 ** g0[t])
                if structural_best is None or sr < structural_best:
                    structural_best = sr
        result['structural_undercounts'] = losses
        result['structural_best'] = str(structural_best)
        result['structural_exact_at_min'] = structural_best == r
    return result

def main():
    output = []
    for name, w, mu, c in sources():
        r = check(name, w, mu, c)
        output.append(r)
        print(name, 'exponents', r['exponent_counts'], 'log2 exact', r['log2_ratio'], 'i,j', r['i'], r['j'], 'structural undercounts', r.get('structural_undercounts'), flush=True)
    controls = [('3x-1 through 5', [1, 2], 3, -1), ('3x-1 through 17', [1, 1, 1, 2, 1, 1, 4], 3, -1), ('3x+1 through -17', [1, 1, 1, 2, 1, 1, 4], 3, 1), ('5x+1 through 13', [1, 1, 5], 5, 1), ('5x+1 through 17', [1, 3, 3], 5, 1)]
    for name, w, mu, c in list(sources()):
        D, ns = labels(w, mu, c)
        q = abs(D) // gcd(D, ns[0])
        controls.append((name + ' clearing', w, mu, q))
    for name, w, mu, c in controls:
        r = check(name, w, mu, c)
        if not r['ordinary']:
            raise AssertionError("r['ordinary']")
        output.append(r)
        print(name, 'ordinary floor', r['log2_ratio'], flush=True)
    (HERE / 'exact_pairs.json').write_text(json.dumps(output, indent=2) + '\n')
if __name__ == '__main__':
    main()
