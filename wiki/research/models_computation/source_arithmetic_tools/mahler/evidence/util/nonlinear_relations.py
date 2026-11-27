"""Exact modular certificates for bounded scalar nonlinear relation boxes.

Full rank excludes rational formal relations in the specified box only.
Known theta and odd-half equations calibrate the rank-deficient controls.
"""

from __future__ import annotations

import itertools
from fractions import Fraction as F

import flint

from .checks import require
from .quadratic import C0, C1, Z0, Z1, Q, R, heads, thue

prime = 2147483647


def residue(x: F | int) -> int:
    """Reduce a rational coefficient at a good prime."""
    x = F(x)
    if x.denominator % prime == 0:
        raise ArithmeticError('bad reduction denominator')
    return x.numerator * pow(x.denominator, -1, prime) % prime


QQ = Q**4
qq = residue(QQ)
alpha = [R * Q * z * z for z in (Z0, Z1)]
beta = [Q**2 * a for a in alpha]
aa = [residue(a) for a in alpha]
bb = [residue(b) for b in beta]
cc = [residue(c) for c in (C0, C1)]
zz = [residue(R * z) for z in (Z0, Z1)]
inv6 = pow(6, -1, prime)


def convolution(v: list[int], w: list[int], h: int) -> list[int]:
    """Multiply two truncated series over the specified prime field."""
    out = [0] * h
    for i, a in enumerate(v):
        if a:
            for j, b in enumerate(w[: h - i]):
                out[i + j] = (out[i + j] + a * b) % prime
    return out


def exponents(variables: int, degree: int):
    """Enumerate every exponent tuple in the total-degree box."""
    for e in itertools.product(range(degree + 1), repeat=variables):
        if sum(e) <= degree:
            yield e


def series(kind: str, h: int) -> list[int]:
    """Construct the full, twisted, odd or theta coefficient prefix."""
    result = []
    for k in range(h):
        gauss = pow(qq, k * (k - 1) // 2, prime)
        sign = 1 if k.bit_count() % 2 == 0 else -1
        if kind == 'full':
            g = sum(
                cc[i]
                * (
                    (5 + sign) * inv6 * pow(aa[i], k, prime)
                    + zz[i] * pow(bb[i], k, prime)
                )
                for i in (0, 1)
            )
        elif kind == 'twisted':
            g = sum(cc[i] * sign * pow(aa[i], k, prime) for i in (0, 1))
        elif kind == 'odd':
            g = sum(cc[i] * zz[i] * pow(bb[i], k, prime) for i in (0, 1))
        elif kind == 'theta':
            g = pow(bb[0], k, prime)
        else:
            raise ArithmeticError('kind')
        result.append(gauss * g % prime)
    return result


def scan(kind: str, order: int, degree: int, coeff_degree: int) -> dict[str, int | str]:
    """Build every monomial column and compute its exact modular rank."""
    ee = list(exponents(order + 1, degree))
    cols = len(ee) * (coeff_degree + 1)
    h = 3 * cols + 8
    data = series(kind, h)
    shifts = [
        [x * pow(qq, j * k, prime) % prime for k, x in enumerate(data)]
        for j in range(order + 1)
    ]
    powers = {tuple([0] * (order + 1)): [1] + [0] * (h - 1)}
    for e in sorted(ee, key=sum):
        if not sum(e):
            continue
        j = next(i for i, a in enumerate(e) if a)
        lower = list(e)
        lower[j] -= 1
        powers[e] = convolution(powers[tuple(lower)], shifts[j], h)
    columns = []
    labels = []
    for e in ee:
        for s in range(coeff_degree + 1):
            columns.append([0] * s + powers[e][: h - s])
            labels.append([s, list(e)])
    mat = flint.nmod_mat([[col[k] for col in columns] for k in range(h)], prime)
    rank = mat.rank()
    if kind in ('full', 'twisted'):
        require(rank == cols, 'complete nonlinear relation box has full column rank')
    if kind == 'theta' and order >= 1 and coeff_degree >= 1 and rank == cols:
        raise ArithmeticError('known theta control relation lost')
    if kind == 'odd' and order >= 2 and coeff_degree >= 2 and rank == cols:
        raise ArithmeticError('known odd control relation lost')
    rec = {
        'kind': kind,
        'order': order,
        'total_function_degree': degree,
        'coefficient_degree': coeff_degree,
        'columns': cols,
        'horizon': h,
        'rank': rank,
        'nullity': cols - rank,
        'prime': prime,
    }
    return rec


def replay() -> list[dict[str, int | str]]:
    """Check full-source boxes and rank-deficient known-equation controls."""
    require(flint.fmpz(prime).is_prime(), 'nonlinear reduction modulus is prime')
    # Verify the explicit inhomogeneous odd recurrence before using the scanner.
    _, partial = heads(thue(82), 80)
    if series('full', 40) != [
        residue(partial[2 * k + 2] - partial[2 * k]) for k in range(40)
    ]:
        raise ArithmeticError('complete original formal coefficients')
    bs = series('odd', 40)
    b0, b1 = bb
    for k in range(40):
        value = bs[k]
        if k >= 1:
            value -= (b0 + b1) * pow(qq, k - 1, prime) * bs[k - 1]
        if k >= 2:
            value += b0 * b1 * qq * pow(qq, 2 * (k - 2), prime) * bs[k - 2]
        rhs = (
            (cc[0] * zz[0] + cc[1] * zz[1])
            if k == 0
            else (-(cc[0] * zz[0] * b1 + cc[1] * zz[1] * b0) if k == 1 else 0)
        )
        if (value - rhs) % prime:
            raise ArithmeticError('odd functional identity')

    records = [
        scan('full', *args)
        for args in [(1, 2, 2), (2, 2, 3), (3, 2, 3), (1, 3, 3), (2, 3, 3), (3, 3, 3)]
    ]
    for kind, args in [
        ('twisted', (2, 3, 3)),
        ('theta', (1, 2, 2)),
        ('odd', (2, 2, 3)),
    ]:
        records.append(scan(kind, *args))
    require(
        [(x['columns'], x['horizon'], x['rank']) for x in records]
        == [
            (18, 62, 18),
            (40, 128, 40),
            (60, 188, 60),
            (40, 128, 40),
            (80, 248, 80),
            (140, 428, 140),
            (80, 248, 80),
            (18, 62, 12),
            (40, 128, 32),
        ],
        'entire nonlinear scan domain and control ranks',
    )
    return records
