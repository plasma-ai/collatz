"""Exact mixed-run constructions and full integer boundary corrections."""

from __future__ import annotations

from dataclasses import dataclass
from fractions import Fraction
from math import gcd, prod
from typing import Any

from .panels import (
    Panel,
    depth,
    evaluated_reciprocal,
    one_run_panel,
    panel,
    reciprocal,
    require,
    trajectory,
    valuation,
    zero_coefficients,
)


def convolution(left: list[int], right: list[int]) -> list[int]:
    """Multiply two finite integer polynomials exactly."""
    result = [0] * (len(left) + len(right) - 1)
    for i, first in enumerate(left):
        for j, second in enumerate(right):
            result[i + j] += first * second
    return result


def integer(value: Fraction | int, label: str) -> int:
    """Make an exact integral conversion, never a truncation."""
    value = Fraction(value)
    require(value.denominator == 1, label)
    return value.numerator


def completion_seed(word: list[int]) -> int:
    """Construct the specified positive finite-profile completion residue."""
    require(bool(word) and word[0] == 1, 'completion starts odd')
    require(all(bit in (0, 1) for bit in word), 'Boolean completion word')
    ones = sum(word)
    require(ones >= 3, 'completion one count')
    carry = 0
    for time, bit in enumerate(word):
        carry = 3**bit * carry + bit * 2**time
    modulus = 2 ** (len(word) + 3 * ones)
    return -carry * pow(3**ones, -1, modulus) % modulus


def completed_profile(
    word: list[int], expected_seed: int, selected_times: list[int]
) -> list[int]:
    """Check every actual guard and the infinite-tail pd certificate."""
    seed = completion_seed(word)
    require(seed == expected_seed, 'retained natural completion seed')
    length, ones = len(word), sum(word)
    padding = 3 * ones
    require(0 < seed < 2 ** (length + padding), 'positive completion size')
    states = trajectory(seed, length + padding)
    require(
        [state % 2 for state in states[:-1]] == word + [0] * padding,
        'all actual completion branches',
    )
    endpoint = states[-1]
    require(1 <= endpoint <= 3**ones, 'completion endpoint bound')
    require(
        (endpoint + 1) ** 3 < 2 ** (2 * padding) and 8 * 27**ones < 64**ones,
        'whole infinite future below the padded zero',
    )
    # The universal factor (27/32)^k is at most one for every k >= 0.
    scores = [
        3 * depth(state) - 2 * time for time, state in enumerate(states[: length + 1])
    ]
    require(scores[length] == -2 * length, 'first padded zero score')
    require(
        all(
            0 <= time < length and scores[time] == max(scores[time:])
            for time in selected_times
        ),
        'selected times are whole-future pd',
    )
    return states


@dataclass
class Mixed:
    """Keep the actual matrix, scalar expression and independently expanded tail."""

    result: Panel
    first_reciprocal: list[int]
    second_reciprocal: list[int]
    forcing: list[int]
    new_inverse: list[int]
    product_degree: int
    h: int
    core: int
    later_value: int
    scalar: int
    correction: int
    scale: int
    a: int
    sigma: int


