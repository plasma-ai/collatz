"""Exact complete originals, tail certificates and literal profile characters."""

from __future__ import annotations

import math
import sys
from pathlib import Path

# Share the existing original evaluator, including every odd denominator.
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / 'evidence/util'))
from model import (
    P,
    Pricer,
    decode,
    fmpz_mat,
    l1,
    paid,
    phi_bits,
    poly_kernel_ok,
    window_ok,
)
from core import mono, require
from edges import gauss
from periodic import prefix_data

ASSETS = Path(__file__).resolve().parent.parent / 'assets'


def mask_bits(n, mask):
    require(0 <= mask < 1 << (3 * n - 1), 'local binary mask domain')
    bits = [0] * (9 * n + 2)
    for j in range(3 * n - 1):
        bits[6 * n + 1 + j] = (mask >> j) & 1
    return bits


def order(p):
    require(bool(p), 'order of a nonzero polynomial')
    return next(j for j in range(p.degree() + 1) if p[j])


def v2(x):
    x = abs(int(x))
    return (x & -x).bit_length() - 1 if x else math.inf


def tail_certificate(n, bits, row, values):
    """Return exact first valuation, later-term lower bound, input minimum."""
    c = prefix_data(bits)
    m = 9 * n + 1
    ex = {
        k: 8 * n * k + (m - k) * (m - k - 1) // 2 + c[m - k]
        for k in range(2 * n + 1)
        if values[k]
    }
    require(bool(ex), 'nonzero point row')
    top = max(ex.values())
    numerator = sum(values[k] * 8**e * 9 ** (top - e) for k, e in ex.items())
    first = v2(numerator) + 7 * m
    lower = min(
        v2(values[k])
        + 24 * n * k
        + 3 * ((m + 1 - k) * (m - k) // 2 + c[m + 1 - k])
        + 7 * (m + 1)
        for k in ex
    )
    bottom = min(v2(values[k]) + 3 * e + 7 * m for k, e in ex.items())
    return first, lower, bottom


def character(n, bits, row):
    ph = phi_bits(n, bits)
    a, b = bits[7 * n], bits[7 * n + 1]
    k = 2 * n if not a else (2 * n - 1 if b else 2 * n - 2)
    sign = 1 if not a else -1
    level = ph[1 - n] + a
    chi = sign * int(row[k][n * n - k * k // 4])
    require(poly_kernel_ok(n, ph, row), 'all character kernel equations')
    require(
        all(not p or order(p) + ph[n + 1 - j] >= level for j, p in enumerate(row)),
        'termwise character order',
    )
    actual = sum(
        int(p[level - ph[n + 1 - j]])
        for j, p in enumerate(row)
        if level >= ph[n + 1 - j]
    )
    require(actual == chi, 'three-case character identity')
    return chi, level


def symbolic_q(n, row, base=3):
    return sum(
        (
            base ** (2 * n - k) * 2**k * mono((8 * n + 2) * k) * p
            for k, p in enumerate(row)
            if p
        ),
        P([]),
    )


def actual_shift(n, row):
    return max(
        p.degree() - (4 * n * n + 4 * n * k - 3 * k * k) // 4
        for k, p in enumerate(row)
        if p
    )


def descend(n, row, base=3):
    out, previous = [], P([])
    for k in range(2 * n):
        quotient, remainder = divmod(base * previous - row[k], 2 * mono(8 * n + 2))
        require(not remainder, 'exact integral symbolic division')
        out.append(quotient)
        previous = quotient
    require(row[2 * n] == base * previous, 'last division equation')
    return out + [P([])]
