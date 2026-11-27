"""Exact binary windows and their expanded integral polynomial equations."""

from fractions import Fraction
import random


def require(condition, detail):
    if not condition:
        raise ValueError(detail)


def word(name, length, seed=17):
    if name in ('zero', 'ramp'):
        return [0] * length
    if name == 'one':
        return [1] * length
    if name in ('tm', 'thue_morse'):
        return [j.bit_count() % 2 for j in range(length)]
    if name in ('p10', 'period10'):
        pattern = [int(x) for x in '1010010100']
        return [pattern[j % 10] for j in range(length)]
    if name == 'rand':
        rng = random.Random(seed)
        return [rng.randrange(2) for _ in range(length)]
    raise ValueError(name)


def cumulative(bits):
    out = [0]
    for bit in bits:
        require(bit in (0, 1), 'Binary input domain')
        out.append(out[-1] + bit)
    return out


def local_setup(n, name, anchor_scale=18):
    m = anchor_scale * n
    if name.startswith('bits:'):
        local = [int(x) for x in name[5:]]
        require(len(local) == 3 * n, 'Complete local word')
        bits = [0] * (m + 8 * n + 100)
        bits[m - 2 * n : m + n] = local
    else:
        bits = word(name, m + 8 * n + 100)
    c = cumulative(bits)
    u = {h: h * (h - 1) // 2 + c[m + h] - c[m] for h in range(-2 * n, 4 * n + 1)}
    require(min(u.values()) >= 0, 'Nonnegative exact exponents')
    return bits, c, u


def system(n, name, degree_scale=2, degree_override=None, anchor_scale=18):
    degree = degree_scale * n * n if degree_override is None else degree_override
    bits, _, u = local_setup(n, name, anchor_scale)
    rows = []
    for i in range(1, n + 1):
        exponents = [u[i - k] for k in range(2 * n + 1)]
        block = [{} for _ in range(degree + max(exponents) + 1)]
        for k, exponent in enumerate(exponents):
            for j in range(degree + 1):
                block[exponent + j][k * (degree + 1) + j] = 1
        rows.extend(block)
    return bits, rows, (2 * n + 1) * (degree + 1), degree


def int_rows(u, rows, cols):
    result = []
    for i in rows:
        exponents = [u[i - k] for k in cols]
        lo, hi = min(exponents), max(exponents)
        result.append([8 ** (x - lo) * 9 ** (hi - x) for x in exponents])
    return result


def valuation(value, prime=2):
    value = Fraction(value)
    if not value:
        return None
    numerator, denominator = abs(value.numerator), value.denominator
    result = 0
    while numerator % prime == 0:
        numerator //= prime
        result += 1
    while denominator % prime == 0:
        denominator //= prime
        result -= 1
    return result


def mod2_rank(rows):
    pivots = {}
    for row in rows:
        value = sum((int(x) % 2) << j for j, x in enumerate(row))
        while value:
            p = value.bit_length() - 1
            if p in pivots:
                value ^= pivots[p]
            else:
                pivots[p] = value
                break
    return len(pivots)
