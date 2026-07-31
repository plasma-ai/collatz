#!/usr/bin/env python3
"""Disjoint exact attack on frozen band_to_digit_transfer section (A).

Unlike the frozen drivers, this checker never evaluates a 2-adic inverse with
``pow(..., -1, 2**k)`` and never obtains a tail valuation from a forward carry
recurrence.  It:

* forms C_N from the closed, unrolled telescope;
* obtains odd-denominator binary expansions by schoolbook one-bit lifting; and
* enumerates each finite word from its last coordinate backwards.

All arithmetic is Python arbitrary-precision integer or Fraction arithmetic.
There are no floating-point operations.
"""

from __future__ import annotations

import argparse
from fractions import Fraction
from itertools import product


def inverse_odd_schoolbook(denominator: int, width: int) -> int:
    """Return denominator^{-1} mod 2^width by setting one bit at a time."""
    assert denominator > 0 and denominator & 1 and width >= 1
    value = 0
    target = 1
    for bit in range(width):
        if ((denominator * value - target) >> bit) & 1:
            value |= 1 << bit
        assert (denominator * value - target) % (1 << (bit + 1)) == 0
    return value


def prefix_arrays(depths: tuple[int, ...], gaps: tuple[int, ...]):
    """Return H_k,D_k for k=0..len(gaps), directly from prefix sums."""
    h = [0]
    d = [0]
    for k, gap in enumerate(gaps):
        d.append(sum(depths[: k + 1]))
        h.append(sum(gaps[: k + 1]) + sum(depths[1 : k + 2]))
    return h, d


def direct_carry(
    depths: tuple[int, ...], gaps: tuple[int, ...], n: int, h: list[int], d: list[int]
) -> int:
    """Closed telescope numerator, not the dossier's forward C recurrence."""
    return sum(
        (1 << h[k])
        * ((1 << gaps[k]) - 1)
        * 3 ** (d[n] - d[k + 1])
        for k in range(n)
    )


def term_mod(
    numerator: int, denominator: int, modulus_width: int
) -> int:
    modulus = 1 << modulus_width
    return numerator * inverse_odd_schoolbook(denominator, modulus_width) % modulus


def reversed_words(alphabet_max: int, hops: int):
    """Enumerate coordinates terminal-first, then reverse into word order."""
    coordinate_count = 2 * hops + 1
    for reversed_coordinates in product(
        range(1, alphabet_max + 1), repeat=coordinate_count
    ):
        coordinates = tuple(reversed(reversed_coordinates))
        yield coordinates[: hops + 1], coordinates[hops + 1 :]


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--alphabet-max", type=int, required=True)
    parser.add_argument("--hops", type=int, required=True)
    args = parser.parse_args()
    assert 1 <= args.alphabet_max <= 5
    assert 1 <= args.hops <= 6

    words = cuts = telescope_checks = 0
    extra_divisibility_mutation_fires = 0
    dropped_cutoff_bit_mutation_fires = 0
    for depths, gaps in reversed_words(args.alphabet_max, args.hops):
        h, d = prefix_arrays(depths, gaps)
        carries = [
            direct_carry(depths, gaps, n, h, d)
            for n in range(args.hops + 1)
        ]
        for n in range(args.hops + 1):
            direct_sum = sum(
                (
                    Fraction(
                        (1 << h[k]) * ((1 << gaps[k]) - 1),
                        3 ** d[k + 1],
                    )
                    for k in range(n)
                ),
                Fraction(),
            )
            assert direct_sum == Fraction(carries[n], 3 ** d[n])
            telescope_checks += 1

        for n in range(args.hops):
            # Precision H_N+1 suffices: the first omitted term is visible and
            # every subsequent term starts at H_{N+1} >= H_N+2.
            width = h[n] + 1
            modulus = 1 << width
            finite = term_mod(carries[n], 3 ** d[n], width)
            first_omitted = term_mod(
                (1 << h[n]) * ((1 << gaps[n]) - 1),
                3 ** d[n + 1],
                width,
            )
            seed_sum = (finite + first_omitted) % modulus
            tail = (seed_sum - finite) % modulus
            assert tail == 1 << h[n]
            extra_divisibility_mutation_fires += int(tail != 0)

            m_star = (-seed_sum) % modulus
            finite_seed = (-finite) % modulus
            p_inverse = inverse_odd_schoolbook(3 ** d[n], width)
            cylinder = ((1 << h[n]) - carries[n]) * p_inverse % modulus
            assert m_star == cylinder
            assert (finite_seed - m_star) % modulus == 1 << h[n]
            dropped_cutoff_bit_mutation_fires += int(finite_seed != m_star)

            if h[n] > 0:
                low_modulus = 1 << h[n]
                assert m_star % low_modulus == (
                    -carries[n]
                    * inverse_odd_schoolbook(3 ** d[n], h[n])
                    % low_modulus
                )
            cuts += 1
        words += 1

    expected_words = args.alphabet_max ** (2 * args.hops + 1)
    assert words == expected_words
    assert cuts == words * args.hops
    assert extra_divisibility_mutation_fires == cuts
    assert dropped_cutoff_bit_mutation_fires == cuts

    # A nonuniform large-coordinate boundary case attacks hidden dependence on
    # d,g <= 3.  Failing input: changing either expected tail residue below
    # makes this assertion fail.
    depths = (7, 1, 9, 2, 11)
    gaps = (8, 1, 6, 3)
    h, d = prefix_arrays(depths, gaps)
    boundary = 0
    for n in range(len(gaps)):
        width = h[n] + 1
        residue = term_mod(
            (1 << h[n]) * ((1 << gaps[n]) - 1), 3 ** d[n + 1], width
        )
        assert residue == 1 << h[n]
        boundary += 1

    print(
        "LOT1 PASS reverse/schoolbook extraction:",
        f"{words} terminal-first words, {cuts} exact-tail cuts,",
        f"{telescope_checks} closed-telescope checks, {boundary} large-coordinate cuts",
    )
    print(
        "LOT1 MUTATIONS FIRED:",
        f"extra-divisibility={extra_divisibility_mutation_fires},",
        f"dropped-cutoff-bit={dropped_cutoff_bit_mutation_fires}",
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
