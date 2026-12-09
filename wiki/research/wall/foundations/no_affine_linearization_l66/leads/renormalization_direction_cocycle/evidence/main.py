#!/usr/bin/env python3
"""Exact first probe of the (rho, D) standard-word ladder.

Scope
-----
The input is exactly the ten continued-fraction rungs certified by L261:

    1/1, 2/1, 3/2, 8/5, 19/12, 65/41, 84/53, 485/306,
    1054/665, 24727/15601.

Words and the functions rho and D use L337's Syracuse convention:

    s_0 = (1), s_1 = (2), s_j = s_{j-1}^{a_j} s_{j-2},
    rho(w) = sum_i 3^(|w|-1-i) 2^E_i,
    D(w) = 2^E(w) - 3^|w|.

The script checks, in exact integer/rational arithmetic:

* all ten word totals, their prefix-discrepancy bound, and all eight
  noninitial companion transfers;
* all nine adjacent Wronskians;
* the exact affine-chart separation |rho_j/D_j-rho_{j-1}/D_{j-1}|;
* two genuine projective separations, the inverse-chart difference and
  the squared normalized wedge;
* the coarse q_j q_{j+1}/32 bounds wherever the next certified rung exists;
* the unconditional last-term bound rho_j >= 2^(p_j - 2) and its
  Christoffel-free rate |rho_j/D_j| > q_{j+1}/8;
* sign covariance: rho changes sign for 3n-1, while D and every transfer
  matrix remain unchanged;
* endpoint sign alternation (rho_j > 0 with sign(D_j) alternating) and
  the nested slope brackets around log_2 3 of width 1/(q_j q_{j+1}).

This finite probe cannot decide continuous, Holder, or bounded cohomology on
an as-yet-unconstructed compact Gauss-shift carrier.  It only audits the
restricted ladder transport and its projective behavior at the certified
rungs.

Standard library only.  ``--quick`` is accepted for evidence-runner
compatibility and performs the same millisecond-scale exact check.
"""

from __future__ import annotations

import argparse
import itertools
from fractions import Fraction

RUNGS = (
    (1, 1),
    (2, 1),
    (3, 2),
    (8, 5),
    (19, 12),
    (65, 41),
    (84, 53),
    (485, 306),
    (1054, 665),
    (24727, 15601),
)


def rho(word: tuple[int, ...]) -> int:
    """L337's positive-sign Bohm--Sontacchi numerator."""
    total = 0
    prefix_sum = 0
    length = len(word)
    for i, exponent in enumerate(word):
        total += 3 ** (length - 1 - i) * 2**prefix_sum
        prefix_sum += exponent
    return total


def partial_quotients() -> tuple[int | None, ...]:
    """Recover a_j from the pinned convergents, checking both coordinates."""
    values: list[int | None] = [None, None]
    for j in range(2, len(RUNGS)):
        p, q = RUNGS[j]
        p1, q1 = RUNGS[j - 1]
        p2, q2 = RUNGS[j - 2]
        if (p - p2) % p1 != 0:
            raise AssertionError(f'p recurrence divisibility failed at j={j}')
        a_j = (p - p2) // p1
        if a_j <= 0:
            raise AssertionError(f'non-positive partial quotient at j={j}: {a_j}')
        if q != a_j * q1 + q2:
            raise AssertionError(f'q recurrence mismatch at j={j}')
        values.append(a_j)
    return tuple(values)


def standard_words(a: tuple[int | None, ...]) -> tuple[tuple[int, ...], ...]:
    """Generate the standard words ``s_j = s_{j-1}^{a_j} s_{j-2}``."""
    words: list[tuple[int, ...]] = [(1,), (2,)]
    for j in range(2, len(RUNGS)):
        a_j = a[j]
        if a_j is None:
            raise AssertionError(f'missing partial quotient at j={j}')
        words.append(words[j - 1] * a_j + words[j - 2])
    return tuple(words)


def recurrence_coefficients(j: int, a_j: int) -> tuple[int, int]:
    """L337 N1 coefficients c_j,d_j for the standard-word recursion."""
    p1, q1 = RUNGS[j - 1]
    _, q2 = RUNGS[j - 2]
    c_j = sum(3 ** ((a_j - 1 - t) * q1 + q2) * 2 ** (t * p1) for t in range(a_j))
    d_j = 2 ** (a_j * p1)
    return c_j, d_j


