"""Exact original-clock price for the three-cluster theorem.

Full integer powers are recomputed; no cached logarithm certifies the price.
"""
from fractions import Fraction as F

from .checks import need


def run():
    d, k = 16785921, 10590737
    q = 1 << d
    p = pow(3, k)
    gap = p - q
    L = 3
    J1 = J2 = 2184 * L
    need(0 < 1000 * (J1 + J2) * gap <= q, 'three-cluster near-return price')
    V = (20 * q + gap - 1) // gap
    U = L * V
    H, h = 1, 0
    while H < 60 * U:
        H *= 3
        h += 1
    beta = F(7, 9)**6 + F(1, 20) + F(45, 1000)
    phase = beta + F(3 * U, H)
    need(beta < F(1, 3) and phase < F(2, 5), 'three-cluster paid bounds')
    need(V == 382405366 and U == 1147216098 and h == 23,
         'three-cluster stated window and refinement')
    need(str(phase) == '738364837457/2092070640600', 'three-cluster phase price')
    return {'support': [0, d, 2*d], 'near_return': [d, k], 'L': L,
            'J1': J1, 'J2': J2, 'V': V, 'U': U, 'h': h, 'H': H,
            'paid_beta': str(beta), 'phase_upper': str(phase),
            'scope': 'Exact price; the written comparison proves all offsets.'}
