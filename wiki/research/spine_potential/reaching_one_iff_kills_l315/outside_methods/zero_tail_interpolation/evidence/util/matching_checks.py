"""Exact finite replay of the common-orbit bound and ternary matching tests.

Five terminating orbit panels; nine retained companion pairs; five exact
natural matching controls; eighteen scalar repairs; nine integer repairs
and nine odd-cleared matched preimages of the original exact-error coset.
Inputs are matching_controls.json and the existing companion_pairs.json.
All arithmetic is integer or Fraction. No discovery search, external
theorem, infinite-tail guess, or cached output is used. The universal
first-impulse floor and full-image assertions have written proofs.
"""

from __future__ import annotations

import json
from fractions import Fraction
from itertools import pairwise, permutations
from math import gcd, lcm, prod
from pathlib import Path

from util.companion_checks import (
    evaluation,
    exact_determinant,
    multiply,
    require,
    v2,
    v3,
    zero_coefficients,
)
from util.depth_checks import row_data, terminating_pd

from tools import Checker


def combine(p: list, q: list, a: int | Fraction, b: int | Fraction) -> list:
    """Form a coefficient combination, retaining trailing zero coefficients."""
    return [
        a * (p[i] if i < len(p) else 0) + b * (q[i] if i < len(q) else 0)
        for i in range(max(len(p), len(q)))
    ]


def bezout(a: int, b: int) -> tuple[int, int, int]:
    """Return a positive gcd and its exact two integer coefficients."""
    old_r, r, old_s, s, old_t, t = a, b, 1, 0, 0, 1
    while r:
        quotient = old_r // r
        old_r, r = r, old_r - quotient * r
        old_s, s = s, old_s - quotient * s
        old_t, t = t, old_t - quotient * t
    if old_r < 0:
        old_r, old_s, old_t = -old_r, -old_s, -old_t
    require(old_r > 0 and old_s * a + old_t * b == old_r, 'trace Bezout identity')
    return old_r, old_s, old_t


def key(item: dict) -> tuple[str, int | None, int]:
    """Identify a retained finite source without a private path or hash."""
    return item['family'], item.get('seed'), item['order']


def target(witness: dict) -> int:
    """Use the natural target or a positive representative of a finite prefix."""
    order = witness['order']
    if witness['family'] == 'natural':
        return witness['seed'] + 1
    value = witness['target_residue_next']
    return value if value > 1 else value + 2 ** (2 * order)


def check_error(p: list[int], q: list[int], c: list[int], contact: int) -> None:
    """Verify the full formal prefix, odd constant, and odd first error."""
    error = multiply(q, c)
    for j, value in enumerate(p):
        error[j] -= value
    require(not any(error[:contact]), 'matched full formal contact')
    require(q[0] % 2 == 1 and error[contact] % 2 == 1, 'matched exact odd error')


def linear_pairs(pairs: list, es: list, ls: list) -> list[list]:
    """Build the pair by multiplying polynomials, not by assigning evaluations."""
    result = []
    for component in range(2):
        acc = [0]
        for e, ell, pair in zip(es, ls, pairs, strict=True):
            multiplier = [e - 2 * ell, 3 * ell - e]
            acc = combine(acc, multiply(multiplier, pair[component]), 1, 1)
        result.append(acc)
    return result


