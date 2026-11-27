"""Complete integer source coefficients and dyadic evaluations.

All recurrence decisions use integers; no logarithmic rounding is used.
"""
from functools import lru_cache


def v2(n):
    n = abs(int(n))
    if not n:
        raise ValueError('The valuation of zero is not a finite integer')
    return (n & -n).bit_length() - 1


def logarithmic_word(count, beta=0):
    total = gaps = 0
    rows = []
    for j in range(count):
        depth = 8 + ((j + 1).bit_length() - 1) // 2
        next_total = total + depth
        ratio_floor = 3**next_total // (2**next_total * (j + 2)**beta)
        next_gaps = ratio_floor.bit_length() - 1
        gap = next_gaps - gaps
        if not 1 <= gap <= depth:
            raise ValueError('Invalid complete logarithmic word')
        rows.append((depth, gap, total, gaps))
        total, gaps = next_total, next_gaps
    return rows


def logarithmic_coefficients(n, beta):
    result = [1] + [0] * n
    for depth, gap, total, gaps in logarithmic_word(n // 8 + 2, beta):
        if total + depth > n:
            break
        result[total + depth] = 2**gaps * (2**gap - 1)
    return result


def sparse_bank(n):
    result = [1] + [0] * n
    exponent, state, gap = 3, -27, 4
    while exponent <= n:
        digit = state % (1 << gap)
        result[exponent] = digit
        state = (state - digit) // (1 << gap) * 3**gap
        exponent += gap
        gap += 1
    return result


def shallow_coefficients(n):
    result = [1] + [0] * n
    total = gaps = cell = 0
    while total <= n:
        lengths = [4 * (cell + 1)] + [1] * (2 * (cell + 1) + cell.bit_count() % 2)
        for depth in lengths:
            total += depth
            if total > n:
                return result
            result[total] = 2**gaps
            gaps += 1
        cell += 1
    return result


@lru_cache(maxsize=None)
def coefficients(kind, n):
    if kind == 'sparse_bank':
        return sparse_bank(n)
    if kind in ('critical_log', 'subcritical_log'):
        return logarithmic_coefficients(n, 0 if kind == 'critical_log' else 2)
    if kind == 'shallow':
        return shallow_coefficients(n)
    if kind == 'digit_minus_seven':
        result = []
        state = -7
        for _ in range(n + 1):
            digit = state % 2
            result.append(digit)
            state = 3 * (state - digit) // 2
        return result
    if kind == 'plus_cycle':
        return [1] + [2**(j - 1) for j in range(1, n + 1)]
    if kind not in ('critical_h1', 'per2', 'tm', 'constant'):
        raise ValueError('Unknown source: ' + kind)
    result = [1] + [0] * n
    total = gaps = j = 0
    depth = 2
    while True:
        if kind == 'critical_h1':
            depth = j + 4
            next_total = total + depth
            next_gaps = (3**next_total).bit_length() - 1 - next_total
            gap = next_gaps - gaps
        else:
            gap = 1
            next_total = total + depth
            next_gaps = gaps + 1
        if next_total > n:
            break
        result[next_total] = 2**gaps * (2**gap - 1)
        total, gaps = next_total, next_gaps
        if kind == 'per2':
            depth += 1 + j % 2
        elif kind == 'tm':
            depth += 1 + j.bit_count() % 2
        elif kind == 'constant':
            depth += 1
        j += 1
    return result


def mod_evaluate(cs, precision):
    modulus = 1 << precision
    q = 2 * pow(3, -1, modulus) % modulus
    value = 0
    for coefficient in reversed(cs):
        value = (value * q + coefficient) % modulus
    return value


@lru_cache(maxsize=None)
def bank_mod(kind, precision):
    return mod_evaluate(coefficients(kind, precision), precision)
