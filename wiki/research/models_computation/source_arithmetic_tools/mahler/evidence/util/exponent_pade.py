"""Full triangular-exponent Padé witnesses and fixed-original controls.

Six supplied rows are checked directly; no lattice search or shortest-vector
claim is made. The profile control keeps 21 complete rational endpoints.
"""

from __future__ import annotations

import json
import math
from fractions import Fraction as F

from . import recurrent_sources as source
from .even_common import BASE, demand


def actual_coefficients(order: int) -> list[F]:
    """Add both deposits at exponent zero and keep every later coefficient."""
    values = [F(0)] * order
    index = 0
    while source.C(index) < order:
        values[source.C(index)] += source.h(index, 'actual')
        index += 1
    return values


def profile_coefficients(order: int, original: int) -> tuple[list[F], int]:
    """Construct the decaying positive control with its complete tail identity."""
    target = -(27 * original + 35) * F(3**7, 2**11)
    initial = source.h(0, 'actual')
    tail = target - initial
    demand(tail < 0 and source.v2(tail) == 39, 'fixed original initial tail')
    values = [F(0)] * order
    values[0] = initial
    partial = initial
    index = 1
    while source.C(index) < order:
        denominator = 3 ** (40 * index + 50)
        next_valuation = 38 * (index + 1) + source.tape(index + 1, 'actual')
        precision = 10 * index + next_valuation + 1
        scaled = tail * denominator
        demand(scaled.denominator == 1, 'entire endpoint denominator cleared')
        numerator = (int(scaled) - 2 ** (precision - 1)) % 2**precision
        deposit = F(numerator, denominator)
        next_tail = (tail - deposit) / source.q**index
        demand(
            0 < deposit < F(2) ** (-11 * index - 34),
            'positive real decay of the complete deposit',
        )
        demand(
            source.v2(deposit) == 38 * index + source.tape(index, 'actual'),
            'actual binary deposit valuation profile',
        )
        demand(
            next_tail < 0 and source.v2(next_tail) == next_valuation,
            'complete rational endpoint valuation',
        )
        partial += source.q ** source.C(index) * deposit
        demand(
            target - partial == source.q ** source.C(index + 1) * next_tail,
            'unchanged original and entire growing endpoint',
        )
        values[source.C(index)] += deposit
        tail = next_tail
        index += 1
    return values, index - 1


def digit_coefficients(order: int, original: int) -> list[F]:
    """Construct the integer-digit control from one fixed ordinary original."""
    target = -(27 * original + 35) * F(3**7, 2**11)
    demand(target.denominator == 1, 'integral digit-control start')
    tail = int(target)
    values = [F(0)] * order
    partial = F(0)
    index = 1
    while source.C(index) < order:
        digit = tail % 1024**index
        next_tail = (tail - digit) // 1024**index * 6561**index
        demand(0 <= digit < 1024**index and next_tail < 0, 'complete digit step')
        partial += digit * source.q ** source.C(index)
        demand(
            target - partial == source.q ** source.C(index + 1) * next_tail,
            'complete ordinary digit endpoint',
        )
        values[source.C(index)] = F(digit)
        tail = next_tail
        index += 1
    return values


def replay() -> dict[str, object]:
    """Check all retained full contacts, primitive prices and control endpoints."""
    data = json.loads((BASE / 'exponent_pade.json').read_text())
    original = int(data['profile_original'])
    demand(original == 692223836235623 and original > 0, 'one fixed positive control')
    q = source.q
    delta = F(1, 4) - q / (1 - q)
    demand(delta == F(1441, 22148), 'exact constant-coefficient cone')
    demand(
        source.c1 < 27
        and source.rho * source.z < F(1, 16)
        and 15 < source.h(0, 'actual') < 16,
        'full actual two-component real bounds',
    )
    demand(29 * q**2 / (1 - q) < 15 * delta, 'uniform real sign bound')
    _, endpoints = profile_coefficients(231, original)
    demand(endpoints == 21, 'complete retained profile-control domain')
    expected = [
        ('actual', 16, 24),
        ('actual', 32, 48),
        ('actual', 64, 96),
        ('profile', 16, 24),
        ('profile', 32, 48),
        ('dense_digit', 32, 48),
    ]
    demand(
        [(item['mode'], item['D'], item['R']) for item in data['witnesses']]
        == expected,
        'entire six-witness domain',
    )
    summaries = []
    for item in data['witnesses']:
        mode, degree, order = item['mode'], item['D'], item['R']
        row = list(map(int, item['coefficients']))
        demand(len(row) == 2 * (degree + 1), 'complete polynomial tuple')
        left, right = row[: degree + 1], row[degree + 1 :]
        demand(left[0] % 2 == 1, 'odd constant of the denominator polynomial')
        if mode == 'actual':
            coefficients = actual_coefficients(order)
            fixed = None
        elif mode == 'profile':
            coefficients, _ = profile_coefficients(order, original)
            fixed = original
        else:
            coefficients = digit_coefficients(order, 1895)
            fixed = 1895
        for exponent in range(order):
            convolution = sum(
                left[j] * coefficients[exponent - j]
                for j in range(min(degree, exponent) + 1)
            )
            demand(
                convolution == (right[exponent] if exponent <= degree else 0),
                'every full rational coefficient equation',
            )
        dominant = 4 * abs(left[0]) >= max(map(abs, left))
        if mode != 'dense_digit':
            demand(dominant, 'entire denominator-coefficient dominance')
        left_value = sum(F(value) * q**j for j, value in enumerate(left))
        right_value = sum(F(value) * q**j for j, value in enumerate(right))
        raw = [27 * left_value, 35 * left_value + source.c * right_value]
        denominator = math.lcm(*(value.denominator for value in raw))
        integers = [int(value * denominator) for value in raw]
        content = math.gcd(*integers)
        demand(
            denominator % 2 == content % 2 == 1, 'no binary clearing or content loss'
        )
        pair = [value // content for value in integers]
        demand(
            pair == list(map(int, item['pair'])),
            'both fully refunded original coordinates',
        )
        height = max(map(abs, pair)).bit_length()
        if fixed is None:
            precision = max(height, 11 + 10 * order) + 2000
            value = (
                pair[0] * source.residue(precision, 'actual') + pair[1]
            ) % 2**precision
            demand(value != 0, 'finite exact valuation resolved')
            valuation = source.v2(value)
        else:
            value = pair[0] * fixed + pair[1]
            valuation = None if value == 0 else source.v2(value)
        demand(
            valuation is None or valuation >= 11 + 10 * order, 'native formal conductor'
        )
        demand(
            (valuation, height, max(map(abs, row)).bit_length())
            == (item['K'], item['height'], item['coefficient_bits']),
            'exact selected valuation and both height bills',
        )
        if mode != 'dense_digit':
            demand(pair[0] * pair[1] > 0, 'same-sign original pair')
        else:
            demand(
                value == 0 and abs(pair[0]) == 1,
                'cheap unit-constant control has a positive integer root',
            )
            demand(not dominant, 'this control does not pass the sufficient cone')
        summaries.append((mode, degree, order, valuation, height))
    return {'selected_pairs': summaries, 'profile_endpoints': endpoints}
