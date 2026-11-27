"""Finite completion diagnostics, without an irrationality or divergence claim.

Mechanical words use the literal floating parameters below. Only the generated
finite binary words are asserted, not fidelity to nominal irrational slopes.
"""
from fractions import Fraction as F
import math

from .clipped_records import require, step


def word(rho, theta, depth):
    return [math.floor((m+1)*rho+theta)-math.floor(m*rho+theta)
            for m in range(depth)]


def residue(bits):
    modulus = 1 << len(bits)
    inv3 = pow(3, -1, modulus)
    total, power = 0, inv3
    for m, bit in enumerate(bits):
        require(bit in (0, 1), 'actual finite parity alphabet')
        if bit:
            total = (total+(1 << m)*power) % modulus
            power = power*inv3 % modulus
    return -total % modulus


def certificate():
    lengths, half_lengths = [], []
    depth = 2000
    slopes = (0.64, 0.66, (math.sqrt(5)-1)/2+0.02, 0.7,
              math.log(2)/math.log(3)+0.01, 0.75, 0.8, 0.9)
    phases = (0.0, 0.1234, 0.5, 0.777)
    for slope in slopes:
        for phase in phases:
            bits = word(slope, phase, depth)
            initial = residue(bits)
            x = initial
            for bit in bits:
                require(x % 2 == bit, 'full generated word realized by the actual integer')
                x = step(x)
            lengths.append(initial.bit_length())
            half_lengths.append(residue(bits[:depth//2]).bit_length())
    require(len(lengths) == 32 and (min(lengths), max(lengths)) == (1994, 2000),
            'complete finite mechanical-word residue range')
    require((min(half_lengths), max(half_lengths)) == (997, 1000),
            'complete truncated residue range')
    require(residue([1, 0]*(depth//2)) == 1, 'ordinary positive-cycle residue')
    require(residue([1]*depth) == (1 << depth)-1, 'negative all-odd residue')
    # A finite five-map control, stopped at its first violating record.
    x, h, peak, seen, first = 7, F(1), 7, set(), None
    for _ in range(10000):
        require(x not in seen, 'five-map finite control before a repeat')
        seen.add(x)
        h *= F(5 if x & 1 else 1, 2)
        x = step(x, 5, 1)
        if x > peak:
            peak = x
            value = h*h/F(2**7)
            if value > F(4, 3):
                first = (x, value)
                break
    require(first == (183, F(9765625, 2097152)), 'first finite source-7 boundary failure')
    require(F(1, 2)+F(1, 3)*F(3, 2) == 1, 'first critical homogeneous moment')
    require(F(1, 4)+F(1, 3)*F(9, 4) == 1, 'squared critical homogeneous moment')
