"""Exploratory first-passage test functions from the conditional density proof.

C(r)=q sum_{M in D_x intersect I_x, M=r mod q} f(Pass_x M)/M,
f(e)=exp(2 pi i v e / 3^(k+m)).  This tests the proposed Fourier avoidance
of short multiplicative lines by bounded endpoint tests.  It is not a test
of the unknown bad basin, or a large-scale theorem.
"""

import json
import math
from pathlib import Path
import numpy as np


def test(x, k, m):
    mu = math.log(4 / 3)
    delta = mu / 4
    low = math.ceil(x * math.exp((mu - delta) * m))
    high = math.floor(x * math.exp((mu + delta) * m))
    start = np.arange(low | 1, high + 1, 2, dtype=np.int64)
    current = start.copy()
    live = np.ones(start.size, dtype=bool)
    for step in range(1, m + 1):
        current = 3 * current + 1
        even = current & 1 == 0
        while even.any():
            current[even] //= 2
            even = current & 1 == 0
        if step < m:
            live &= current > x
    keep = live & (current <= x)
    start = start[keep]
    end = current[keep]
    q = 3**k
    q_out = 3 ** (k + m)
    K = int(k * math.log2(3)) - 3
    v = pow(2, K + 2 * m, q_out)
    test_value = np.exp(2j * np.pi * (v * end % q_out) / q_out)
    C = np.zeros(q, dtype=complex)
    np.add.at(C, start % q, q * test_value / start)
    transform = np.fft.fft(C) / q
    energy = np.abs(transform) ** 2
    positions = np.arange(q)
    primitive = positions % 3 != 0
    band = sorted({v * pow(2, -A, q) % q for A in range(m, 4 * m + 13)})
    peak = int(positions[primitive][energy[primitive].argmax()])
    return {
        'x': x,
        'k': k,
        'm': m,
        'K': K,
        'v': v,
        'points': int(start.size),
        'max_abs_C': float(np.abs(C).max()),
        'band_positions': band,
        'band_size': len(band),
        'band_uniform_share': len(band) / int(primitive.sum()),
        'band_primitive_energy_share': float(
            energy[band].sum() / energy[primitive].sum()
        ),
        'primitive_energy': float(energy[primitive].sum()),
        'nonprimitive_energy': float(energy[~primitive].sum()),
        'peak_frequency': peak,
        'peak_amplitude': float(abs(transform[peak])),
        'target_frequency': pow(2, K, q),
        'target_amplitude': float(abs(transform[pow(2, K, q)])),
    }


def isolation_test(x=1000000, k=6):
    """Actual one-step endpoints near x isolate exactly the a=2 branch."""
    mu = math.log(4 / 3)
    lo = math.exp(3 * mu / 4)
    hi = math.exp(5 * mu / 4)
    q = 3**k
    M = np.arange(math.ceil(lo * x) | 1, math.floor(hi * x) + 1, 2, dtype=np.int64)
    E = 3 * M + 1
    A = np.zeros(M.size, dtype=np.int64)
    even = E & 1 == 0
    while even.any():
        E[even] //= 2
        A[even] += 1
        even = E & 1 == 0
    chosen = (E > (3 * lo * x - 1) / 4) & (E <= x) & (E % 3 == 1)
    if not np.all(A[chosen] == 2):
        raise ArithmeticError('Failed finite obligation: np.all(A[chosen] == 2)')
    weights = np.zeros(q)
    np.add.at(weights, M[chosen] % q, q / M[chosen])
    error = float(np.max(np.abs(weights - mu / 32)))
    if not error <= 3 * q / x:
        raise ArithmeticError('Failed finite obligation: error <= 3 * q / x')
    return {
        'x': x,
        'k': k,
        'isolated_valuation': 2,
        'limiting_multiplier': mu / 32,
        'max_weight_error': error,
        'simple_error_bound': 3 * q / x,
    }