def check_orbit_bounds(checks: Checker, witnesses: list[dict]) -> None:
    """Check exact signed determinants and their compulsory absolute products."""
    require(len(witnesses) == 5, 'five common-orbit norm controls')
    q = Fraction(2, 3)
    for witness in witnesses:
        states = terminating_pd(witness['seed'], witness['times'])
        depths = [v2(state + 1) for state in states]
        require(depths == witness['depths'], 'selected norm-control depths')
        require(all(a < b for a, b in pairwise(depths)), 'increasing depths')
        rank = len(states)
        urows, matrix = [], []
        for state in states:
            values, coefficients = row_data(state, depths[-1] + 1)
            urow = [q ** (d + 1) * values[d + 1] for d in depths]
            require(
                all(
                    entry
                    == state + 1 + sum(coefficients[k] * q**k for k in range(d + 1))
                    for entry, d in zip(urow, depths, strict=True)
                ),
                'finite normalized row identity',
            )
            urows.append(urow)
            matrix.append([values[d + 1] // 3 for d in depths])
        vrows = [
            [row[j] - row[-1] for j in range(rank - 1)] + [row[-1]] for row in urows
        ]
        factor = Fraction(1, 2**rank) * q ** (-sum(depths))
        signed, absolute = Fraction(0), Fraction(0)
        for permutation in permutations(range(rank)):
            term = prod(vrows[i][permutation[i]] for i in range(rank))
            inversions = sum(
                permutation[i] > permutation[j]
                for i in range(rank)
                for j in range(i + 1, rank)
            )
            signed += (-1) ** inversions * term
            absolute += abs(term)
        determinant = exact_determinant(matrix)
        require(factor * signed == determinant, 'subtracted signed determinant')
        require(determinant == witness['determinant'], 'retained signed norm control')
        compulsory = (
            factor * vrows[0][-1] * prod(-vrows[i][i - 1] for i in range(1, rank))
        )
        core = (states[0] + 1) // 2 ** depths[0]
        floor = Fraction(3 ** depths[0] * core + 1, 2**rank)
        require(compulsory >= floor, 'literal first-impulse product floor')
        require(factor * absolute >= compulsory, 'absolute bound includes the product')
        require(compulsory == Fraction(*witness['term']), 'exact compulsory product')
        require(
            factor * absolute == Fraction(*witness['majorant']), 'exact absolute sum'
        )
        if depths[0] >= 1:
            require(
                floor > Fraction(3 ** depths[0] - 1, 2**rank),
                'strict deficit in the attempted upper bound',
            )
    checks.check(
        'common-orbit absolute norm floor',
        True,
        'five exact pd panels, rank one included',
    )


def check_matching(checks: Checker) -> None:
    """Replay every new finite construction and all its content accounting."""
    assets = Path(__file__).resolve().parents[1] / 'assets'
    data = json.loads((assets / 'matching_controls.json').read_text())
    witnesses = json.loads((assets / 'companion_pairs.json').read_text())['witnesses']
    check_orbit_bounds(checks, data['orbit_bounds'])
    expected = {key(item): item for item in data['matched_preimages']}
    require(len(witnesses) == len(expected) == 9, 'nine two-place source pairs')
    require(
        set(map(key, witnesses)) == set(expected), 'complete matching source coverage'
    )
    natural = {
        (item['seed'], item['order']): item for item in data['natural_constant_matches']
    }
    require(len(natural) == 5, 'five natural constant-matching controls')
    scalar_count = 0
    for witness in witnesses:
        order, h, a = witness['order'], witness['denominator'], target(witness)
        contact = 2 * order - 1
        pairs = witness['polynomials']
        c = zero_coefficients(witness, 2 * order + 3)
        zeros = [0]
        for value in c:
            zeros.append(zeros[-1] + int(value != 0))
        modulus = 2 ** (contact + 1)
        residue = (
            -sum(
                value * pow(2, k, modulus) * pow(3, -k, modulus)
                for k, value in enumerate(c)
            )
            % modulus
        )
        require(a % modulus == residue, 'compatible target through the exact-error bit')
        values = [[evaluation(p, order), evaluation(q, order)] for p, q in pairs]
        ss = [x + a * y for x, y in values]
        traces = [2 * sum(p) + sum(q) for p, q in pairs]
        for pair, trace in zip(pairs, traces, strict=True):
            require(
                trace
                == sum(qj * 3 ** zeros[contact - j] for j, qj in enumerate(pair[1])),
                'finite literal ternary trace',
            )
            require(trace % 3 ** zeros[order - 1] == 0, 'guaranteed trace floor')
        delta = values[0][0] * values[1][1] - values[1][0] * values[0][1]
        require(delta == 3 * h**2 * 2**contact, 'raw specialized monomial determinant')
        require(
            traces[0] * sum(pairs[1][1]) - traces[1] * sum(pairs[0][1]) == 2 * h**2,
            'monomial determinant at the ternary point',
        )
        trace_v = min(v3(trace) for trace in traces if trace)
        require(trace_v <= 2 * v3(h), 'trace valuation paid by clearing')
        require(
            ss[0] % (2 ** (contact + 1)) == 0 and v2(ss[1]) == contact,
            'original exact errors',
        )

        alpha, beta = ss[1] - traces[1], traces[0] - ss[0]
        pp, qq = [combine(pairs[0][j], pairs[1][j], alpha, beta) for j in range(2)]
        matched = [evaluation(poly, order) for poly in (pp, qq)]
        value = matched[0] + a * matched[1]
        require(
            value == 2 * sum(pp) + sum(qq) == ss[1] * traces[0] - ss[0] * traces[1],
            'constant matching',
        )
        require(
            matched
            == [
                a * delta + traces[0] * values[1][0] - traces[1] * values[0][0],
                -delta + traces[0] * values[1][1] - traces[1] * values[0][1],
            ],
            'independent evaluated-coordinate formula',
        )
        content = gcd(*matched)
        require(
            content > 0 and content % 3**trace_v == 0,
            'entire trace factor in common content',
        )
        if witness['family'] == 'natural':
            control = natural[witness['seed'], order]
            require(
                traces == control['traces'] and trace_v == control['trace_v3'],
                'natural exact traces',
            )
            require(content == control['content'], 'natural full matched content')
            require(
                [entry // content for entry in matched] == control['primitive_row'],
                'natural primitive matched row',
            )
            require(
                value // content == control['target_value'],
                'natural matched target or root',
            )

        for pair, row, s, trace in zip(pairs, values, ss, traces, strict=True):
            multiplier = [trace - 2 * s, 3 * s - trace]
            newpair = [multiply(multiplier, poly) for poly in pair]
            newrow = [evaluation(poly, order + 1) for poly in newpair]
            require(
                newrow == [trace * entry for entry in row],
                'scalar repair evaluated row',
            )
            require(
                2 * sum(newpair[0]) + sum(newpair[1]) == s * trace,
                'scalar repair trace',
            )
            if trace:
                require(
                    gcd(*newrow) == abs(trace) * gcd(*row), 'scalar repair full content'
                )
            else:
                require(newrow == [0, 0], 'zero-trace scalar degeneracy')
            scalar_count += 1

        gamma, b0, b1 = bezout(*traces)
        require((2 * h**2) % gamma == 0 and v2(gamma) <= 1, 'trace-gcd binary bound')
        index = gamma // gcd(gamma, ss[1])
        require(index % 2 == 1, 'integer matching multiplier is odd')
        ell_scale = index * ss[1] // gamma
        integer_pair = linear_pairs(pairs, [0, index], [b0 * ell_scale, b1 * ell_scale])
        integer_row = [evaluation(poly, order + 1) for poly in integer_pair]
        require(
            integer_row == [index * entry for entry in values[1]],
            'integer repair keeps companion direction',
        )
        require(
            2 * sum(integer_pair[0]) + sum(integer_pair[1]) == index * ss[1],
            'integer repaired match',
        )
        check_error(*integer_pair, c, contact)
        require(
            gcd(*integer_row) == index * gcd(*values[1]),
            'integer repair full common content',
        )

        row = witness['saturated_unit_row']['primitive_row']
        require(gcd(*row) == 1 and row[1] % 2, 'primitive old exact-error row')
        target_value = row[0] + a * row[1]
        require(
            v2(target_value) == contact, 'old exact-error value at compatible target'
        )
        es = [
            Fraction(row[0] * values[1][1] - row[1] * values[1][0], delta),
            Fraction(values[0][0] * row[1] - values[0][1] * row[0], delta),
        ]
        pivot = min((i for i in range(2) if traces[i]), key=lambda i: v2(traces[i]))
        ls = [Fraction(0), Fraction(0)]
        ls[pivot] = Fraction(target_value, traces[pivot])
        require(
            all(value.denominator % 2 for value in es + ls),
            'odd-localized matching coordinates',
        )
        require(
            es[0].numerator % 2 == 0 and es[1].numerator % 2 == 1,
            'exact-error coefficient coset',
        )
        fractional_pair = linear_pairs(pairs, es, ls)
        denominator = lcm(
            *(value.denominator for poly in fractional_pair for value in poly)
        )
        require(denominator % 2 == 1, 'odd matching clearing')
        constructed = [
            [int(value * denominator) for value in poly] for poly in fractional_pair
        ]
        require(
            len(constructed[0]) <= order + 1 and len(constructed[1]) <= order + 2,
            'matched enlarged degree bounds',
        )
        check_error(*constructed, c, contact)
        constructed_row = [evaluation(poly, order + 1) for poly in constructed]
        require(
            constructed_row == [denominator * entry for entry in row],
            'full-image matched evaluation',
        )
        trace = 2 * sum(constructed[0]) + sum(constructed[1])
        require(trace == denominator * target_value, 'full-image exact match')
        require(gcd(*constructed_row) == denominator, 'full-image exact common content')
        record = expected[key(witness)]
        require(
            v3(denominator) == record['content_v3'],
            'retained matching content valuation',
        )
        require(
            v3(target_value) == record['value_v3'],
            'retained primitive target valuation',
        )
        floor = zeros[max(0, order - 2)]
        require(
            floor == record['trace_floor'] and v3(trace) >= floor,
            'new-degree trace floor and its cost',
        )

        # Recover the two linear multipliers from the polynomial determinants.
        numerators = [
            combine(
                multiply(constructed[0], pairs[1][1]),
                multiply(constructed[1], pairs[1][0]),
                1,
                -1,
            ),
            combine(
                multiply(pairs[0][0], constructed[1]),
                multiply(pairs[0][1], constructed[0]),
                1,
                -1,
            ),
        ]
        for i, numerator in enumerate(numerators):
            require(
                not any(numerator[:contact]), 'module numerator formal divisibility'
            )
            require(not any(numerator[contact + 2 :]), 'module numerator degree bound')
            actual = [Fraction(numerator[contact + j], h**2) for j in range(2)]
            wanted = [
                denominator * (es[i] - 2 * ls[i]),
                denominator * (3 * ls[i] - es[i]),
            ]
            require(actual == wanted, 'exact full-space multiplier reconstruction')

    require(scalar_count == 18, 'eighteen scalar matching repairs')
    checks.check(
        'literal ternary traces',
        True,
        'nine pairs, both polynomial determinant evaluations',
    )
    checks.check(
        'constant matching content and roots',
        True,
        'nine pairs; five exact natural controls',
    )
    checks.check(
        'scalar matching repair',
        True,
        'eighteen exact rows, including zero traces and roots',
    )
    checks.check(
        'integer one-degree matching repair',
        True,
        'nine nonzero exact-error values; same primitive companions',
    )
    checks.check(
        'odd-cleared matched full image',
        True,
        'nine old exact-error rows recovered with every content paid',
    )
