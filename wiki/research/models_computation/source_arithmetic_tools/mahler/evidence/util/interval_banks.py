"""Exact complete interval-bank normalization and finite twist checks."""

from __future__ import annotations

import math
from fractions import Fraction as F

from .checks import require


def eps(k: int) -> int:
    """Return the Thue bit at a nonnegative index."""
    return k.bit_count() % 2


def E(k: int) -> int:
    """Count Thue bits through the index."""
    return sum(eps(j) for j in range(k + 1))


def A(k: int) -> int:
    """Return the exact binary deposit exponent."""
    return 5 * k * (k - 1) + 38 * k + E(k)


def B(k: int) -> int:
    """Return the exact ternary deposit exponent."""
    return 4 * k * (k - 1) + 30 * k + 15 + E(k)


def N(k: int) -> int:
    """Return the undivided two-exponential numerator."""
    return 7 * 2 ** (5 * k + 28) - 51 * 3 ** (3 * k + 15)


def v2(x: int) -> int:
    """Value a nonzero integer at two."""
    require(x, 'x')
    return (abs(x) & -abs(x)).bit_length() - 1


def remove(x: int, primes: list[int]) -> int:
    """Remove exactly the specified prime factors."""
    x = abs(x)
    require(x, 'x')
    for p in primes:
        while x % p == 0:
            x //= p
    return x


def xi_residue(precision: int) -> int:
    """Compute the complete source residue with a tail cutoff."""
    mod = 1 << precision
    s, k = (0, 0)
    while A(k) + 11 < precision:
        s = (s + pow(2, A(k), mod) * pow(3, -B(k), mod) * N(k)) % mod
        k += 1
    return (
        (-35 - 2**11 * pow(3, -7, mod) * s * pow(5, -1, mod)) * pow(27, -1, mod) % mod
    )


def X(k: int, M: int | F) -> int | F:
    """Evaluate the full cleared original head."""
    return 5 * 3 ** (B(k) + 7) * (27 * M + 35) + sum(
        2 ** (A(j) + 11) * 3 ** (B(k) - B(j)) * N(j) for j in range(k)
    )


def bank(J: int, K: int, M: int) -> list[int]:
    """Retain both complete endpoints and every internal term."""
    vals = [3 ** (B(K) - B(J)) * X(J, M)]
    for k in range(J, K):
        vals.extend(
            [
                7 * 2 ** (A(k) + 5 * k + 39) * 3 ** (B(K) - B(k)),
                -51 * 2 ** (A(k) + 11) * 3 ** (B(K) - B(k) + 3 * k + 15),
            ]
        )
    vals.append(-X(K, M))
    return vals


def replay() -> dict[str, object]:
    """Check all retained interval shapes and exact price bounds."""
    S = [2, 3, 7, 17]
    records = []
    for K in range(2, 13):
        M = xi_residue(A(K) + 12)
        require(M > 0, 'M > 0')
        for j in range(1, K + 1):
            require(v2(X(j, M)) == A(j) + 11, 'v2(X(j, M)) == A(j) + 11')
            e = B(j) - B(j - 1)
            raw = [5 * 3 ** (B(j) + 7) * (27 * M + 35)]
            for k in range(j):
                raw.extend(
                    [
                        7 * 2 ** (A(k) + 5 * k + 39) * 3 ** (B(j) - B(k)),
                        -51 * 2 ** (A(k) + 11) * 3 ** (B(j) - B(k) + 3 * k + 15),
                    ]
                )
            raw.append(-X(j, M))
            require(
                math.gcd(*raw) == 2**11 * 3**e, 'math.gcd(*raw) == 2 ** 11 * 3 ** e'
            )
            require(max(map(abs, raw)) == X(j, M), 'max(map(abs, raw)) == X(j, M)')
            H = X(j, M) // (2**11 * 3**e)
            require(
                remove(X(j, M), S) <= H // 2 ** A(j),
                'remove(X(j, M), S) <= H // 2 ** A(j)',
            )
        for J in range(1, K):
            vals = bank(J, K, M)
            require(sum(vals) == 0 and all(vals), 'sum(vals) == 0 and all(vals)')
            g = 2 ** (A(J) + 11) * 3 ** (B(K) - B(K - 1))
            require(math.gcd(*vals) == g, 'math.gcd(*vals) == g')
            xx = [v // g for v in vals]
            require(math.gcd(*xx) == 1, 'math.gcd(*xx) == 1')
            H = max(map(abs, xx))
            require(X(K, M) // g == H, 'H == X(K, M) // g')
            mass = math.prod(remove(x, S) for x in xx)
            HJ = X(J, M) // (2**11 * 3 ** (B(J) - B(J - 1)))
            HK = X(K, M) // (2**11 * 3 ** (B(K) - B(K - 1)))
            require(HK // 2 ** A(J) == H, 'H == HK // 2 ** A(J)')
            require(
                mass <= F(HJ * HK, 2 ** (A(J) + A(K))),
                'mass <= F(HJ * HK, 2 ** (A(J) + A(K)))',
            )
            require(F(mass, H) <= F(HJ, 2 ** A(K)), 'F(mass, H) <= F(HJ, 2 ** A(K))')
            if K - J <= 4:
                sums = [0]
                for x in xx:
                    sums += [s + x for s in sums]
                require(
                    sum(s == 0 for s in sums) == 2, 'sum((s == 0 for s in sums)) == 2'
                )
            records.append(
                {
                    'J': J,
                    'K': K,
                    'm': len(xx),
                    'M_bits': M.bit_length(),
                    'primitive_height_bits': H.bit_length(),
                    'mass_bits': mass.bit_length(),
                }
            )
    L = F(198, 125)
    require(3**125 > 2**198, '3 ** 125 > 2 ** 198')
    a = 4 * L - 5
    b0 = F(67, 2) - F(37, 2) * L
    p2 = 10 - F(45, 2) * L + 25 / a
    p1 = F(135, 2) + 45 * L + 5 * b0 / a
    p0 = 12 + L / 2 + b0 * b0 / (4 * a)
    require(
        p2 < 0 and 2 * p2 * 23 + p1 < 0 and (p2 * 23**2 + p1 * 23 + p0 < 0),
        'p2 < 0 and 2 * p2 * 23 + p1 < 0 and (p2 * 23 ** 2 + p1 * 23 + p0 < 0)',
    )
    bits = [eps(k) for k in range(2048)]
    for n in range(3, 65):
        for start in range(1024):
            ones = sum(bits[start : start + n])
            require(
                min(ones, n - ones) >= (n - 1) // 2,
                'min(ones, n - ones) >= (n - 1) // 2',
            )
    out = {
        'interval_banks': len(records),
        'records': records,
        'ts_polynomial': [str(p2), str(p1), str(p0)],
        'ts_at_23': str(p2 * 23**2 + p1 * 23 + p0),
        'L': math.log2(3),
        'rho': 5 / (4 * math.log2(3)),
        'C_critical_zero': 5 * math.log2(3) / (4 * math.log2(3) - 5),
    }
    return out
