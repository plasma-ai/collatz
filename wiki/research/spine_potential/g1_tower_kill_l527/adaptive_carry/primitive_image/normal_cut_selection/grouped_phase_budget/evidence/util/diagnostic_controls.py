"""Rational-source, cycle, window, and parity-restriction first tests."""
from local_checks import require
from pathlib import Path
from fractions import Fraction as F
from math import gcd, lcm
import sys
import json
HERE = Path(__file__).resolve().parent.parent / 'output'
import source_control as C
S = C.S

def periodic_normals():
    cases = [([1, 0, 0], F(1, 5), '3x+5'), ([1, 1, 0, 0], F(5, 7), '3x+7'), ([1] * 5 + [0] * 4, F(211, 269), '269'), ([1, 1, 0], F(-5), '3x-1')]
    out = []
    for period, root, name in cases:
        z = root
        for b in period:
            require(z.numerator & 1 == b, 'z.numerator & 1 == b')
            z = (3 * z + 1) / 2 if b else z / 2
        require(z == root, 'z == root')
        normal = []
        degrees = []
        w = period * 1000
        for N in range(2, 81, 2):
            f = S.cs.word_coefficients(w, N + 1)
            basis = S.cs.module(f, N)
            dd = [S.cs.degree(v) for v in basis]
            if dd[0] == dd[1]:
                normal.append(N)
            degrees.append(dd)
        row = dict(name=name, root=str(root), normal_cuts=normal, degrees_at_80=degrees[-1])
        out.append(row)
        print('cycle', row, flush=True)
    return out

def stable_root():
    ds = [4]
    for i in range(100):
        ds.append(ds[-1] + 1 + (i.bit_count() & 1))
    rows = []
    for N in (40, 80, 120, 160, 200):
        nd = C.norm_data(ds, N)
        if not nd:
            continue
        Q = 1 << nd['H']
        for M in (1, 27, 1001):
            TT = [(a - M * b, Q * b) for a, b in nd['T']]
            (raw, z), _ = S.integral.minimum(TT)
            a, b = (z[0], Q * z[1] - M * z[0])
            root = F(-b, a)
            rows.append(dict(N=N, source=M, selected=str(root), same=root == M))
    print('rational source controls', rows, flush=True)
    return rows

def window_test():
    for d in range(4, 80):
        for e in range(4, 80):
            lo = 2 * F(2, 3) ** e - 2
            hi = 4 * F(2, 3) ** e - 1
            require(-2 < lo < -1 < hi < 0, '-2 < lo < -1 < hi < 0')
    T = ((1024, 0), (0, 1))
    (raw, z), _ = S.integral.minimum(T)
    (odd, zo), _ = S.integral.minimum(T, odd_first=True)
    (second, zz), _ = S.integral.minimum(T, excluded=z)
    (opair, zp), _ = S.integral.minimum(T, excluded=zo, odd_first=True)
    require((raw, odd, second, opair) == (1, 1024, 1024, 1025), '(raw, odd, second, opair) == (1, 1024, 1024, 1025)')
    for mult, sign, d, g, bank in ((3, 1, 1, 1, 1), (3, -1, 2, 1, 1), (5, 1, 2, 3, 1)):
        y = (1 << d) * bank
        require((y - sign) % (mult - 2) == 0, '(y - sign) % (mult - 2) == 0')
        seed = (y - sign) // (mult - 2)
        state = seed
        for bit in [1] * d + [0] * g:
            require(state & 1 == bit, 'state & 1 == bit')
            state = (mult * state + sign) // 2 if bit else state // 2
        require(state == seed, 'state == seed')
        require((1 << g + d) * bank == mult ** d * bank + sign * ((1 << g) - 1), '(1 << g + d) * bank == mult ** d * bank + sign * ((1 << g) - 1)')
    require(F(9 * (7 - 7), 4096) == 0, 'F(9 * (7 - 7), 4096) == 0')
    print('window, parity and affine controls passed', flush=True)

def run_all():
    window_test()
    out = dict(periodic=periodic_normals(), stable=stable_root())
    (HERE / 'controls.json').write_text(json.dumps(out, indent=2) + '\n')
