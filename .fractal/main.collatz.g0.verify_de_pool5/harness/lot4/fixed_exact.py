#!/usr/bin/env python3
"""Independent exact audit of adjacent/two-step/fixed-horizon constants."""

from __future__ import annotations

import argparse
import math
import sys
from fractions import Fraction
from itertools import product

from exact import (
    certified_ladder,
    determinant_by_permutations,
    fib,
    g_holds,
    w_holds,
)


GAMMA = Fraction(133, 10)


class Audit:
    def __init__(self) -> None:
        self.failures: list[str] = []

    def check(self, label: str, condition: bool, detail: str = "") -> None:
        print(
            f"[{'PASS' if condition else 'FAIL'}] {label}"
            + (f" — {detail}" if detail else "")
        )
        if not condition:
            self.failures.append(label)


def geometric_closed(length: int) -> Fraction:
    """1+gamma+...+gamma^(length-1), by the closed form."""
    if length < 0:
        raise ValueError("negative series length")
    if length == 0:
        return Fraction(0)
    return (GAMMA**length - 1) / (GAMMA - 1)


def constants(m: int) -> tuple[Fraction, Fraction, Fraction]:
    t = GAMMA ** (m - 1) + GAMMA**m - 1
    b = GAMMA * t
    c = (
        1
        + 4 * (m - 2)
        + 9 * (geometric_closed(m - 1) + geometric_closed(m))
        + 12 * t
    )
    return t, b, c


def least_k(m: int, b: Fraction, c: Fraction) -> int:
    candidates = [
        k
        for k in range(5, 8 * m + 101)
        if (1 << k) > 8 * b
        and (1 << k) > 21 + 4 * c + 4 * b * k
    ]
    if not candidates:
        raise ArithmeticError(f"no k_m in fixed range at m={m}")
    return min(candidates)


