#!/usr/bin/env python3
"""Independent Stern--Brocot audit of the E-5 finite sweep.

This verifier deliberately does not import the primary driver.  It constructs
the same bounded chain by exact sign-guided mediants rather than by continued-
fraction tail recurrence.
"""

from __future__ import annotations

import argparse
import json
from fractions import Fraction
from pathlib import Path


PINNED_TRANSPORT_SPINE = [
    (3, 2),
    (5, 3),
    (8, 5),
    (19, 12),
    (27, 17),
    (46, 29),
    (65, 41),
    (84, 53),
    (149, 94),
]


def is_below_log2_3(cell: tuple[int, int]) -> bool:
    """A/K < log_2(3), decided by the exact comparison 2^A < 3^K."""

    a, k = cell
    return (1 << a) < 3**k


def stern_brocot_chain(max_k: int) -> list[tuple[int, int]]:
    lower = (1, 1)
    upper = (2, 1)
    assert is_below_log2_3(lower)
    assert not is_below_log2_3(upper)
    chain = [lower, upper]
    while True:
        mediant = (lower[0] + upper[0], lower[1] + upper[1])
        if mediant[1] > max_k:
            break
        chain.append(mediant)
        if is_below_log2_3(mediant):
            lower = mediant
        else:
            upper = mediant
    return chain


def conductor(cell: tuple[int, int]) -> int:
    a, k = cell
    return abs((1 << a) - 3**k)


def pair_checks(
    previous: tuple[int, int], current: tuple[int, int]
) -> tuple[Fraction, dict[str, bool]] | None:
    d_previous = conductor(previous)
    d = conductor(current)
    if d_previous < 3 or d < 3:
        return None
    beta = (d - 1).bit_length()
    rho = (d * d_previous - 1).bit_length()
    epsilon = Fraction(rho + 2 - beta, rho + 1)
    i = rho + 1
    checks = {
        "epsilon_range": 0 < epsilon < 1,
        "rho_beta": rho >= beta + 1,
        "epsilon_floor": epsilon >= Fraction(1, 3),
        "EF_n_power": Fraction(2, 1) / epsilon <= i,
        "EF_coefficient_height": (1 << (9 * i)) > d,
        "coverage": (
            (d - 1) // 2 < (1 << (beta - 1))
            and 1 - epsilon == Fraction(beta - 1, rho + 1)
        ),
    }
    return epsilon, checks


def is_subsequence(
    needle: list[tuple[int, int]], haystack: list[tuple[int, int]]
) -> bool:
    cursor = iter(haystack)
    return all(any(cell == wanted for cell in cursor) for wanted in needle)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-k", type=int, required=True)
    parser.add_argument("--results", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    if not 1 <= args.max_k <= 20000:
        raise SystemExit("--max-k must lie in the predeclared range 1..20000")

    primary = json.loads(args.results.read_text())
    primary_chain = [(int(row["A"]), int(row["K"])) for row in primary["chain"]]
    independent_chain = stern_brocot_chain(args.max_k)

    audited_pairs = []
    for previous, current in zip(independent_chain, independent_chain[1:]):
        audited = pair_checks(previous, current)
        if audited is None:
            continue
        epsilon, checks = audited
        audited_pairs.append((previous, current, epsilon, checks))

    minimum = min(audited_pairs, key=lambda row: row[2])
    checks = {
        "primary_status_pass": primary["status"] == "PASS",
        "all_primary_gates_true": all(primary["checks"].values()),
        "independent_chain_matches_primary_byte_for_coordinates": (
            independent_chain == primary_chain
        ),
        "independent_chain_has_42_cells": len(independent_chain) == 42,
        "independent_chain_last_in_bound_cell": (
            independent_chain[-1] == (25781, 16266)
        ),
        "independent_next_mediant_exceeds_bound": (
            independent_chain[-1][1] <= args.max_k
            and (independent_chain[-1][1] + 15601) > args.max_k
        ),
        "pinned_spine_is_ordered_subsequence": is_subsequence(
            PINNED_TRANSPORT_SPINE, independent_chain
        ),
        "all_independent_pair_checks_pass": all(
            all(row_checks.values())
            for _, _, _, row_checks in audited_pairs
        ),
        "independent_minimum_exact": (
            minimum[0] == (569, 359)
            and minimum[1] == (1054, 665)
            and minimum[2] == Fraction(561, 1600)
        ),
    }
    result = {
        "status": "PASS" if all(checks.values()) else "FAIL",
        "method": (
            "independent exact Stern-Brocot construction from the bracket "
            "1/1 < log2(3) < 2/1; no import from the primary driver"
        ),
        "bound": {"max_K_inclusive": args.max_k},
        "summary": {
            "chain_cells": len(independent_chain),
            "eligible_pairs": len(audited_pairs),
            "minimum_transition": [list(minimum[0]), list(minimum[1])],
            "minimum_epsilon_fraction": (
                f"{minimum[2].numerator}/{minimum[2].denominator}"
            ),
        },
        "checks": checks,
        "chain": [list(cell) for cell in independent_chain],
    }
    args.output.write_text(json.dumps(result, indent=2) + "\n")
    print(f"E-5 INDEPENDENT STERN-BROCOT AUDIT {result['status']}")
    print(
        f"chain_cells={len(independent_chain)} eligible_pairs={len(audited_pairs)} "
        f"minimum={minimum[2]} at {minimum[0]} -> {minimum[1]}"
    )
    print(f"WROTE {args.output}")
    if result["status"] != "PASS":
        raise SystemExit(1)


if __name__ == "__main__":
    main()
