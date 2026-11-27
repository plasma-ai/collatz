"""Exact full-determinant order tests and two explicit counterexamples."""
from math import gcd, lcm
from sympy import n_order
from .common import need


def run():
    rows = []
    for t in range(2, 41):
        for a in range(t+1, 2*t):
            delta = (1 << a) - 3**t
            if delta <= 1:
                continue
            lam = lcm(int(n_order(2, delta)), int(n_order(3, delta)))
            need(pow(2, lam, delta) == pow(3, lam, delta) == 1,
                 'complete determinant orders')
            rows.append((t, a, delta, lam))
    count = shared = false_positive = 0
    for t, a, delta, lam in rows:
        for K in range(t+1, 81):
            for A in range(K+1, 2*K):
                D = (1 << A) - 3**K
                if D <= 0 or gcd(K, A) > 1:
                    continue
                N = abs(t*A-a*K)
                need(N > 0, 'proper primitive source is not proportional')
                g = gcd(D, delta)
                need(pow(2, N, g) == pow(3, N, g) == 1 % g,
                     'cross-product full-power necessity')
                yes, necessary = D % delta == 0, N % lam == 0
                need(not yes or necessary, 'full sharing implies order condition')
                if gcd(t, a) == 1:
                    need(yes == necessary, 'primitive target converse')
                false_positive += necessary and not yes
                count += 1
                shared += yes
    need(((1 << 13)-3**7) % 5 == 0 and gcd(7, 13) == 1,
         'coprime source can share a proper target determinant')
    D = (1 << 121)-3**61
    need(abs(6*121-10*61) == 116 and D % 295 == 64,
         'nonprimitive target order condition is not sufficient')
    return dict(target_cells=len(rows), cell_pairs=count, full_shared=shared,
                nonprimitive_target_order_false_positives=false_positive)
