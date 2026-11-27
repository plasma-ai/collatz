"""Independent exact checks of the affine minimum-selection identity."""

from fractions import Fraction as F
from .core import need


def affine_product(rows):
    slope, constant = (F(1), F(0))
    for a, b in rows:
        slope, constant = (a * slope, a * constant + b)
    return (slope, constant)


def selected_phases(rows):
    """Only proper arcs, with no ordinary-height floor or denominator test."""
    out = []
    n = len(rows)
    for i in range(n):
        lower, upper = (F(0), None)
        failed = False
        for j in range(1, n):
            a, b = affine_product([rows[(i + t) % n] for t in range(j)])
            c, d = affine_product([rows[(i - j + t) % n] for t in range(j)])
            if c >= 1:
                failed = True
                break
            lower = max(lower, d / (1 - c))
            if a < 1:
                cap = b / (1 - a)
                upper = cap if upper is None else min(upper, cap)
        if not failed and (upper is None or lower <= upper):
            out.append(i)
    return out


def verify_minimum(rows):
    r, c = affine_product(rows)
    need(0 < r < 1 and c > 0, 'exact obligation: 0 < r < 1 and c > 0')
    x = c / (1 - r)
    values = []
    for a, b in rows:
        values.append(x)
        x = a * x + b
    need(x == values[0], 'exact obligation: x == values[0]')
    expected = [i for i, v in enumerate(values) if v == min(values)]
    need(
        selected_phases(rows) == expected,
        'exact obligation: selected_phases(rows) == expected',
    )
    for i, xi in enumerate(values):
        for j in range(1, len(rows)):
            a, b = affine_product([rows[(i + t) % len(rows)] for t in range(j)])
            c, d = affine_product(
                [rows[(i + j + t) % len(rows)] for t in range(len(rows) - j)]
            )
            need(a * c == r, 'exact obligation: a * c == r')
            need(
                values[(i + j) % len(rows)] - xi
                == (b * (1 - c) - d * (1 - a)) / (1 - r),
                'exact obligation: values[(i + j) % len(rows)] - xi == (b * (1 - c) - d * (1 - a)) / (1 - r)',
            )
    return values
