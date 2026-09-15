#!/usr/bin/env python3
"""Exact finite checks for the sharp-survival argument (author evidence).

Full: length DP and scalar GF through 320, weight GF through 180,
bivariate GF through 24, exhaustive minimum splitting through 11, affine
residue realization through 10 for four odd offsets and three lifts,
first-failure thresholds through 10, and actual non-descent counts through
length 10 on [1, 2**12]. Quick reduces those finite ranges. Both modes
also run every effective-bound certificate: unmarked prefixes through
1024, marked prefixes through 4096, and exact finite logarithmic sums.
They also rebuild the exact extremal first-failure table through 512.
Record duality, shifted minima, reversal, and the three-block estimate
are checked by raw words through 11 (quick: 8), at six shifted heights
and three rational letter biases. Renewal atoms and the weight/boundary
identity are checked with strict cutoffs; finite renewal-mass sums retain
their terminal remainder through length 160 (quick: 50).
First-crossing tails are checked through the length DP horizon. Raw words
through 12 (quick: 9) check conditional crossing weights and finite moments;
residues through length 10 (quick: 7) check three odd offsets. High all-ones
cylinders check every extension through 6 further letters (quick: 4).
An abstract height-beta reset distinguishes a strict crossing from a weak one.
The two-height block bound is checked at four exact initial heights through
length 9 (quick: 7), at three rational letter probabilities.

All decisions use integers or Fractions. The universal sharp orders,
phase asymptotics, and use of L328 are proved in the accompanying text;
the finite upper-bound certificates feed the proved analytic bootstrap.
Mutations test a dropped logarithmic denominator, an incorrect weight
endpoint, and weakened finite-certificate constants. Expected full runtime:
about ten seconds on a laptop. Run from the repository root with uv.
"""

from __future__ import annotations

from fractions import Fraction
from itertools import product
from math import comb

from util.effective_bounds import check_effective_bounds
from util.failure_thresholds import maximal_failure_thresholds
from util.first_failure import check_first_failure
from util.positive_walk import check_positive_walk

from tools import Checker, evidence_parser


def positive(word: tuple[int, ...]) -> bool:
    """Test every strict prefix with exact powers."""
    weight = 0
    for length, bit in enumerate(word, 1):
        weight += bit
        if 3**weight <= 2**length:
            return False
    return True


def negative(word: tuple[int, ...]) -> bool:
    """Test every negative prefix with exact powers."""
    weight = 0
    for length, bit in enumerate(word, 1):
        weight += bit
        if 3**weight >= 2**length:
            return False
    return True


def prefix_dp(limit: int) -> list[dict[int, int]]:
    """Count all surviving words by their literal prefix weights."""
    layers = [{0: 1}]
    for length in range(1, limit + 1):
        layer: dict[int, int] = {}
        for weight, count in layers[-1].items():
            for bit in (0, 1):
                next_weight = weight + bit
                if 3**next_weight > 2**length:
                    layer[next_weight] = layer.get(next_weight, 0) + count
        layers.append(layer)
    return layers


def affine_data(word: tuple[int, ...]) -> list[tuple[int, int]]:
    """Return weight and affine carry for every prefix, including empty."""
    data = [(0, 0)]
    weight, carry = 0, 0
    for length, bit in enumerate(word, 1):
        weight += bit
        carry = 3**bit * carry + bit * 2 ** (length - 1)
        data.append((weight, carry))
    return data


def trajectory(
    start: int, length: int, offset: int
) -> tuple[tuple[int, ...], list[int]]:
    """Iterate the shortcut map over signed integers and record parities."""
    values = [start]
    word = []
    value = start
    for _ in range(length):
        bit = value % 2
        word.append(bit)
        value = (3 * value + offset) // 2 if bit else value // 2
        values.append(value)
    return tuple(word), values


