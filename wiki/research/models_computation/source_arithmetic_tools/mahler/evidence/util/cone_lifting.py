"""Complete odd-constant rounding and exact-denominator countercontrols.

This replays supplied identities and contacts, not a lattice search or a
uniform height estimate. No optimality or full-basis claim is inferred.
"""

from __future__ import annotations

import json
import math
from fractions import Fraction as F

from . import recurrent_sources as source
from .even_common import BASE, demand
from .exponent_pade import actual_coefficients, profile_coefficients


def numerator(index: int) -> int:
    """Return the exact integer numerator with both exponential components."""
    value = F(7 * 2 ** (28 + 5 * index) - 51 * 3 ** (15 + 3 * index), 5)
    demand(value.denominator == 1, 'entire actual numerator is integral')
    return int(value)


def v3(value: F | int) -> int:
    """Compute the ternary valuation of a nonzero rational."""
    value = F(value)
    demand(value != 0, 'ternary valuation has a nonzero argument')
    a, b = abs(value.numerator), value.denominator
    result = 0
    while a % 3 == 0:
        a //= 3
        result += 1
    while b % 3 == 0:
        b //= 3
        result -= 1
    return result


def exact_denominator_coefficients(order: int, original: int) -> tuple[list[F], int]:
    """Rebuild the fixed-original control and every complete rational endpoint."""
    target = -(27 * original + 35) * F(3**7, 2**11)
    initial = source.h(0, 'actual')
    tail = target - initial
    demand(tail < 0 and source.v2(tail) == 39, 'one fixed positive original tail')
    values = [F(0)] * order
    values[0] = initial
    partial = initial
    index = 1
    while source.C(index) < order:
        exponent = 30 * index + source.tape(index, 'actual') + 15
        denominator = 3**exponent
        next_valuation = 38 * (index + 1) + source.tape(index + 1, 'actual')
        precision = 10 * index + next_valuation + 1
        scaled = tail * denominator
        demand(scaled.denominator == 1, 'exact denominator clears the entire tail')
        value = (int(scaled) - 2 ** (precision - 1)) % 2**precision
        if value % 3 == 0:
            value += 2**precision
        deposit = F(value, denominator)
        next_tail = (tail - deposit) / source.q**index
        demand(
            deposit > 0
            and deposit.denominator == source.h(index, 'actual').denominator,
            'positive deposit with the actual exact denominator',
        )
        demand(
            source.v2(deposit) == source.v2(source.h(index, 'actual')),
            'actual exact binary deposit valuation',
        )
        demand(deposit < 2 ** (3 * index + 19), 'uniform coefficient growth bound')
        demand(
            next_tail < 0 and source.v2(next_tail) == next_valuation,
            'entire nonunit next endpoint',
        )
        partial += deposit * source.q ** source.C(index)
        demand(
            target - partial == source.q ** source.C(index + 1) * next_tail,
            'full growing endpoint at the unchanged ordinary original',
        )
        values[source.C(index)] += deposit
        tail = next_tail
        index += 1
    return values, index - 1


def check_contact(
    row: list[int | F], degree: int, order: int, coefficients: list[F]
) -> None:
    """Check all coefficient equations without integer truncation."""
    demand(len(row) == 2 * (degree + 1), 'complete polynomial coordinates')
    for exponent in range(order):
        value = sum(
            row[j] * coefficients[exponent - j]
            for j in range(min(degree, exponent) + 1)
        )
        demand(
            value == (row[degree + 1 + exponent] if exponent <= degree else 0),
            'every full rational contact equation',
        )


def nearest(value: F) -> int:
    """Round a rational to a nearest integer, with ties rounded upward."""
    return (2 * value.numerator + value.denominator) // (2 * value.denominator)


