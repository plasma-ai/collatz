"""Exact tests for a balanced-block size barrier and its rotation repair.

No enormous word or power is materialized. A word is specified by floor
differences; logarithm bounds use finite rational series with rigorous tails.
"""
from fractions import Fraction as F
from math import gcd
import json

def log_bounds(x, terms=100):
    """Bounds for log((1+x)/(1-x)), 0<x<1, using rational arithmetic."""
    low = 2 * sum((x ** (2 * j + 1) / F(2 * j + 1) for j in range(terms)), F(0))
    high = low + 2 * x ** (2 * terms + 1) / (F(2 * terms + 1) * (1 - x * x))
    return (low, high)

def rho_base(word, N):
    out = 0
    total = 0
    for letter in word:
        out = N * out + 2 ** total
        total += letter
    return out

def floor_word(k, a, phase=0):
    return [((i + 1) * a + phase) // k - (i * a + phase) // k for i in range(k)]

def rotation_test():
    count = 0
    for k in range(3, 52, 2):
        for h in range(1, k):
            if gcd(h, k) > 1:
                continue
            for m in [2, 4]:
                a = k * m + h
                word = floor_word(k, a)
                D = 2 ** a - 3 ** k
                if not D > 0:
                    raise ValueError('Required exact check failed: D > 0')
                if not gcd(D, rho_base(word, 3)) == 1:
                    raise ValueError('Required exact check failed: gcd(D, rho_base(word, 3)) == 1')
                j = 0
                w1 = floor_word(k, a, 1)
                w2 = floor_word(k, a, 2)
                r1 = rho_base(w1, 3)
                r2 = rho_base(w2, 3)
                delta = r2 - r1
                if not delta != 0:
                    raise ValueError('Required exact check failed: delta != 0')
                while delta % 2 == 0:
                    delta //= 2
                while delta % 3 == 0:
                    delta //= 3
                if not abs(delta) == 1:
                    raise ValueError('Required exact check failed: abs(delta) == 1')
                if not any((w1 == word[s:] + word[:s] for s in range(k))):
                    raise ValueError('Required exact check failed: any((w1 == word[s:] + word[:s] for s in range(k)))')
                if not any((w2 == word[s:] + word[:s] for s in range(k))):
                    raise ValueError('Required exact check failed: any((w2 == word[s:] + word[:s] for s in range(k)))')
                count += 1
    for N in [5, 9, 27, 3 ** 36]:
        for k in [3, 5, 7, 9, 11]:
            for h in range(1, k):
                if gcd(h, k) > 1:
                    continue
                m = N.bit_length()
                a = m * k + h
                D = 2 ** a - N ** k
                if not gcd(D, rho_base(floor_word(k, a), N)) == 1:
                    raise ValueError('Required exact check failed: gcd(D, rho_base(floor_word(k, a), N)) == 1')
                count += 1
    print(json.dumps({'exact_rotation_cases': count}), flush=True)

def uniform_tail():
    if not 3 ** 1540 * 69 ** 10 > 36000 ** 10 * 154 ** 133 * 6 ** 220:
        raise ValueError('Required exact check failed: 3 ** 1540 * 69 ** 10 > 36000 ** 10 * 154 ** 133 * 6 ** 220')
    l2, u2 = log_bounds(F(1, 3))
    l3, u3 = log_bounds(F(1, 2))
    if not (l3 > 1 and u2 + u3 < 2):
        raise ValueError('Required exact check failed: l3 > 1 and u2 + u3 < 2')
    if not F(7) - 2 - F(133, 10 * 22) > 0:
        raise ValueError('Required exact check failed: F(7) - 2 - F(133, 10 * 22) > 0')
    if not F(22) - F(133, 10 * 7) > 0:
        raise ValueError('Required exact check failed: F(22) - F(133, 10 * 7) > 0')
    print(json.dumps({'balanced_uniform_tail_n': 22, 'k': 7, 'exact': True}), flush=True)

def candidate():
    ln2lo, ln2hi = log_bounds(F(1, 3))
    ln3lo, ln3hi = log_bounds(F(1, 2))
    if not F(1, 2) < ln2lo < ln2hi < F(7, 10):
        raise ValueError('Required exact check failed: F(1, 2) < ln2lo < ln2hi < F(7, 10)')
    rlo = ln3lo / ln2hi
    rhi = ln3hi / ln2lo
    H = 21
    n = 36
    B = 2 ** H
    R = 3 ** n - 2 ** n
    low = n * rlo
    high = n * rhi
    Pm2, Pm1 = (0, 1)
    Qm2, Qm1 = (1, 0)
    for step in range(60):
        digit = low.numerator // low.denominator
        if not digit == high.numerator // high.denominator:
            raise ValueError('Required exact check failed: digit == high.numerator // high.denominator')
        a = digit * Pm1 + Pm2
        k = digit * Qm1 + Qm2
        Pm2, Pm1 = (Pm1, a)
        Qm2, Qm1 = (Qm1, k)
        if k >= 7 and k % 2:
            t = n * k
            dlo = F(a) - t * rhi
            dhi = F(a) - t * rlo
            if 0 < dlo < dhi < 1:
                Amax = (a + k - 1) // k
                Amin = a // k
                if not (Amin >= n + H and t + k * H <= a < 2 * t):
                    raise ValueError('Required exact check failed: Amin >= n + H and t + k * H <= a < 2 * t')
                g = gcd(pow(2, a, B + 1) - pow(3, t, B + 1), B + 1)
                p = gcd(pow(2, a, B - 1) + pow(3, t, B - 1), B - 1)
                u = F(7, 5) * dhi
                if u < 1:
                    lower = F(g * p * R * k, 2 ** (2 * Amax + 1)) * (1 - u) / u
                    if lower > 1:
                        if not gcd(a, k) == 1:
                            raise ValueError('Required exact check failed: gcd(a, k) == 1')
                        if not lower > 32:
                            raise ValueError('Required exact check failed: lower > 32')
                        Ylower = F(3 ** n + 2 ** (Amin - H), g * p) * lower
                        if not Ylower > 10 ** 17:
                            raise ValueError('Required exact check failed: Ylower > 10 ** 17')
                        if not (t > 1000 and dlo > F(1, 2 ** 100)):
                            raise ValueError('Required exact check failed: t > 1000 and dlo > F(1, 2 ** 100)')
                        if not 2 ** 899 > (B + 1) * R:
                            raise ValueError('Required exact check failed: 2 ** 899 > (B + 1) * R')
                        print(json.dumps({'H': H, 'n': n, 'k': k, 't': t, 'a': a, 'Amin': Amin, 'Amax': Amax, 'g': g, 'p': p, 'delta_interval_float': [float(dlo), float(dhi)], 'zeta_strict_lower_float': float(lower), 'Y_strict_lower_float': float(Ylower), 'exact_tests': True}), flush=True)
                        return (H, n, k, t, a, g, p, lower)
        low, high = (1 / (high - digit), 1 / (low - digit))
    raise AssertionError('No certified size barrier found')
if __name__ == '__main__':
    rotation_test()
    uniform_tail()
    candidate()
