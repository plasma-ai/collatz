"""Finite ordinary identities and actual signed renewal controls."""

import json
from fractions import Fraction as F
from pathlib import Path


def need(condition, label):
    if not condition:
        raise ValueError(label)


def T(x):
    return x // 2 if x % 2 == 0 else (3 * x + 1) // 2


def complete(n):
    values = []
    x = n
    for _ in range(100000):
        values.append(x)
        if x == 1:
            break
        x = T(x)
    else:
        raise ValueError('complete ordinary control exceeded cap')
    depth = [3] * len(values)
    for i in range(len(values) - 2, -1, -1):
        z = values[i] + 1
        d = (z & -z).bit_length() - 1
        depth[i] = max(3 * d, depth[i + 1] - 2)
    return values, depth


def finite_identities():
    signs = set()
    count = 0
    for n in list(range(3, 2000, 4)) + [27, 23547, 5535, 111, 167]:
        Z, U = T(n) + 1, (n + 1) // 2
        eZ = eU = 0
        SZ = SU = AZ = AU = F(0)
        for t in range(121):
            a = 1 + eZ - eU
            p, q = 3 ** max(a, 0), 3 ** max(-a, 0)
            c = q * Z - p * U
            WZ, WU = F(2**t, 3**eZ), F(2**t, 3**eU)
            need(c * WZ == q * (SZ - 3 * SU), 'original-prefix identity')
            need(AZ == 3 + 4 * SZ - 3 * WZ, 'input mass telescoping')
            need(AU == 3 + 4 * SU - 3 * WU, 'output mass telescoping')
            signs.add((a > 0) - (a < 0))
            if t == 120:
                break
            AZ += WZ
            AU += WU
            if Z % 2:
                SZ += WZ
                Z = (Z + 1) // 2
            else:
                eZ += 1
                Z = 3 * Z // 2
            if U % 2:
                SU += WU
                U = (U + 1) // 2
            else:
                eU += 1
                U = 3 * U // 2
            count += 1
    need(signs == {-1, 0, 1}, 'both lag signs and zero covered')
    return f'{count} ordinary paired steps; all lag signs'


def signed_renewals():
    data = json.loads((Path(__file__).parents[1] / 'assets' / 'inputs.json').read_text())
    checked = 0
    active_sources = 0
    for item in data:
        n, length, K, W = (int(item[k]) for k in ('original', 'length', 'K', 'W'))
        values, D = complete(n)
        X, Y, a, s = T(n), (n - 1) // 2, 1, 0
        rows = []
        for t in range(min(length + 1, len(values) - 1)):
            if abs(a) > K:
                break
            c = 3 ** max(-a, 0) * (X + 1) - 3 ** max(a, 0) * (Y + 1)
            rows.append((t, a, c, s, D[t + 1]))
            s += X % 2
            a += X % 2 - Y % 2
            X, Y = T(X), T(Y)
        source_count = 0
        for lag in range(-K, K + 1):
            chosen = []
            for row in rows:
                if row[1] != lag or row[4] > W:
                    continue
                if chosen:
                    prev = chosen[-1]
                    if 3 ** (row[3] - prev[3]) < 2 ** (row[0] - prev[0] + 1):
                        continue
                chosen.append(row)
            H, total = F(1), F(0)
            for prev, row in zip(chosen, chosen[1:]):
                L, s = row[0] - prev[0], row[3] - prev[3]
                lam = F(3**s, 2**L)
                theta = F(2**L * row[2] - 3**s * prev[2], 2**L - 3**s)
                need(lam >= 2, 'actual growth-doubling guard')
                next_H = H * lam
                weight = 1 / H - 1 / next_H
                need(weight > 0, 'positive renewal weight')
                total += theta * weight
                need(chosen[0][2] == row[2] / next_H + total, 'signed finite renewal')
                H = next_H
                source_count += 1
        checked += source_count
        active_sources += bool(source_count)
    need(active_sources >= 6 and checked > 100, 'nonvacuous renewal controls')
    return f'{len(data)} complete sources; {checked} signed returns; finite scope only'


def slow_formal_word():
    # Integer comparisons compute floor(log_3(2^t (64+t)^2 / 64^2)).
    e = 0
    word = []
    G = []
    for t in range(4097):
        target = 2**t * (64 + t) ** 2
        while 3 ** (e + 1) * 64**2 <= target:
            e += 1
        need(3**e * 64**2 <= target < 3 ** (e + 1) * 64**2, 'exact floor exponent')
        G.append(F(3**e, 2**t))
        if t:
            word.append(e - previous_e)
        previous_e = e
        need(F((64 + t) ** 2, 3 * 64**2) <= G[-1] <= F((64 + t) ** 2, 64**2), 'polynomial bounds')
    need(set(word) == {0, 1}, 'binary floor word')
    need('111' not in ''.join(map(str, word)), 'no length-three odd run')
    for t in (64, 128, 512, 2048):
        need(all(G[t + u] <= 12 * G[t] for u in range(t + 1)), 'forward mass term bound')
    return '4096 formal steps; no claim of an ordinary infinite original'


def controls():
    x = 5
    values = [x]
    for _ in range(3):
        x = x // 2 if x % 2 == 0 else (3 * x - 1) // 2
        values.append(x)
    need(values == [5, 7, 10, 5], 'signed cycle')
    need(F(9, 8) * 5 - F(5, 8) == 5, 'signed center five')
    for n in range(1, 100):
        x = n
        for _ in range(20):
            x = x // 2 if x % 2 == 0 else (5 * x + 1) // 2
            need(isinstance(x, int) and x > 0, 'quinary projection integrality')
    return 'signed center and quinary projections remain possible'
