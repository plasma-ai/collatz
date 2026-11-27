"""Exact finite checks for the explicitly specified formal bridge construction."""

import json
from fractions import Fraction as F
from pathlib import Path

A = tuple(map(int, '010000000111'))


def need(condition, label):
    if not condition:
        raise ValueError(label)


def T(x):
    return x // 2 if x % 2 == 0 else (3 * x + 1) // 2


def step(a, c, f):
    e = f ^ (c & 1)
    ap = a + f - e
    k = f + min(a, 0) - min(ap, 0)
    need(k >= 0, 'integral carry multiplier')
    num = 3**k * c + 3 ** max(-ap, 0) * (1 - f) - 3 ** max(ap, 0) * (1 - e)
    need(num % 2 == 0, 'carry parity')
    return ap, num // 2, e


def bridge(r):
    g = F(1)
    word = []
    for _ in range(r):
        b = 9 if g * F(3**13, 2**21) >= 1 else 10
        g *= F(3 ** (b + 4), 2 ** (b + 12))
        need(1 <= g < F(3, 2), 'macro endpoint')
        word.extend((1,) * b + A)
    g = F(1)
    for f in word:
        g *= F(3 if f else 1, 2)
        need(F(8, 27) <= g <= 87, 'all bridge prefix bounds')
    need(21 * r <= len(word) <= 22 * r, 'bridge length')
    return word


def certificate():
    a, c = 1, 0
    states, output = [], []
    for f in A:
        states.append((a, c))
        a, c, e = step(a, c, f)
        output.append(e)
    expected = [(1, 0), (1, -1), (2, -6), (2, -7), (1, -3), (0, -1),
                (-1, 0), (-1, 1), (-2, 6), (-2, 7), (-1, 3), (0, 1)]
    need(states == expected and (a, c) == (1, 0), 'exact A return')
    need(''.join(map(str, output)) == '000111010000', 'literal companion word')
    need(step(1, 0, 1) == (1, 0, 1), 'B self-loop')
    need(3**14 > 2**22, 'exhibited expanding return')
    return 'literal twelve-step return; expanding B^10 A'


def finite_construction():
    word, blocks = [], []
    for j in range(16, 61):
        word.extend((1,) * j + A)
        q = len(word)
        word.extend(bridge(j + 1))
        blocks.append((j, q, len(word)))
    states = []
    a, c = 1, 0
    for f in word:
        states.append((a, c))
        need(abs(a) <= 2 and abs(c) <= 7, 'whole formal carry and lag bounds')
        a, c, _ = step(a, c, f)
    d, D = [0] * (len(word) + 1), [0] * (len(word) + 1)
    for t in range(len(word) - 1, -1, -1):
        d[t] = 1 + d[t + 1] if word[t] else 0
        D[t] = max(3 * d[t], D[t + 1] - 2)
    for j, q, end in blocks:
        need(states[q] == (1, 0), 'zero-carry bridge entry')
        need(D[q] <= 39, 'finite lower-envelope check')
        if j in (16, 20, 30, 40, 60):
            mass = F(0)
            for f in reversed(word[q:end]):
                mass = 1 + F(2, 3 if f else 1) * mass
            need(mass >= F(end - q, 87), 'bridge mass lower bound')
    # Future blocks are controlled by the written infinite argument, not D above.
    data = json.loads((Path(__file__).parents[1] / 'assets' / 'originals.json').read_text())
    for item in data:
        last, n = int(item['last']), int(item['original'])
        end = next(end for j, _, end in blocks if j == last)
        x, low = n, n
        for f in [1] + word[:end]:
            need(x % 2 == f, 'actual original parity prefix')
            x = T(x)
            low = min(low, x)
        need(low == n and n % 3 != 2, 'full displayed original floor and guard')
        X, Y, a = T(n), (n - 1) // 2, 1
        for t, f in enumerate(word[:end]):
            c = 3 ** max(-a, 0) * (X + 1) - 3 ** max(a, 0) * (Y + 1)
            need((a, c) == states[t] and X % 2 == f, 'same ordinary companion')
            a += X % 2 - Y % 2
            X, Y = T(X), T(Y)
        need(n.bit_length() == {16: 399, 18: 1262, 21: 2725}[last], 'literal original size')
    return f'{len(word)} formal letters; three varying ordinary prefixes; no infinite ordinary claim'