def matmul2(
    left: tuple[tuple[int, int], tuple[int, int]],
    right: tuple[tuple[int, int], tuple[int, int]],
) -> tuple[tuple[int, int], tuple[int, int]]:
    """Multiply two 2x2 integer matrices."""
    return (
        (
            left[0][0] * right[0][0] + left[0][1] * right[1][0],
            left[0][0] * right[0][1] + left[0][1] * right[1][1],
        ),
        (
            left[1][0] * right[0][0] + left[1][1] * right[1][0],
            left[1][0] * right[0][1] + left[1][1] * right[1][1],
        ),
    )


def floor_log2_fraction(value: Fraction) -> int:
    """Return floor(log_2(value)) by integer comparisons only."""
    if value <= 0:
        raise AssertionError(
            f'floor_log2_fraction requires positive value, got {value}'
        )
    numerator = value.numerator
    denominator = value.denominator
    candidate = numerator.bit_length() - denominator.bit_length()
    if candidate >= 0:
        return candidate if numerator >= denominator << candidate else candidate - 1
    return candidate if numerator << (-candidate) >= denominator else candidate - 1


def bit_row(value: Fraction) -> str:
    """Format numerator bit-length, denominator bit-length, and ``floor_log2``."""
    return (
        f'num_bits={value.numerator.bit_length():5d} '
        f'den_bits={value.denominator.bit_length():5d} '
        f'floor_log2={floor_log2_fraction(value):4d}'
    )


