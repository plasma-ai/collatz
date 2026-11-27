"""Triangular Gaussian auxiliaries and original-seed transport."""

from __future__ import annotations

import math
from typing import Any

import flint

from . import common


def qbinom_row(m: Any) -> Any:
    """Reconstruct and check qbinom row."""
    row = [flint.fmpz_poly([1])]
    for size in range(1, m + 1):
        new = []
        for j in range(size + 1):
            left = row[j] if j < size else flint.fmpz_poly([])
            right = row[j - 1].left_shift(size - j) if j else flint.fmpz_poly([])
            new.append(left + right)
        row = new
    return row


def pade(r: Any, m: Any) -> Any:
    """Reconstruct and check pade."""
    row = qbinom_row(m)
    A, B = (flint.fmpz_poly([]), flint.fmpz_poly([]))
    for j in range(m + 1):
        term = row[j].left_shift((r + 1) * j) * (-2) ** j
        A += term
        for k in range(r - j + 1):
            B += term.left_shift(k * (k + 1) // 2) * 2**k
    L = (r * (r + 1) + m * (m + 1)) // 2
    T = (r + 1) * (r + 2) // 2 + m * (r + 1) + r + m + 1
    if max(A.degree(), B.degree()) != L:
        raise AssertionError(('degree', r, m, A.degree(), B.degree(), L))
    return (A, B, L, T)


def eval_clear(poly: Any, L: Any, p: Any) -> Any:
    """Reconstruct and check eval clear."""
    return sum((int(c) * 2**k * p ** (L - k) for k, c in enumerate(poly)))


def triangular_g_mod(P: Any, p: Any = 3) -> Any:
    """Reconstruct and check triangular g mod."""
    mod = 1 << P
    q = 2 * pow(p, -1, mod) % mod
    out, n = (0, 0)
    while n * (n + 1) // 2 + n < P:
        out += (1 << n) * pow(q, n * (n + 1) // 2, mod)
        n += 1
    return out % mod


def prefix(x0: Any) -> Any:
    """Reconstruct and check prefix."""
    x, bits = (x0, [])
    while x != 1:
        bits.append(x & 1)
        x = (3 * x + 1) // 2 if x & 1 else x // 2
    t, o, B = (0, 0, 0)
    for bit in bits:
        if bit:
            B *= 3
            o += 1
        else:
            B += 1 << t
        t += 1
    if 3**o * (x0 + 1) + B != (1 << t) * 2:
        raise AssertionError('affine prefix mismatch')
    return (t, o, B)


def floor_bits(a: Any, b: Any, T: Any) -> Any:
    """Reconstruct and check floor bits."""
    return T + math.log2(common.odd_part(math.gcd(a, b))) - math.log2(abs(a) + abs(b))


def examples() -> Any:
    """Reconstruct and check examples."""
    t, o, Bprefix = prefix(670617279)
    rows = []
    for p in [3, 5]:
        for k in [1, 2, 3, 4, 6, 10, 20]:
            r, m = (3 * k, 2 * k)
            gaussian = qbinom_row(m)
            for n in range(r + 1, r + m + 1):
                coefficient = flint.fmpz_poly([])
                for j, g in enumerate(gaussian):
                    exponent = (r + 1) * j + (n - j) * (n - j + 1) // 2
                    coefficient += g.left_shift(exponent) * (-1) ** j
                if coefficient:
                    raise AssertionError('formal Gaussian zero window failed')
            A, B, L, T = pade(r, m)
            a, b = (eval_clear(A, L, p), eval_clear(B, L, p))
            P = T + 100
            residual = (a * triangular_g_mod(P, p) - b) % (1 << P)
            actual = common.v2(residual)
            if actual != T or a <= 0 or b <= a:
                raise AssertionError(('bad certificate', p, k, T, actual, a > 0, b > a))
            tail_pair = [2 * a, b - a]
            row = {
                'p': p,
                'k': k,
                'r': r,
                'm': m,
                'L': L,
                'T': T,
                'tail_Q_bits': floor_bits(*tail_pair, T),
            }
            if p == 3:
                pair = [
                    3**o * tail_pair[0],
                    Bprefix * tail_pair[0] + (1 << t) * tail_pair[1],
                ]
                row['prefix_Q_bits'] = floor_bits(*pair, T + t)
                mod = 1 << P + t
                g = triangular_g_mod(P + t + 1)
                tail_alpha = (1 - g) // 2 % mod
                alpha = ((1 << t) * tail_alpha - Bprefix) * pow(3**o, -1, mod) % mod
                if (pair[0] * alpha + pair[1]) % (1 << T + t):
                    raise AssertionError('transport divisibility')
                if alpha % (1 << t) != 670617280:
                    raise AssertionError('original prefix')
                n0 = alpha % (1 << T + t) or 1 << T + t
                if (1 << T + t) * common.odd_part(math.gcd(*pair)) > n0 * sum(pair):
                    raise AssertionError('residue ceiling')
                row['prefix_residue_bits'] = n0.bit_length()
            rows.append(row)
    return rows
