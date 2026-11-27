"""Exact arithmetic for the two finite price-transport witnesses.

High-price maxima have an exhaustive decreasing tail bound. Low-price
values are never optimized here. All guards remain active under python -O.
"""

from __future__ import annotations


def energy(z: int, s: int) -> int:
    """Count the all-one binary windows of length s+1."""
    if z < 0 or s < 1:
        raise ValueError('energy requires z>=0 and s>=1')
    mask = z
    for shift in range(1, s + 1):
        mask &= z >> shift
    return mask.bit_count()


def v2(n: int) -> int:
    """Return the two-adic valuation of a positive integer."""
    if n <= 0:
        raise ValueError('valuation requires a positive integer')
    return (n & -n).bit_length() - 1


def step(n: int) -> int:
    """Apply one positive shortcut 3x+1 step."""
    return (3 * n + 1) // 2 if n % 2 else n // 2


def construct(h: int, length: int, depth: int, incoming_depth: int) -> dict[str, int]:
    """Reconstruct the specified largest odd CRT bank and its actual prefix."""
    gap = 3 * depth // 2 - incoming_depth
    if min(h, length, depth, incoming_depth, gap) <= 0:
        raise ValueError('positive construction parameters required')
    modulus = 3**incoming_depth
    residue = (
        (pow(2, gap, modulus) - 1) * pow(pow(2, gap + depth, modulus), -1, modulus)
    ) % modulus
    q = (1 << length) // 3**h
    m = residue + modulus * ((q - residue) // modulus)
    if m % 2 == 0:
        m -= modulus
    if m <= 0 or m % 2 != 1:
        raise ValueError('construction did not produce a positive odd bank')
    x = (m << depth) - 1
    source = (x << gap) + 1
    if source % modulus:
        raise ArithmeticError('incoming bank is not integral')
    n = ((source // modulus) << incoming_depth) - 1
    return {
        'm': m,
        'x': x,
        'n': n,
        'source': source,
        'target': 3**depth * m,
        'gap': gap,
        'q': q,
        'residue': residue,
        'modulus': modulus,
    }


def pd_certificate(seed: int) -> dict[str, int | bool | str | None]:
    """Use the universal growth horizon, or an exact 1,2 tail if reached."""
    if seed <= 0:
        raise ValueError('positive seed required')
    d = v2(seed + 1)
    horizon = 15 * ((seed + 1).bit_length() - d)
    n = seed
    worst = None
    worst_t = None
    for t in range(1, horizon):
        n = step(n)
        score = 3 * v2(n + 1) - 2 * t
        if worst is None or score > worst:
            worst, worst_t = score, t
        if score > 3 * d:
            return {
                'pd': False,
                'witness_t': t,
                'witness_depth': v2(n + 1),
                'horizon': horizon,
            }
        if n == 1:
            return {
                'pd': True,
                'method': 'exact prefix and 1,2 tail',
                'steps': t,
                'horizon': horizon,
                'max_later_score': worst,
                'max_later_t': worst_t,
            }
    return {
        'pd': True,
        'method': 'universal growth horizon',
        'steps': horizon - 1,
        'horizon': horizon,
        'max_later_score': worst,
        'max_later_t': worst_t,
    }


def high_exact(m: int, s: int, numerator: int = 161) -> tuple[int, int, int]:
    """Return scaled maximum, least phase, and first excluded tail exponent.

    The caller checks 3**200 < 2**317. Therefore scores scaled by 200
    are strictly below 200*(bit_length(m)+1)-(2*numerator-317)*a.
    A strict improvement convention retains the least maximizing phase.
    """
    slope_twice = 2 * numerator - 317
    if m <= 0 or m % 2 != 1 or slope_twice <= 0:
        raise ValueError('positive odd bank and price above 317/200 required')
    z, best, at, a = m, 0, 0, 0
    upper_intercept = 200 * (m.bit_length() + 1)
    while upper_intercept - slope_twice * a >= 2 * best:
        score = 100 * energy(z - 1, s) - numerator * a
        if score > best:
            best, at = score, a
        z *= 3
        a += 1
    if upper_intercept - slope_twice * a >= 2 * best:
        raise ArithmeticError('high-price tail was not excluded')
    return best, at, a
