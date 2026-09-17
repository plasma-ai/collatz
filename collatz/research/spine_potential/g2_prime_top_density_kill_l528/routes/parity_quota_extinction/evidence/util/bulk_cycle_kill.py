#!/usr/bin/env python3
"""Recover the (2,2,2,1) non-saturated plus-bulk cycle exactly."""

from __future__ import annotations

from fractions import Fraction
import hashlib
import json
from math import gcd
from pathlib import Path
import sys
import time


HERE = Path(__file__).resolve().parent
PATTERN = (2, 2, 2, 1)  # successive d_next choices
ZSTAR = Fraction(-7256, 139)
KS = tuple(range(8, 17))
CREDIT = {1: -7095, 2: 2905}


def hard_guard() -> None:
    if len(sys.argv) != 1:
        raise SystemExit("REGISTERED-DOMAIN GUARD: K=8..16 is fixed")


def v2_integer(n: int) -> int | None:
    if n == 0:
        return None
    n = abs(n)
    return (n & -n).bit_length() - 1


def v2_fraction(x: Fraction) -> int | None:
    assert x.denominator & 1
    return v2_integer(x.numerator)


def fraction_mod(x: Fraction, modulus: int) -> int:
    assert x.denominator & 1
    return (x.numerator * pow(x.denominator, -1, modulus)) % modulus


def build_four_cycle() -> tuple[list[dict[str, object]], Fraction]:
    z = ZSTAR
    states: list[dict[str, object]] = []
    cumulative = 0
    for i, d_next in enumerate(PATTERN):
        d_prev = PATTERN[i - 1]
        b = (z - 1) / (3**d_prev)
        assert 3**d_prev * b + 1 == z
        e = 1 + d_next
        assert v2_fraction(z) == e
        b_next = z / (2**e)
        z_next = Fraction(3**d_next) * b_next + 1
        cumulative += CREDIT[d_next]
        states.append(
            {
                "index": i,
                "d_prev": d_prev,
                "d_next": d_next,
                "e": e,
                "A": str(z),
                "b": str(b),
                "b_next": str(b_next),
                "v2_A": v2_fraction(z),
                "v2_b_plus_1": v2_fraction(b + 1),
                "v2_b_minus_1": v2_fraction(b - 1),
                "credit_increment": CREDIT[d_next],
                "credit_after_hop": cumulative,
            }
        )
        z = z_next
    assert z == ZSTAR
    assert states[-1]["b_next"] == states[0]["b"]
    return states, z


