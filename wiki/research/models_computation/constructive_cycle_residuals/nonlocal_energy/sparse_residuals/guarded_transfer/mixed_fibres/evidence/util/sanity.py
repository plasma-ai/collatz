"""Replay native controls, the calibrated literal identities and the shadow.

These are author checks; they do not certify a universal source supplier.
"""

from common import HERE, ROOT, WORD, require

from fractions import Fraction
import json
import os
from pathlib import Path
import sys
from chan import channels, gmpy2, mpz
from binary_channel import complete_orbit, visits
from screen_fast import compose


def source(w, p, c):
    D = (mpz(1) << sum(w)) - mpz(p) ** len(w)
    rho = mpz(0)
    E = 0
    for e in w:
        rho = p * rho + (mpz(1) << E)
        E += e
    rho *= c
    first = rho
    vals = []
    for i, e in enumerate(w):
        vals.append(rho)
        numerator = p * rho + c * D
        require('sanity: numerator % (1 << e) == 0', numerator % (1 << e) == 0)
        rho = numerator >> e
    require('sanity: rho == first', rho == first)
    for i in range(len(w)):
        if w[i - 1] > 1:
            k = 1
            while w[(i + k - 1) % len(w)] == 1:
                k += 1
            numerator = (p - 2) * vals[i] + c * D
            require('sanity: numerator % (1 << k) == 0', numerator % (1 << k) == 0)
            vals.append(numerator >> k)
    if D < 0:
        D = -D
        vals = [-N for N in vals]
    require(
        'sanity: all((N > 0 and N % 2 for N in vals))',
        all((N > 0 and N % 2 for N in vals)),
    )
    return (D, vals)


def controls():
    out = []
    for label, w, p, c in [
        ('3minus5', [1, 2], 3, -1),
        ('3minus17', [1, 1, 1, 2, 1, 1, 4], 3, -1),
        ('5plus13', [1, 1, 5], 5, 1),
        ('5plus17', [1, 3, 3], 5, 1),
        ('terminal', [2], 3, 1),
    ]:
        for repetitions in (1, 2, 3, 5, 8, 20):
            D, vals = source(w * repetitions, p, c)
            checked = zero = 0
            for N in vals:
                require('sanity: N % D == 0', N % D == 0)
                for eps in (1, -1):
                    B = abs(N - eps * D)
                    if B == 0:
                        zero += 1
                        continue
                    B, b = gmpy2.remove(B, 2)
                    H, s = gmpy2.remove(B, p)
                    require('sanity: H % D == 0', H % D == 0)
                    eta = int(H // D)
                    for base, guard in ((p, 2), (2, p)):
                        orbit = complete_orbit(1, eta, base, guard)
                        require(
                            'sanity: min(map(abs, orbit)) == 1',
                            min(map(abs, orbit)) == 1,
                        )
                        M = guard * H
                        inverse = gmpy2.invert(mpz(base), M)
                        for j, h in enumerate(orbit):
                            actual = D * pow(inverse, j, M) % M
                            if 2 * actual > M:
                                actual -= M
                            require(
                                'sanity: actual == D * h and abs(actual) >= D',
                                actual == D * h and abs(actual) >= D,
                            )
                        checked += 1
            out.append(
                dict(
                    label=label,
                    repetitions=repetitions,
                    channels_checked=checked,
                    zero_shifts=zero,
                    full_D_bits=D.bit_length(),
                )
            )
    return out
