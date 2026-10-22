"""Arbitrary finite run-block forcing and the exact nested integer telescope."""

from __future__ import annotations

from dataclasses import dataclass
from fractions import Fraction
from math import gcd
from typing import Any

from .mixed_runs import completed_profile, convolution, integer
from .panels import (
    depth,
    evaluated_reciprocal,
    panel,
    reciprocal,
    require,
    valuation,
    zero_coefficients,
)
from .return_phases import full_content, matrix_value, original_matrix


@dataclass
class Nested:
    """Keep all original entries, forcing polynomials and unscaled integers."""

    depths: list[int]
    matrix: list[list[int]]
    cores: list[int]
    forcing: list[list[int]]
    polynomials: list[list[int]]
    inverse: list[int]
    values: list[int]
    block_sums: list[int]
    block_values: list[int]
    contents: list[int]
    primitives: list[int]


def word_from_entry(entry: dict[str, Any]) -> tuple[list[int], list[int]]:
    """Build only the explicitly retained finite natural profile."""
    depths, bridges = entry['depths'], entry['bridges']
    require(len(depths) == len(bridges) + 1, 'nested bridge count')
    word, starts = [], []
    for i, d in enumerate(depths):
        require(isinstance(d, int) and d >= 1, 'nested positive run depth')
        starts.append(len(word))
        word += [1] * d
        if i < len(bridges):
            bridge = bridges[i]
            require(
                bool(bridge)
                and bridge[0] == bridge[-1] == '0'
                and set(bridge) <= {'0', '1'},
                'nested literal bridge',
            )
            word += [int(bit) for bit in bridge]
    return word, starts


