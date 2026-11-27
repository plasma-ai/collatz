"""Exact finite-reference defect clocks; H31 and fixed-total random cores."""
from random import Random
from pathlib import Path
import json

def v2(n):
    if n == 0:
        raise ArithmeticError('zero clock')
    return (abs(n) & -abs(n)).bit_length() - 1
REF = (1, 5, 7, 17, 25, 37, 55, 41, 61, 91)

def data(word):
    A = R = 0
    for e in word:
        R = 3 * R + (1 << A)
        A += e
    return (3 ** len(word), R, A)

def clock(word):
    N, R, P = data(word)
    return (max((v2(N * k - R) for k in REF)), P)

def core_info(word):
    r = len(word)
    N, R, E = data(word)
    p = R + (1 << E)
    delta = E - r
    m = r + 1
    certificate_at_core = 1 << 2 * (m + delta) >= p * ((1 << m + delta) + 3 ** m)
    while 1 << 2 * (m + delta) < p * ((1 << m + delta) + 3 ** m):
        m += 1
    return (certificate_at_core, m - r - 1, p.bit_length() - E)
first = {str(k): v2(9 * k - 7) for k in REF}
if not max(first.values()) == 3:
    raise ArithmeticError('Failed exact check: max(first.values()) == 3')
z = 1
c = (1 << 31) - 1
for expected in (2, 2):
    num = 3 * z - c
    if not v2(num) == expected:
        raise ArithmeticError('Failed exact check: v2(num) == expected')
    z = num // (1 << expected)
rng = Random(2338)
rows = []
for length in (50, 100, 200):
    for sample in range(128):
        while True:
            cuts = [0] + sorted(rng.sample(range(1, 2 * length), length - 1)) + [2 * length]
            word = [b - a for a, b in zip(cuts, cuts[1:])]
            if word[-1] > 1:
                break
        best, P = clock(word)
        cert, tail, gain = core_info(word)
        if not (P == 2 * length and best < P):
            raise ArithmeticError('Failed exact check: P == 2 * length and best < P')
        rows.append(dict(length=length, sample=sample, clock=best, P=P, tail_base_certificate=cert, extra_ones_for_certificate=tail, reference_ratio_bits=gain, word=word))
for length in (50, 100, 200):
    rs = [r for r in rows if r['length'] == length]
for r in (4, 16, 64, 256):
    sparse = [r] + [1] * (r - 2) + [2]
    all2 = [2] * r
    N, R, E = data(sparse)
    if not (R + (1 << E)) * 9 * (1 << r) >= 3 ** r * (1 << E):
        raise ArithmeticError('Failed exact check: (R + (1 << E)) * 9 * (1 << r) >= 3 ** r * (1 << E)')
    N, R, E = data(all2)
    if not R + (1 << E) == 2 * 4 ** r - 3 ** r:
        raise ArithmeticError('Failed exact check: R + (1 << E) == 2 * 4 ** r - 3 ** r')
    if not -4 * 12 ** r + 3 * 9 ** r < 0:
        raise ArithmeticError('Failed exact check: -4 * 12 ** r + 3 * 9 ** r < 0')
    if not 8 * 16 ** r - 14 * 12 ** r + 9 * 9 ** r > 0:
        raise ArithmeticError('Failed exact check: 8 * 16 ** r - 14 * 12 ** r + 9 * 9 ** r > 0')
