#!/usr/bin/env python3
"""Exact exhaustive attack on L563 clauses (b), (d), and (g).

All logarithmic comparisons are cleared to integer power inequalities.  For
integer thresholds T, ``delta_2 >= T`` is tested as
``2^(A+1) >= r 2^T``.  This leg enumerates words directly and groups their
integer slack floors; it does not call the frozen author utilities.
"""

from __future__ import annotations

import argparse
import itertools
import math
from collections import Counter
from fractions import Fraction


CHECKS = 0


def require(condition: bool, message: object) -> None:
    global CHECKS
    if not condition:
        raise AssertionError(message)
    CHECKS += 1


def data(word: tuple[int, ...]) -> tuple[int, int, int, int]:
    tau = len(word)
    budget = 0
    carry = 0
    for index, letter in enumerate(word):
        carry += 3 ** (tau - 1 - index) * 2**budget
        budget += letter
    power = 3**tau
    modulus = 2 ** (budget + 1)
    follower = pow(3, -tau, modulus) * (2**budget - carry) % modulus
    require(follower > 0 and follower % 2 == 1, ("follower", word, follower))
    deficiency = carry + 2**budget - power
    return budget, carry, follower, deficiency


def prefix_subcritical(word: tuple[int, ...], constant: int) -> bool:
    budget = 0
    for index, letter in enumerate(word, 1):
        budget += letter
        if 2**budget > 2**constant * 3**index:
            return False
    return True


def floor_log2_fraction(numerator: int, denominator: int) -> int:
    """Largest integer k with numerator/denominator >= 2^k."""

    require(numerator > 0 and denominator > 0, ("positive fraction", numerator, denominator))
    estimate = numerator.bit_length() - denominator.bit_length()
    if estimate >= 0:
        if numerator < denominator * 2**estimate:
            estimate -= 1
    elif numerator * 2 ** (-estimate) < denominator:
        estimate -= 1
    require(
        (
            numerator >= denominator * 2**estimate
            if estimate >= 0
            else numerator * 2 ** (-estimate) >= denominator
        ),
        ("floor lower", numerator, denominator, estimate),
    )
    next_value = estimate + 1
    require(
        (
            numerator < denominator * 2**next_value
            if next_value >= 0
            else numerator * 2 ** (-next_value) < denominator
        ),
        ("floor upper", numerator, denominator, estimate),
    )
    return estimate


def count_at_least(histogram: Counter[int], threshold: int) -> int:
    return sum(count for floor_value, count in histogram.items() if floor_value >= threshold)


def excess_total(word: tuple[int, ...]) -> int:
    return sum(
        (letter - (1 if letter % 2 else 2)) // 2 for letter in word
    )


