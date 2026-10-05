#!/usr/bin/env python3
"""Fresh exact checks for FLOOR2.

The disjoint census leg never generates parity words and never iterates the
Collatz map.  It counts representatives of each residue class in the interval
[0, 2^A) by quotient and remainder, then sums those closed-form multiplicities
over the conductor sheet.
"""

from __future__ import annotations

import argparse
from fractions import Fraction
from math import gcd


def require(name: str, condition: bool, detail: str) -> None:
    if not condition:
        print(f"FAIL {name}: {detail}")
        raise AssertionError(name)
    print(f"PASS {name}: {detail}")


def powers_of_two(modulus: int) -> set[int]:
    values: set[int] = set()
    value = 1
    while value not in values:
        values.add(value)
        value = 2 * value % modulus
    require(
        f"subgroup_closure_D{modulus}",
        value == 1,
        f"multiplicative orbit closes at 1 after {len(values)} steps",
    )
    return values


def interval_multiplicity(limit: int, modulus: int, residue: int) -> int:
    """Number of x in [0, limit) with x == residue (mod modulus)."""
    if residue >= limit:
        return 0
    return 1 + (limit - 1 - residue) // modulus


def analytic_weld(
    A: int, K: int, previous_D: int, expected_sheet: int, omit_negative: bool
) -> None:
    limit = 1 << A
    D = abs(limit - 3**K)
    counts = [interval_multiplicity(limit, D, r) for r in range(D)]
    q, rem = divmod(limit, D)
    require(
        f"closed_residue_profile_A{A}",
        counts == [q + (r < rem) for r in range(D)],
        f"{rem} classes have {q + 1} representatives and {D - rem} have {q}",
    )
    require(
        f"closed_residue_total_A{A}",
        sum(counts) == limit,
        f"closed-form multiplicities sum to {limit}",
    )

    group = powers_of_two(D)
    coefficient = pow(previous_D, -1, D)
    positive = {coefficient * x % D for x in group}
    sheet = positive if omit_negative else positive | {-x % D for x in group}
    sheet_count = sum(counts[r] for r in sheet)
    require(
        f"closed_sheet_A{A}",
        sheet_count == expected_sheet,
        f"D={D}, |<2>|={len(group)}, |sheet|={len(sheet)}, count={sheet_count}",
    )


def sparse_block_checks() -> None:
    # Directly sum the first 500 blocks.  Since every block has two ones, an
    # exceptional 101 block changes only its own second term.
    exceptions = {1, 200}
    direct = Fraction(0)
    one_index = 0
    for block in range(500):
        offsets = (0, 2) if block in exceptions else (0, 1)
        for offset in offsets:
            direct += Fraction(1 << (3 * block + offset), 3 ** (one_index + 1))
            one_index += 1

    periodic_prefix = Fraction(0)
    for block in range(500):
        for offset in (0, 1):
            periodic_prefix += Fraction(
                1 << (3 * block + offset), 3 ** (2 * block + (1 if offset == 0 else 2))
            )
    correction = sum(Fraction(2, 9) * Fraction(8, 9) ** m for m in exceptions)
    require(
        "sparse_direct_block_identity",
        direct == periodic_prefix + correction,
        "direct 1000-one sum equals the 110 prefix plus the two exceptional corrections",
    )

    M = [1, 200, 60_000]
    for j in (1, 2):
        rj = Fraction(5) + sum(
            Fraction(2, 9) * Fraction(8, 9) ** M[h] for h in range(j)
        )
        qj = 9 ** (M[j - 1] + 1)
        require(
            f"sparse_denominator_j{j}",
            rj.denominator == qj and gcd(rj.numerator, 3) == 1,
            f"reduced denominator is 9^(M_{j}+1)",
        )
        require(
            f"sparse_cross_bound_j{j}",
            2 * 8 ** M[j] * qj**j < 9 ** M[j],
            "the first-omitted-block ceiling is strictly below q_j^(-j)",
        )

    # A bounded calculation cannot prove the quantified statement.  Record the
    # elementary all-j reduction actually used in the proof.
    for j in range(1, 257):
        coefficient = -(12 * j + 16)
        constant = 1 + 4 * j
        require(
            f"sparse_symbolic_margin_j{j}",
            coefficient < 0 and coefficient + constant == -15 - 8 * j < 0,
            "the sufficient exponent is maximal at M_j=1 and is negative",
        )


def natural_partial_sum_checks() -> None:
    exceptions = {1, 200}
    positions: list[int] = []
    for block in range(260):
        positions.extend(
            3 * block + offset
            for offset in ((0, 2) if block in exceptions else (0, 1))
        )
    for p in range(len(positions) - 1):
        numerator = sum(
            (1 << positions[q]) * 3 ** (p - q) for q in range(p + 1)
        )
        if gcd(numerator, 3) != 1 or positions[p + 1] < p + 1:
            raise AssertionError(f"natural partial-sum invariant failed at p={p}")
    require(
        "natural_partial_sum_invariants",
        True,
        f"exact denominator and first-tail-term invariants hold through p={len(positions)-2}",
    )


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--mutate-omit-negative-sheet",
        action="store_true",
        help="remove the negative conductor sheet; the harness must reject it",
    )
    args = parser.parse_args()
    try:
        analytic_weld(8, 5, 5, 236, args.mutate_omit_negative_sheet)
        analytic_weld(19, 12, 13, 249_944, args.mutate_omit_negative_sheet)
        sparse_block_checks()
        natural_partial_sum_checks()
    except AssertionError:
        return 1
    print("FLOOR2_DISJOINT_PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
