#!/usr/bin/env python3
"""Disjoint verifier leg for lot 1.

The author's Theorem-D engine performs Gaussian elimination only after
discarding composite moduli.  This leg instead works on an actual composite
partition fiber and analyzes its coefficient kernel as a Z/175-module.  It
also checks the advertised Hamming-slice boundary by exact rational rank,
rather than by the author's finite-field rank and exhaustive-function routes.

Normal execution confirms the refutation witness.  ``--control`` plants a
named bad input; a detected mutation exits zero but prints
``status=control-detected``.  An undetected control exits nonzero.
"""

from __future__ import annotations

import argparse
import itertools
import json
import math
import sys
from fractions import Fraction
from pathlib import Path


PIN = "fcd08fb40b8834aa267eda51b37269f495dc6fba"
CONTROLS = ("d_unit_coefficient", "d_unfiltered_projection", "boundary_off_by_one")


def carry(bits: tuple[int, ...]) -> int:
    """Carry by the affine recurrence, not the author's closed-form sum."""
    value = 0
    for position, bit in enumerate(bits):
        if bit:
            value = 3 * value + 2**position
    return value


def words(length: int, ones: int):
    for positions in itertools.combinations(range(length), ones):
        bits = [0] * length
        for position in positions:
            bits[position] = 1
        yield tuple(bits)


def rational_rank(rows: list[list[int]]) -> int:
    """Exact row rank over Q, with no modular pivot assumptions."""
    matrix = [[Fraction(entry) for entry in row] for row in rows]
    if not matrix:
        return 0
    rank = 0
    for column in range(len(matrix[0])):
        pivot = next(
            (row for row in range(rank, len(matrix)) if matrix[row][column]),
            None,
        )
        if pivot is None:
            continue
        matrix[rank], matrix[pivot] = matrix[pivot], matrix[rank]
        scale = matrix[rank][column]
        matrix[rank] = [entry / scale for entry in matrix[rank]]
        for row in range(len(matrix)):
            if row == rank or not matrix[row][column]:
                continue
            scale = matrix[row][column]
            matrix[row] = [
                left - scale * right
                for left, right in zip(matrix[row], matrix[rank], strict=True)
            ]
        rank += 1
    return rank


def hamming_kernel_dimension(length: int, ones: int) -> tuple[int, int, int]:
    pairs = list(itertools.combinations(range(length), 2))
    rows: list[list[int]] = []
    for positions in itertools.combinations(range(length), ones):
        support = set(positions)
        rows.append(
            [1]
            + [int(index in support) for index in range(length)]
            + [int(i in support and j in support) for i, j in pairs]
        )
    columns = 1 + length + len(pairs)
    rank = rational_rank(rows)
    return columns, rank, columns - rank


def theorem_d_leg(control: str | None) -> dict:
    # Actual page fiber: cell (K,A)=(4,8), blocks (2,4)+(2,4).
    modulus = abs(2**8 - 3**4)
    carries = sorted({carry(word) for word in words(4, 2)})
    closure = (3**2, 2**4)
    closing = sorted(
        (left, right)
        for left, right in itertools.product(carries, repeat=2)
        if (closure[0] * left + closure[1] * right) % modulus == 0
    )
    projection = sorted({left for left, _ in closing})
    if control == "d_unfiltered_projection":
        projection = carries
    coefficient = 1 if control == "d_unit_coefficient" else 25
    residues = [coefficient * value * value % modulus for value in projection]
    solution_coefficients = [
        candidate
        for candidate in range(modulus)
        if all(candidate * value * value % modulus == 0 for value in {7, 14})
    ]

    # The normal witness is nonzero and vanishes on the genuine projection.
    # Its full coefficient kernel has seven elements, hence is not a free
    # Z/175-module: a free module has cardinality 175^d.
    witness = (
        modulus == 175
        and carries == [5, 7, 10, 11, 14, 20]
        and closing == [(7, 7), (14, 14)]
        and coefficient % modulus != 0
        and residues == [0, 0]
        and solution_coefficients == [0, 25, 50, 75, 100, 125, 150]
        and len(solution_coefficients) not in {1, modulus}
    )
    return {
        "name": "Theorem D composite-module counterexample",
        "pass": witness,
        "detail": {
            "cell": {"K": 4, "A": 8, "N": modulus},
            "partition": [[4, 2], [4, 2]],
            "carry_set": carries,
            "closure_vector": list(closure),
            "Z": [list(point) for point in closing],
            "projection_used": projection,
            "quadratic": f"{coefficient}*X_1^2",
            "residues_on_projection": residues,
            "all_vanishing_coefficients": solution_coefficients,
            "kernel_cardinality": len(solution_coefficients),
            "free_module_cardinalities_in_dimensions_0_and_1": [1, modulus],
        },
    }


def boundary_leg(control: str | None) -> dict:
    valid = hamming_kernel_dimension(6, 4)
    boundary_ones = 4 if control == "boundary_off_by_one" else 5
    outside = hamming_kernel_dimension(6, boundary_ones)
    ok = valid == (22, 15, 7) and outside == (22, 6, 16)
    return {
        "name": "Hamming-slice K<=A-2 boundary",
        "pass": ok,
        "detail": {
            "valid_(A,K)=(6,4)_(columns,rank,kernel)": list(valid),
            "outside_cell": [6, boundary_ones],
            "outside_(columns,rank,kernel)": list(outside),
            "claimed_boundary_kernel": 16,
        },
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("output_dir", nargs="?", type=Path, default=Path("output"))
    parser.add_argument("--control", choices=CONTROLS)
    args = parser.parse_args()

    legs = [theorem_d_leg(args.control), boundary_leg(args.control)]
    failed = [leg["name"] for leg in legs if not leg["pass"]]
    if args.control is None:
        status = "refutation-witness-confirmed" if not failed else "fail"
        exit_code = 0 if not failed else 1
    else:
        target = {
            "d_unit_coefficient": "Theorem D composite-module counterexample",
            "d_unfiltered_projection": "Theorem D composite-module counterexample",
            "boundary_off_by_one": "Hamming-slice K<=A-2 boundary",
        }[args.control]
        other_failures = [name for name in failed if name != target]
        detected = target in failed and not other_failures
        status = "control-detected" if detected else "control-missed"
        exit_code = 0 if detected else 1

    report = {
        "schema": 1,
        "frozen_pin": PIN,
        "route": "actual composite fiber + CRT/module cardinality; exact-Q boundary rank",
        "control": args.control,
        "legs": legs,
        "failures": failed,
        "status": status,
    }
    args.output_dir.mkdir(parents=True, exist_ok=True)
    target_path = args.output_dir / "report.json"
    target_path.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n")
    for leg in legs:
        print(f"leg={leg['name']} pass={str(leg['pass']).lower()}")
        print(json.dumps(leg["detail"], sort_keys=True))
    print(f"report={target_path}")
    if args.control:
        print(f"control={args.control}")
    print(f"status={status}")
    return exit_code


if __name__ == "__main__":
    sys.exit(main())
