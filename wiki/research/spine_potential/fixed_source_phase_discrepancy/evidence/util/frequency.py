"""Sparse ordered Fourier recurrence; floating checks are diagnostic only."""
from .checks import need
import cmath
import json
import math
import numpy as np
A = 1.5 ** 0.25
B = 0.5 ** 0.25
P = A / (A + B)
Q = B / (A + B)

def sparse(depth, xi):
    old = [1 + 0j] * (depth + 1)
    pair_levels = [[1.0] * (depth + 1)]
    for j in range(1, depth + 1):
        modulus = 2 ** j
        inv = pow(3, -1, modulus)
        freq = xi * inv % modulus
        new, pair = ([], [])
        for k in range(depth - j + 1):
            phase = cmath.exp(2j * math.pi * (freq / modulus))
            new.append(Q * old[k] + P * phase * old[k + 1])
            if j == 1:
                pair.append(abs(Q + P * phase))
            else:
                lower = pair_levels[j - 2]
                pair.append(Q ** 2 * lower[k] + 2 * P * Q * abs(math.cos(math.pi * freq / modulus)) * lower[k + 1] + P ** 2 * lower[k + 2])
            freq = freq * inv % modulus
        old = new
        pair_levels.append(pair)
    return (old[0], pair_levels[-1][0])

def direct(depth):
    x = np.arange(2 ** depth, dtype=np.int64)
    o = np.zeros_like(x)
    for _ in range(depth):
        bit = x & 1
        o += bit
        x = np.where(bit, (3 * x + 1) // 2, x // 2)
    weights = np.power(3.0, o / 4) / (1 + 3 ** 0.25) ** depth
    return np.fft.fft(weights)

def run():
    max_error = 0.0
    cases = 0
    for depth in range(1, 11):
        transform = direct(depth)
        for xi in range(1, 2 ** depth, 2):
            value, bound = sparse(depth, xi)
            error = abs(value - transform[xi])
            max_error = max(max_error, error)
            need(error < 2e-13, 'exact or declared numerical check: error < 2e-13')
            need(abs(value) <= bound + 2e-13, 'exact or declared numerical check: abs(value) <= bound + 2e-13')
            cases += 1
    rows = []
    for depth in (22, 55, 96, 192):
        for k in sorted(set((0, depth // 4, int(P * depth), int(depth * math.log(2) / math.log(3))))):
            xi = 3 ** k % 2 ** depth
            value, bound = sparse(depth, xi)
            rows.append({'depth': depth, 'k': k, 'xi': str(xi), 'abs_H': abs(value), 'two_step_bound': bound, 'real_H': value.real, 'imag_H': value.imag})
    print(json.dumps({'FFT_recurrence_cases': cases, 'max_float_error': max_error, 'sparse_diagnostics': rows}, indent=2))