def main() -> int:
    """Run the documented exact finite comparisons and mutations."""
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    length_limit = 120 if args.quick else 320
    weight_limit = 70 if args.quick else 180
    bivariate_limit = 12 if args.quick else 24
    split_limit = 8 if args.quick else 11
    arithmetic_limit = 7 if args.quick else 10
    sample_limit = 2 ** (9 if args.quick else 12)

    layers = prefix_dp(length_limit)
    check_positive_walk(checker, layers, args.quick)
    check_first_failure(checker, layers, args.quick)
    check_effective_bounds(checker, layers)
    counts = [sum(layer.values()) for layer in layers]
    terminal = [0] + [
        sum(comb(n, a) for a in range(n + 1) if 3**a > 2**n)
        for n in range(1, length_limit + 1)
    ]
    scalar_ok = all(
        n * counts[n] == sum(terminal[j] * counts[n - j] for j in range(1, n + 1))
        for n in range(1, length_limit + 1)
    )
    checker.check(f'length GF vs literal prefix DP, 1..{length_limit}', scalar_ok)
    checker.check(
        'empty word and small length counts',
        counts[:13] == [1, 1, 1, 2, 3, 4, 8, 13, 19, 38, 64, 128, 226],
    )

    bivariate_ok = True
    for n in range(1, bivariate_limit + 1):
        for a in range(n + 1):
            right = sum(
                comb(j, b) * layers[n - j].get(a - b, 0)
                for j in range(1, n + 1)
                for b in range(j + 1)
                if 3**b > 2**j
            )
            bivariate_ok &= n * layers[n].get(a, 0) == right
    checker.check(
        f'bivariate GF, every endpoint through {bivariate_limit}', bivariate_ok
    )

    maximum_lengths = [0] + [
        (3**d).bit_length() - 1 for d in range(1, weight_limit + 1)
    ]
    checker.check(
        'weight range completely covered by DP', maximum_lengths[-1] <= length_limit
    )
    weights = [1] + [
        sum(layers[n].get(d, 0) for n in range(d, maximum_lengths[d] + 1))
        for d in range(1, weight_limit + 1)
    ]
    weight_ok = all(
        d * weights[d]
        == sum(comb(maximum_lengths[j], j) * weights[d - j] for j in range(1, d + 1))
        for d in range(1, weight_limit + 1)
    )
    checker.check(
        f'weight GF vs full endpoint aggregation, 1..{weight_limit}', weight_ok
    )
    checker.check(
        'strict weight endpoints certified by powers',
        all(
            2 ** maximum_lengths[d] < 3**d < 2 ** (maximum_lengths[d] + 1)
            for d in range(1, weight_limit + 1)
        ),
    )

    split_ok = True
    split_words = 0
    for n in range(split_limit + 1):
        image_pairs = set()
        enumerated: dict[int, int] = {}
        for word in product((0, 1), repeat=n):
            split_words += 1
            weight = 0
            heights = [Fraction(1)]
            for j, bit in enumerate(word, 1):
                weight += bit
                heights.append(Fraction(3**weight, 2**j))
            split_ok &= len(set(heights)) == n + 1
            t = min(range(n + 1), key=heights.__getitem__)
            left, right = tuple(reversed(word[:t])), word[t:]
            split_ok &= negative(left) and positive(right)
            split_ok &= tuple(reversed(left)) + right == word
            image_pairs.add((left, right))
            if positive(word):
                enumerated[weight] = enumerated.get(weight, 0) + 1
        split_ok &= len(image_pairs) == 2**n and enumerated == layers[n]
    checker.check(f'unique-minimum split and raw words through {split_limit}', split_ok)
    checker.check(
        'exhaustive split population', split_words == 2 ** (split_limit + 1) - 1
    )
    checker.check(
        'two distinct good cyclic rotations',
        positive((1, 1, 1, 0)) and positive((1, 1, 0, 1)),
    )

    affine_ok = True
    threshold_ok = True
    residues_ok = True
    thresholds = [Fraction(0)] * (arithmetic_limit + 1)
    for n in range(1, arithmetic_limit + 1):
        residues = {b: set() for b in (-5, -1, 1, 3)}
        for word in product((0, 1), repeat=n):
            data = affine_data(word)
            weight, carry = data[-1]
            explicit = sum(
                bit * 3 ** (weight - data[i][0]) * 2 ** (i - 1)
                for i, bit in enumerate(word, 1)
            )
            affine_ok &= carry == explicit
            modulus = 2**n
            for b in residues:
                residue = (-b * carry * pow(3**weight, -1, modulus)) % modulus
                residues[b].add(residue)
                for lift in (-1, 0, 1):
                    start = residue + lift * modulus
                    actual_word, values = trajectory(start, n, b)
                    affine_ok &= actual_word == word
                    affine_ok &= all(
                        2**j * values[j] == 3**a * start + b * c
                        for j, (a, c) in enumerate(data)
                    )
            if positive(word[:-1]) and 3**weight < 2**n:
                threshold = Fraction(carry, 2**n - 3**weight)
                thresholds[n] = max(thresholds[n], threshold)
                threshold_ok &= word[-1] == 0 and 3**weight < 2**n < 3 ** (weight + 1)
                threshold_ok &= Fraction(carry, 3**weight) < Fraction(n, 2)
                residue = (-carry * pow(3**weight, -1, modulus)) % modulus
                low = (
                    residue
                    + (
                        (threshold.numerator // threshold.denominator - residue)
                        // modulus
                    )
                    * modulus
                )
                for start in (low, low + modulus):
                    actual_word, values = trajectory(start, n, 1)
                    threshold_ok &= actual_word == word
                    threshold_ok &= (values[-1] < start) == (start > threshold)
        residues_ok &= all(len(values) == modulus for values in residues.values())
        thresholds[n] = max(thresholds[n], thresholds[n - 1])
    checker.check(
        f'affine formulas for four offsets and signed lifts through {arithmetic_limit}',
        affine_ok,
    )
    checker.check('word-to-residue bijection at every tested length', residues_ok)
    checker.check(
        'first-failure coefficient and strict actual-descent thresholds', threshold_ok
    )
    extremal, extremal_lengths = maximal_failure_thresholds(512)
    checker.check(
        f'canonical extremal thresholds vs all words through {arithmetic_limit}',
        thresholds == extremal[: arithmetic_limit + 1],
    )
    checker.check(
        'exact extremal threshold table and 64-step arithmetic count',
        extremal_lengths[:3] == [0, 1, 2]
        and [
            (extremal_lengths[k], extremal[k].numerator // extremal[k].denominator)
            for k in (64, 128, 256, 512)
        ]
        == [(46, 281), (65, 867), (233, 4862), (485, 72058)]
        and counts[64] == 27542195013871668,
    )

    non_descent = [0] * (arithmetic_limit + 1)
    for start in range(1, sample_limit + 1):
        _, values = trajectory(start, arithmetic_limit, 1)
        still_above = True
        for n in range(1, arithmetic_limit + 1):
            still_above &= values[n] >= start
            non_descent[n] += still_above
    checker.check(
        f'actual non-descent bound on [1,{sample_limit}] through {arithmetic_limit}',
        all(
            non_descent[n]
            <= thresholds[n].numerator // thresholds[n].denominator
            + ((sample_limit + 2**n - 1) // 2**n) * counts[n]
            for n in range(1, arithmetic_limit + 1)
        ),
    )

    checker.check(
        'carry prevents strict descent at n=1, prefix 10',
        trajectory(1, 2, 1)[1][-1] == 1,
    )
    checker.check(
        'minus fixed point realizes all ones',
        trajectory(1, 12, -1) == ((1,) * 12, [1] * 13),
    )
    checker.check(
        'minus nontrivial cycle and coefficient survival',
        trajectory(5, 12, -1)[0] == (1, 1, 0) * 4 and positive((1, 1, 0) * 4),
    )
    checker.check(
        'all-ones residues distinguish positive compatibility',
        all(
            (-b * (3**n - 2**n) * pow(3**n, -1, 2**n)) % 2**n == (-b) % 2**n
            for n in range(1, 30)
            for b in (-1, 1)
        ),
    )

    checker.check(
        'dropped logarithmic denominator mutation is detected',
        any(
            n * counts[n]
            != sum(j * terminal[j] * counts[n - j] for j in range(1, n + 1))
            for n in range(1, 8)
        ),
    )
    checker.check(
        'ceiling instead of floor weight endpoint mutation is detected',
        any(
            d * weights[d]
            != sum(
                comb(maximum_lengths[j] + 1, j) * weights[d - j]
                for j in range(1, d + 1)
            )
            for d in range(1, 8)
        ),
    )
    minimal_word: tuple[int, ...] = ()
    previous_threshold = 0
    unbounded_threshold_examples = 0
    unbounded_threshold_ok = True
    for n in range(1, length_limit + 1):
        threshold = min(layers[n])
        bit = threshold - previous_threshold
        if n >= 2 and bit == 1:
            word = (*minimal_word, 0)
            weight, carry = affine_data(word)[-1]
            unbounded_threshold_ok &= positive(word[:-1]) and not positive(word)
            unbounded_threshold_ok &= weight == threshold - 1
            unbounded_threshold_ok &= Fraction(carry, 2**n - 3**weight) > Fraction(
                weight, 12
            )
            unbounded_threshold_examples += 1
        minimal_word = (*minimal_word, bit)
        previous_threshold = threshold
    checker.check(
        'minimal-prefix failure thresholds exceed weight/12 at every tested jump',
        unbounded_threshold_ok and unbounded_threshold_examples == min(layers[-1]) - 1,
    )
    print('N_3(0..12):', counts[:13])
    print('W_beta(0..12):', weights[:13])
    print('Finite evidence only; asymptotics and the L328 transfer rest on the proofs.')
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
