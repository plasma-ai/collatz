"""Exact finite legs of the short-arc exclusion, conditional on L9583's tail input."""
from .common import require
from fractions import Fraction as F
from .common import step, cycle, data, phases, blocks, lemma_g, j2_family, target_stats
from itertools import product
from math import gcd

def first_low_k_bound():
    bounds = []
    for k in range(1, 18):
        A = 3 ** k
        Q = 1 << A.bit_length()
        D = Q - A
        bounds.append((F(k * Q, 3 * D), k))
    worst, k = max(bounds)
    bound = (worst.numerator - 1) // worst.denominator
    require(bound == 149 and k == 17, 'bound == 149 and k == 17')
    peak = 0
    maxsteps = 0
    for start in range(1, bound + 1):
        n = start
        seen = set()
        while n != 1:
            require(n not in seen and len(seen) < 10000, 'n not in seen and len(seen) < 10000')
            seen.add(n)
            peak = max(peak, n)
            n = step(n)
        maxsteps = max(maxsteps, len(seen))
    print('low k:', dict(k_through=17, max_min_bound=str(worst), integer_limit=bound, terminating_starts=bound, peak=peak, maxsteps=maxsteps))

def size_inequality():
    for k in range(18, 4096):
        A = 3 ** k
        Q = 1 << A.bit_length()
        D = Q - A
        require(4 ** k * D ** 2 > Q * 9 ** k, '4 ** k * D ** 2 > Q * 9 ** k')
    C = 540 * 4096 ** 14
    require(4 ** 4096 > 3 ** 4096 * C * (C + 1), '4 ** 4096 > 3 ** 4096 * C * (C + 1)')
    require(4 * 128 ** 28 > 3 * 129 ** 28, '4 * 128 ** 28 > 3 * 129 ** 28')
    print('size inequality: exact k=18..4095, tail base4096 and monotonicity passed')

def parity_floor_audit():
    samples = 0
    for d, a, start in [(1, 3, 1), (-1, 3, 5), (-1, 3, 17), (1, 5, 13), (1, 5, 17), (55, 3, 11), (101, 3, 23)]:
        c = cycle(start, d, a)
        w = ''.join((str(n % 2) for n in c))
        k = w.count('1')
        bl = dict(blocks(w))
        for r, B in bl.items():
            b = len(B)
            for t in [-1, 0, 1, 2]:
                z = c[r] + 2 ** b * t
                if z <= 0:
                    continue
                old = c[r]
                new = z
                o = 0
                for j, bit in enumerate(B):
                    require(new % 2 == int(bit), 'new % 2 == int(bit)')
                    require(new - old == a ** o * 2 ** (b - j) * t, 'new - old == a ** o * 2 ** (b - j) * t')
                    if a == 3 and t > 0:
                        require(new - old >= 2 ** k, 'new - old >= 2 ** k')
                    old = step(old, d, a)
                    new = step(new, d, a)
                    o += int(bit)
                require(new - old == a ** k * t, 'new - old == a ** k * t')
                samples += 1
        for r, s, m0, m1, W, z in j2_family(w, c, a, d, include_trivial=True, only_integral=True):
            mn, mx, vals = target_stats(W, z, d, a)
            floor = c[r] < 2 ** len(bl[r]) and c[s] < 2 ** len(bl[s])
            if floor:
                require(mn >= min(c) and mx >= max(c), 'mn >= min(c) and mx >= max(c)')
            for v, bit in zip(vals, W):
                require(v.denominator == 1 and int(v) % 2 == int(bit), 'v.denominator == 1 and int(v) % 2 == int(bit)')
    print('pointwise floor audit:', samples, 'integer prefix witnesses; zero seams covered')

def native_prefix_first_tests():
    for d, srcstart, tgtstart in [(149, 667, 149), (101, 23, 11)]:
        src = cycle(srcstart, d)
        tgt = cycle(tgtstart, d)
        w = ''.join((str(n % 2) for n in src))
        v = ''.join((str(n % 2) for n in tgt))
        rows = []
        for r, x in enumerate(src):
            h = 0
            while h < 2 * len(src) * len(tgt) and w[(r + h) % len(w)] == v[h % len(v)]:
                h += 1
            require(min(tgt) < x, 'min(tgt) < x')
            require(h <= x.bit_length() - 1, 'h <= x.bit_length() - 1')
            rows.append((h, x, r))
        print('minimum-prefix test', dict(d=d, source=srcstart, target=tgtstart, longest=sorted(rows, reverse=True)[:3]))

def small_order_first_test():
    for d, a, x in [(35, 3, 25), (55, 3, 11), (101, 3, 23), (145, 3, 5), (-1, 3, 5), (-1, 3, 17), (1, 5, 13), (1, 5, 17)]:
        c = cycle(x, d, a)
        w = ''.join((str(n % 2) for n in c))
        A, S, Q = data(w, a)
        H = Q + A
        m = H // gcd(H, d)
        if m == 1:
            print('unpaid H2 order', dict(d=d, a=a, x=x, H=H, unpaid=m, order=1))
            continue
        gamma = Q * pow(A, -1, m) % m
        require(gamma == m - 1 and pow(gamma, 2, m) == 1 and (gamma != 1), 'gamma == m - 1 and pow(gamma, 2, m) == 1 and (gamma != 1)')
        print('unpaid H2 order', dict(d=d, a=a, x=x, H=H, unpaid=m, order=2))

def main():
    first_low_k_bound()
    size_inequality()
    parity_floor_audit()
    native_prefix_first_tests()
    small_order_first_test()
