"""Exact checks of the common-prefix residue trap; no census as proof."""
from fractions import Fraction as F
from itertools import product
from math import gcd, lcm
from random import Random
from pathlib import Path
import sys
import json
from words import source, rho

def signed_cycle(N, C, As):
    gain = F(1)
    off = F(0)
    for A in As:
        off = (C - N * off) / 2 ** A
        gain = -N * gain / 2 ** A
    u = off / (1 - gain)
    vals = []
    for A in As:
        vals.append(u)
        u = (C - N * u) / 2 ** A
    if not u == vals[0]:
        raise AssertionError('u == vals[0]')
    return vals

def trap(N, C, As):
    q = 2 ** min(As)
    return C < q * q and N * C < q ** 3

def exact_lattice_tests():
    count = integral = 0
    for N in [3, 5, 9, 27, 81]:
        for C in range(1, 100, 2):
            for m in range(1, 7):
                for bs in product(range(2), repeat=3):
                    if min(bs) != 0:
                        continue
                    As = [m + b for b in bs]
                    us = signed_cycle(N, C, As)
                    if any((u.denominator != 1 for u in us)):
                        continue
                    integral += 1
                    q = 2 ** m
                    if not all(((int(u) - int(us[0])) % q == 0 for u in us)):
                        raise AssertionError('all(((int(u) - int(us[0])) % q == 0 for u in us))')
                    if not any((0 < us[(i + 1) % 3] < F(C, q) for i in range(3) if us[i] > 0 and us[(i + 1) % 3] > 0)):
                        raise AssertionError('any((0 < us[(i + 1) % 3] < F(C, q) for i in range(3) if us[i] > 0 and us[(i + 1) % 3] > 0))')
                    if trap(N, C, As):
                        if not (len(set(As)) == 1 and len(set(us)) == 1):
                            raise AssertionError('len(set(As)) == 1 and len(set(us)) == 1')
                        count += 1
    print(json.dumps(dict(integral_signed_cycles=integral, trap_cases=count)))

def actual_words():
    rng = Random(2060)
    count = 0
    for H in [1, 2, 3, 5, 11, 21, 37]:
        for n in [2, 3, 5, 9, 17]:
            for k in [1, 3, 5]:
                prefix = [rng.randrange(1, 4) for _ in range(n - 1)]
                m = sum(prefix) + H + 1
                bs = [0] + [rng.randrange(4) for _ in range(k - 1)]
                alpha = []
                J = set()
                starts = []
                for b in bs:
                    starts.append(len(alpha))
                    alpha.extend(prefix)
                    J.add(len(alpha))
                    alpha.append(H + 1 + b)
                src = source(alpha, J, H)
                if src is None:
                    continue
                xs, XY, _ = src
                c = 2 ** H - 1
                R = rho(prefix + [H + 1])
                N = 3 ** n
                us = signed_cycle(N, c * R, [m + b for b in bs])
                if not us == [XY[i][0] - 2 ** H * XY[i][1] for i in starts]:
                    raise AssertionError('us == [XY[i][0] - 2 ** H * XY[i][1] for i in starts]')
                d = lcm(*(u.denominator for u in us))
                scaled = signed_cycle(N, d * c * R, [m + b for b in bs])
                if not scaled == [d * u for u in us]:
                    raise AssertionError('scaled == [d * u for u in us]')
                if len(set(bs)) > 1:
                    if not not trap(N, d * c * R, [m + b for b in bs]):
                        raise AssertionError('not trap(N, d * c * R, [m + b for b in bs])')
                count += 1
    print(json.dumps(dict(actual_common_prefix_words=count)))

def boundary_tests():
    count = 0
    for H in range(1, 10):
        for n in range(1, 80):
            m = n + H
            if 9 ** n > 2 ** (2 * m + n):
                continue
            for excess in [0, 1, 3, 9]:
                mm = m + excess
                prefix = [1] * (n - 1)
                if prefix:
                    prefix[0] += excess
                else:
                    continue
                R = rho(prefix + [H + 1])
                N = 3 ** n
                q = 2 ** mm
                C = (2 ** H - 1) * R
                if not (C < q * q and N * C < q ** 3):
                    raise AssertionError('C < q * q and N * C < q ** 3')
                count += 1
    if not trap(27, 19, [4, 5, 5, 5, 5]):
        raise AssertionError('trap(27, 19, [4, 5, 5, 5, 5])')
    rows = []
    for H in [1, 2, 3, 5, 11, 21, 37]:
        n = 12 * H
        m = n + H
        N = 3 ** n
        R = N - 2 ** n
        q = 2 ** m
        C = (2 ** H - 1) * R
        rows.append(dict(H=H, n=n, trap=trap(N, C, [m, m + 1, m + 1]), C_lt_q2=C < q * q, NC_lt_q3=N * C < q ** 3))
    print(json.dumps(dict(actual_bound_tests=count, complement=rows)))
if __name__ == '__main__':
    exact_lattice_tests()
    actual_words()
    boundary_tests()