def least_j(m: int, k: int) -> int:
    candidates = [
        j
        for j in range(m + 3, 10 * m + 101)
        if fib(j - m + 1) > 1 << k
        and fib(j + 1) > 1 << (m + 1)
    ]
    if not candidates:
        raise ArithmeticError(f"no J_m in fixed range at m={m}")
    return min(candidates)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--control", choices=("undercut_k3", "all_tails_coprime")
    )
    args = parser.parse_args()
    audit = Audit()

    expected_rows = {
        2: (18, 29),
        3: (22, 36),
        4: (26, 43),
        5: (30, 49),
        6: (34, 56),
        7: (38, 63),
        8: (42, 70),
    }
    rows: dict[int, tuple[Fraction, Fraction, Fraction, int, int]] = {}
    for m in range(2, 9):
        t, b, c = constants(m)
        k = least_k(m, b, c)
        j = least_j(m, k)
        wanted = expected_rows[m]
        if args.control == "undercut_k3" and m == 3:
            wanted = (21, 36)
        audit.check(
            f"minimal fixed-horizon row m={m}",
            (k, j) == wanted,
            f"(k,J)=({k},{j}), expected={wanted}",
        )
        audit.check(
            f"strict k_m endpoint m={m}",
            (1 << k) > 8 * b
            and (1 << k) > 21 + 4 * c + 4 * b * k,
        )
        rows[m] = (t, b, c, k, j)

    t2, b2, c2, _, _ = rows[2]
    t3, b3, c3, _, _ = rows[3]
    audit.check(
        "m=2 specialization identities",
        t2 == Fraction(18_919, 100)
        and b2 == Fraction(2_516_227, 1_000)
        and c2 == Fraction(120_449, 50),
        f"T/B/C={t2}, {b2}, {c2}",
    )
    audit.check(
        "m=3 specialization identities",
        t3 == Fraction(2_528_527, 1_000)
        and b3 == Fraction(336_294_091, 10_000)
        and c3 == Fraction(16_098_367, 500),
        f"T/B/C={t3}, {b3}, {c3}",
    )
    adjacent_endpoint = (
        fib(27) - 21 - 4 * c2 - 4 * b2 * 18
    )
    two_step_endpoint = (
        (1 << 22) - 21 - 4 * c3 - 4 * b3 * 22
    )
    audit.check(
        "adjacent C5 endpoint",
        adjacent_endpoint == Fraction(699_092, 125) > 0,
        f"value={adjacent_endpoint}",
    )
    audit.check(
        "two-step C6 endpoint",
        two_step_endpoint == Fraction(1_382_635_079, 1_250) > 0,
        f"value={two_step_endpoint}",
    )

    adjacent_gcds = {
        a: math.gcd((1 << a) - 1, 3**a - 1) for a in (1, 2, 3)
    }
    two_step_gcds = {
        d: math.gcd((1 << d) - 1, 3**d - 1) for d in (2, 3, 5)
    }
    audit.check(
        "adjacent determinant gcd rows",
        adjacent_gcds == {1: 1, 2: 1, 3: 1},
        f"rows={adjacent_gcds}",
    )
    audit.check(
        "two-step determinant gcd rows",
        two_step_gcds == {2: 1, 3: 1, 5: 1},
        f"rows={two_step_gcds}",
    )

    # Check the uniform envelopes directly over the page's stated finite
    # checker range, using the closed-form series rather than its summation.
    envelope_failures: list[int] = []
    fibonacci_leg_failures: list[int] = []
    for m in range(2, 201):
        _, b, c = constants(m)
        k = 4 * m + 10
        j = 7 * m + 15
        if not (
            (1 << k) > 8 * b
            and (1 << k) > 21 + 4 * c + 4 * b * k
            and fib(j - m + 1) > 1 << k
            and fib(j + 1) > 1 << (m + 1)
        ):
            envelope_failures.append(m)
        if not fib(6 * m + 16) > 1 << (4 * m + 10):
            fibonacci_leg_failures.append(m)
    audit.check(
        "uniform k_m/J_m envelopes m=2..200",
        not envelope_failures,
        f"failures={envelope_failures}",
    )
    audit.check(
        "Fibonacci induction leg m=2..200",
        not fibonacci_leg_failures
        and fib(28) == 317_811
        and fib(34) == 5_702_887
        and all(
            fib(n + 6) == 8 * fib(n + 1) + 5 * fib(n)
            for n in range(2, 202)
        ),
        f"failures={fibonacci_leg_failures}",
    )

    tail_rows: list[tuple[tuple[int, ...], int, int]] = []
    for length in range(1, 6):
        for tail in product((1, 2), repeat=length):
            determinant = determinant_by_permutations(tail)
            common = math.gcd(
                (1 << determinant) - 1, 3**determinant - 1
            )
            tail_rows.append((tail, determinant, common))
    coprime = sum(common == 1 for _, _, common in tail_rows)
    expected_coprime = 62 if args.control == "all_tails_coprime" else 41
    audit.check(
        "tail-continuant gcd census",
        len(tail_rows) == 62 and coprime == expected_coprime,
        f"coprime={coprime}/62",
    )
    witnesses = {
        tail: (determinant, common)
        for tail, determinant, common in tail_rows
        if tail in ((1, 2, 1), (2, 2, 2), (1, 2, 1, 2))
    }
    audit.check(
        "nonautomatic tail-gcd witnesses",
        witnesses
        == {
            (1, 2, 1): (4, 5),
            (2, 2, 2): (12, 455),
            (1, 2, 1, 2): (11, 23),
        },
        f"witnesses={witnesses}",
    )

    # Direct actual-prefix anchors, with digits obtained from the Mercator
    # certificate rather than copied from either target checker.
    digits, p, q, _ = certified_ladder()
    anchors = []
    for r, j, expected_digits, expected_det in (
        (21, 23, (9, 2), 2),
        (24, 27, (7, 1, 1), 2),
    ):
        determinant = abs(p[r] * q[j] - p[j] * q[r])
        anchors.append(
            (
                r,
                j,
                tuple(digits[r + 1 : j + 1]),
                determinant,
                w_holds(p, q, r, j),
                g_holds(q, r, j),
                math.gcd(
                    (1 << determinant) - 1, 3**determinant - 1
                ),
            )
        )
        audit.check(
            f"actual prefix anchor {(r, j)}",
            tuple(digits[r + 1 : j + 1]) == expected_digits
            and determinant == expected_det
            and w_holds(p, q, r, j)
            and g_holds(q, r, j),
            f"row={anchors[-1]}",
        )

    print(
        "SUMMARY: "
        f"adjacent_endpoint={adjacent_endpoint}, "
        f"two_step_endpoint={two_step_endpoint}, "
        f"tail_coprime={coprime}/62, anchors={anchors}, "
        f"failures={len(audit.failures)}"
    )
    if audit.failures:
        print("FAILED LABELS:", audit.failures)
        return 1
    print("FIXED-HORIZON EXACT LEG PASSED")
    return 0


if __name__ == "__main__":
    sys.exit(main())
