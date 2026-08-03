#!/usr/bin/env python3
"""Exact finite sweep for the E-5 rung-local-epsilon lead record.

The finite search is bounded by ``--max-k``.  All predicates that decide
PASS/FAIL use Python integers or ``fractions.Fraction``.  Decimal expansions
are display fields only.
"""

from __future__ import annotations

import argparse
import hashlib
import json
from decimal import Decimal, localcontext
from fractions import Fraction
from math import gcd
from pathlib import Path
from typing import Iterable


CERTIFIED_CF_PREFIX = [1, 1, 1, 2, 2, 3, 1, 5, 2, 23]
EXPECTED_WORKING_PREFIX = CERTIFIED_CF_PREFIX + [2]
EXPECTED_CONVERGENT_GROWTH_FAILURES = [
    ((19, 12), (65, 41)),
    ((84, 53), (485, 306)),
    ((1054, 665), (24727, 15601)),
]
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
EXPECTED_RECORDED_PINNED_EPSILONS = [
    ((8, 5), (19, 12), Fraction(1, 3)),
    ((19, 12), (27, 17), Fraction(15, 37)),
    ((27, 17), (46, 29), Fraction(3, 8)),
    ((46, 29), (65, 41), Fraction(43, 101)),
    ((65, 41), (84, 53), Fraction(4, 9)),
    ((84, 53), (149, 94), Fraction(77, 219)),
]


def cf_log2_3(n_terms: int) -> list[int]:
    """Compute CF(log_2 3) by exact rational-base power comparisons.

    This is the classical tail recurrence
    log_u(v) = m + log_(v/u^m)(u).  No floating point enters.
    """

    vn, vd, un, ud = 3, 1, 2, 1
    terms: list[int] = []
    for _ in range(n_terms):
        m = 0
        while un ** (m + 1) * vd <= vn * ud ** (m + 1):
            m += 1
        terms.append(m)
        vn, vd, un, ud = un, ud, vn * ud**m, vd * un**m
        g_v, g_u = gcd(vn, vd), gcd(un, ud)
        vn, vd = vn // g_v, vd // g_v
        un, ud = un // g_u, ud // g_u
    return terms


def full_mediant_chain(
    terms: list[int], max_k: int
) -> list[dict[str, int | bool]]:
    """Return all intermediate convergents with denominator K <= max_k."""

    if not terms or terms[0] <= 0:
        raise ValueError("a positive initial partial quotient is required")
    chain: list[dict[str, int | bool]] = [
        {
            "A": terms[0],
            "K": 1,
            "cf_term_index": 0,
            "fan_multiplier": terms[0],
            "partial_quotient": terms[0],
            "is_convergent": True,
        }
    ]
    # Standard convergent seeds: p_{-1}/q_{-1}=1/0 and p_0/q_0=a_0/1.
    p_nm2, q_nm2 = 1, 0
    p_nm1, q_nm1 = terms[0], 1
    stopped = False
    for term_index, a in enumerate(terms[1:], start=1):
        p_n = p_nm2 + a * p_nm1
        q_n = q_nm2 + a * q_nm1
        for multiplier in range(1, a + 1):
            p = p_nm2 + multiplier * p_nm1
            q = q_nm2 + multiplier * q_nm1
            if q > max_k:
                stopped = True
                break
            chain.append(
                {
                    "A": p,
                    "K": q,
                    "cf_term_index": term_index,
                    "fan_multiplier": multiplier,
                    "partial_quotient": a,
                    "is_convergent": multiplier == a,
                }
            )
        p_nm2, q_nm2 = p_nm1, q_nm1
        p_nm1, q_nm1 = p_n, q_n
        if stopped:
            break
    if not stopped:
        raise RuntimeError("partial-quotient prefix did not cross --max-k")
    return chain


def conductor(a: int, k: int) -> int:
    return abs((1 << a) - 3**k)