def verify_at_K(K: int, four: list[dict[str, object]]) -> dict[str, object]:
    bits = K + 3
    modulus = 1 << bits
    conductor_order = 1 << (bits - 2)
    assert pow(3, conductor_order, modulus) == 1
    assert pow(3, conductor_order // 2, modulus) != 1
    pattern_sum = sum(PATTERN)
    period_in_patterns = conductor_order // gcd(pattern_sum, conductor_order)
    cycle_length = len(PATTERN) * period_in_patterns

    bmods = [fraction_mod(Fraction(row["b"]), modulus) for row in four]
    assert len(set(bmods)) == 4
    plus_fuels = [int(row["v2_b_plus_1"]) for row in four]
    saturated_indices = [i for i, phi in enumerate(plus_fuels) if phi >= K]
    bulk_cycle = not saturated_indices

    phase = 1
    D_exp = 0
    digest = hashlib.sha256()
    first_states: list[dict[str, object]] = []
    transitions_checked = 0
    credit = 0
    min_credit = 0
    for t in range(cycle_length):
        i = t % len(PATTERN)
        row = four[i]
        d_prev = int(row["d_prev"])
        d_next = int(row["d_next"])
        e = int(row["e"])
        b = Fraction(row["b"])
        b_next = Fraction(row["b_next"])
        b_mod = fraction_mod(b, modulus)
        next_mod = fraction_mod(b_next, modulus)
        assert b_mod & 1 and next_mod & 1

        # The compatible lift at the extra e bits is the actual 2-adic
        # rational residue.  It has correction j=0 and divides to b_next.
        high_modulus = 1 << (bits + e)
        b_lift = fraction_mod(b, high_modulus)
        A_lift = (3**d_prev * b_lift + 1) % high_modulus
        phase_next_low = (phase * pow(3, d_prev, modulus)) % modulus
        j = (-A_lift * pow(phase_next_low, -1, 1 << e)) % (1 << e)
        child_from_lift = ((A_lift + j * phase_next_low) % high_modulus) >> e
        child_from_lift %= modulus
        assert j == 0
        assert child_from_lift == next_mod

        state = {
            "t": t,
            "pattern_index": i,
            "b_mod": b_mod,
            "phase_mod": phase,
            "d_prev": d_prev,
            "d_next": d_next,
            "compatible_b_lift_mod_2pow_bits_plus_e": b_lift,
            "j": j,
            "child_b_mod": next_mod,
            "fuel": plus_fuels[i],
        }
        digest.update(
            (
                f"{t},{i},{b_mod},{phase},{d_prev},{d_next},"
                f"{b_lift},{j},{next_mod},{plus_fuels[i]}\n"
            ).encode()
        )
        if len(first_states) < 8:
            first_states.append(state)

        credit += CREDIT[d_next]
        min_credit = min(min_credit, credit)
        phase = phase_next_low
        D_exp += d_prev
        transitions_checked += 1

    assert D_exp == period_in_patterns * pattern_sum
    assert phase == 1
    assert cycle_length % 4 == 0
    assert credit == period_in_patterns * sum(CREDIT[d] for d in PATTERN)
    quota_admissible = min_credit >= 0 and credit > 0
    return {
        "K": K,
        "state_bits": bits,
        "modulus": modulus,
        "conductor_order": conductor_order,
        "pattern_sum": pattern_sum,
        "period_in_patterns": period_in_patterns,
        "cycle_length": cycle_length,
        "four_b_residues": bmods,
        "plus_fuels": plus_fuels,
        "saturated_indices": saturated_indices,
        "cycle_survives_plus_bulk": bulk_cycle,
        "quota_credit_per_pattern": sum(CREDIT[d] for d in PATTERN),
        "quota_minimum_over_full_cycle": min_credit,
        "quota_total_over_full_cycle": credit,
        "quota_admissible": quota_admissible,
        "unit_edge_spectral_radius_lower_bound": 1 if bulk_cycle else None,
        "transitions_checked": transitions_checked,
        "cycle_certificate_sha256": digest.hexdigest(),
        "first_states": first_states,
    }


def main() -> None:
    hard_guard()
    started = time.monotonic()
    four, returned = build_four_cycle()
    rows = []
    for K in KS:
        row = verify_at_K(K, four)
        rows.append(row)
        print(
            "KROW "
            + json.dumps(
                {
                    k: row[k]
                    for k in (
                        "K",
                        "cycle_length",
                        "plus_fuels",
                        "saturated_indices",
                        "cycle_survives_plus_bulk",
                        "quota_credit_per_pattern",
                        "quota_minimum_over_full_cycle",
                        "unit_edge_spectral_radius_lower_bound",
                    )
                },
                sort_keys=True,
            ),
            flush=True,
        )

    kills = [
        row["K"]
        for row in rows
        if row["cycle_survives_plus_bulk"]
        and row["quota_admissible"]
        and row["unit_edge_spectral_radius_lower_bound"] >= 1
    ]
    result = {
        "probe": "P3_non_saturated_periodic_cycle",
        "digest_note": (
            "cycle_certificate_sha256 is, for each K row, the digest of the "
            "computed cycle transition rows (one line per transition: t, i, "
            "b_mod, phase, d_prev, d_next, b_lift, j, child_b_mod, fuel), "
            "not of a repository file"
        ),
        "operator_interpretation": (
            "literal sparse 0/1-weighted compatible-lift adjacency from the "
            "survey report; no unstated probability normalization"
        ),
        "pattern": list(PATTERN),
        "A_fixed_point": str(ZSTAR),
        "four_state_rational_exhibit": four,
        "fixed_point_returns": str(returned),
        "rows": rows,
        "registered_kill_fires": bool(kills),
        "killing_K_values": kills,
        "registered_predictions_pass": not kills,
        "total_transitions_checked": sum(row["transitions_checked"] for row in rows),
        "elapsed_seconds": time.monotonic() - started,
        "scope_warning": (
            "A probability-normalized or exponentially tilted matrix was not "
            "defined by the lead.  Different edge weights require a new "
            "formulation; the recovered path remains a quota-admissible "
            "non-saturated abstract cycle."
        ),
    }
    (HERE / "cycle_exhibit.json").write_text(
        json.dumps(result, indent=2, sort_keys=True) + "\n"
    )
    print(
        "RESULT "
        + json.dumps(
            {
                "registered_kill_fires": result["registered_kill_fires"],
                "killing_K_values": kills,
                "total_transitions_checked": result["total_transitions_checked"],
                "elapsed_seconds": result["elapsed_seconds"],
            },
            sort_keys=True,
        )
    )
    # A firing registered kill is deliberately nonzero.
    raise SystemExit(1 if kills else 0)


if __name__ == "__main__":
    main()

