"""Equal-denominator numerator compensation and its unequal-block boundary."""
from fractions import Fraction as F
from math import gcd
from random import Random
from itertools import product
from pathlib import Path
import sys
import json
from words import rho

def cycle(N, qs, Cs):
    gain = F(1)
    off = F(0)
    for q, C in zip(qs, Cs):
        off = (N * off + C) / q
        gain *= F(N, q)
    if not gain != 1:
        raise AssertionError('gain != 1')
    x = off / (1 - gain)
    vals = []
    for q, C in zip(qs, Cs):
        vals.append(x)
        x = (N * x + C) / q
    if not x == vals[0]:
        raise AssertionError('x == vals[0]')
    return vals

def equal_q_case(H, n, m, Rs):
    q = 2 ** m
    N = 3 ** n
    h = 2 ** H + 1
    k = len(Rs)
    if not q > N:
        raise AssertionError('q > N')
    base = min(Rs)
    delta = 0
    for R in Rs:
        delta = gcd(delta, R - base)
    if delta == 0:
        return None
    digits = [(R - base) // delta for R in Rs]
    L = max(digits)
    D = q ** k - N ** k
    Lk = D // (q - N)
    g = gcd(delta, Lk)
    Ss = cycle(N, [q] * k, [h * R for R in Rs])
    zs = cycle(N, [q] * k, [h * (q - N) * v for v in digits])
    if not zs == [((q - N) * S - h * base) / delta for S in Ss]:
        raise AssertionError('zs == [((q - N) * S - h * base) / delta for S in Ss]')
    if not all((0 < z < h * L for z in zs)):
        raise AssertionError('all((0 < z < h * L for z in zs))')
    if all((S.denominator == 1 for S in Ss)):
        if not all(((g * z).denominator == 1 for z in zs)):
            raise AssertionError('all(((g * z).denominator == 1 for z in zs))')
        if not q <= g * h * L:
            raise AssertionError('q <= g * h * L')
    return dict(H=H, n=n, m=m, k=k, digit_diameter=L, delta_bits=delta.bit_length(), g=g, uniform_criterion=q > g * h * L, integral_sum=all((S.denominator == 1 for S in Ss)))

def main():
    rng = Random(2063)
    count = 0
    for H in [1, 2, 3, 5, 11, 21, 37]:
        n = 4 * H
        m = (3 ** n).bit_length() + 1
        j = max(1, n // 3)
        prefixes = []
        for a in [j, j + 1]:
            p = [1] * (n - 1)
            p[a] = 2
            prefixes.append(p)
        Rs0 = [rho(p + [m - sum(p)]) for p in prefixes]
        delta = abs(Rs0[0] - Rs0[1])
        if not delta == 2 ** (j + 1) * 3 ** (n - j - 2):
            raise AssertionError('delta == 2 ** (j + 1) * 3 ** (n - j - 2)')
        for k in [3, 5, 19, 41, 101]:
            bits = [0, 1] + [rng.randrange(2) for _ in range(k - 2)]
            row = equal_q_case(H, n, m, [Rs0[b] for b in bits])
            if not (row['g'] == 1 and row['digit_diameter'] == 1):
                raise AssertionError("row['g'] == 1 and row['digit_diameter'] == 1")
            if not (row['uniform_criterion'] and (not row['integral_sum'])):
                raise AssertionError("row['uniform_criterion'] and (not row['integral_sum'])")
            count += 1
    print(json.dumps(dict(adjacent_swap_arbitrary_order_tests=count)))
    rows = []
    for H in [3, 5, 11, 21, 37]:
        n = 4 * H
        m = (3 ** n).bit_length() + 1
        start = n // 3
        Rs = []
        for j in range(start, start + 4):
            p = [1] * (n - 1)
            p[j] = 2
            Rs.append(rho(p + [m - sum(p)]))
        row = equal_q_case(H, n, m, Rs + [Rs[1], Rs[2], Rs[0]])
        if not (row['g'] == 1 and row['uniform_criterion']):
            raise AssertionError("row['g'] == 1 and row['uniform_criterion']")
        rows.append(row)
    print(json.dumps(dict(moving_defect_four_positions=rows)))
    H = 5
    n = 20
    m = (3 ** n).bit_length() + 1
    N = 3 ** n
    q = 2 ** m
    j = n // 3
    ps = []
    for a in [j, j + 1]:
        p = [1] * (n - 1)
        p[a] = 2
        ps.append(p)
    R0, R1 = [rho(p + [m - sum(p)]) for p in ps]
    delta = abs(R1 - R0)
    det = (q - N) * R1 - (2 * q - N) * R0
    if not det % delta != 0:
        raise AssertionError('det % delta != 0')
    print(json.dumps(dict(unequal_denominator_boundary=dict(H=H, n=n, m=m, R0=R0, R1=R1, delta=delta, determinant=det, remainder=det % delta))))
if __name__ == '__main__':
    main()
