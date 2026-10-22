"""Literal return phases, original matrix determinants and full content."""

from __future__ import annotations

from fractions import Fraction
from itertools import pairwise
from math import gcd, prod
from typing import Any

from .mixed_runs import completed_profile, integer
from .panels import (
    depth,
    determinant,
    evaluated_reciprocal,
    reciprocal,
    require,
    trajectory,
    valuation,
    zero_coefficients,
)


def bridge(k: int) -> list[int]:
    """The actual Boolean word, not a changed zero carrier."""
    require(k >= 1, 'return bridge domain')
    return [0, 1, 1] * k + [0]


def phase(k: int, rank: int) -> tuple[Fraction, Fraction, int]:
    """Finite evaluation, signed residual, and exact binary content."""
    require(k >= 1 and rank >= 1, 'return phase domain')
    period = 3 * (k + 1)
    lam = Fraction(8, 9) ** (k + 1)
    h_value = 9 * (1 - lam)
    quotient, residue = divmod(rank, period)
    if residue == 0:
        residual = lam**quotient
        binary = 0
    elif residue <= 3:
        residual = (1 - h_value) * lam**quotient
        binary = 3 - residue
    else:
        residual = lam ** (quotient + 1)
        binary = period - residue
    return (1 - residual) / h_value, residual, binary


