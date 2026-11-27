"""Positive-tail coherent packet: exact Fourier formula, no 3**k arrays.

Tests a universal entropy-contraction proposal on artificial positive tails,
not on the actual Syracuse tail. The head distribution is the actual geometric
word, truncated at total height 30. The full-versus-truncated relative-energy
error is bounded using its exact omitted mass; floating error is not certified.
"""

import math

import numpy as np

from .posterior import HCAP, heads


def packet(m, k):
    start, length = (k // 4, k // 4)
    n = k + m
    coarse = 3**m
    if not 2 ** (start + length - 1 + HCAP) < (3**k - 1) / 2:
        raise ArithmeticError(
            "Finite mathematical check failed: 2 ** (start + length - 1 + HCAP) < (3 ** k - 1) / 2"
        )
    coefficients = np.zeros((coarse, start + length + HCAP + 1), complex)
    coarse_mass = np.zeros(coarse)
    for h, numerator in heads(m):
        p = 2.0 ** (-h)
        c = numerator * pow(2, -h, coarse) % coarse
        coarse_mass[c] += p
        for s in range(start, start + length):
            phase = 2**s * (2**h * c - numerator) / 3**n
            coefficients[c, s + h] += p * np.exp(2j * np.pi * phase)
    mass = coarse_mass.sum()
    active = coarse_mass > 0
    ratio = float(
        (np.abs(coefficients[active]) ** 2 / coarse_mass[active, None]).sum()
        / (length * mass)
    )
    tail = sum(math.comb(HCAP, j) for j in range(m)) / 2**HCAP
    record = {
        "m": m,
        "k": k,
        "packet_length": length,
        "retained_head_mass": float(mass),
        "energy_output_over_input": ratio,
        "omitted_head_probability": tail,
        "crude_relative_pair_error": 64 * length * tail,
    }
    return record
