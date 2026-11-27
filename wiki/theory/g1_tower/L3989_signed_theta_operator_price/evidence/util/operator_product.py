"""Test scalar versus shift-operator TM products and pay the original heads."""
from proof_checks import require, checker
import json
import math
from fractions import Fraction
from pathlib import Path
Q = Fraction(2 ** 40, 3 ** 32)

def tm(n):
    return -1 if n.bit_count() % 2 else 1

def shifted_product(b):
    out = [Fraction(1)]
    j = 1
    while j < b:
        new = out + [Fraction(0)] * j
        for n, c in enumerate(out):
            new[n + j] -= c * Q ** (j * (j - 1) // 2 + j * n)
        out = new
        j *= 2
    require(len(out) == b, 'len(out) == b')
    require(out == [tm(n) * Q ** (n * (n - 1) // 2) for n in range(b)], 'out == [tm(n) * Q ** (n * (n - 1) // 2) for n in range(b)]')
    return out

def original_head(k):
    t = odd = deposit = 0

    def step(bit):
        nonlocal t, odd, deposit
        if bit:
            deposit = 3 * deposit + (1 << t)
            odd += 1
        t += 1
    for bit in (1, 1, 1, 0):
        step(bit)
    for j in range(2 * k):
        for _ in range(7 + 5 * j + j.bit_count() % 2):
            step(1)
        step(0)
        for _ in range(5 + j):
            for bit in (1, 1, 0, 1, 0):
                step(bit)
    require(t == 20 * k * k + 57 * k + 4, 't == 20 * k * k + 57 * k + 4')
    require(odd == 16 * k * k + 37 * k + 3, 'odd == 16 * k * k + 37 * k + 3')
    slope = 3 ** odd
    intercept = deposit + (1 << t)
    require(math.gcd(slope, intercept) == 1, 'math.gcd(slope, intercept) == 1')
    depth = 10 * k + 7 + k.bit_count() % 2
    expected = t + depth
    for _ in range(depth):
        step(1)
    step(0)
    modulus = 1 << t
    source = -deposit * pow(pow(3, odd, modulus), -1, modulus) % modulus
    value = (slope * source + intercept) % modulus
    v2 = (value & -value).bit_length() - 1
    require(v2 == expected, 'v2 == expected')
    norm = slope + intercept
    return dict(k=k, primitive_gcd=1, H=v2, norm_bits=math.log2(norm), gain=v2 - math.log2(norm), positive_gain=norm < 2 ** v2, negative_gain=norm > 2 ** v2, slope_three_exponent=16 * k * k + 37 * k + 3)
