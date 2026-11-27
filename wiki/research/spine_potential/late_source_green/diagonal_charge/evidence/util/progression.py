"""First tests of progression flatness and exact HHL bookkeeping.

Only integer trajectories are exact. Fractional moments are diagnostics.
Every source in the stated finite bands is included with its original v.
"""
from collections import Counter, defaultdict
from fractions import Fraction
import json
from math import log2
P = 7 / 5
S = 1 / 4
B = 3 / 10
THETA = P * (S + B)
PHI = (0.5 ** THETA + 1.5 ** THETA) / 2

def walk(x, t):
    o = 0
    word = 0
    for j in range(t):
        odd = x & 1
        word |= odd << j
        o += odd
        x = (3 * x + 1) // 2 if odd else x // 2
    return (x, o, word)

def window(x):
    h = max(1, x.bit_length() - 1)
    z, o, _ = walk(x, h)
    return (z, h, o)

def v3(n):
    j = 0
    while n % 3 == 0:
        n //= 3
        j += 1
    return j

def finite_progressions():
    checked = 0
    for k in range(1, 8):
        for a in range(1 << k):
            u, o, word = walk(a, k)
            for L in (1, 2, 4, 6):
                words = []
                for m in range(1 << L, 2 << L):
                    x = a + (m << k)
                    z, oo, ww = walk(x, k)
                    if not (z, oo, ww) == (u + 3 ** o * m, o, word):
                        raise AssertionError('Failed obligation: (z, oo, ww) == (u + 3 ** o * m, o, word)')
                    words.append(walk(z, L)[2])
                if not sorted(words) == list(range(1 << L)):
                    raise AssertionError('Failed obligation: sorted(words) == list(range(1 << L))')
                checked += 1
    print(json.dumps(dict(test='exact_progression_parities', cases=checked)))

def source_bands():
    for K in (4, 8, 12, 16):
        sums = [0.0] * 4
        worst = (0.0, None)
        groups = defaultdict(lambda: [0, 0.0, 0.0])
        worst_class = defaultdict(lambda: [0, 0.0, 0.0])
        for x in range(1 << K, 2 << K):
            y, k, o = window(x)
            z, h, oo = window(y)
            lam = 3.0 ** oo / 2.0 ** h
            ratio = lam ** THETA / PHI ** h
            price = (2.0 ** v3(x + 1) / (x + 1) ** 1.25) ** P
            arrival = price * (3.0 ** o / 2.0 ** k) ** (S * P) * y ** (B * P)
            actual = arrival * lam ** (S * P) * (z / y) ** (B * P)
            flat = arrival * PHI ** h
            sums[0] += arrival
            sums[1] += actual
            sums[2] += flat
            sums[3] += arrival * lam ** THETA
            if ratio > worst[0]:
                worst = (ratio, (x, y, z, k, o, h, oo))
            if h >= 8:
                groups[h][0] += 1
                groups[h][1] += actual
                groups[h][2] += flat
            worst_class[o][0] += 1
            worst_class[o][1] += actual
            worst_class[o][2] += flat
        print(json.dumps(dict(test='second_window_progression', K=K, theta=THETA, actual_over_flat=sums[1] / sums[2], homogeneous_over_flat=sums[3] / sums[2], actual_over_incoming=sums[1] / sums[0], worst_atom=worst, occupied_height_ratios={h: [c, a / f] for h, (c, a, f) in groups.items()}, first_odd_class_ratios={o: [c, a / f] for o, (c, a, f) in worst_class.items()})))

def required_controls():
    rows = []
    for x in (13, 20, 27, 31, 63728127, 2047):
        states = []
        y = x
        for _ in range(8):
            z, h, o = window(y)
            states.append((y, z, h, o, str(Fraction(3 ** o, 2 ** h))))
            y = z
        rows.append(dict(source=x, windows=states))
    print(json.dumps(dict(test='controls', rows=rows)))
if __name__ == '__main__':
    finite_progressions()
    source_bands()
    required_controls()
