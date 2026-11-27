"""Exact selected-cube Walsh checks with the original source as zero vertex."""

from fractions import Fraction

from .checks import need
from .common import cut, orbit, p0


def alive(m, horizon):
    x = m
    coefficient = 1
    for u in range(1, horizon + 1):
        if x & 1:
            x = (3 * x + 1) // 2
            coefficient *= 3
        else:
            x //= 2
        if coefficient < 2**u:
            return 0
    return 1


def transform(values):
    values = list(values)
    width = 1
    while width < len(values):
        for offset in range(0, len(values), 2 * width):
            for j in range(width):
                left = values[offset + j]
                right = values[offset + j + width]
                values[offset + j] = left + right
                values[offset + j + width] = left - right
        width *= 2
    return values


def run():
    horizon = 22
    for m, expected_cut in ((27, 10), (31, 8)):
        xs, odd, _, _, _ = orbit(m, horizon)
        q = cut(xs, 6, horizon)
        need(q == expected_cut, (m, "original selected cut"))
        size = 2 ** (horizon - q)
        values = [alive(m + 2**q * h, horizon) for h in range(size)]
        coefficients = transform(values)
        need(Fraction(coefficients[0], size) == p0(odd[q], q, horizon-q),
             (m, "selected cube has selected fair mass"))
        need(sum(coefficients) == size * values[0],
             (m, "Walsh zero-vertex identity"))
        odd_sum = sum(value for s, value in enumerate(coefficients)
                      if s.bit_count() & 1)
        need(2 * odd_sum == size * (values[0] - values[-1]),
             (m, "Walsh opposite-vertex identity"))
        need((m + 2**q * (size-1) - (m-2**q)) % 2**horizon == 0,
             (m, "opposite source phase"))
        print({"source": m, "horizon": horizon, "selected_cut": q,
               "cube_size": size, "surviving_vertices": coefficients[0]})
