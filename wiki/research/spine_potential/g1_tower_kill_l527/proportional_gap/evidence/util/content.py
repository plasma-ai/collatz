"""Checks for the period-ten formal-q divisor, including negative indices."""

from __future__ import annotations
import json
from flint import fmpq


def vp(x, p):
    x = abs(int(x))
    if x == 0:
        return None
    low, high = (0, 1)
    while x % p**high == 0:
        low, high = (high, 2 * high)
    while high - low > 1:
        middle = (low + high) // 2
        if x % p**middle == 0:
            low = middle
        else:
            high = middle
    return low


def gaps(i):
    return (3 * (11 + i) + 9) // 10


def two_sided(a, eta, lower, upper):
    q = fmpq(a, 2)
    A, B = ({0: fmpq(1024)}, {0: fmpq(0)})
    for i in range(upper):
        multiplier = q ** (10 + i) / fmpq(2) ** gaps(i)
        source = eta * (1 - fmpq(2) ** (-gaps(i)))
        A[i + 1], B[i + 1] = (multiplier * A[i], multiplier * B[i] + source)
    for i in range(-1, lower - 1, -1):
        multiplier = q ** (10 + i) / fmpq(2) ** gaps(i)
        source = eta * (1 - fmpq(2) ** (-gaps(i)))
        A[i], B[i] = (A[i + 1] / multiplier, (B[i + 1] - source) / multiplier)
    return (A, B)


def factors(a, level):
    nu = fmpq(a**10, 2**13)
    coeff = [fmpq(1)]
    for k in range(level):
        for e in range(10):
            for divisor in (1, 8):
                c = nu ** (10 * k + e) / divisor
                new = [fmpq(0)] * (len(coeff) + 1)
                for r, v in enumerate(coeff):
                    new[r] += v
                    new[r + 1] -= c * v
                coeff = new
    return coeff


def qval(c, p):
    return None if not c else vp(c.numerator, p) - vp(c.denominator, p)


def tests():
    results = []
    for a, eta in ((3, 1), (3, -1), (5, 1)):
        A, B = two_sided(a, eta, -450, 300)
        if not all(
            (c == 0 or qval(c, a) >= -45 for seq in (A, B) for c in seq.values())
        ):
            raise ValueError(
                'Exact evidence obligation failed: all((c == 0 or qval(c, a) >= -45 for seq in (A, B) for c in seq.values()))'
            )
        for level, indices in (
            (1, (80, 105, 110, 150, 210)),
            (2, (180, 215, 220, 250, 300)),
        ):
            coeff = factors(a, level)
            for m in indices:
                values = [
                    sum((c * seq[m - 10 * r] for r, c in enumerate(coeff)))
                    for seq in (A, B)
                ]
                bound = 10 * level * m - 1050 * level**2 - 5 * level - 45
                vals = [qval(c, a) for c in values]
                if not all((v is None or v >= bound for v in vals)):
                    raise ValueError(
                        'Exact evidence obligation failed: all((v is None or v >= bound for v in vals))'
                    )
                record = dict(a=a, eta=eta, level=level, m=m, bound=bound, orders=vals)
                results.append(record)
                print(json.dumps(record), flush=True)
    return results


def lower(n):
    levels = [
        max(0, min(j // 20, (10 * (n - 1 + 9 * j) - 5) // 2100)) for j in range(n)
    ]
    if not levels == sorted(levels):
        raise ValueError('Exact evidence obligation failed: levels == sorted(levels)')
    return max(
        0,
        sum(
            (
                10 * l * (n - 1 + 9 * j) - 1050 * l * l - 5 * l
                for j, l in enumerate(levels)
            )
        )
        - 45 * n,
    )
