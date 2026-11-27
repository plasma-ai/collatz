"""Rational certificates for the continued-fraction and one-block bounds."""
from .support import require
from fractions import Fraction as F
from math import gcd
import json

def log_bracket(z, N):
    total = sum((2 * z ** (2 * j + 1) / F(2 * j + 1) for j in range(N)), F(0))
    tail = 2 * z ** (2 * N + 1) / (F(2 * N + 1) * (1 - z * z))
    return (total, total + tail)

def main():
    N, cutoff = (400, 10 ** 99)
    l2, h2 = log_bracket(F(1, 3), N)
    l3, h3 = log_bracket(F(1, 2), N)
    require(l2 > F(9, 13), 'certify_bounds: l2 > F(9, 13)')
    lo, hi = (l3 / h2, h3 / l2)
    require(hi - lo < F(1, 10 ** 240), 'certify_bounds: hi - lo < F(1, 10 ** 240)')
    P0, P1, Q0, Q1 = (0, 1, 1, 0)
    cf = []
    max_next = 0
    while True:
        a = lo.numerator // lo.denominator
        require(a == hi.numerator // hi.denominator, 'certify_bounds: a == hi.numerator // hi.denominator')
        P, Q = (a * P1 + P0, a * Q1 + Q0)
        if cf and Q1 < cutoff:
            max_next = max(max_next, a)
        cf.append(dict(a=a, p=P, q=Q))
        if Q >= cutoff:
            break
        lo, hi = (1 / (hi - a), 1 / (lo - a))
        P0, P1, Q0, Q1 = (P1, P, Q1, Q)
    require(max_next <= 55, 'certify_bounds: max_next <= 55')
    checks = []
    for K in range(1, 97):
        a = 1
        while 2 ** (K + a) <= 3 ** K:
            a += 1
        D = 2 ** (K + a) - 3 ** K
        require(D >= 2 ** a - 1, 'certify_bounds: D >= 2 ** a - 1')
        if D == 2 ** a - 1:
            require((K, a) == (1, 1), 'certify_bounds: (K, a) == (1, 1)')
        checks.append(dict(K=K, a=a, D=D))
    require((9 * (2 ** 97 - 1)) ** 10 > (360 * 13) ** 10 * 97 ** 133, 'certify_bounds: (9 * (2 ** 97 - 1)) ** 10 > (360 * 13) ** 10 * 97 ** 133')
    require(98 ** 133 < 2 ** 10 * 97 ** 133, 'certify_bounds: 98 ** 133 < 2 ** 10 * 97 ** 133')
    print(json.dumps(dict(log_terms=N, cf=cf, max_next_partial_quotient=max_next, cutoff=cutoff, one_block=checks, one_block_tail_from=97), indent=2))