def check_rounding(item: dict, row: list[int], coefficients: list[F]) -> None:
    """Replay the full section, corrections, rounding and coefficient price."""
    degree, order = item['D'], item['R']
    certificate = item['rounding_certificate']
    initial = list(map(int, certificate['initial']))
    corrections = [
        list(map(int, values)) for values in certificate['zero_constant_rows']
    ]
    coordinates = list(map(F, certificate['projection_coefficients']))
    demand(len(corrections) == len(coordinates) > 0, 'entire correction family')
    check_contact(initial, degree, order, coefficients)
    for values in corrections:
        check_contact(values, degree, order, coefficients)
        demand(values[0] == 0, 'every correction preserves the constant')
    g = initial[0]
    demand(g == int(item['g']) and g > 0 and g % 2, 'actual odd integral lift')
    section = [
        (F(value) - sum(c * u[j] for c, u in zip(coordinates, corrections))) / g
        for j, value in enumerate(initial)
    ]
    check_contact(section, degree, order, coefficients)
    alpha = max(map(abs, section[: degree + 1]))
    beta = max(map(abs, section))
    radius = F(sum(max(map(abs, values)) for values in corrections), 2)
    demand(
        section[0] == 1 and alpha == 1 and beta == coefficients[0],
        'exact strict real section',
    )
    demand(
        (alpha, beta, radius)
        == tuple(F(item[key]) for key in ('alpha', 'beta', 'radius')),
        'whole section norm and correction radius',
    )
    threshold = radius / (4 - alpha)
    multiplier = int(item['odd_multiplier'])
    demand(
        multiplier > 0
        and multiplier % 2
        and multiplier * g >= threshold
        and (multiplier == 1 or (multiplier - 2) * g < threshold),
        'smallest adequate positive odd multiplier',
    )
    reconstructed = [
        multiplier * value
        - sum(nearest(multiplier * c) * u[j] for c, u in zip(coordinates, corrections))
        for j, value in enumerate(initial)
    ]
    demand(reconstructed == row, 'exact whole rounded contact')
    demand(
        max(abs(F(value) - multiplier * g * section[j]) for j, value in enumerate(row))
        <= radius,
        'entire rounding error is paid',
    )
    bound = beta * (threshold + 2 * g) + radius
    demand(max(map(abs, row)) < bound, 'full conditional coefficient bound')
    demand(math.ceil(bound).bit_length() == item['bound_bits'], 'recorded full bound')