def two_runs(seed: int, d: int, e: int, p: int, q: int, bridge: list[int]) -> Mixed:
    """Construct the matrix and both forms of the finite literal correction."""
    require(1 <= p <= d and q >= 1, 'mixed ranks')
    require(bool(bridge) and bridge[0] == bridge[-1] == 0, 'bridge boundaries')
    first_depth, second_depth = d - p + 1, e - q + 1
    h = second_depth - first_depth
    require(second_depth > d, 'disjoint increasing depth intervals')
    length, ones = len(bridge), sum(bridge)
    target = d + length
    states = trajectory(seed, target + e)
    require(depth(seed) == d and depth(states[target]) == e, 'actual run depths')
    require(
        [state % 2 for state in states[d:target]] == bridge,
        'actual intermediate bridge',
    )
    chosen = states[:p][::-1] + states[target : target + q][::-1]
    result = panel(chosen)
    u = (seed + 1) // 2**d
    v = (states[target] + 1) // 2**e
    h_poly = zero_coefficients(states[d], length)
    p_poly = reciprocal((h_poly + [0] * p)[:p])
    product = convolution(p_poly, h_poly)
    degree = max(i for i, value in enumerate(product) if value)

    def coefficient(index: int) -> int:
        return product[index] if index < len(product) else 0

    forcing = [
        -sum(coefficient(m) * 2 ** (m - p) * 3 ** (h - m) for m in range(p, h + 1))
    ]
    forcing += [
        -(2 ** (h - p)) * coefficient(h + offset)
        for offset in range(1, max(1, degree - h + 1))
    ]
    later_exit = 3**e * v - 1
    q_poly = reciprocal(zero_coefficients(later_exit, q))
    combined = convolution(forcing, q_poly)
    beta = (combined + [0] * q)[:q]
    require(result.inverse == p_poly + beta, 'full mixed polynomial forcing')
    same_numerator = (
        1
        + 3**d * u * evaluated_reciprocal(p_poly)
        + 2**p * 3 ** (first_depth + q - 1) * v * evaluated_reciprocal(beta)
    )
    require(
        same_numerator == 2 ** (p + q) * result.value,
        'mixed same-value core pairing',
    )
    kap = integer(3**ones * evaluated_reciprocal(h_poly), 'bridge clearing')
    sigma = integer(3 ** (p - 1) * evaluated_reciprocal(p_poly), 'inverse clearing')
    a = integer(
        Fraction(3 ** (ones + p - 1) - kap * sigma, 2**p),
        'binary contact of evaluated product',
    )
    later = one_run_panel(states[target], q)
    first = one_run_panel(seed, p)
    core_sum = sum(
        value * 2**offset * 3 ** (q - 1 - offset) for offset, value in enumerate(beta)
    )
    require(core_sum % 3 == 0, 'later block retains a factor of three')
    require(
        2**q * result.value == first.value + 3**first_depth * v * core_sum,
        'fixed-first-block exact core divisor',
    )
    if q > valuation(first.value, 2):
        require(core_sum != 0, 'binary content forces a nonzero later core sum')
        require(
            abs(result.value)
            >= Fraction(3 ** (first_depth + 1) * v - abs(first.value), 2**q),
            'fixed-first-block compulsory core cost',
        )
    scalar = a * later.value + 2 ** (length + e - p - q) * v * sigma
    tail = [0] * q + combined[q:]
    correction = integer(
        Fraction(3 ** (ones + d + q - 1) * v, 2**q) * evaluated_reciprocal(tail),
        'integral complete-convolution correction',
    )
    literal_correction = 0
    prefix_ones = 0
    for k, bit in enumerate(bridge):
        if bit == 0:
            for i, old_coefficient in enumerate(p_poly):
                for j, new_coefficient in enumerate(q_poly):
                    if i + k > h and i + j + k >= h + q:
                        binary = i + j + k - p - q
                        ternary = e + p - 1 - i - j + ones - prefix_ones
                        require(binary >= h - p, 'boundary binary cost')
                        require(ternary >= second_depth, 'boundary ternary cost')
                        literal_correction -= (
                            v
                            * old_coefficient
                            * new_coefficient
                            * 2**binary
                            * 3**ternary
                        )
        prefix_ones += bit
    require(correction == literal_correction, 'literal triple-sum boundary correction')
    require(
        correction % (2 ** (h - p) * 3**second_depth * v) == 0,
        'full boundary divisor',
    )
    scale = 3 ** (ones + p - 1)
    require(
        scale * result.value == scalar - correction,
        'corrected scalar equals the SAME determinant',
    )
    require(
        valuation(scalar - correction, 3) == ones + p - 1,
        'all displayed ternary content consumed',
    )
    if degree <= h:
        require(correction == 0, 'complete convolution has no boundary term')
    return Mixed(
        result,
        p_poly,
        q_poly,
        forcing,
        beta,
        degree,
        h,
        v,
        later.value,
        scalar,
        correction,
        scale,
        a,
        sigma,
    )


