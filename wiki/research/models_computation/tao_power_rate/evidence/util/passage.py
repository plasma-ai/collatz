"""Cyclic record identity and passage operator diagnostics.

The cyclic identity is checked with exact rational products, before logs.
The phase and harmonic measurements are exploratory floats.
"""

import json
import math
from fractions import Fraction
from pathlib import Path
import numpy as np
from .head_phase import laws


def words(length, total):
    if length == 1:
        if total >= 1:
            yield (total,)
        return
    for a in range(1, total - length + 2):
        for rest in words(length - 1, total - a):
            yield ((a,) + rest)


def record_ratio(word):
    path = Fraction(1)
    maximum = path
    for j, a in enumerate(word):
        path *= Fraction(2**a, 3)
        if j + 1 < len(word):
            maximum = max(maximum, path)
    return max(Fraction(1), path / maximum)


def exact_cyclic():
    count = 0
    for m in range(1, 7):
        for word in words(m, 2 * m):
            product = Fraction(1)
            for j in range(m):
                product *= record_ratio(word[j:] + word[:j])
            if not product == Fraction(4**m, 3**m):
                raise ArithmeticError((m, word))
            count += 1
    return count


def leading_character(m):
    mu = math.log(4 / 3)
    k = 5 * m
    Q = 3 ** (k + m)
    log2, log3 = (math.log(2), math.log(3))
    leading = 0j
    full = 0.0
    count = 0
    for word in words(m, 2 * m):
        height = 0
        largest = 0.0
        B = 0
        for j, a in enumerate(word):
            B = 3 * B + 2**height
            height += a
            if j + 1 < m:
                largest = max(largest, height * log2 - (j + 1) * log3)
        gap = max(0.0, mu * m - largest)
        full += gap
        length = min(gap, mu * m / 4)
        leading += length * np.exp(2j * np.pi * B / Q)
        count += 1
    if not abs(full / count - mu) < 5e-13:
        raise ArithmeticError(
            'Failed finite obligation: abs(full / count - mu) < 5e-13'
        )
    leading *= 2.0 ** (-2 * m - 1)
    p = math.comb(2 * m - 1, m - 1) * 2.0 ** (-2 * m)
    return {
        'm': m,
        'k': k,
        'words_at_height_2m': count,
        'full_average_record_gap': full / count,
        'mu': mu,
        'central_height_probability': p,
        'unclipped_prediction': mu * p / 2,
        'leading_coefficient_real': float(leading.real),
        'leading_coefficient_imag': float(leading.imag),
    }


def finite_pushforward(m, ds, x=1000000, k=6):
    q = 3**k
    Q = 3 ** (k + m)
    mu = math.log(4 / 3)
    lo = math.ceil(x * math.exp(3 * mu * m / 4))
    hi = math.floor(x * math.exp(5 * mu * m / 4))
    M = np.arange(lo | 1, hi + 1, 2, dtype=np.int64)
    E = M.copy()
    live = np.ones(M.size, dtype=bool)
    for j in range(m):
        E = 3 * E + 1
        even = E & 1 == 0
        while even.any():
            E[even] //= 2
            even = E & 1 == 0
        if j + 1 < m:
            live &= E > x
    keep = live & (E <= x)
    M, E = (M[keep], E[keep])
    weight = 1.0 / M
    Z = float(weight.sum())
    coarse = np.tile(ds[m], q // 3**m) / (q // 3**m)
    discrepancy = ds[k] - coarse
    cases = [
        ('actual_discrepancy', discrepancy),
        ('flat_primitive_character', np.exp(-2j * np.pi * np.arange(q) / q) / q),
    ]
    rows = []
    for name, d in cases:
        norm = float(np.abs(d).sum())
        nu = np.zeros(x + 1, dtype=complex)
        np.add.at(nu, E, q * d[M % q] * weight)
        output = np.zeros(Q, dtype=complex)
        np.add.at(output, np.arange(x + 1) % Q, nu)
        spectrum = np.fft.ifft(output) * Q
        v = pow(2, 2 * m, Q)
        rows.append(
            {
                'm': m,
                'k': k,
                'x': x,
                'input': name,
                'Z': Z,
                'input_l1': norm,
                'full_endpoint_norm_ratio': float(np.abs(nu).sum() / (Z * norm)),
                'periodic_endpoint_norm_ratio': float(
                    np.abs(output).sum() / (Z * norm)
                ),
                'best_character_ratio': float(np.abs(spectrum).max() / (Z * norm)),
                'cold_character_ratio': float(abs(spectrum[v]) / (Z * norm)),
            }
        )
    return rows
