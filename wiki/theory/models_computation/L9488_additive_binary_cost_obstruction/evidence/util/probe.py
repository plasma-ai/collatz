"""Exact checks for the fixed-denominator reset/expansion construction.

These are finite falsification/calibration tests, not evidence for the
asymptotic readout obstruction by themselves. No random or floating verdicts.
"""
from collections import Counter
from fractions import Fraction
import json
from pathlib import Path
import sys
from .support import module, require
controls = module('automata')
union_control, run = (controls.union_control, controls.run)

def oddstep(x):
    y = 3 * x + 1
    v = (y & -y).bit_length() - 1
    return (y >> v, v)

def block_for_prefix(a, b):
    """An exact valuation cylinder contained in n == a mod 2**b."""
    x = a + (1 << b)
    exponents = []
    total = 0
    while total < b:
        x, v = oddstep(x)
        exponents.append(v)
        total += v
    return exponents

def affine(exponents):
    s = B = 0
    for v in exponents:
        B = 3 * B + (1 << s)
        s += v
    return (len(exponents), s, B)

def construct(a, b, k, r, height, count):
    """One CRT parameter determines source, all steps, and target."""
    exponents = block_for_prefix(a, b) + [2] * k
    d, s, B = affine(exponents)
    C = (1 << s) + B
    require(C % 3, 'Failed obligation: C % 3')
    z = s + r + 1
    mod3 = 3 ** (d + 1)
    y3 = (C + 2 * 3 ** d) * pow(1 << z, -1, mod3) % mod3
    mod2 = 1 << b - 1
    y2 = (a + 1) // 2 * pow(3 ** r, -1, mod2) % mod2 if mod2 > 1 else 0
    residue = y3 + mod3 * ((y2 - y3) * pow(mod3, -1, mod2) % mod2) if mod2 > 1 else y3
    modulus = mod3 * mod2
    Y = 1 << height
    y0 = residue + (Y - residue + modulus - 1) // modulus * modulus
    out = []
    tail = -C * pow(3 ** d, -1, 1 << z) % (1 << z)
    for j in range(count):
        y = y0 + j * modulus
        require(y < 2 * Y, 'Failed obligation: y < 2 * Y')
        n = ((1 << z) * y - C) // 3 ** d
        target = 2 * 3 ** r * y - 1
        require(n % 3 == 2 and target % 3 == 2, 'Failed obligation: n % 3 == 2 and target % 3 == 2')
        require(n % (1 << b) == a == target % (1 << b), 'Failed obligation: n % (1 << b) == a == target % (1 << b)')
        require(n % (1 << z) == tail, 'Failed obligation: n % (1 << z) == tail')
        path = [n]
        x = n
        for v in exponents + [1] * r:
            nxt, actual = oddstep(x)
            require(x > 1 and x % 3 and (actual == v), 'Failed obligation: x > 1 and x % 3 and (actual == v)')
            path.append(nxt)
            x = nxt
        require(x == target, 'Failed obligation: x == target')
        require(path[len(exponents)] == (1 << r + 1) * y - 1, 'Failed obligation: path[len(exponents)] == (1 << r + 1) * y - 1')
        out.append((n, target, path))
    return dict(d=d, s=s, C=C, r=r, tail_bits=z, modulus=modulus, residue=residue, pairs=out)

def periodic_bits(d):
    """Pure 2-adic period of -1/3**d, in LSB order."""
    den = 3 ** d
    n = -1
    out = []
    while True:
        b = n & 1
        out.append(b)
        n = (n - b * den) // 2
        if n == -1:
            break
    require(len(out) == 2 * 3 ** (d - 1), 'Failed obligation: len(out) == 2 * 3 ** (d - 1)')
    return out

def periodic_rate(dt, costs, bits, q):
    states = {}
    total = length = 0
    while q not in states:
        states[q] = (total, length)
        for b in bits:
            total += costs[q][b]
            q = dt[q][b]
        length += len(bits)
    oldtotal, oldlength = states[q]
    return Fraction(total - oldtotal, length - oldlength)

def one_window_tests():
    count = 0
    for m in (1, 3, 5, 9, 17):
        for N in (2 * m + 1, 127, 1024):
            if N < 2 * m:
                continue
            for A in (0, 13, N):
                xs = [x for x in range(A, A + N) if x % m == 1 % m]
                for ell in (1, 2, 3):
                    for t in (0, 2, 5):
                        counts = Counter(((x >> t) % (1 << ell) for x in xs))
                        tv = sum((abs(Fraction(counts[z], len(xs)) - Fraction(1, 1 << ell)) for z in range(1 << ell))) / 2
                        P = 1 << t + ell
                        require(tv <= Fraction(2 * m * P, N), 'Failed obligation: tv <= Fraction(2 * m * P, N)')
                        require(tv <= Fraction(8 * m, 1 << t) + Fraction(4 * P, N), 'Failed obligation: tv <= Fraction(8 * m, 1 << t) + Fraction(4 * P, N)')
                        count += 1
    return count

def run_checks():
    ud, uf, _ = union_control()
    rows = []
    for a, b in ((1, 2), (3, 3), (5, 3), (7, 4), (11, 4), (29, 5)):
        for k in (1, 2, 4, 6):
            for r in (3, 7, 15, 31):
                case = construct(a, b, k, r, 96, 4)
                for n, target, path in case['pairs']:
                    require(all((not uf[run(ud, x)] for x in path)), 'Failed obligation: all((not uf[run(ud, x)] for x in path))')
                rows.append({key: value for key, value in case.items() if key != 'pairs'} | dict(prefix=a, prefix_bits=b, samples=len(case['pairs']), source_bits=case['pairs'][0][0].bit_length(), target_bits=case['pairs'][0][1].bit_length()))
    states = [(a, p) for a in range(3) for p in (1, 2)]
    dt = [[states.index(((a + b * p) % 3, 2 * p % 3)) for b in (0, 1)] for a, p in states]
    costs = [[int(a == 0) + b for b in (0, 1)] for a, _ in states]
    mean = Fraction(5, 6)
    period_rows = []
    for d in range(1, 10):
        bits = periodic_bits(d)
        for ell in range(1, 6):
            counts = Counter((tuple((bits[(i + j) % len(bits)] for j in range(ell))) for i in range(len(bits))))
            for key in range(1 << ell):
                word = tuple((key >> j & 1 for j in range(ell)))
                require(abs(Fraction(counts[word]) - Fraction(len(bits), 1 << ell)) <= 2, 'Failed obligation: abs(Fraction(counts[word]) - Fraction(len(bits), 1 << ell)) <= 2')
        rates = [periodic_rate(dt, costs, bits, q) for q in range(len(dt))]
        period_rows.append(dict(d=d, period=len(bits), minimum=str(min(rates)), maximum=str(max(rates)), mean=str(mean)))
    result = dict(literal_cases=len(rows), literal_pairs=sum((x['samples'] for x in rows)), one_window_cases=one_window_tests(), periodic_rates=period_rows, literal_details=rows)
    return result
