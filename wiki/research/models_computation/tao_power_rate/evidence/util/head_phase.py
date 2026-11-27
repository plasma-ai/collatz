"""Finite full-frequency census of the actual head/tail mass-phase split.

All residue arithmetic is exact; complex sums and extrema are exploratory
floats. No finite census or sampled size twists are a uniform certificate.
"""

import json
import math
from pathlib import Path
import numpy as np
from scipy.signal import lfilter


def laws(nmax, tau):
    values = [np.ones(1, dtype=complex)]
    z = np.exp(1j * tau)
    for n in range(1, nmax + 1):
        q = 3**n
        new = np.zeros(q, dtype=complex)
        base = 1 + 3 * np.arange(q // 3, dtype=np.int64)
        inv = pow(2, -1, q)
        c = 1
        weight = 1.0 + 0j
        for _ in range(90):
            c = c * inv % q
            weight *= z / 2
            np.add.at(new, c * base % q, weight * values[-1])
        values.append(new)
    return values


def scan(n, k, tau, distributions):
    q = 3**n
    N = n - k
    qN = 3**N
    period = 2 * 3 ** (N - 1)
    H = 5 * n + 64
    xi = np.arange(1, q, dtype=np.int64)
    xi = xi[xi % 3 != 0]
    inv_powers = np.array([pow(2, -a, q) for a in range(H + 1)], dtype=np.int64)
    residue = xi[:, None] * inv_powers[None, :] % q
    c = np.zeros(residue.shape, dtype=complex)
    c[:, 0] = 1
    qj = q
    z = np.exp(1j * tau) / 2
    for _ in range(k):
        c = lfilter([0, z], [1, -z], c, axis=1)
        c *= np.exp(-2j * np.pi * (residue % qj) / qj)
        qj //= 3
    p = np.array(
        [math.comb(a - 1, k - 1) * 2.0 ** (-a) if a >= k else 0.0 for a in range(H + 1)]
    )
    if period <= H:
        C = np.stack([c[:, r::period].sum(axis=1) for r in range(period)], axis=1)
        P = np.array([p[r::period].sum() for r in range(period)])
        lookup = residue[:, :period] % qN
    else:
        C, P, lookup = (c, p, residue % qN)
    g = np.fft.fft(distributions[N])[lookup]
    phi = (C * g).sum(axis=1)
    expected = np.fft.fft(distributions[n])[xi]
    error = float(np.max(np.abs(phi - expected)))
    if not error < 5e-13:
        raise ArithmeticError('Failed finite obligation: error < 5e-13')
    B = (np.abs(C) * np.abs(g)).sum(axis=1)
    U = (P[None, :] * np.abs(g)).sum(axis=1)
    actual = np.abs(phi)
    top = []
    for j in np.argsort(B)[-6:][::-1]:
        representative = int(xi[j])
        if representative > q // 2:
            representative -= q
        core = abs(representative)
        valuation = (core & -core).bit_length() - 1
        top.append(
            {
                'xi': int(xi[j]),
                'centered': representative,
                'odd_core': core >> valuation,
                'dyadic_exponent': valuation,
                'phi': float(actual[j]),
                'B': float(B[j]),
                'U': float(U[j]),
                'head_retention': float(B[j] / U[j]),
                'coherence': float(actual[j] / B[j]),
            }
        )
    return {
        'n': n,
        'k': k,
        'tau': tau,
        'frequencies': int(xi.size),
        'max_phi': float(actual.max()),
        'max_B': float(B.max()),
        'max_U': float(U.max()),
        'composition_error': error,
        'top_B': top,
    }