def replay() -> dict[str, object]:
    """Verify the complete retained finite domain and every stated full price."""
    data = json.loads((BASE / 'cone_lifting.json').read_text())
    original = int(data['original'])
    demand(original == 692223836235623, 'fixed unchanged positive control')
    q = source.q
    delta = F(1, 4) - q / (1 - q)
    demand(2**29 * (2 * q) ** 20 < 15 * delta, 'real sign bound from order20')
    demand(
        sum(F(2) ** (3 * j - source.C(j)) for j in range(1, 8)) == 209,
        'finite real tail bound',
    )
    demand(F(1, 16) / (1 - F(1, 32)) < F(1, 8), 'remaining geometric tail bound')
    control_coefficients, endpoints = exact_denominator_coefficients(231, original)
    demand(endpoints == 21, 'entire exact-denominator endpoint domain')
    first_control = control_coefficients[0] - source.h(0, 'actual')
    demand(
        first_control > 27 * source.rho * source.z,
        'this control does not preserve the actual coefficient decay bound',
    )
    demand(
        control_coefficients[1]
        - (source.z + source.rho * source.z) * source.r * first_control
        + source.z**2 * source.rho * source.r**2 * source.h(0, 'actual')
        != 0,
        'the exact-denominator control fails the actual recurrence',
    )
    for index in range(30):
        left, middle, right = (numerator(index + j) for j in range(3))
        demand(
            left > 0 and left % 2 and math.gcd(left, 51) == 1, 'actual numerator guards'
        )
        demand(
            source.h(index, 'actual')
            == F(
                2 ** (38 * index + source.tape(index, 'actual')) * left,
                3 ** (30 * index + source.tape(index, 'actual') + 15),
            ),
            'both full deposit components and all exact denominator powers',
        )
        demand(
            middle - 32 * left == 17 * 3 ** (16 + 3 * index),
            'complete first numerator recurrence',
        )
        demand(
            right == 59 * middle - 864 * left, 'complete second numerator recurrence'
        )
        demand(math.gcd(left, middle) == 1, 'adjacent actual numerators are coprime')
        e1, e2 = (index + 1).bit_count() % 2, (index + 2).bit_count() % 2
        residual = (
            source.h(index + 2, 'actual')
            - (source.z + source.rho * source.z)
            * source.r**e2
            * source.h(index + 1, 'actual')
            + source.z**2
            * source.rho
            * source.r ** (e1 + e2)
            * source.h(index, 'actual')
        )
        demand(residual == 0, 'entire Thue-modulated two-component recurrence')

    f0 = source.h(0, 'actual') + source.h(1, 'actual')
    h2, h3 = source.h(2, 'actual'), source.h(3, 'actual')
    demand(
        (v3(f0), v3(h2), v3(h3)) == (-46, -77, -107),
        'three exact valuations in the ideal proof',
    )
    m2, m3 = numerator(2), numerator(3)
    demand(
        m2 == 278133467051 and math.gcd(m2, 6 * m3) == 1,
        'non-3 factor forced by the last equation',
    )
    a0, a2 = 3**77 * m2, -(2**38) * 3**47 * m3
    ideal_witness = [F(a0), F(0), F(a2), f0 * a0, h2 * a0, f0 * a2]
    demand(
        all(value.denominator == 1 for value in ideal_witness),
        'complete integral ideal-generator lift',
    )
    check_contact(ideal_witness, 2, 4, actual_coefficients(4))

    expected = [
        ('actual', 16, 24),
        ('actual', 32, 48),
        ('actual', 64, 96),
        ('profile', 16, 24),
        ('profile', 32, 48),
        ('exactden', 16, 24),
        ('exactden', 32, 48),
    ]
    demand(
        [(x['mode'], x['D'], x['R']) for x in data['contacts']] == expected,
        'complete seven-contact domain',
    )
    certificates = 0
    summaries = []
    for item in data['contacts']:
        mode, degree, order = item['mode'], item['D'], item['R']
        coefficients = (
            actual_coefficients(order)
            if mode == 'actual'
            else profile_coefficients(order, original)[0]
            if mode == 'profile'
            else exact_denominator_coefficients(order, original)[0]
        )
        row = list(map(int, item['coefficients']))
        check_contact(row, degree, order, coefficients)
        demand(
            row[0] % 2 == 1 and 4 * abs(row[0]) >= max(map(abs, row[: degree + 1])),
            'whole useful coefficient cone',
        )
        if 'rounding_certificate' in item:
            check_rounding(item, row, coefficients)
            certificates += 1
        left = sum(F(row[j]) * q**j for j in range(degree + 1))
        right = sum(F(row[degree + 1 + j]) * q**j for j in range(degree + 1))
        raw = [27 * left, 35 * left + source.c * right]
        denominator = math.lcm(*(value.denominator for value in raw))
        integers = [int(value * denominator) for value in raw]
        content = math.gcd(*integers)
        demand(
            denominator % 2 == content % 2 == 1,
            'entire clearing and primitive content are odd',
        )
        pair = [value // content for value in integers]
        demand(
            pair == list(map(int, item['primitive_pair'])) and pair[0] * pair[1] > 0,
            'full same-sign primitive original pair',
        )
        height = max(map(abs, pair)).bit_length()
        if mode == 'actual':
            precision = max(height, 11 + 10 * order) + 2000
            value = (
                pair[0] * source.residue(precision, 'actual') + pair[1]
            ) % 2**precision
        else:
            value = pair[0] * original + pair[1]
        demand(value != 0, 'complete nonzero source evaluation')
        valuation = source.v2(value)
        demand(valuation >= 11 + 10 * order, 'full original conductor')
        demand(
            (valuation, height, valuation - height, max(map(abs, row)).bit_length())
            == (item['K'], item['height'], item['margin'], item['coefficient_bits']),
            'exact selected prices and conductor surplus',
        )
        summaries.append((mode, degree, order, valuation, height))
    demand(certificates == 2, 'both entire rounding certificates')
    lifts = data['small_constant_lifts']
    demand(
        [(x['D'], x['R']) for x in lifts] == [(16, 24), (32, 48), (64, 96)],
        'three specified small-constant lifts',
    )
    for item, exponent in zip(lifts, (138, 198, 260)):
        row = list(map(int, item['row']))
        degree, order = item['D'], item['R']
        check_contact(row, degree, order, actual_coefficients(order))
        demand(
            row[0] == int(item['constant']) == 3**exponent,
            'entire selected fixed constant',
        )
        demand(
            4 * row[0] < max(map(abs, row[: degree + 1])),
            'this selected lift fails the cone',
        )
        demand(
            (
                max(map(abs, row)).bit_length(),
                max(map(abs, row[: degree + 1])).bit_length(),
            )
            == (item['lift_bits'], item['A_bits']),
            'both full selected lifting costs',
        )
    return {
        'selected_pairs': summaries,
        'rounding_certificates': certificates,
        'control_endpoints': endpoints,
    }