def integer_sha256(value: int) -> str:
    """Hash the canonical unsigned big-endian byte encoding of value."""

    if value <= 0:
        raise ValueError("integer_sha256 expects a positive integer")
    encoded = value.to_bytes((value.bit_length() + 7) // 8, "big")
    return hashlib.sha256(encoded).hexdigest()


def ceil_log2(n: int) -> int:
    if n <= 0:
        raise ValueError("ceil_log2 expects a positive integer")
    return (n - 1).bit_length()


def decimal_fraction(value: Fraction, places: int = 12) -> str:
    with localcontext() as ctx:
        ctx.prec = max(50, places + 20)
        decimal_value = Decimal(value.numerator) / Decimal(value.denominator)
        return f"{decimal_value:.{places}f}"


def rung_pair_record(
    previous: tuple[int, int], current: tuple[int, int]
) -> dict[str, object]:
    previous_a, previous_k = previous
    a, k = current
    d_previous = conductor(previous_a, previous_k)
    d = conductor(a, k)
    eligible = d_previous >= 3 and d >= 3
    record: dict[str, object] = {
        "previous": [previous_a, previous_k],
        "current": [a, k],
        "D_previous_hex": hex(d_previous),
        "D_hex": hex(d),
        "D_previous_bits": d_previous.bit_length(),
        "D_bits": d.bit_length(),
        "D_previous_sha256": integer_sha256(d_previous),
        "D_sha256": integer_sha256(d),
        "eligible_D_previous_and_D_at_least_3": eligible,
        "growth_bridge_D_previous_fourth_at_least_D": d_previous**4 >= d,
    }
    if not eligible:
        return record

    beta = (d - 1).bit_length()
    rho = ceil_log2(d * d_previous)
    epsilon = Fraction(rho + 2 - beta, rho + 1)
    minimum_i = rho + 1
    largest_odd_head_below_half = (d - 1) // 2

    checks = {
        "epsilon_strictly_between_zero_and_one": 0 < epsilon < 1,
        "rho_at_least_beta_plus_one": rho >= beta + 1,
        "epsilon_at_least_one_third": epsilon >= Fraction(1, 3),
        # EF's n^(n/eps) threshold at n=2: H=2^i >= 2^(2/eps).
        "EF_n_power_threshold_2_over_epsilon_at_most_i": (
            Fraction(2, 1) / epsilon <= minimum_i
        ),
        # EF's coefficient-height threshold, with H*=D and R=3.
        "EF_coefficient_height_threshold_2_to_9i_exceeds_D": (
            (1 << (9 * minimum_i)) > d
        ),
        # Since 1-eps=(beta-1)/(rho+1), the RHS at i=rho+1 is
        # exactly 2^(beta-1); this integer comparison certifies all
        # heads y<D/2, and larger i only increase the RHS.
        "all_odd_heads_below_half_covered_at_minimum_i": (
            largest_odd_head_below_half < (1 << (beta - 1))
            and 1 - epsilon == Fraction(beta - 1, rho + 1)
        ),
    }
    record.update(
        {
            "beta_bitlength_D_minus_one": beta,
            "rho_ceil_log2_D_times_D_previous": rho,
            "minimum_i": minimum_i,
            "epsilon_fraction": f"{epsilon.numerator}/{epsilon.denominator}",
            "epsilon_decimal": decimal_fraction(epsilon),
            "one_minus_epsilon_fraction": (
                f"{(1 - epsilon).numerator}/{(1 - epsilon).denominator}"
            ),
            "largest_odd_head_below_half_hex": hex(largest_odd_head_below_half),
            "coverage_boundary_power_of_two_exponent": beta - 1,
            "checks": checks,
            "all_threshold_and_coverage_checks_pass": all(checks.values()),
        }
    )
    return record


def records_for_sequence(sequence: Iterable[tuple[int, int]]) -> list[dict]:
    seq = list(sequence)
    return [
        rung_pair_record(seq[index - 1], seq[index])
        for index in range(1, len(seq))
    ]


def epsilon_from_record(record: dict) -> Fraction:
    numerator, denominator = str(record["epsilon_fraction"]).split("/")
    return Fraction(int(numerator), int(denominator))


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-k", type=int, required=True)
    parser.add_argument("--expect-chain-cells", type=int, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    if not 1 <= args.max_k <= 20000:
        raise SystemExit("--max-k must lie in the predeclared range 1..20000")

    terms = cf_log2_3(11)
    chain_meta = full_mediant_chain(terms, args.max_k)
    chain = [(int(row["A"]), int(row["K"])) for row in chain_meta]
    chain_pairs = records_for_sequence(chain)
    eligible_chain_pairs = [
        row
        for row in chain_pairs
        if row["eligible_D_previous_and_D_at_least_3"]
    ]

    convergents = [
        (int(row["A"]), int(row["K"]))
        for row in chain_meta
        if bool(row["is_convergent"])
    ]
    convergent_pairs = records_for_sequence(convergents)
    convergent_growth_failures = [
        (tuple(row["previous"]), tuple(row["current"]))
        for row in convergent_pairs
        if row["eligible_D_previous_and_D_at_least_3"]
        and not row["growth_bridge_D_previous_fourth_at_least_D"]
    ]

    chain_set = set(chain)
    pinned_is_subchain = all(cell in chain_set for cell in PINNED_TRANSPORT_SPINE)
    pinned_pairs = records_for_sequence(PINNED_TRANSPORT_SPINE)
    eligible_pinned_pairs = [
        row
        for row in pinned_pairs
        if row["eligible_D_previous_and_D_at_least_3"]
    ]

    minimum_chain_record = min(
        eligible_chain_pairs, key=epsilon_from_record
    )
    minimum_chain_epsilon = epsilon_from_record(minimum_chain_record)
    minimum_pinned_record = min(
        eligible_pinned_pairs, key=epsilon_from_record
    )
    minimum_pinned_epsilon = epsilon_from_record(minimum_pinned_record)
    recorded_pinned_epsilons = [
        (
            tuple(row["previous"]),
            tuple(row["current"]),
            epsilon_from_record(row),
        )
        for row in pinned_pairs
        if tuple(row["current"]) >= (19, 12)
    ]

    chain_rows: list[dict[str, object]] = []
    for index, meta in enumerate(chain_meta):
        a, k = int(meta["A"]), int(meta["K"])
        d = conductor(a, k)
        row = dict(meta)
        row.update(
            {
                "index": index,
                "D_hex": hex(d),
                "D_bits": d.bit_length(),
                "D_sha256": integer_sha256(d),
                "side": "supercritical" if 3**k > (1 << a) else "subcritical",
            }
        )
        if index > 0:
            row["pair_from_previous"] = chain_pairs[index - 1]
        chain_rows.append(row)

    checks = {
        "cf_certified_ten_term_prefix_reproduced": (
            terms[:10] == CERTIFIED_CF_PREFIX
        ),
        "working_eleven_term_prefix_reproduced_exactly": (
            terms == EXPECTED_WORKING_PREFIX
        ),
        "chain_cell_count_matches_bound_record": (
            len(chain) == args.expect_chain_cells
        ),
        "chain_has_unique_cells": len(set(chain)) == len(chain),
        "chain_denominators_nondecrease_with_only_initial_tie": (
            chain[:2] == [(1, 1), (2, 1)]
            and all(
                chain[index - 1][1] < chain[index][1]
                for index in range(2, len(chain))
            )
        ),
        "chain_bound_honored": all(k <= args.max_k for _, k in chain),
        "next_full_convergent_exceeds_bound": (
            chain[-1] == (25781, 16266)
            and (50508, 31867)[1] > args.max_k
        ),
        "pinned_transport_spine_is_subchain": pinned_is_subchain,
        "all_eligible_chain_threshold_and_coverage_checks_pass": all(
            bool(row["all_threshold_and_coverage_checks_pass"])
            for row in eligible_chain_pairs
        ),
        "all_eligible_pinned_threshold_and_coverage_checks_pass": all(
            bool(row["all_threshold_and_coverage_checks_pass"])
            for row in eligible_pinned_pairs
        ),
        "chain_epsilon_minimum_rounds_to_recorded_0_3506": (
            f"{Decimal(minimum_chain_epsilon.numerator) / Decimal(minimum_chain_epsilon.denominator):.4f}"
            == "0.3506"
        ),
        "chain_epsilon_minimum_location_reproduced": (
            minimum_chain_record["previous"] == [569, 359]
            and minimum_chain_record["current"] == [1054, 665]
        ),
        "chain_epsilon_at_least_one_third": all(
            epsilon_from_record(row) >= Fraction(1, 3)
            for row in eligible_chain_pairs
        ),
        "pinned_epsilon_minimum_equals_one_third": (
            minimum_pinned_epsilon == Fraction(1, 3)
        ),
        "recorded_six_row_pinned_epsilon_table_reproduced": (
            recorded_pinned_epsilons == EXPECTED_RECORDED_PINNED_EPSILONS
        ),
        "all_full_chain_growth_bridges_pass": all(
            bool(row["growth_bridge_D_previous_fourth_at_least_D"])
            for row in eligible_chain_pairs
        ),
        "convergent_only_growth_failures_reproduced": (
            convergent_growth_failures == EXPECTED_CONVERGENT_GROWTH_FAILURES
        ),
        # The EF Cor. 3.2 displayed count is a product of positive powers
        # of eps^-1 and logs of increasing functions of eps^-1 on
        # eps in [1/3,1].  Hence eps>=1/3>1/5 gives C(eps)<C(1/5).
        "count_constant_factorwise_comparison_domain": all(
            Fraction(1, 3) <= epsilon_from_record(row) < 1
            for row in eligible_chain_pairs + eligible_pinned_pairs
        ),
    }

    result = {
        "status": "PASS" if all(checks.values()) else "FAIL",
        "scope": {
            "arithmetic": "exact Python integers and Fraction; decimals display-only",
            "max_K_inclusive": args.max_k,
            "expected_chain_cells": args.expect_chain_cells,
            "eligible_pair_condition": "D_previous>=3 and D>=3",
            "quantifier_limit": (
                "finite chain and pinned-spine checks; the accompanying four-line "
                "derivation proves threshold clearance for arbitrary odd D,D_previous>=3"
            ),
        },
        "definitions": {
            "D": "abs(2^A-3^K)",
            "beta": "bit_length(D-1)",
            "rho": "ceil(log2(D*D_previous))",
            "epsilon": "(rho+2-beta)/(rho+1)",
        },
        "cf_terms": terms,
        "summary": {
            "chain_cells": len(chain),
            "eligible_chain_pairs": len(eligible_chain_pairs),
            "eligible_pinned_pairs": len(eligible_pinned_pairs),
            "chain_minimum_epsilon_fraction": (
                f"{minimum_chain_epsilon.numerator}/{minimum_chain_epsilon.denominator}"
            ),
            "chain_minimum_epsilon_decimal": decimal_fraction(
                minimum_chain_epsilon
            ),
            "chain_minimum_transition": {
                "previous": minimum_chain_record["previous"],
                "current": minimum_chain_record["current"],
            },
            "pinned_minimum_epsilon_fraction": (
                f"{minimum_pinned_epsilon.numerator}/{minimum_pinned_epsilon.denominator}"
            ),
            "pinned_minimum_transition": {
                "previous": minimum_pinned_record["previous"],
                "current": minimum_pinned_record["current"],
            },
            "convergent_only_growth_failures": [
                {"previous": list(previous), "current": list(current)}
                for previous, current in convergent_growth_failures
            ],
        },
        "checks": checks,
        "chain": chain_rows,
        "pinned_transport_spine": PINNED_TRANSPORT_SPINE,
        "pinned_pairs": pinned_pairs,
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + "\n")

    print(f"E-5 RUNG-LOCAL EPSILON SWEEP {result['status']}")
    print(
        f"chain_cells={len(chain)} eligible_pairs={len(eligible_chain_pairs)} "
        f"max_K={args.max_k}"
    )
    print(
        "chain_min_epsilon="
        f"{minimum_chain_epsilon} ({decimal_fraction(minimum_chain_epsilon)}) "
        f"at {minimum_chain_record['previous']} -> {minimum_chain_record['current']}"
    )
    print(
        "pinned_min_epsilon="
        f"{minimum_pinned_epsilon} "
        f"at {minimum_pinned_record['previous']} -> {minimum_pinned_record['current']}"
    )
    print(f"convergent_growth_failures={convergent_growth_failures}")
    print(f"WROTE {args.output}")
    if result["status"] != "PASS":
        raise SystemExit(1)


if __name__ == "__main__":
    main()
