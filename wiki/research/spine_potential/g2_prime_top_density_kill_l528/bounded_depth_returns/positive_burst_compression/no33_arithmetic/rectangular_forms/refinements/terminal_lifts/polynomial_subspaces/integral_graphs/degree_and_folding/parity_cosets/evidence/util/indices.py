"""Terminal-support minimal indices over F_p and F_2, torsion length tau, odd thresholds."""

from __future__ import annotations

import random


def exponents(bits, n):
    C = [0]
    for b in bits:
        C.append(C[-1] + b)
    return [
        h * (h - 1) // 2 + C[h + 2 * n - 1] - C[2 * n - 1]
        for h in range(1 - 2 * n, n + 1)
    ]


def words(length):
    tm = [bin(j).count('1') % 2 for j in range(length)]
    per = [int(ch) for ch in ('1010010101' * (length // 10 + 2))[:length]]
    fib = []
    a, b = ('0', '01')
    while len(b) < length:
        a, b = (b, b + a)
    fib = [int(ch) for ch in b[:length]]
    out = dict(tm=tm, p1010010101=per, fib=fib)
    for s in (1, 2, 3):
        r = random.Random(s)
        out[f'rnd{s}'] = [r.randint(0, 1) for _ in range(length)]
    return out


def require(condition, message):
    if not condition:
        raise AssertionError(message)
