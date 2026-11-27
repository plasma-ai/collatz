"""Exact actual-numerator recurrence, radical and positive finite windows."""

from __future__ import annotations

import math
from fractions import Fraction as F

import flint

from .checks import require
from .interval_banks import A, B, N, X, eps, xi_residue


def nh(k: int) -> int:
    """Divide the complete numerator by its fixed factor five."""
    require(N(k) % 5 == 0, 'N(k) % 5 == 0')
    return N(k) // 5


def da(k: int) -> int:
    """Return the next binary exponent increment."""
    return A(k + 1) - A(k)


def db(k: int) -> int:
    """Return the last ternary exponent increment."""
    return B(k) - B(k - 1)


def carry(k: int, M: int) -> F:
    """Evaluate one complete rational carry at the same original."""
    return F(X(k, M), 5 * 2 ** (A(k) + 11) * 3 ** db(k))


def fq(x: F | int) -> flint.fmpq:
    """Convert a rational to an exact Flint value."""
    x = F(x)
    return flint.fmpq(x.numerator, x.denominator)


def replay() -> dict[str, object]:
    """Check the actual recurrence and positive radical windows."""
    records = []
    for k in range(1, 65):
        require(da(k) == 10 * k + 38 + eps(k + 1), 'da(k) == 10 * k + 38 + eps(k + 1)')
        require(db(k) == 8 * k + 22 + eps(k), 'db(k) == 8 * k + 22 + eps(k)')
        require(
            nh(k + 2) == 59 * nh(k + 1) - 864 * nh(k),
            'nh(k + 2) == 59 * nh(k + 1) - 864 * nh(k)',
        )
        require(math.gcd(nh(k), nh(k + 1)) == 1, 'math.gcd(nh(k), nh(k + 1)) == 1')
        require(
            nh(k + 1) ** 2 - nh(k) * nh(k + 2) == 119 * 2**28 * 3**16 * 864**k,
            'nh(k + 1) ** 2 - nh(k) * nh(k + 2) == 119 * 2 ** 28 * 3 ** 16 * 864 ** k',
        )
    for k in (1, 2, 4, 8, 16, 32):
        coeff = []
        for j in range(k, k + 4):
            intercept = carry(j, 0)
            slope = carry(j, 1) - intercept
            require(
                slope == F(27 * 3 ** (B(j - 1) + 7), 2 ** (A(j) + 11)),
                'slope == F(27 * 3 ** (B(j - 1) + 7), 2 ** (A(j) + 11))',
            )
            coeff.append((slope, intercept))
        lm = []
        for i in range(3):
            row = [0] * 4
            row[i] = -(3 ** db(k + i))
            row[i + 1] = 2 ** da(k + i)
            lm.append(row)
            require(
                sum((x * c[0] for x, c in zip(row, coeff))) == 0,
                'sum((x * c[0] for x, c in zip(row, coeff))) == 0',
            )
            require(
                sum((x * c[1] for x, c in zip(row, coeff))) == nh(k + i),
                'sum((x * c[1] for x, c in zip(row, coeff))) == nh(k + i)',
            )
        LL = flint.fmpq_mat([[fq(x) for x in row] for row in lm])
        CC = flint.fmpq_mat([[0, 0, fq(F(-1, 2))], [0, 1, 0], [fq(F(-1, 2)), 0, 0]])
        QQ = LL.transpose() * CC * LL
        require(LL.rank() == QQ.rank() == 3, 'LL.rank() == QQ.rank() == 3')
        slopevec = flint.fmpq_mat([[fq(c[0])] for c in coeff])
        require(
            all(x == 0 for x in (QQ * slopevec).entries()),
            'all((x == 0 for x in (QQ * slopevec).entries()))',
        )
        primitive = [F(c[0], coeff[0][0]) for c in coeff]
        den = math.lcm(*(x.denominator for x in primitive))
        primitive = [int(x * den) for x in primitive]
        gcd = math.gcd(*primitive)
        primitive = [x // gcd for x in primitive]
        precision = A(k + 3) + 12
        M0 = xi_residue(precision)
        require(M0 > 0, 'M0 > 0')
        for shift in (0, 1, 7):
            M = M0 + shift * 2**precision
            tt = [carry(j, M) for j in range(k, k + 4)]
            require(
                all(
                    t.denominator == 1 and t > 0 and int(t) % 2 and int(t) % 3
                    for t in tt
                ),
                'all((t.denominator == 1 and t > 0 and int(t) % 2 and int(t) % 3 for t in tt))',
            )
            tt = list(map(int, tt))
            require(
                math.gcd(*tt[:3]) == math.gcd(*tt[1:]) == 1,
                'math.gcd(*tt[:3]) == math.gcd(*tt[1:]) == 1',
            )
            require(
                math.gcd(tt[0], tt[1]) and nh(k) % math.gcd(tt[0], tt[1]) == 0,
                'math.gcd(tt[0], tt[1]) and nh(k) % math.gcd(tt[0], tt[1]) == 0',
            )
            ls = [sum((x * t for x, t in zip(row, tt))) for row in lm]
            require(
                ls == [nh(j) for j in range(k, k + 3)],
                'ls == [nh(j) for j in range(k, k + 3)]',
            )
            require(
                ls[1] ** 2 - ls[0] * ls[2] == 119 * 2**28 * 3**16 * 864**k,
                'ls[1] ** 2 - ls[0] * ls[2] == 119 * 2 ** 28 * 3 ** 16 * 864 ** k',
            )
            records.append(
                {
                    'k': k,
                    'shift': shift,
                    'precision': precision,
                    'M_bits': M.bit_length(),
                    'carry_max_bits': max(t.bit_length() for t in tt),
                    'primitive_radical_height_bits': max(primitive).bit_length(),
                }
            )
    out = {
        'numerator_checks': 64,
        'integer_windows': records,
        'conclusion': 'The rank-three quadratic form has the entire original coefficient vector in its radical; fixed-window integer points have unbounded original height.',
    }
    return out
