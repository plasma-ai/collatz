"""Exact L8995 (C=1) check on m=2^n-1 for small n over the whole live prefix,
and exact verification of scanned candidates (n, s): parities of x_(n+s) come
from 3^n mod 2^(s+2), so a candidate is decided by integers only."""
import sys, json
from fractions import Fraction

def live_prefix_ok(o, u):
    return 3 ** o >= 2 ** u

def price_fails(n, s, os_):
    return 3 ** (40 * os_) * 1 > 2 ** (40 * s) * (2 * (n + s + 1)) ** 41

def full_small(n, cap=100000):
    m = (1 << n) - 1
    x, o, worst = (m, 0, None)
    for u in range(cap + 1):
        if u > 0 and (not live_prefix_ok(o, u)):
            return {'n': n, 'dip': u, 'worst': worst}
        if u % 4 == 0 and u >= n:
            s, os_ = (u - n, o - n)
            num, den = (3 ** (40 * os_), 2 ** (40 * s) * (2 * (u + 1)) ** 41)
            r = Fraction(num, den)
            if worst is None or r > worst[0]:
                worst = (r, u)
        elif u % 4 == 0 and u < n:
            pass
        if x & 1:
            x = 3 * x + 1 >> 1
            o += 1
        else:
            x >>= 1
    return {'n': n, 'dip': None, 'worst': worst}

def verify_candidate(n, s_target):
    K = s_target + 8
    x = pow(3, n, 1 << K) - 1
    o = 0
    for s in range(s_target):
        if x & 1:
            x = 3 * x + 1 >> 1
            o += 1
        else:
            x >>= 1
        if not live_prefix_ok(n + o, n + s + 1):
            return {'n': n, 's': s_target, 'live': False}
    return {'n': n, 's': s_target, 'os': o, 'aligned': (n + s_target) % 4 == 0, 'fails': price_fails(n, s_target, o)}
