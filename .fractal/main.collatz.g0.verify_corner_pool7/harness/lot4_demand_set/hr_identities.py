#!/usr/bin/env python3
"""Exact attacks on HR identities (1)--(6) and their boundary clauses."""

from __future__ import annotations

import argparse
from decimal import Decimal, getcontext
from fractions import Fraction
from itertools import product

from exact_common import activation, convergents, independently_certified_digits


def fibonacci(n: int) -> int:
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return a


def advance(q_previous: int, q_current: int, word: tuple[int, ...]) -> int:
    for digit in word:
        q_previous, q_current = q_current, digit * q_current + q_previous
    return q_current


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--mutate-recurrence", action="store_true")
    parser.add_argument("--mutate-fibonacci", action="store_true")
    args = parser.parse_args()

    digits, _ = independently_certified_digits()
    p, q = convergents(digits)

    activation_rows = 0
    for r in range(3, 118):
        rhs = (digits[r + 1] - 3) * p[r] + p[r - 1] - 21
        if activation(p, r) != rhs:
            raise AssertionError(f"activation identity (1) fails at r={r}")
        if digits[r + 1] <= 2 and activation(p, r) >= 0:
            raise AssertionError(f"a_(r+1)<=2 nevertheless activates r={r}")
        if digits[r + 1] == 3 and (
            (activation(p, r) >= 0) != (p[r - 1] >= 21)
        ):
            raise AssertionError(f"digit-3 activation boundary fails at r={r}")
        activation_rows += 1

    recurrence_rows = 0
    digit_one_rows = 0
    digit_two_rows = 0
    for j in range(8, 118):
        active = [r for r in range(3, j - 1) if activation(p, r) >= 0]
        if not active:
            raise AssertionError(f"actual active inventory empty at j={j}")
        r = max(active)
        h, t = r + 1, j - r - 1
        if (q[j] > (1 << (j - r + 1))) != (Fraction(q[j], 1 << t) > 4):
            raise AssertionError(f"equation (2) index shift fails at j={j}")
        u_minus_two = Fraction(2 * q[h - 1])
        u_previous = Fraction(q[h])
        for s in range(1, t + 1):
            second_coefficient = (
                Fraction(1, 2) if args.mutate_recurrence else Fraction(1, 4)
            )
            u = (
                Fraction(digits[h + s], 2) * u_previous
                + second_coefficient * u_minus_two
            )
            exact = Fraction(q[h + s], 1 << s)
            if u != exact:
                raise AssertionError(f"recurrence (3) fails at {(j, s)}")
            if digits[h + s] == 1:
                digit_one_rows += 1
                if not u < u_previous:
                    raise AssertionError("digit 1 did not strictly decrease u")
            if digits[h + s] == 2:
                digit_two_rows += 1
                if not u > u_previous:
                    raise AssertionError("digit 2 did not strictly increase u")
            u_minus_two, u_previous = u_previous, u
            recurrence_rows += 1

    continuant_cases = 0
    universal_words = 0
    for q_previous, q_current in ((1, 2), (2, 5), (5, 12), (13, 29)):
        for t in range(1, 11):
            all_one = advance(q_previous, q_current, (1,) * t)
            fib_index = t + (2 if args.mutate_fibonacci else 1)
            fib_value = fibonacci(fib_index) * q_current + fibonacci(t) * q_previous
            if all_one != fib_value:
                raise AssertionError(f"Fibonacci identity (4) fails at t={t}")
            for word in product((1, 2), repeat=t):
                if advance(q_previous, q_current, word) < all_one:
                    raise AssertionError(f"all-1 word is not coefficientwise minimal: {word}")
                universal_words += 1
            continuant_cases += 1

    getcontext().prec = 80
    phi = (Decimal(1) + Decimal(5).sqrt()) / 2
    c_phi = Decimal(2).ln() / (Decimal(2) / phi).ln()
    if not Decimal("3.27055") < c_phi < Decimal("3.27057"):
        raise AssertionError(f"c_phi display is wrong: {c_phi}")

    all_two_cases = 0
    for q_previous in range(1, 8):
        for q_current in range(5, 13):
            for t in range(1, 13):
                value = advance(q_previous, q_current, (2,) * t)
                if not value > (1 << t) * q_current:
                    raise AssertionError("all-2 strict growth failed")
                if not Fraction(value, 1 << t) > 4:
                    raise AssertionError("q_h>4 did not preserve HR")
                all_two_cases += 1
    edge_after_one = advance(1, 4, (2,)) > 8 * 4 // 4
    if not edge_after_one:
        raise AssertionError("q_h=4 edge probe unexpectedly failed")

    print(
        "PASS HR_activation_and_recurrence "
        f"activation_rows={activation_rows} recurrence_rows={recurrence_rows} "
        f"digit1={digit_one_rows} digit2={digit_two_rows}"
    )
    print(
        "PASS HR_Fibonacci_and_universal_minimum "
        f"identities={continuant_cases} words={universal_words}"
    )
    print(f"PASS HR_c_phi value={c_phi}")
    print(
        "PASS HR_all_two_sufficient_threshold "
        f"cases={all_two_cases}; q_h=4 is a safe-edge observation, not claimed"
    )


if __name__ == "__main__":
    main()
