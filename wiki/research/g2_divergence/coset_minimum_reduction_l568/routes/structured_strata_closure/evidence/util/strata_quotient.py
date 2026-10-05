#!/usr/bin/env python3
"""Finite algebra audit for the P-5 structured-strata filing candidate.

This script does not implement or certify a Subspace Theorem.  It tests the
corpus-facing quotient claimed for that import: on three completely enumerated
small S-unit conductors, every run-closing event with 2-3-smooth Bezout
cofactor determines exactly one proportionality class, and that class is
exactly one maximal no-wrap doubling block with one odd chain head.

It also checks the elementary algebra behind the survey's K1--K3 obstruction
analysis.  All unit cosets at D in {5,13,7153} are enumerated.
"""

from __future__ import annotations

import argparse
import json
import math
from fractions import Fraction
from pathlib import Path


RUNGS = [(5, 3), (8, 5), (19, 12)]

EXPECTED_SMOOTH_HEADS = {
    (5, 1): [],
    (13, 1): [(3, 4, 1)],
    (7153, 1): [(1039, 13, 1), (1159, 16, 9)],
    (7153, 5): [(3087, 11, 1)],
    (7153, 11): [(1069, 11, 3)],
    (7153, 29): [(271, 8, 1)],
}


def orbit_of_two(D: int) -> list[int]:
    orbit = []
    value = 1
    while value not in orbit:
        orbit.append(value)
        value = 2 * value % D
    assert value == 1
    assert len(set(orbit)) == len(orbit)
    return orbit


def unit_cosets(D: int, subgroup: list[int]) -> list[set[int]]:
    unseen = {value for value in range(1, D) if math.gcd(value, D) == 1}
    cosets = []
    while unseen:
        seed = min(unseen)
        coset = {seed * element % D for element in subgroup}
        assert len(coset) == len(subgroup)
        assert coset <= unseen
        unseen -= coset
        cosets.append(coset)
    return cosets


def is_23_smooth(value: int) -> bool:
    if value <= 0:
        return False
    for prime in (2, 3):
        while value % prime == 0:
            value //= prime
    return value == 1


def run_certificate(
    D: int, b: int, order: int, i: int, m: int, y: int
) -> dict[str, object]:
    """Certify the complete no-wrap proportional block through one head."""
    assert b * 2**i == y + m * D
    assert y & 1 and 2 * y < D and is_23_smooth(m)
    # Since i>0 at every positive-cofactor head, parity forces m odd.  Thus
    # chain-dedup collapses the nominal 2^alpha*3^beta cofactor to 3^beta.
    assert i > 0 and m & 1
    pure = m
    while pure % 3 == 0:
        pure //= 3
    assert pure == 1

    last_t = 0
    while y * 2 ** (last_t + 1) < D:
        last_t += 1
    assert last_t >= 1

    states = []
    for t in range(last_t + 1):
        raw_value = y * 2**t
        scaled_m = m * 2**t
        exponent = i + t
        assert raw_value < D
        assert b * 2**exponent == raw_value + scaled_m * D
        assert b * pow(2, exponent % order, D) % D == raw_value
        states.append(
            {
                "unwrapped_exponent": exponent,
                "position_mod_order": exponent % order,
                "value": raw_value,
                "cofactor": scaled_m,
            }
        )

    # The very next doubling wraps exactly once and changes 2*m to 2*m+1,
    # leaving the projective class.  Its canonical value is odd.
    doubled = y * 2 ** (last_t + 1)
    assert D < doubled < 2 * D
    next_value = doubled - D
    next_m = m * 2 ** (last_t + 1) + 1
    next_exponent = i + last_t + 1
    assert next_value & 1
    assert b * 2**next_exponent == next_value + next_m * D
    assert b * pow(2, next_exponent % order, D) % D == next_value

    assert sum(int(row["value"]) & 1 for row in states) == 1
    assert int(states[0]["value"]) == y
    return {
        "head": y,
        "pin_position": i,
        "head_cofactor": m,
        "positions_are_pin_plus_t": True,
        "block": states,
        "first_wrapped_state": {
            "position_mod_order": next_exponent % order,
            "value": next_value,
            "cofactor": next_m,
        },
    }


