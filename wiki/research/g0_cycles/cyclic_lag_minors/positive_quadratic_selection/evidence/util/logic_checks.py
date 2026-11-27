"""Exact small witnesses for scope corrections to the proposed barriers."""
from fractions import Fraction
from itertools import combinations, product
from math import gcd
import json
from random import Random
from exact_pairs import HERE, labels, norm, vp
from board_tests import words
from mixed_pairs import native_candidates

def theta(w, c):
    A, K = (sum(w), len(w))
    D, ns = labels(w, 3, c)
    if not all((n % D == 0 for n in ns)):
        raise AssertionError('all((n % D == 0 for n in ns))')
    B = 0
    out = [0] * K
    for j, a in enumerate(w):
        e = K * B - A * j
        if not e >= 0:
            raise AssertionError('e >= 0')
        nu, i = divmod(e, K)
        out[i] = ns[j] // D * 2 ** nu
        B += a
    return out

def descent(c, A, K):
    cycles = []
    for w in words(A, K):
        D, ns = labels(w, 3, c)
        if ns[0] % D == 0:
            th = theta(w, c)
            cycles.append(dict(word=w, theta=th, mass=sum(th)))
    edges = []
    for i, a in enumerate(cycles):
        for j, b in enumerate(cycles):
            if i == j:
                continue
            q = [x - y for x, y in zip(a['theta'], b['theta'])]
            if not all(q):
                raise AssertionError('all(q)')
            if min(q) > 0:
                edges.append([i, j])
    low = min((x['mass'] for x in cycles))
    stuck = [i for i, x in enumerate(cycles) if x['mass'] > low and all((e[0] != i for e in edges))]
    if not stuck:
        raise AssertionError('stuck')
    return dict(c=c, A=A, K=K, cycles=cycles, edges=edges, nonminimal_stuck=stuck)

def undercount():
    for K in range(2, 6):
        for w in product(range(1, 6), repeat=K):
            if 2 ** sum(w) <= 3 ** K:
                continue
            D, ns = labels(w)
            if len(set(ns)) < K:
                continue
            for d in range(1, K):
                g = [0] * K
                for _ in range(2):
                    for t in range(K):
                        p = (t - 1) % K
                        k = abs(w[p] - w[(p + d) % K])
                        g[t] = min(1 + g[p], vp(2 ** k - 1, 3)) if k else 1 + g[p]
                for t in range(K):
                    n = ns[t] - ns[(t + d) % K]
                    v = vp(n, 3)
                    if v > g[t]:
                        return dict(word=w, d=d, t=t, difference=str(Fraction(n, D)), lower=g[t], actual=v)
    raise AssertionError('expected cancellation example')

def local():
    w = [1, 2, 2, 2, 2, 2]
    D, ns = labels(w)
    if not (D == 1319 and ns[0] == 1805):
        raise AssertionError('D == 1319 and ns[0] == 1805')
    lo, hi = (Fraction(729, D), Fraction(4096, D))
    div1, div2 = (2, 3)
    F = lambda x: (1 - x) / 3
    G = lambda x: (1 - x) / 2
    h1 = max(abs(F(lo)), abs(F(hi))) / div1
    h2 = max(abs(G(lo)), abs(G(hi))) / div2
    if not h1 == h2 == Fraction(2777, 7914) < 1:
        raise AssertionError('h1 == h2 == Fraction(2777, 7914) < 1')
    if not (F(1) == G(1) == 0 and lo < 1 < hi and (lo > -5) and (hi < 7)):
        raise AssertionError('F(1) == G(1) == 0 and lo < 1 < hi and (lo > -5) and (hi < 7)')
    if not (F(Fraction(ns[0], D)) and G(Fraction(ns[0], D))):
        raise AssertionError('F(Fraction(ns[0], D)) and G(Fraction(ns[0], D))')
    return dict(word=w, D=D, S=ns[0], interval=list(map(str, [lo, hi])), ordinary_class='1+6Z', shared_local_zero=1, normalized_paid_bounds=[str(h1), str(h2)], actual_values=[str(F(Fraction(ns[0], D))), str(G(Fraction(ns[0], D)))])

def bound_checks():
    rng = Random(12278)
    count = hits = 0
    for mu in (3, 5):
        for _ in range(250):
            a = 2 * rng.choice([i for i in range(-100, 101) if i])
            b = 2 * rng.choice([i for i in range(-100, 101) if i])
            D = rng.choice([n for n in range(5, 100, 2) if gcd(n, mu) == 1])
            allowed, T = native_candidates(a, b, D, mu)
            allowed = set(allowed)
            for h in range(10):
                for l in range(7):
                    for sign in (1, -1):
                        k = sign * 2 ** h * mu ** l
                        f, g = (a + k * b, mu * a + k * b)
                        count += 1
                        if max(norm(f, D, mu), norm(g, D, mu)) < 1:
                            hits += 1
                            if not abs(k) in allowed:
                                raise AssertionError('abs(k) in allowed')
    return dict(synthetic_comparisons=count, jointly_strict=hits, missed=0, multipliers=[3, 5], scope='finite implementation check; proof is on the owning mathematical page')
if __name__ == '__main__':
    result = dict(descent=[descent(95, 11, 5), descent(215, 19, 9)], valuation_undercount=undercount(), local_nonvanishing=local(), coefficient_bound=bound_checks())
    (HERE / 'logic_checks.json').write_text(json.dumps(result, indent=2) + '\n')
    for r in result['descent']:
        print('DESCENT', r['c'], r['A'], r['K'], 'cycles', len(r['cycles']), 'edges', r['edges'], 'nonminimal stuck', r['nonminimal_stuck'], flush=True)
    print('UNDERCOUNT', result['valuation_undercount'])
    print('LOCAL', result['local_nonvanishing'])
    print('BOUND', result['coefficient_bound'])
