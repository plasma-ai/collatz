"""Exact finite mathematical checks; see the owning evidence page."""

from checking import require
from fractions import Fraction
from itertools import product
from math import gcd
from pathlib import Path
import sys
from word import deposit, period_form, prefix, least_realizer, realizes

def convex_selection():
    word = sum(([1] * (4 + i) + [0] for i in range(40)), [])
    zeros = [i for i, b in enumerate(word) if not b]
    require(all((zeros[i + 2] - zeros[i + 1] > zeros[i + 1] - zeros[i] for i in range(len(zeros) - 2))), 'all((zeros[i + 2] - zeros[i + 1] > zeros[i + 1] - zeros[i] for i in range(len(zeros) - 2)))')
    examined = matched = 0
    example = None
    for t in range(100):
        for length in range(1, 81):
            for k in range(2, 7):
                if t + 2 * k * length > len(word):
                    continue
                blocks = [word[t + j * length:t + (j + 1) * length] for j in range(2 * k)]
                odd = [sum(b) for b in blocks]
                if len(set(odd)) != 1 or odd[0] == length:
                    continue
                first = [b.index(0) for b in blocks]
                require(all((first[j + 2] - first[j + 1] > first[j + 1] - first[j] for j in range(2 * k - 2))), 'all((first[j + 2] - first[j + 1] > first[j + 1] - first[j] for j in range(2 * k - 2)))')
                es = [deposit(b)[1] for b in blocks]
                examined += 1
                if len({es[j] + es[j + k] for j in range(k)}) == 1:
                    require(k <= 2, 'k <= 2')
                    matched += 1
                    if example is None:
                        example = (t, length, k, first, es)
    print('convex first-zero selection', 'equal-clock windows', examined, 'matched pairs', matched, 'first witness', example)

def exact_ramp_bounds():
    word = sum(([1] * (4 + i) + [0] for i in range(70)), [])
    pre = prefix(word)
    count = 0
    for i in range(51):
        d = 4 + i
        prior_odd = 4 * i + i * (i - 1) // 2
        anchor = prior_odd + i
        length = d + 3
        p, q = (3 ** (length - 1), 2 ** length)
        aa = (p - q) * (p * p + q * q)
        reference = None
        for r in range(d):
            t = anchor + r
            a = d - r
            window = word[t:t + 4 * length]
            blocks = [window[j * length:(j + 1) * length] for j in range(4)]
            require(blocks[0] == blocks[3] and blocks[1] == blocks[2], 'blocks[0] == blocks[3] and blocks[1] == blocks[2]')
            require(blocks[0] != blocks[1], 'blocks[0] != blocks[1]')
            require([b.index(0) for b in blocks] == [a, a - 1, a - 1, a], '[b.index(0) for b in blocks] == [a, a - 1, a - 1, a]')
            u, v, n, e = period_form(word, t, 4 * length, pre=pre)
            g = gcd(u, v)
            require(gcd(n, e) == p + q, 'gcd(n, e) == p + q')
            require(g == (p + q) * 3 ** r, 'g == (p + q) * 3 ** r')
            kk = t + 4 * length + a
            require(kk == prior_odd + i + 5 * length - 3, 'kk == prior_odd + i + 5 * length - 3')
            actual = (u // g, v // g, kk)
            if reference is None:
                reference = actual
            require(actual == reference, 'actual == reference')
            require(u // g == 3 ** prior_odd * aa, 'u // g == 3 ** prior_odd * aa')
            count += 1
        if i in [0, 10, 20, 40, 50]:
            from word import log2
            u, v, kk = reference
            print('ramp k=2', 'anchor index', i, 'L', length, 'precision', kk, 'surplus', round(kk - log2(abs(u) + abs(v)), 3), 'slope-only upper', round(kk - log2(abs(u)), 3))
    print('exact full primitive ramp formulas and cut invariance:', count)

def bounded_increment_checks():
    count = 0
    for increments in [[2] * 50, [1 + i.bit_count() % 2 for i in range(50)]]:
        depths = [4]
        for delta in increments:
            depths.append(depths[-1] + delta)
        word = sum(([1] * d + [0] for d in depths), [])
        pre = prefix(word)
        for i in range(35):
            delta = depths[i + 2] - depths[i + 1]
            if depths[i + 3] - depths[i + 2] != delta:
                continue
            length = depths[i + 2] + 1
            p, q = (3 ** (length - 1), 2 ** length)
            aa = (p - q) * (p * p + q * q)
            anchor = sum(depths[:i]) + i
            for r in range(depths[i] - delta + 1):
                t = anchor + r
                window = word[t:t + 4 * length]
                blocks = [window[j * length:(j + 1) * length] for j in range(4)]
                require(blocks[0] == blocks[3] and blocks[1] == blocks[2], 'blocks[0] == blocks[3] and blocks[1] == blocks[2]')
                u, v, n, e = period_form(word, t, 4 * length, pre=pre)
                gw = gcd(n, e)
                gs = gw // (p + q)
                require(gw == (p + q) * gs, 'gw == (p + q) * gs')
                require(gcd(p - q, 3 ** delta + 2 ** delta) * gcd(p * p + q * q, 3 ** delta - 2 ** delta) % gs == 0, 'gcd(p - q, 3 ** delta + 2 ** delta) * gcd(p * p + q * q, 3 ** delta - 2 ** delta) % gs == 0')
                require(gcd(u, v) == gw * 3 ** r, 'gcd(u, v) == gw * 3 ** r')
                require(u // gcd(u, v) == 3 ** sum(depths[:i]) * aa // gs, 'u // gcd(u, v) == 3 ** sum(depths[:i]) * aa // gs')
                count += 1
    print('bounded-increment full primitive checks:', count)