def audit_coset(D: int, b: int, subgroup_order: int) -> dict[str, object]:
    residues = [b * pow(2, i, D) % D for i in range(subgroup_order)]
    # K1 seam: the orbit is injective within one period, so every value fixes
    # its position and hence fixes every coefficient tuple derived from it.
    assert len(set(residues)) == subgroup_order
    positions = {value: i for i, value in enumerate(residues)}
    assert len(positions) == subgroup_order

    smooth_events = []
    head_count = 0
    k3_odd_checks = 0
    k3_all_state_checks = 0
    for i, y in enumerate(residues):
        lift = b * 2**i
        m, remainder = divmod(lift - y, D)
        assert remainder == 0 and m >= 0

        # K3 seam: exact rational approximation for every state.  For an odd
        # unit state the displayed numerator y is already primitive.
        assert Fraction(b, D) - Fraction(m, 2**i) == Fraction(
            y, D * 2**i
        )
        k3_all_state_checks += 1
        if y & 1:
            assert math.gcd(y, D * 2**i) == 1
            reduced = Fraction(y, D * 2**i)
            assert reduced.numerator == y
            k3_odd_checks += 1

        if y & 1 and 2 * y < D:
            head_count += 1
            if is_23_smooth(m):
                smooth_events.append((y, i, m))

    expected = EXPECTED_SMOOTH_HEADS[(D, b)]
    assert smooth_events == expected
    certificates = [
        run_certificate(D, b, subgroup_order, i, m, y)
        for y, i, m in smooth_events
    ]

    # Two odd heads cannot represent the same proportionality class: a ratio
    # of their first coordinates is a power of two, while the corresponding
    # residue ratio would take one odd residue to another only at ratio one.
    projective_keys = [(i, m) for _, i, m in smooth_events]
    assert len(projective_keys) == len(set(projective_keys))

    return {
        "representative_b": b,
        "orbit_size": subgroup_order,
        "run_closing_head_count": head_count,
        "smooth_cofactor_head_count": len(smooth_events),
        "smooth_cofactor_heads": [
            {"value": y, "position": i, "cofactor": m}
            for y, i, m in smooth_events
        ],
        "proportionality_classes": certificates,
        "K1_unique_value_positions_checked": subgroup_order,
        "K3_all_state_identities_checked": k3_all_state_checks,
        "K3_primitive_odd_numerators_checked": k3_odd_checks,
    }


def k2_height_check(max_delta: int = 128) -> dict[str, object]:
    """Check h(1-2^-Delta)=Delta*log(2) without floating point."""
    for delta in range(1, max_delta + 1):
        numerator = 2**delta - 1
        denominator = 2**delta
        assert math.gcd(numerator, denominator) == 1
        value = Fraction(numerator, denominator)
        assert value == 1 - Fraction(1, 2**delta)
        assert max(abs(value.numerator), value.denominator) == 2**delta
    return {
        "delta_range": [1, max_delta],
        "identity": "multiplicative height max(|num|,den)=2^Delta",
        "checks": max_delta,
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()

    rows = []
    total_cosets = 0
    total_states = 0
    total_smooth_heads = 0
    for A, K in RUNGS:
        D = abs(2**A - 3**K)
        subgroup = orbit_of_two(D)
        cosets = unit_cosets(D, subgroup)
        coset_rows = []
        for coset in cosets:
            b = min(value for value in coset if value & 1)
            assert {b * element % D for element in subgroup} == coset
            row = audit_coset(D, b, len(subgroup))
            coset_rows.append(row)
            total_cosets += 1
            total_states += int(row["orbit_size"])
            total_smooth_heads += int(row["smooth_cofactor_head_count"])
        rows.append(
            {
                "A": A,
                "K": K,
                "D": D,
                "order": len(subgroup),
                "unit_coset_count": len(cosets),
                "cosets": coset_rows,
            }
        )

    height = k2_height_check()
    assert total_cosets == 6
    assert total_states == 6836
    assert total_smooth_heads == 6

    result = {
        "status": "PASS",
        "scope": {
            "rungs": RUNGS,
            "all_unit_cosets": True,
            "cosets_checked": total_cosets,
            "orbit_states_checked": total_states,
            "smooth_cofactor_classes_checked": total_smooth_heads,
            "optional_A_K_le_12_sweep": (
                "not run: the proposed sweep does not specify a finite "
                "cofactor/lift exponent domain"
            ),
        },
        "K1": (
            "within-period orbit injectivity and unique value-position pins "
            "checked on every enumerated coset"
        ),
        "K2": height,
        "K3": (
            "exact Fraction identity checked at every state; primitive "
            "numerator checked at every odd state"
        ),
        "rows": rows,
        "limitation": (
            "finite quotient audit only; no Subspace Theorem, uniform class "
            "bound, or initial-discrete-log algorithm is certified"
        ),
    }
    args.output.write_text(json.dumps(result, indent=2) + "\n")
    print("P-5 STRUCTURED-STRATA FINITE AUDIT PASS")
    print(
        f"rungs={RUNGS} cosets={total_cosets} states={total_states} "
        f"smooth_classes={total_smooth_heads}"
    )
    for row in rows:
        for coset in row["cosets"]:
            if coset["smooth_cofactor_head_count"]:
                triples = [
                    (
                        event["value"],
                        event["position"],
                        event["cofactor"],
                    )
                    for event in coset["smooth_cofactor_heads"]
                ]
                print(
                    f"D={row['D']} b={coset['representative_b']} "
                    f"smooth_heads={triples}"
                )
    print("K1/K2/K3 algebra seams PASS")
    print(f"WROTE {args.output}")


if __name__ == "__main__":
    main()
