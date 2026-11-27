"""Exact modular rank for a bounded half-shift relation box and theta control."""

from __future__ import annotations

from fractions import Fraction as F

import flint

from .checks import require

P = 2147483647


def mod(x: F | int) -> int:
    """Reduce a rational with a unit denominator modulo the test prime."""
    x = F(x)
    require(x.denominator % P, 'x.denominator % P')
    return x.numerator * pow(x.denominator, -1, P) % P


def mul(a: list[int], b: list[int], N: int) -> list[int]:
    """Multiply formal series to the fixed coefficient cutoff."""
    c = [0] * N
    for i, x in enumerate(a):
        if x:
            for j in range(N - i):
                c[i + j] = (c[i + j] + x * b[j]) % P
    return c


def scan(s: F, theta: bool = False) -> dict[str, object]:
    """Reconstruct the specified finite relation box modulo the prime."""
    N = 128
    sm = mod(s)
    q = sm * sm % P
    f = [
        pow(q, k * (k - 1) // 2, P) * (1 if theta or k.bit_count() % 2 == 0 else -1) % P
        for k in range(N)
    ]
    shift = q if theta else sm
    g = [f[k] * pow(shift, k, P) % P for k in range(N)]
    if theta:
        require(
            all((f[k] - (1 if k == 0 else g[k - 1])) % P == 0 for k in range(N)),
            'all(((f[k] - (1 if k == 0 else g[k - 1])) % P == 0 for k in range(N)))',
        )
    exp = [(a, b) for a in range(4) for b in range(4 - a)]
    powers = {(0, 0): [1] + [0] * (N - 1)}
    cols = []
    for a, b in sorted(exp, key=sum):
        if a:
            powers[a, b] = mul(powers[a - 1, b], f, N)
        elif b:
            powers[a, b] = mul(powers[a, b - 1], g, N)
        for j in range(4):
            cols.append([0] * j + powers[a, b][: N - j])
    rank = flint.nmod_mat([[c[k] for c in cols] for k in range(N)], P).rank()
    require(rank == (22 if theta else 40), 'exact nonlinear box or theta-control rank')
    return {
        's': str(s),
        'theta': theta,
        'shift': 'q' if theta else 'sqrt(q)',
        'columns': 40,
        'rows': N,
        'rank': rank,
        'prime': P,
        'function_degree': 3,
        'coefficient_degree': 3,
    }


def replay() -> list[dict[str, object]]:
    """Check three half-shift boxes and the theta identity control."""
    records = [scan(F(2, 3)), scan(F(3, 5)), scan(F(2**20, 3**16)), scan(F(2, 3), True)]
    return records