def main() -> None:
    """Run all exact standard-word ladder checks across the ten L261 convergents."""
    parser = argparse.ArgumentParser()
    parser.add_argument(
        '--quick',
        action='store_true',
        help='accepted for runner compatibility; the exact domain is unchanged',
    )
    parser.parse_args()

    a = partial_quotients()
    words = standard_words(a)
    vectors: list[tuple[int, int]] = []
    prefix_discrepancies: list[Fraction] = []

    print('DOMAIN: the ten L261-certified convergents; exact integers throughout')
    print('j  (p,q)          a_j  rho_bits  |D|_bits  sign(D)')
    for j, (word, (p, q)) in enumerate(zip(words, RUNGS, strict=True)):
        if len(word) != q:
            raise AssertionError(f'word length mismatch at j={j}: {len(word)} != {q}')
        if sum(word) != p:
            raise AssertionError(f'word sum mismatch at j={j}: {sum(word)} != {p}')
        if not (set(word) <= {1, 2}):
            raise AssertionError(f'unexpected letters at j={j}: {set(word)}')
        prefix_sum = 0
        discrepancies: list[Fraction] = []
        for i, exponent in enumerate(word):
            discrepancies.append(abs(Fraction(prefix_sum * q - i * p, q)))
            prefix_sum += exponent
        max_discrepancy = max(discrepancies)
        if max_discrepancy >= 1:
            raise AssertionError(f'prefix discrepancy >= 1 at j={j}: {max_discrepancy}')
        prefix_discrepancies.append(max_discrepancy)
        rho_j = rho(word)
        D_j = 2**p - 3**q
        if rho_j <= 0 or D_j == 0:
            raise AssertionError(f'invalid (rho, D) at j={j}: {(rho_j, D_j)}')
        vectors.append((rho_j, D_j))
        print(
            f'{j:1d}  ({p:5d},{q:5d}) '
            f'{"-" if a[j] is None else a[j]:>5} '
            f'{rho_j.bit_length():9d} {abs(D_j).bit_length():9d} '
            f'{"+" if D_j > 0 else "-"}'
        )

    # The companion transport acts on the adjacent-column frame
    #
    #   F_j = [v_j v_{j-1}] = F_{j-1} R_j,
    #   R_j = [[c_j, 1], [d_j, 0]].
    #
    # There is no canonical first-order matrix taking v_{j-1} alone to v_j;
    # the adjacent frame is the precise first-order state.
    for j in range(2, len(RUNGS)):
        a_j = a[j]
        if a_j is None:
            raise AssertionError(f'missing partial quotient at j={j}')
        c_j, d_j = recurrence_coefficients(j, a_j)
        rho_j, D_j = vectors[j]
        rho_1, D_1 = vectors[j - 1]
        rho_2, D_2 = vectors[j - 2]
        if rho_j != c_j * rho_1 + d_j * rho_2:
            raise AssertionError(f'rho recurrence failed at j={j}')
        if D_j != c_j * D_1 + d_j * D_2:
            raise AssertionError(f'D recurrence failed at j={j}')
        F_previous = ((rho_1, rho_2), (D_1, D_2))
        R_j = ((c_j, 1), (d_j, 0))
        F_j = ((rho_j, rho_1), (D_j, D_1))
        if matmul2(F_previous, R_j) != F_j:
            raise AssertionError(f'companion matrix transfer failed at j={j}')
        if -d_j == 0:  # det(R_j), hence R_j is in GL(2,Q).
            raise AssertionError(f'zero determinant for R_{j}')

    print()
    print('[PASS] all ten word totals and all eight companion transfers are exact')
    print(
        '[PASS] every certified standard word has prefix discrepancy < 1 :: '
        + str([str(value) for value in prefix_discrepancies])
    )
    for j in range(len(RUNGS) - 1):
        _, q = RUNGS[j]
        _, q_next = RUNGS[j + 1]
        rho_j, D_j = vectors[j]
        core_magnitude = abs(Fraction(rho_j, D_j))
        if core_magnitude <= Fraction(q * q_next, 32):
            raise AssertionError(f'core magnitude lower bound failed at j={j}')
        if abs(Fraction(D_j, rho_j)) >= Fraction(32, q * q_next):
            raise AssertionError(f'inverse chart upper bound failed at j={j}')
    print(
        '[PASS] on the first nine rungs, |rho_j/D_j| > '
        'q_j q_{j+1}/32 and |D_j/rho_j| < 32/(q_j q_{j+1})'
    )

    # The unconditional half needs no prefix discrepancy: every letter lies
    # in {1, 2} (asserted per word above), so the last term of rho alone
    # gives rho_j >= 2^(p_j - 2).
    for j, (word, (p, _)) in enumerate(zip(words, RUNGS, strict=True)):
        rho_j, _ = vectors[j]
        if word[-1] > 2:
            raise AssertionError(f'last letter exceeds 2 at j={j}: {word[-1]}')
        if rho_j < 2 ** (p - 2):
            raise AssertionError(f'unconditional rho lower bound failed at j={j}')
    for j in range(len(RUNGS) - 1):
        _, q_next = RUNGS[j + 1]
        rho_j, D_j = vectors[j]
        if abs(Fraction(rho_j, D_j)) <= Fraction(q_next, 8):
            raise AssertionError(f'unconditional rate failed at j={j}')
    print(
        '[PASS] rho_j >= 2^(p_j - 2) at all ten rungs, hence '
        '|rho_j/D_j| > q_{j+1}/8 on the first nine -- the unconditional '
        'rate, no Christoffel input'
    )
    print()
    print(
        'j  W_exp  raw |Delta(rho/D)|                         '
        'inverse-chart |Delta(D/rho)|                  normalized wedge^2'
    )

    raw_deltas: list[Fraction] = []
    inverse_deltas: list[Fraction] = []
    normalized_wedge_squares: list[Fraction] = []
    scaled_inverse: list[Fraction] = []
    scaled_wedge: list[Fraction] = []

    for j in range(1, len(RUNGS)):
        p, q = RUNGS[j]
        p0, q0 = RUNGS[j - 1]
        rho_j, D_j = vectors[j]
        rho_0, D_0 = vectors[j - 1]

        signed_wronskian = rho_j * D_0 - rho_0 * D_j
        expected = (-1) ** j * 2 ** (p + p0 - 2)
        if signed_wronskian != expected:
            raise AssertionError(f'Wronskian mismatch at j={j}')

        raw_delta = abs(Fraction(rho_j, D_j) - Fraction(rho_0, D_0))
        # Because adjacent D's have opposite signs, the absolute denominator
        # is required.  Omitting it gives the wrong sign.
        if raw_delta != Fraction(abs(expected), abs(D_j * D_0)):
            raise AssertionError(f'raw_delta identity failed at j={j}')

        inverse_delta = abs(Fraction(D_j, rho_j) - Fraction(D_0, rho_0))
        if inverse_delta != Fraction(abs(expected), rho_j * rho_0):
            raise AssertionError(f'inverse_delta identity failed at j={j}')

        normalized_wedge_square = Fraction(
            expected * expected,
            (rho_j * rho_j + D_j * D_j) * (rho_0 * rho_0 + D_0 * D_0),
        )
        q_product = q * q0

        raw_deltas.append(raw_delta)
        inverse_deltas.append(inverse_delta)
        normalized_wedge_squares.append(normalized_wedge_square)
        scaled_inverse.append(inverse_delta * q_product)
        scaled_wedge.append(normalized_wedge_square * q_product * q_product)

        print(
            f'{j:1d} {p + p0 - 2:6d}  '
            f'{bit_row(raw_delta)}   '
            f'{bit_row(inverse_delta)}   '
            f'{bit_row(normalized_wedge_square)}'
        )

    if not all(
        D_j * vectors[j - 1][1] < 0 for j, (_, D_j) in enumerate(vectors[1:], 1)
    ):
        raise AssertionError('adjacent D signs did not alternate')
    if not all(x < y for x, y in itertools.pairwise(raw_deltas)):
        raise AssertionError('raw_deltas not strictly increasing')
    if not all(x > y for x, y in itertools.pairwise(inverse_deltas)):
        raise AssertionError('inverse_deltas not strictly decreasing')
    if not all(x > y for x, y in itertools.pairwise(normalized_wedge_squares)):
        raise AssertionError('normalized_wedge_squares not strictly decreasing')
    # Exact finite-range comparison with the natural q_j q_{j-1} scale.
    if not all(Fraction(3, 2) < x < Fraction(5, 2) for x in scaled_inverse):
        raise AssertionError('scaled_inverse out of (3/2, 5/2)')
    if not all(Fraction(1, 2) < x < 5 for x in scaled_wedge):
        raise AssertionError('scaled_wedge out of (1/2, 5)')

    print()
    print('[PASS] all nine Wronskians equal (-1)^j 2^(p_j+p_{j-1}-2)')
    print(
        '[PASS] the requested rho/D chart separation grows strictly; it is '
        'not a projective-collapse statistic'
    )
    print(
        '[PASS] genuine projective separation collapses strictly: '
        '|Delta(D/rho)| decreases, and the squared normalized wedge decreases '
        f'from {normalized_wedge_squares[0]} to a value in '
        f'[2^{floor_log2_fraction(normalized_wedge_squares[-1])}, '
        f'2^{floor_log2_fraction(normalized_wedge_squares[-1]) + 1})'
    )
    print(
        '[PASS] on these nine pairs, exact comparisons give '
        '3/2 < q_j q_{j-1}|Delta(D/rho)| < 5/2 and '
        '1/2 < (q_j q_{j-1})^2 wedge^2 < 5'
    )

    # The sign is a marked-section datum, not a datum of R_j:
    # F_j^(-) = diag(-1,1) F_j^(+).  Thus W changes sign while D and every
    # coefficient transfer remain the same.
    for j in range(1, len(RUNGS)):
        rho_j, D_j = vectors[j]
        rho_0, D_0 = vectors[j - 1]
        plus_W = rho_j * D_0 - rho_0 * D_j
        minus_W = (-rho_j) * D_0 - (-rho_0) * D_j
        if minus_W != -plus_W:
            raise AssertionError(f'sign covariance failed at j={j}')
    print(
        '[PASS] sign covariance: rho -> -rho flips the oriented Wronskian, '
        'while D, |W|, and every companion transfer R_j are sign-blind'
    )

    # The marked section's endpoints alternate: rho_j > 0 at every rung and
    # sign(D_j) = sign(2^{p_j} - 3^{q_j}) alternates, so the axis endpoints
    # rho_j/D_j run to -infinity on even rungs and +infinity on odd ones.
    signs = []
    for j, (p, q) in enumerate(RUNGS):
        rho_j, D_j = vectors[j]
        if rho_j <= 0:
            raise AssertionError(f'expected positive rho_j at j={j}')
        sign = 1 if 2**p > 3**q else -1
        if (D_j > 0) != (sign > 0):
            raise AssertionError(f'sign(D_j) mismatch at j={j}')
        signs.append(sign)
    if not all(a_s * b_s == -1 for a_s, b_s in itertools.pairwise(signs)):
        raise AssertionError('signs did not alternate')
    print(
        '[PASS] rho_j > 0 and sign(D_j) alternates at every rung: the axis '
        'endpoints reach [1:0] from opposite sides, so only an '
        'end-identifying compactification erases the mark'
    )

    # Localization: consecutive slopes lie on opposite sides of log_2 3 and
    # bracket it at width 1/(q_j q_{j+1}), nested and strictly shrinking.
    widths = []
    for j in range(len(RUNGS) - 1):
        p, q = RUNGS[j]
        p_next, q_next = RUNGS[j + 1]
        if abs(p_next * q - p * q_next) != 1:
            raise AssertionError(f'convergent unimodularity failed at j={j}')
        if signs[j] * signs[j + 1] != -1:
            raise AssertionError(f'bracket sign alternation failed at j={j}')
        widths.append(Fraction(1, q * q_next))
    if not all(x > y for x, y in itertools.pairwise(widths)):
        raise AssertionError('bracket widths not strictly shrinking')
    print(
        '[PASS] consecutive slopes bracket log_2 3 at strictly shrinking '
        'width 1/(q_j q_{j+1}): the rung inventory accumulates at the '
        'single critical slope'
    )
    print()
    print('SUMMARY: ALL CHECKS PASS')


if __name__ == '__main__':
    main()
