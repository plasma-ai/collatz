"""Finite time-Abel tests with rational enclosures and verified cycle tails.

The same sources below 32 are used at every horizon. Full discounted sums
use their detected cycles; five-map source 7 is only a finite observation.
The displayed decimals are approximations, not enclosure endpoints.
"""

import json
from fractions import Fraction
from math import isqrt

from .checks import need

ROOT_DENOMINATOR = 1 << 64
HORIZON = 1024


def root4(value):
    """Return integer endpoints for a fourth root on the fixed dyadic mesh."""
    scaled_numerator = value.numerator * ROOT_DENOMINATOR**4
    lower = isqrt(isqrt(scaled_numerator // value.denominator))
    need(
        lower**4 * value.denominator <= scaled_numerator,
        'time-Abel fourth-root lower endpoint',
    )
    need(
        (lower + 1)**4 * value.denominator > scaled_numerator,
        'time-Abel fourth-root upper endpoint',
    )
    return lower, lower + 1


def trace(source, multiplier=3, offset=1):
    """Trace actual states and rational coefficient products through HORIZON."""
    seen = {}
    coefficients = []
    coefficient = Fraction(1)
    repeat = None
    for time in range(HORIZON + 1):
        if source in seen and repeat is None:
            entry = seen[source]
            repeat = entry, time - entry, coefficient / coefficients[entry]
        seen.setdefault(source, time)
        coefficients.append(coefficient)
        odd = source % 2
        source = (multiplier * source + offset) // 2 if odd else source // 2
        coefficient *= Fraction(multiplier if odd else 1, 2)
    return coefficients, repeat


def finite_mean(bounds, exponent, horizon):
    """Enclose (1-r) sum_{t<=horizon} r^t f_t at r=1-2^-exponent."""
    denominator = 1 << exponent
    numerator = denominator - 1
    result = []
    for side in (0, 1):
        total, power = bounds[horizon][side], 1
        for time in range(horizon - 1, -1, -1):
            power *= denominator
            total = numerator * total + bounds[time][side] * power
        result.append(Fraction(total, ROOT_DENOMINATOR * power * denominator))
    return result


def infinite_mean(coefficients, repeat, exponent):
    """Enclose the convergent discounted sum using its actual periodic tail."""
    entry, period, ratio = repeat
    radius = Fraction((1 << exponent) - 1, 1 << exponent)
    ratio_bounds = [Fraction(n, ROOT_DENOMINATOR) for n in root4(ratio)]
    need(radius**period * ratio_bounds[1] < 1, 'time-Abel cycle-tail convergence')
    result = []
    for side, cycle_ratio in enumerate(ratio_bounds):
        prefix = sum(
            (radius**time * Fraction(root4(coefficients[time])[side], ROOT_DENOMINATOR)
             for time in range(entry)),
            Fraction(0),
        )
        cycle = sum(
            (radius**time * Fraction(root4(coefficients[time])[side], ROOT_DENOMINATOR)
             for time in range(entry, entry + period)),
            Fraction(0),
        )
        result.append((1 - radius) * (prefix + cycle / (1 - radius**period * cycle_ratio)))
    return result


def display(interval):
    lower, upper = interval
    need(lower <= upper, 'time-Abel enclosure ordering')
    return {'approx': float((lower + upper) / 2), 'width_approx': float(upper - lower)}


def run():
    traces = [trace(source) for source in range(32)]
    need(
        all(repeat is not None and repeat[2] < 1 for _, repeat in traces),
        'every tested plus-map source reaches a contracting cycle',
    )
    roots = [[root4(value) for value in coefficients] for coefficients, _ in traces]
    rows = []
    for block_exponent in (4, 5):
        size = 1 << block_exponent
        block = [
            tuple(sum(roots[source][time][side] for source in range(size)) for side in (0, 1))
            for time in range(HORIZON + 1)
        ]
        for exponent in range(1, 11):
            fulls = [infinite_mean(*traces[source], exponent) for source in range(size)]
            full = [sum((value[side] for value in fulls), Fraction(0)) for side in (0, 1)]
            partial = finite_mean(block, exponent, 1 << exponent)
            need(partial[0] <= full[1], 'time-Abel nonnegative tail consistency')
            need(full[1] - full[0] < Fraction(4, 10**18), 'time-Abel full-mean precision')
            rows.append({
                'j': block_exponent, 'k': exponent, 'T': 1 << exponent,
                'partial': display(partial), 'full': display(full),
            })

    minus, repeat = trace(5, offset=-1)
    need(repeat == (0, 3, Fraction(9, 8)), 'minus cycle 5,7,10 and its coefficient')
    minus_roots = [root4(value) for value in minus]
    controls = []
    for exponent in range(1, 11):
        radius = Fraction((1 << exponent) - 1, 1 << exponent)
        diverges = radius**12 * Fraction(9, 8) >= 1
        need(diverges == (exponent >= 7), 'minus-cycle discounted series convergence boundary')
        controls.append({
            'k': exponent,
            'partial': display(finite_mean(minus_roots, exponent, 1 << exponent)),
            'infinite_series_diverges': diverges,
        })

    five_rows = []
    expected_repeats = {1: (0, 5, Fraction(25, 32)), 5: (1, 7, Fraction(125, 128)), 7: None}
    for source in (1, 5, 7):
        coefficients, repeat = trace(source, multiplier=5)
        need(repeat == expected_repeats[source], f'five-map finite repeat check, source {source}')
        bounds = [root4(value) for value in coefficients]
        five_rows.append({
            'source': source,
            'repeat': None if repeat is None else [repeat[0], repeat[1], str(repeat[2])],
            'partial_k10': display(finite_mean(bounds, 10, HORIZON)),
        })

    print(json.dumps({
        'time_abel_scope': 'finite fixed blocks; rational enclosures; displayed decimals approximate',
        'plus': rows, 'minus_cycle': controls, 'five_map': five_rows,
    }, indent=2))
