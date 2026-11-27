"""Exact finite character polynomials; keys are (time, positive rational)."""

from collections import Counter
from fractions import Fraction

ONE = (0, Fraction(1))


def orbit(n, length, a=3, c=1):
    values = [n]
    for _ in range(length):
        x = values[-1]
        values.append((a * x + c) // 2 if x % 2 else x // 2)
    return values


def multiply(left, right):
    out = Counter()
    for (t, q), x in left.items():
        for (u, r), y in right.items():
            out[(t + u, q * r)] += x * y
    return {key: value for key, value in out.items() if value}


def norm(poly):
    return sum(value * value for value in poly.values())


def graphs(states, length, a=3, c=1):
    alpha = Fraction(c, a - 2)
    graph = {(t, x + alpha): 1 for t, x in enumerate(states[:length])}
    factor = {ONE: 1, (1, Fraction(a, 2)): -1}
    residual = multiply(factor, graph)
    starts = [0] + [t + 1 for t in range(length - 1) if states[t] % 2 == 0]
    blocks = [
        (t, states[t] + alpha, end - t) for t, end in zip(starts, starts[1:] + [length])
    ]
    return graph, factor, residual, blocks


def block_residual(blocks, a=3):
    result = Counter()
    for t, y, length in blocks:
        result[(t, y)] += 1
        result[(t + length, y * Fraction(a, 2) ** length)] -= 1
    return {key: value for key, value in result.items() if value}


def positive_covariance(*polys):
    result = Counter()
    for poly in polys:
        for (t, q), x in poly.items():
            for (u, r), y in poly.items():
                if t > u:
                    result[(t - u, q / r)] += x * y
    return {key: value for key, value in result.items() if value}


def combine(coefficients, bases):
    result = Counter()
    for value, basis in zip(coefficients, bases):
        for key, coefficient in basis.items():
            result[key] += value * coefficient
    return {key: value for key, value in result.items() if value}


def unpack(row):
    denominator = int(row['coeff_denominator'])
    return {
        (t, Fraction(int(num), int(den))): Fraction(int(value), denominator)
        for t, num, den, value in row['coefficients']
    }


def complete_energy(multiplier, factor, residual):
    return norm(multiply(multiplier, factor)) + norm(multiply(multiplier, residual))


def factor_integer(value):
    """Trial division for the small control integers, never the large source."""
    if value < 1:
        raise ValueError('positive factorization input required')
    out, divisor = {}, 2
    while divisor * divisor <= value:
        while value % divisor == 0:
            out[divisor] = out.get(divisor, 0) + 1
            value //= divisor
        divisor += 1
    if value > 1:
        out[value] = out.get(value, 0) + 1
    return out