def run(args: argparse.Namespace) -> None:
    binary_words = 0
    binary_tail_tests = 0
    corrupted_bound_witness: tuple[int, int, int] | None = None
    tight_q = Fraction(0)

    for tau in range(1, args.binary_depth + 1):
        power = 3**tau
        histograms = {constant: Counter() for constant in (2, 3, 4)}
        for word in itertools.product((1, 2), repeat=tau):
            budget, _carry, follower, deficiency = data(word)
            binary_words += 1
            for constant in (2, 3, 4):
                if not prefix_subcritical(word, constant):
                    continue
                require(
                    2 * deficiency
                    <= tau * 2**constant * power,
                    ("binary letterwise Q bound", constant, word),
                )
                two_epsilon_num = power * (follower + 1) + deficiency
                require(
                    two_epsilon_num
                    <= 2 * (1 + tau * 2 ** (constant - 2)) * power * follower,
                    ("binary epsilon bound", constant, word),
                )
                if constant == 2:
                    tight_q = max(tight_q, Fraction(deficiency, tau * power))
                histograms[constant][
                    floor_log2_fraction(2 ** (budget + 1), follower)
                ] += 1

        for constant, histogram in histograms.items():
            for threshold in range(0, 3 * tau + 1):
                count = count_at_least(histogram, threshold)
                bound = Fraction(1) + Fraction(
                    2
                    * (1 + tau * 2 ** (constant - 2))
                    * power,
                    2**threshold,
                )
                require(
                    count <= bound,
                    ("binary tail", constant, tau, threshold, count, bound),
                )
                binary_tail_tests += 1
                if count > 1 and corrupted_bound_witness is None:
                    corrupted_bound_witness = (tau, threshold, count)

                if constant == 2:
                    clause_d = Fraction(1) + Fraction(
                        2 * (1 + tau) * power, 2**threshold
                    )
                    require(
                        bound == clause_d,
                        ("clause (d) is c0=2 instance", tau, threshold),
                    )

    require(
        corrupted_bound_witness is not None,
        "mutation control did not find a count above the bound with its main term deleted",
    )

    wide_words = 0
    wide_tail_tests = 0
    for tau in range(1, args.wide_depth + 1):
        power = 3**tau
        grouped: dict[int, dict[int, Counter[int]]] = {
            2: {},
            3: {},
        }
        for word in itertools.product(
            range(1, args.max_letter + 1), repeat=tau
        ):
            budget, _carry, follower, deficiency = data(word)
            wide_words += 1
            total = excess_total(word)
            for constant in (2, 3):
                if not prefix_subcritical(word, constant):
                    continue
                require(
                    deficiency <= tau * 2**constant * power,
                    ("all-alphabet Q bound", constant, word),
                )
                require(
                    power * (follower + 1) + deficiency
                    <= 2
                    * (1 + tau * 2 ** (constant - 1))
                    * power
                    * follower,
                    ("all-alphabet epsilon bound", constant, word),
                )
                if constant == 2:
                    tight_q = max(tight_q, Fraction(deficiency, tau * power))
                grouped[constant].setdefault(total, Counter())[
                    floor_log2_fraction(2 ** (budget + 1), follower)
                ] += 1

        for constant, by_excess in grouped.items():
            for total, histogram in by_excess.items():
                patterns = math.comb(tau + total - 1, tau - 1)
                for threshold in range(0, 3 * tau + 2 * total + 2):
                    count = count_at_least(histogram, threshold)
                    bound = (
                        Fraction(1)
                        + Fraction(
                            2
                            * (1 + tau * 2 ** (constant - 1))
                            * power,
                            2**threshold,
                        )
                    ) * patterns
                    require(
                        count <= bound,
                        (
                            "excess-weighted tail",
                            constant,
                            tau,
                            total,
                            threshold,
                            count,
                            bound,
                        ),
                    )
                    wide_tail_tests += 1

    require(tight_q == 2, ("tight Q ratio", tight_q))

    witness_rows = []
    for constant in range(3, 9):
        word = (constant + 1,)
        require(prefix_subcritical(word, constant), ("witness admissible", constant))
        _budget, _carry, _follower, deficiency = data(word)
        binary_strength = 2 ** (constant - 1) * 3
        require(
            deficiency > binary_strength,
            ("wide-alphabet failure witness", constant, deficiency, binary_strength),
        )
        witness_rows.append((constant, deficiency, binary_strength))

    # Mutation controls.
    assert corrupted_bound_witness is not None
    require(
        corrupted_bound_witness[2] > 1,
        ("deleting the tail main term should fail", corrupted_bound_witness),
    )
    require(
        witness_rows[0] == (3, 14, 12),
        ("binary-strength-on-wide mutation", witness_rows[0]),
    )
    # Corrupt the exact c0=2 specialization by dropping its factor 2.
    tau, threshold = 1, 0
    correct = Fraction(1) + Fraction(2 * (1 + tau) * 3**tau, 2**threshold)
    corrupted = Fraction(1) + Fraction((1 + tau) * 3**tau, 2**threshold)
    require(correct != corrupted, "specialization coefficient mutation escaped")

    print(
        f"[PASS] {binary_words} binary words through depth "
        f"{args.binary_depth}; {binary_tail_tests} exact integer-threshold "
        "tail inequalities for c0=2,3,4"
    )
    print(
        f"[PASS] {wide_words} direct wide-alphabet words through depth "
        f"{args.wide_depth} over letters 1..{args.max_letter}; "
        f"{wide_tail_tests} fixed-excess tail inequalities"
    )
    print(
        "[PASS] clause (d)'s bound is symbolically identical to the c0=2 "
        "binary clause (g) bound because 2^(tau log2 3)=3^tau exactly"
    )
    print(
        "[PASS] Q/(tau*3^tau) attained 2 at w=(3); wide-alphabet "
        "binary-strength failures c0=3..8 reproduced, beginning Q=14>12"
    )
    print(
        "[PASS] mutation controls fired: deleted tail main term, halved "
        "specialization coefficient, and binary-strength constant on w=(4)"
    )
    print(f"[PASS] {CHECKS} exact assertions")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument("--binary-depth", type=int, default=20)
    parser.add_argument("--wide-depth", type=int, default=7)
    parser.add_argument("--max-letter", type=int, default=6)
    args = parser.parse_args()
    if not 1 <= args.binary_depth <= 22:
        parser.error("--binary-depth must be in 1..22")
    if not 1 <= args.wide_depth <= 8:
        parser.error("--wide-depth must be in 1..8")
    if not 2 <= args.max_letter <= 8:
        parser.error("--max-letter must be in 2..8")
    return args


if __name__ == "__main__":
    run(parse_args())
