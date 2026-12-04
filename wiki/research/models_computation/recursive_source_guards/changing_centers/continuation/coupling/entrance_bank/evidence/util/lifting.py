"""Exact parameter lift, followed by native positive-original replay."""
from .bank import A0, DA, need, source

def lift(word):
    length = len(word)
    mod = 1 << length
    o, C = (0, -10)
    for t, b in enumerate(word):
        if b:
            C = 3 * C + (1 << t)
            o += 1
    target = -C * pow(3, -o, mod) % mod
    value, factor, j = (pow(3, A0, mod), pow(3, DA, mod), 0)
    need('(value - target) % 16 == 0', (value - target) % 16 == 0)
    for bit in range(length - 4):
        if (value - target) % (1 << bit + 5):
            j |= 1 << bit
            value = value * factor % mod
        factor = factor * factor % mod
    need('value == target', value == target)
    A, native_bits, rows = source(j, length)
    need('native_bits == word', native_bits == word)
    N = 3 * (A - 2) // 2
    need('all((19 * ((A - 1 - r) // 12) - (t + q) >= N for t, (_, q, r) in enumerate(rows)))', all((19 * ((A - 1 - r) // 12) - (t + q) >= N for t, (_, q, r) in enumerate(rows))))
    return j