def original_matrix(states: list[int]) -> tuple[list[int], list[list[int]]]:
    """Use only actual restarted states, zero counts, and the original entries."""
    depths = [depth(state) for state in states]
    require(depths[0] >= 1, 'positive original depth')
    require(
        all(left < right for left, right in pairwise(depths)),
        'increasing original panel depths',
    )
    matrix = []
    for state in states:
        orbit = trajectory(state, depths[-1] + 1)
        zero_counts = [0]
        for value in orbit[:-1]:
            zero_counts.append(zero_counts[-1] + (value % 2 == 0))
        row = []
        for d in depths:
            entry = 3 ** zero_counts[d + 1] * (orbit[d + 1] + 1)
            require(entry % 3 == 0, 'original quotient entry is integral')
            row.append(entry // 3)
        matrix.append(row)
    return depths, matrix


def matrix_value(depths: list[int], matrix: list[list[int]]) -> int:
    """Exact determinant by column differences and a triangular Schur complement.

    Column j is replaced by 2^delta column j - 3^delta column (j-1),
    using the original columns. Its entries below row j vanish, and its
    diagonal is 2^(delta-1). The first column stays unchanged. No reciprocal
    polynomial or phase formula is used to construct or evaluate this matrix.
    """
    size = len(depths)
    require(size >= 2, 'matrix-value rank')
    transformed = [row[:] for row in matrix]
    for j in range(1, size):
        gap = depths[j] - depths[j - 1]
        for i in range(size):
            transformed[i][j] = 2**gap * matrix[i][j] - 3**gap * matrix[i][j - 1]
        require(
            transformed[j][j] == 2 ** (gap - 1),
            'direct matrix diagonal after column differences',
        )
        require(
            all(transformed[i][j] == 0 for i in range(j + 1, size)),
            'direct matrix triangularity',
        )
    solution = [Fraction(0)] * size
    for i in range(size - 1, 0, -1):
        solution[i] = Fraction(
            matrix[i][0]
            - sum(transformed[i][j] * solution[j] for j in range(i + 1, size)),
            transformed[i][i],
        )
    remainder = matrix[0][0] - sum(
        transformed[0][j] * solution[j] for j in range(1, size)
    )
    value = integer(remainder / 2 ** (size - 1), 'exact original determinant')
    modulus = 3 ** depths[0]
    residue = pow(2, -size, modulus)
    require(value % modulus == residue, 'original determinant residue')
    require(abs(value) >= min(residue, modulus - residue), 'original threshold')
    return value


def full_content(matrix: list[list[int]], value: int) -> tuple[int, int, int]:
    """Remove complete original row and column gcds, then remaining powers of two."""
    rows = [gcd(*row) for row in matrix]
    reduced = [
        [entry // content for entry in row] for row, content in zip(matrix, rows)
    ]
    columns = [gcd(*column) for column in zip(*reduced)]
    content = prod(rows) * prod(columns)
    require(value % content == 0, 'complete matrix content divides determinant')
    reduced_value = value // content
    binary = valuation(reduced_value, 2)
    primitive = reduced_value // 2**binary
    require(gcd(primitive, 6) == 1, 'remaining primitive value is prime to six')
    odd_content = content // 2 ** valuation(content, 2)
    return primitive, odd_content, content * 2**binary


def profile(entry: dict[str, Any]) -> tuple[list[int], int, int, int, int]:
    """Rebuild one retained natural completion and certify its full pd prefixes."""
    b = entry['b']
    d, e, f = 300 * b, 450 * b, 675 * b
    k, kp = 4 * b - 1, 6 * b - 1
    word = [1] * d + bridge(k) + [1] * e + bridge(kp) + [1] * f
    target = d + len(bridge(k))
    pmax = (174 * b - 4) // 5 + 1
    seed = int(entry['seed_binary'], 2)
    selected = list(range(pmax)) + list(range(target, target + 36 * b))
    states = completed_profile(word, seed, selected)
    scores = [
        3 * depth(state) - 2 * t for t, state in enumerate(states[: len(word) + 1])
    ]
    for start, length, count in (
        (0, d, pmax),
        (target, e, (261 * b - 4) // 5 + 1),
    ):
        flags = [scores[t] == max(scores[t:]) for t in range(start, start + length)]
        require(
            flags == [True] * count + [False] * (length - count),
            'complete pd-prefix counts, not just selected points',
        )
    return states, target, pmax, k, kp


def phase_checks(data: dict[str, Any]) -> None:
    """Check actual reciprocal coefficients at every phase in the declared ranges."""
    entries = data['profiles']
    require([entry['b'] for entry in entries] == [1, 2], 'return-profile coverage')
    require(8**5 * 2 > 9**5 and 3**5 > 2**7, 'universal phase-bound constants')
    for entry in entries:
        b = entry['b']
        states, target, pmax, k, kp = profile(entry)
        for start, length, count, old_k, reset_key in (
            (0, 300 * b, pmax, k, 'old_reset_coefficient'),
            (target, 450 * b, 36 * b, kp, 'later_reset_coefficient'),
        ):
            exit_state = states[start + length]
            coefficients = zero_coefficients(exit_state, count)
            expected = [
                3 ** (i // 3) if i % 3 == 0 and i <= 3 * old_k else 0
                for i in range(count)
            ]
            require(coefficients == expected, 'literal units and all sampled zeros')
            inverse = reciprocal(coefficients)
            period = 3 * (old_k + 1)
            require(
                inverse[period] == entry[reset_key] == 3 ** (old_k + 1),
                'retained reciprocal reset coefficient',
            )
            for rank in range(1, count + 1):
                actual = evaluated_reciprocal(inverse[:rank])
                total, residual, binary = phase(old_k, rank)
                h_value = sum(
                    (Fraction(8, 9) ** j for j in range(old_k + 1)),
                    start=Fraction(0),
                )
                require(
                    actual == total and 1 - h_value * actual == residual,
                    'all finite reciprocal phases',
                )
                require(
                    valuation(residual.numerator, 2) - rank == binary,
                    'phase binary valuation with odd denominator',
                )
                require(0 < total < 2, 'positive evaluated inverse')
                if rank >= 4:
                    require(total >= Fraction(1, 9), 'post-return positive floor')


def check_pair(
    states: list[int], start: int, b: int, p: int, q: int, expected_binary: int
) -> None:
    """Compare a phase formula with the original natural matrix and its contents."""
    d, e = 300 * b, 450 * b
    k, kp = 4 * b - 1, 6 * b - 1
    length, ones = len(bridge(k)), 2 * k
    target = start + d + length
    pmax = (174 * b - 4) // 5 + 1
    require(4 <= p <= pmax and 4 <= q <= 36 * b, 'proved two-block rank domain')
    selected = states[start : start + p][::-1] + states[target : target + q][::-1]
    depths, matrix = original_matrix(selected)
    value = matrix_value(depths, matrix)
    require(
        8 * matrix[0][3] == 27 * matrix[0][0] + 12,
        'literal first-return row relation controlling odd content',
    )
    if p == q == 4:
        require(value == determinant(matrix), 'small independent Bareiss comparison')
    later_depths, later_matrix = original_matrix(states[target : target + q][::-1])
    later = matrix_value(later_depths, later_matrix)
    v = (states[target] + 1) // 2**e
    p_value, residual, p_binary = phase(k, p)
    q_value, _, q_binary = phase(kp, q)
    require(
        2**q * later == 1 + 3**e * v * q_value,
        'actual later reciprocal equals original later determinant',
    )
    require(valuation(later, 2) == q_binary, 'later content from the long next run')
    first_term = residual * later / 2**p
    endpoint = Fraction(2 ** (length + e - p - q), 3**ones) * v * p_value
    require(value == first_term + endpoint, 'same two-block signed value')
    require(2 * endpoint < abs(first_term), 'paid endpoint cannot cancel first term')
    require((value > 0) == (residual > 0), 'exact residual sign phase')
    h_value = sum((Fraction(8, 9) ** j for j in range(k + 1)), start=Fraction(0))
    kap = integer(3**ones * h_value, 'literal bridge denominator')
    sigma = integer(3 ** (p - 1) * p_value, 'reciprocal denominator')
    alpha = integer(
        Fraction(3 ** (ones + p - 1) - kap * sigma, 2**p),
        'contact binary divisor',
    )
    numerator = alpha * later + 2 ** (length + e - p - q) * v * sigma
    require(
        numerator == 3 ** (ones + p - 1) * value
        and valuation(numerator, 3) == ones + p - 1,
        'all evaluated ternary content is paid',
    )
    total_binary = p_binary + q_binary
    require(
        valuation(value, 2) == expected_binary == total_binary,
        'retained total binary content',
    )
    require(
        all(gcd(*row) == 2 ** valuation(gcd(*row), 2) for row in matrix)
        and all(
            gcd(*column) == 2 ** valuation(gcd(*column), 2) for column in zip(*matrix)
        ),
        'every original row and column has only binary content',
    )
    primitive, odd_content, divisor = full_content(matrix, value)
    require(
        odd_content == 1 and primitive == value // 2**total_binary,
        'complete primitive value agrees with exact binary removal',
    )
    require(
        abs(primitive) > 3**d >= 3 ** depths[0],
        'primitive norm stays above the whole transported modulus',
    )
    modulus = 3 ** depths[0]
    require(
        primitive % modulus == pow(2 ** (p + q) * divisor, -1, modulus),
        'same threshold transported through every content factor',
    )


def pointed(states: list[int], start: int, b: int, q: int) -> None:
    """The canonical moving anchor, its core contraction and all odd content."""
    d, e, k, kp = 300 * b, 450 * b, 4 * b - 1, 6 * b - 1
    length = len(bridge(k))
    pmax = (174 * b - 4) // 5 + 1
    last, target = start + pmax - 1, start + d + length
    a = depth(states[last])
    require(a == d - pmax + 1, 'canonical last pd depth')
    gap = target - last
    delta = 3 * a + 2 * gap - 3 * e
    require(delta == (174 * b - 4) % 5, 'canonical score phase')
    target_score = 3 * e - 2 * target
    require(
        all(
            3 * depth(states[t]) - 2 * t < target_score for t in range(last + 1, target)
        ),
        'canonical pair has no intervening pd point',
    )
    u, v = (states[last] + 1) // 2**a, (states[target] + 1) // 2**e
    require(
        v**3 * 32**gap <= u**3 * 2**delta * 27**gap and v < u,
        'canonical real contraction on the SAME orbit',
    )
    selected = [states[last], *states[target : target + q][::-1]]
    depths, matrix = original_matrix(selected)
    value = matrix_value(depths, matrix)
    later_depths, later_matrix = original_matrix(states[target : target + q][::-1])
    later = matrix_value(later_depths, later_matrix)
    _, _, q_binary = phase(kp, q)
    h_value = sum((Fraction(8, 9) ** j for j in range(k + 1)), start=Fraction(0))
    expected = (1 - h_value) * later / 2 + Fraction(
        2 ** (length + e - 1 - q) * v, 3 ** (2 * k)
    )
    require(value == expected < 0, 'canonical pointed signed value')
    require(valuation(value, 2) == q_binary + 2, 'pointed full binary content')
    primitive, odd_content, divisor = full_content(matrix, value)
    c = 9**k - 8**k
    require(c**2 % odd_content == 0, 'pointed full odd content divides bridge cost')
    require(abs(primitive) > 3**d > 3**a, 'pointed primitive exceeds original modulus')
    modulus = 3**a
    require(
        primitive % modulus == pow(2 ** (q + 1) * divisor, -1, modulus),
        'pointed residue transported through odd and binary content',
    )


def panel_checks(data: dict[str, Any]) -> None:
    """Ten original two-block panels and seven pointed panels across all phases."""
    coverage = {
        1: [(4, 4), (12, 18), (13, 19), (16, 22), (25, 36), (35, 36)],
        2: [(24, 36), (25, 37), (28, 40), (69, 72)],
    }
    for entry in data['profiles']:
        b = entry['b']
        require(
            [(row['p'], row['q']) for row in entry['cases']] == coverage[b],
            'two-block reset and boundary coverage',
        )
        require(
            entry['pointed_ranks'] == ([4, 18, 19, 36] if b == 1 else [36, 37, 72]),
            'pointed rank and reset coverage',
        )
        states, _, _, _, _ = profile(entry)
        for row in entry['cases']:
            check_pair(states, 0, b, row['p'], row['q'], row['binary_content'])
        for q in entry['pointed_ranks']:
            pointed(states, 0, b, q)


def chain_checks(data: dict[str, Any]) -> None:
    """Two consecutive triples on ONE natural completion, including all pd guards."""
    entries = data['chains']
    require([entry['triples'] for entry in entries] == [2], 'coherent triple coverage')
    for entry in entries:
        m = entry['triples']
        depths = [75 * 2 ** (m + 1 - i) * 3**i for i in range(m + 2)]
        require(entry['depths'] == depths == [600, 900, 1350, 2025], 'chain depths')
        word, starts = [], []
        for i, d in enumerate(depths):
            starts.append(len(word))
            word += [1] * d
            if i + 1 < len(depths):
                word += bridge(d // 75 - 1)
        selected = []
        for i in range(m):
            b = 2 ** (m - 1 - i) * 3**i
            pmax = (174 * b - 4) // 5 + 1
            selected += list(range(starts[i], starts[i] + pmax))
            selected += list(range(starts[i + 1], starts[i + 1] + 36 * b))
        states = completed_profile(word, int(entry['seed_binary'], 2), selected)
        for i in range(m):
            b = 2 ** (m - 1 - i) * 3**i
            check_pair(states, starts[i], b, 12 * b, 18 * b, 0)
            pointed(states, starts[i], b, 18 * b)


def joint_checks(data: dict[str, Any]) -> None:
    """Six genuinely joint three-run matrices on one completed natural orbit."""
    entry = data['chains'][0]
    coverage = [
        (4, 4, 4, 102),
        (24, 36, 54, 0),
        (25, 36, 55, 4),
        (25, 37, 55, 6),
        (28, 40, 58, 102),
        (69, 72, 108, 3),
    ]
    require(
        [tuple(row) for row in entry['joint_cases']] == coverage,
        'joint resets, opposite signs and rank-boundary coverage',
    )
    word, starts = [], []
    for i, d in enumerate(entry['depths']):
        starts.append(len(word))
        word += [1] * d
        if i + 1 < len(entry['depths']):
            word += bridge(d // 75 - 1)
    selected = sorted(
        {
            starts[i] + j
            for row in coverage
            for i, rank in enumerate(row[:3])
            for j in range(rank)
        }
    )
    states = completed_profile(word, int(entry['seed_binary'], 2), selected)
    d, e, f = 600, 900, 1350
    k1, k2, k3 = 7, 11, 17
    length1, length2 = len(bridge(k1)), len(bridge(k2))
    ones1, ones2 = 2 * k1, 2 * k2
    u, v, w = [
        (states[start] + 1) // 2**length for start, length in zip(starts, (d, e, f))
    ]
    for p, q, r, expected_binary in coverage:
        chosen = [
            state
            for start, rank in zip(starts, (p, q, r))
            for state in states[start : start + rank][::-1]
        ]
        depths, matrix = original_matrix(chosen)
        value = matrix_value(depths, matrix)
        if p == q == r == 4:
            require(value == determinant(matrix), 'small joint Bareiss comparison')
        p_value, first_residual, first_binary = phase(k1, p)
        q_value, second_residual, second_binary = phase(k2, q)
        r_value, _, third_binary = phase(k3, r)
        total_rank = p + q + r
        pairing = (
            1
            + 3**d * u * p_value
            + 3**e * v * first_residual * q_value
            + 3**f * w * first_residual * second_residual * r_value
        ) / 2**total_rank
        require(pairing == value, 'original joint three-core pairing')
        last_depths, last_matrix = original_matrix(
            states[starts[2] : starts[2] + r][::-1]
        )
        last = matrix_value(last_depths, last_matrix)
        require(
            2**r * last == 1 + 3**f * w * r_value,
            'actual final one-run panel',
        )
        main = first_residual * second_residual * last / 2 ** (p + q)
        endpoint2 = (
            Fraction(2 ** (length2 + f - total_rank), 3**ones2)
            * w
            * first_residual
            * q_value
        )
        endpoint1 = Fraction(2 ** (length1 + e - total_rank), 3**ones1) * v * p_value
        require(
            value == main + endpoint2 + endpoint1, 'joint signed transport identity'
        )
        require(
            2 * (abs(endpoint1) + abs(endpoint2)) < abs(main),
            'both actual endpoints fail to cancel the signed main term',
        )
        require((value > 0) == (main > 0), 'joint positive and negative sign phases')
        clearing1, clearing2 = ones1 + p - 1, ones2 + q - 1
        sigma1 = integer(3 ** (p - 1) * p_value, 'first joint reciprocal clearing')
        sigma2 = integer(3 ** (q - 1) * q_value, 'second joint reciprocal clearing')
        a1 = integer(3**clearing1 * first_residual / 2**p, 'first joint contact')
        a2 = integer(3**clearing2 * second_residual / 2**q, 'second joint contact')
        numerator = (
            a1 * a2 * last
            + a1 * 2 ** (length2 + f - q - r) * w * sigma2
            + 3**clearing2 * 2 ** (length1 + e - total_rank) * v * sigma1
        )
        require(
            numerator == 3 ** (clearing1 + clearing2) * value
            and valuation(numerator, 3) == clearing1 + clearing2,
            'all joint evaluated ternary content is paid',
        )
        binary = first_binary + second_binary + third_binary
        require(
            valuation(value, 2) == binary == expected_binary,
            'joint exact binary content after cancellation',
        )
        primitive, odd_content, divisor = full_content(matrix, value)
        require(
            odd_content == 1 and primitive == value // 2**binary,
            'joint full row and column content',
        )
        require(abs(primitive) > 3**d, 'joint primitive norm exceeds entire modulus')
        modulus = 3 ** depths[0]
        require(
            primitive % modulus == pow(2**total_rank * divisor, -1, modulus),
            'joint threshold transported through all contents',
        )