def bridge_checks(data: dict[str, Any]) -> None:
    """Check nonconsecutive bridges and the sign-reversing omitted-tail control."""
    entries = data['bridges']
    require(
        [(row['d'], row['e'], row['p'], row['q'], row['runs']) for row in entries]
        == [
            (40, 60, 4, 3, [1, 1, 1]),
            (50, 70, 5, 4, [1, 1, 2, 2, 1]),
            (50, 80, 5, 4, [1] * 81),
            (20, 28, 4, 4, [1, 8, 1]),
            (20, 28, 4, 4, [1, 10, 1]),
        ],
        'mixed bridge coverage',
    )
    for entry in entries:
        d, e, p, q = (entry[key] for key in ('d', 'e', 'p', 'q'))
        bridge = [
            bit
            for position, count in enumerate(entry['runs'])
            for bit in [position % 2] * count
        ]
        target = d + len(bridge)
        word = [1] * d + bridge + [1] * e
        selected = list(range(p)) + list(range(target, target + q))
        completed_profile(word, entry['seed'], selected)
        mixed = two_runs(entry['seed'], d, e, p, q, bridge)
        require(
            mixed.first_reciprocal == entry['first_reciprocal'],
            'retained first reciprocal',
        )
        require(mixed.forcing == entry['forcing'], 'retained full forcing polynomial')
        require(mixed.new_inverse == entry['new_inverse'], 'retained produced block')
        require(
            (mixed.correction == 0) == entry['scalar_exact'],
            'declared scalar-compression scope',
        )
        require(
            (mixed.scalar > 0, mixed.result.value > 0) == tuple(entry['positive']),
            'retained scalar and actual signs',
        )
        if entry['runs'] == [1, 10, 1]:
            require(
                (mixed.a, mixed.sigma) == (-3456, 27)
                and mixed.correction == 16 * 3**31 * mixed.core,
                'exact sign-reversing boundary cost',
            )
            require(
                mixed.scalar > 0 > mixed.scale * mixed.result.value,
                'omitting the paid boundary reverses the sign',
            )