def construct(states: list[int], starts: list[int], ranks: list[int]) -> Nested:
    """Solve every block using finite literal products, with no overlap margin."""
    require(len(starts) == len(ranks) and bool(starts), 'nested block coverage')
    run_depths = [depth(states[start]) for start in starts]
    first_depths = [d - rank + 1 for d, rank in zip(run_depths, ranks)]
    require(all(rank >= 1 for rank in ranks), 'nested positive ranks')
    require(first_depths[0] >= 1, 'nested first depth')
    require(
        all(first_depths[j] > run_depths[j - 1] for j in range(1, len(ranks))),
        'nested disjoint increasing intervals',
    )
    chosen = [
        states[time]
        for start, rank in zip(starts, ranks)
        for time in range(start, start + rank)[::-1]
    ]
    depths, matrix = original_matrix(chosen)
    cores = [(states[start] + 1) // 2**d for start, d in zip(starts, run_depths)]
    exits = [states[start + d] for start, d in zip(starts, run_depths)]
    polynomials: list[list[int]] = []
    forcing: list[list[int]] = []
    offsets, index = [], 0
    for block, (a, rank) in enumerate(zip(first_depths, ranks)):
        offsets.append(index)
        if block == 0:
            current = [1] + [0] * (rank - 1)
        else:
            previous = run_depths[block - 1]
            current = [0] * rank
            for old in range(block):
                horizon = run_depths[block] - first_depths[old]
                coefficients = zero_coefficients(exits[old], horizon + 1)
                product = convolution(polynomials[old], coefficients)
                h = a - first_depths[old]
                lower = previous - first_depths[old] + 1
                for m in range(lower, h + 1):
                    binary = offsets[old] + m - index
                    require(binary >= 0, 'nested constant integer weight')
                    current[0] -= product[m] * 2**binary * 3 ** (h - m)
                binary = offsets[old] + h - index
                require(binary >= 0, 'nested subsequent integer weight')
                for j in range(1, rank):
                    current[j] -= 2**binary * product[h + j]
        forcing.append(current)
        inverse = reciprocal(zero_coefficients(exits[block], rank))
        polynomials.append(convolution(current, inverse)[:rank])
        index += rank
    inverse = [coefficient for block in polynomials for coefficient in block]
    individual_cores = [
        3 ** (rank - 1 - j) * core
        for core, rank in zip(cores, ranks)
        for j in range(rank)
    ]
    values = [1]
    for i, (coefficient, core) in enumerate(zip(inverse, individual_cores)):
        values.append(
            integer(
                Fraction(values[-1] + 3 ** depths[0] * coefficient * core, 2),
                'nested integral rank update',
            )
        )
        require(
            values[-1] % (3 ** depths[0]) == pow(2, -i - 1, 3 ** depths[0]),
            'nested original rank residue',
        )
    if len(inverse) <= 33:
        separate = panel(chosen)
        require(separate.inverse == inverse, 'nested forcing versus separate kernel')
        require(separate.value == values[-1], 'nested final Bareiss determinant')
    block_sums, block_values, contents, primitives = [], [], [], []
    index = 0
    for rank, polynomial, core in zip(ranks, polynomials, cores):
        end = index + rank
        submatrix = [row[:end] for row in matrix[:end]]
        value = matrix_value(depths[:end], submatrix) if end > 1 else matrix[0][0]
        require(value == values[end], 'nested original block determinant')
        block_sum = integer(
            3 ** (rank - 1) * evaluated_reciprocal(polynomial),
            'nested full evaluated block sum',
        )
        require(
            2**rank * value == values[index] + 3 ** depths[0] * core * block_sum,
            'nested SAME-integer block telescope',
        )
        nonzero_terms = [
            valuation(coefficient, 3) + rank - 1 - j
            for j, coefficient in enumerate(polynomial)
            if coefficient
        ]
        if nonzero_terms:
            mu = min(nonzero_terms)
            require(block_sum % 3**mu == 0, 'nested weighted ternary divisor')
            if block_sum:
                require(
                    2**rank * abs(value) + abs(values[index])
                    >= 3 ** (depths[0] + mu) * core,
                    'nested paid endpoint inequality',
                )
        if rank > valuation(values[index], 2):
            require(block_sum != 0, 'nested finite zero-force budget')
        primitive, _, content = full_content(submatrix, value)
        require(
            gcd(content, 3) == 1
            and primitive % (3 ** depths[0])
            == pow(2**end * content, -1, 3 ** depths[0]),
            'nested content transports its OWN threshold',
        )
        block_sums.append(block_sum)
        block_values.append(value)
        contents.append(content)
        primitives.append(primitive)
        index = end
    return Nested(
        depths,
        matrix,
        cores,
        forcing,
        polynomials,
        inverse,
        values,
        block_sums,
        block_values,
        contents,
        primitives,
    )


def finite_phases(result: Nested) -> None:
    """Check each finite stabilized ternary interval on the actual integers."""
    size, a = len(result.inverse), result.depths[0]
    for start in range(1, size):
        nonzero = [valuation(b, 3) for b in result.inverse[start:] if b]
        precision = a + (min(nonzero) if nonzero else 3)
        modulus = 3**precision
        phase = 2**start * result.values[start] % modulus
        require(phase % 3 != 0, 'nested ternary phase is a unit')
        for end in range(start, size + 1):
            require(
                result.values[end] % modulus == phase * pow(2, -end, modulus) % modulus,
                'nested stabilized finite phase',
            )
    old_value, old_content = 1, 1
    for rank, content, primitive, core, block_sum in zip(
        [len(polynomial) for polynomial in result.polynomials],
        result.contents,
        result.primitives,
        result.cores,
        result.block_sums,
    ):
        require(
            2**rank * content * primitive - old_content * old_value
            == 3**a * core * block_sum,
            'nested primitive telescope restores BOTH contents',
        )
        old_value, old_content = primitive, content


def forcing_checks(data: dict[str, Any]) -> None:
    """Check a five-run natural trajectory in two distinct block partitions."""
    entry = data['general']
    require(entry['depths'] == [20, 28, 60, 90, 135], 'nested general depths')
    require(
        entry['bridges'] == ['0110110', '0' * 30, '0110', '000'],
        'nested general bridges',
    )
    require(
        [case['ranks'] for case in entry['cases']]
        == [[4, 4, 4, 4, 5], [1, 1, 1, 1, 1]],
        'nested general rank coverage',
    )
    word, starts = word_from_entry(entry)
    selected = sorted(
        {
            t
            for case in entry['cases']
            for start, rank in zip(starts, case['ranks'])
            for t in range(start, start + rank)
        }
    )
    states = completed_profile(word, int(entry['seed_binary'], 2), selected)
    for case in entry['cases']:
        result = construct(states, starts, case['ranks'])
        require(result.forcing == case['forcing'], 'retained nested literal forcing')
        finite_phases(result)


def four_run_checks(data: dict[str, Any]) -> None:
    """Check long zero-force stretches, their first pulse and every content."""
    require(
        [entry['b'] for entry in data['four_runs']] == [1, 2],
        'nested four-run family coverage',
    )
    for entry in data['four_runs']:
        b = entry['b']
        require(
            entry['depths'] == [100 * b, 150 * b, 225 * b, 350 * b]
            and entry['bridges'] == ['0'] * 3,
            'nested four-run profile',
        )
        ranks = [4 * b, 6 * b, 9 * b, 14 * b]
        require(entry['ranks'] == ranks, 'nested four-run canonical ranks')
        word, starts = word_from_entry(entry)
        times = [
            t for start, rank in zip(starts, ranks) for t in range(start, start + rank)
        ]
        states = completed_profile(word, int(entry['seed_binary'], 2), times)
        scores = [
            3 * depth(state) - 2 * t for t, state in enumerate(states[: len(word) + 1])
        ]
        maxima = scores[:]
        for t in range(len(maxima) - 2, -1, -1):
            maxima[t] = max(maxima[t], maxima[t + 1])
        for start, d, count in zip(
            starts, entry['depths'], [10 * b + 1, 15 * b + 1, 15 * b + 1, 350 * b]
        ):
            require(
                [scores[t] == maxima[t] for t in range(start, start + d)]
                == [True] * count + [False] * (d - count),
                'four-run exact whole-future pd-prefix counts',
            )
        result = construct(states, starts, ranks)
        amplitude = -(2 ** (131 * b + 1)) * 3 ** (90 * b)
        expected = [1] + [0] * (19 * b - 1) + [amplitude, -3 * amplitude]
        expected += [0] * (14 * b - 2)
        require(result.inverse == expected, 'four-run exact inverse pulse')
        u0, u1, u2, u3 = result.cores
        require(
            3 ** (100 * b) * u0 + 1 == 2 ** (150 * b + 1) * u1
            and 3 ** (150 * b) * u1 + 1 == 2 ** (225 * b + 1) * u2
            and 3 ** (225 * b) * u2 + 1 == 2 ** (350 * b + 1) * u3,
            'four-run actual core transports',
        )
        require(
            result.block_values[:3]
            == [2 ** (150 * b + 1 - n) * u1 for n in [4 * b, 10 * b, 19 * b]],
            'four-run SAME nested pure-halving endpoints',
        )
        require(
            result.primitives[:3] == [1, 1, 1],
            'four-run first three FULL primitive values',
        )
        raw = 2 ** (117 * b + 1) * (u1 + 3 ** (200 * b) * u3)
        primitive = integer(
            Fraction(u1 + 3 ** (200 * b) * u3, 2 ** (225 * b + 1)),
            'four-run primitive formula integrality',
        )
        require(result.block_values[-1] == raw, 'four-run first pulse original value')
        require(valuation(raw, 2) == 342 * b + 2, 'four-run full binary content')
        require(result.contents[-1] == 2 ** (342 * b + 2), 'four-run full odd content')
        require(
            result.primitives[-1] == primitive > 3 ** (100 * b),
            'four-run paid primitive exceeds entire modulus',
        )
        require(
            3 ** (350 * b) * u3 - 1 > 0
            and (3 ** (350 * b) * u3 - 1) % 2 ** (2475 * b) == 0,
            'four-run endpoint retains the full zero padding',
        )
        require(
            result.block_sums[1:3] == [0, 0]
            and result.block_sums[3] == 2 ** (131 * b + 1) * 3 ** (104 * b - 1),
            'four-run zero blocks and exact weighted pulse',
        )
        # Primitive values 1 cannot be substituted into the old unscaled update.
        require(
            2 ** (6 * b) * result.primitives[1] != result.primitives[0],
            'dropping primitive content changes the zero-force identity',
        )
        finite_phases(result)