def consecutive_checks(data: dict[str, Any]) -> None:
    """Check scalar phases, local costs, and complete primitive saturation."""
    entries = data['consecutive']
    require(
        [(row['d'], row['e'], row['g'], row['p'], row['q']) for row in entries]
        == [
            (25, 30, 1, 1, 1),
            (50, 60, 1, 2, 2),
            (75, 90, 1, 3, 3),
            (20, 28, 2, 4, 4),
            (20, 28, 2, 3, 4),
            (20, 28, 3, 3, 4),
            (20, 28, 3, 4, 4),
            (20, 28, 3, 5, 4),
        ],
        'consecutive scalar-phase coverage',
    )
    for entry in entries:
        d, e, g, p, q = (entry[key] for key in ('d', 'e', 'g', 'p', 'q'))
        word = [1] * d + [0] * g + [1] * e
        selected = list(range(p)) + list(range(d + g, d + g + q))
        completed_profile(word, entry['seed'], selected)
        mixed = two_runs(entry['seed'], d, e, p, q, [0] * g)
        require(e - q + 1 >= d + g, 'consecutive separation')
        if g == 1:
            t, total = 0, 1
        else:
            residue = p % g
            t = (
                1
                if residue == 0
                else -(2 ** (g - 1) - 1)
                if residue == 1
                else 2 ** (g - residue)
            )
            total = integer(Fraction(1 - 2**p * t, 2**g - 1), 'geometric partial sum')
        require(
            mixed.result.value
            == t * mixed.later_value + 2 ** (g + e - p - q) * mixed.core * total,
            'consecutive core compression',
        )
        first_depth = d - p + 1
        if g == 1:
            row_content = gcd(*mixed.result.matrix[0])
            require(
                row_content == 2**first_depth * mixed.core, 'complete first-row gcd'
            )
            require(
                mixed.result.value // row_content == 2 ** (e + 1 - p - q - first_depth),
                'first-row reduction leaves only a power of two',
            )
            row_contents = [gcd(*row) for row in mixed.result.matrix]
            row_reduced = [
                [value // content for value in row]
                for row, content in zip(mixed.result.matrix, row_contents)
            ]
            col_contents = [gcd(*column) for column in zip(*row_reduced)]
            primitive = integer(
                Fraction(mixed.result.value, prod(row_contents) * prod(col_contents)),
                'full row and column content division',
            )
            require(
                primitive > 0 and primitive // 2 ** valuation(primitive, 2) == 1,
                'complete primitive value saturates at one',
            )
        else:
            bound = Fraction(
                abs(t) * ((3**e - 2 ** (e + 1)) * mixed.core - 1),
                2**q,
            )
            require(
                abs(mixed.result.value) >= bound > mixed.result.threshold,
                'two-run pre-return compulsory cost',
            )


def first_overlap_checks(data: dict[str, Any]) -> None:
    """Check the first active three-run transfer and its full content."""
    entries = data['first_overlap']
    require([row['k'] for row in entries] == [1, 2, 3, 6], 'first-overlap coverage')
    for entry in entries:
        k = entry['k']
        d, e, f, p, q, s = 50 * k, 80 * k, 129 * k + 1, 2 * k, k, k
        word = [1] * d + [0] + [1] * e + [0] + [1] * f
        starts = [0, d + 1, d + e + 2]
        times = (
            list(range(p))[::-1]
            + list(range(starts[1], starts[1] + q))[::-1]
            + list(range(starts[2], starts[2] + s))[::-1]
        )
        states = completed_profile(word, entry['seed'], times)
        result = panel([states[time] for time in times])
        a, b = d - p + 1, f - s + 1
        require(b == a + e + 1, 'first overlap at exact boundary')
        v, w = (states[starts[1]] + 1) // 2**e, (states[starts[2]] + 1) // 2**f
        u = (states[0] + 1) // 2**d
        require(
            3**d * u + 1 == 2 ** (e + 1) * v and 3**e * v + 1 == 2 ** (f + 1) * w,
            'both actual three-run core relations',
        )
        inverse = reciprocal(zero_coefficients(3**f * w - 1, s))
        total = evaluated_reciprocal(inverse)
        require(total == (1 if s == 1 else -1), 'pre-return third reciprocal')
        initial_transfer = -(2 ** (e + 1)) * 3 ** (b - a - e)
        coefficients = (
            [1]
            + [0] * (p + q - 1)
            + [
                initial_transfer * 2**offset * value
                for offset, value in enumerate(inverse)
            ]
        )
        require(
            [2**i * value for i, value in enumerate(result.inverse)] == coefficients,
            'first nonzero transfer and its entire produced block',
        )
        numerator = integer((2 ** (f + 1) - 3**f * total) * w - 1, 'third numerator')
        rank = p + q + s
        require(
            Fraction(2) ** (e + 1 - rank) * numerator / 3**e
            == Fraction(2) ** (e + 1 - rank) * (v - 3 ** (f - e) * w * total)
            == result.value,
            'two actual core substitutions preserve the determinant',
        )
        require(
            valuation(numerator, 3) == e
            and valuation(result.value, 2) == valuation(numerator, 2) + e + 1 - rank,
            'exact ternary and binary content at first overlap',
        )
        bound = Fraction(2) ** (a - s) * (3 ** (a + s - 1) - Fraction(1, 3**e))
        require(
            abs(result.value) >= bound > 3**a - 1 >= 2 * result.threshold,
            'first-overlap original integer-scale cost',
        )
