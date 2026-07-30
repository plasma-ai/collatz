#!/usr/bin/env python3
"""Exact expanded-rung check of the sharpened Lemma F floor."""

from __future__ import annotations

import argparse
import json
import math
import time
from pathlib import Path


CHAIN = (
    (8, 5),
    (19, 12),
    (27, 17),
    (46, 29),
    (65, 41),
    (84, 53),
    (149, 94),
    (233, 147),
    (317, 200),
    (401, 253),
    (485, 306),
    (569, 359),
    (1054, 665),
)
TWIN_CYCLE = (17, 25, 37, 55, 82, 41, 61, 91, 136, 68, 34)


def error(rung: tuple[int, int]) -> int:
    return (1 << rung[0]) - 3 ** rung[1]


def verify_twin() -> dict[str, object]:
    rows = []
    all_ok = True
    for idx, start in enumerate(TWIN_CYCLE):
        x = start
        carry = 0
        ones = 0
        orbit = []
        word = []
        for j in range(len(TWIN_CYCLE)):
            orbit.append(x)
            bit = x & 1
            word.append(bit)
            if bit:
                x = (3 * x - 1) // 2
                carry = 3 * carry + (1 << j)
                ones += 1
            else:
                x //= 2
        expected = tuple(
            TWIN_CYCLE[(idx + j) % len(TWIN_CYCLE)]
            for j in range(len(TWIN_CYCLE))
        )
        ok = (
            tuple(orbit) == expected
            and x == start
            and ones == 7
            and carry == 139 * start
            and 3**ones - (1 << len(TWIN_CYCLE)) == 139
        )
        all_ok &= ok
        rows.append(
            {
                "start": start,
                "word": word,
                "orbit": orbit,
                "ones": ones,
                "carry": carry,
                "carry_equals_139m": carry == 139 * start,
                "ok": ok,
            }
        )
    return {"rows": rows, "all_rotations_ok": all_ok}


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--output", type=Path, required=True)
    ap.add_argument("--max-rungs", type=int, default=12)
    ap.add_argument("--max-monomials-per-rung", type=int, default=1_000_000)
    ap.add_argument("--max-total-monomials", type=int, default=3_000_000)
    ap.add_argument("--deadline-seconds", type=int, default=900)
    args = ap.parse_args()
    if args.max_rungs != 12:
        ap.error("registered domain has exactly twelve current rungs")
    if args.max_monomials_per_rung != 1_000_000:
        ap.error("registered per-rung cap is 1,000,000")
    if args.max_total_monomials != 3_000_000:
        ap.error("registered total cap is 3,000,000")
    if not (1 <= args.deadline_seconds <= 900):
        ap.error("deadline must lie in [1,900]")
    if len(CHAIN) - 1 != args.max_rungs:
        raise AssertionError("chain/domain mismatch")

    deadline = time.monotonic() + args.deadline_seconds
    failures: list[dict[str, object]] = []
    rung_rows: list[dict[str, object]] = []
    total_monomials = 0

    for rung_index in range(1, len(CHAIN)):
        previous = CHAIN[rung_index - 1]
        current = CHAIN[rung_index]
        d_previous = abs(error(previous))
        d_current = abs(error(current))
        step_a = current[0] - previous[0]
        step_k = current[1] - previous[1]
        eprime = (1 << step_a) - 3**step_k
        raw_labels = [
            ("D_previous", d_previous),
            ("eprime_abs", abs(eprime)),
        ]
        labels_by_value: dict[int, list[str]] = {}
        for name, value in raw_labels:
            labels_by_value.setdefault(value, []).append(name)
        label_values = sorted(labels_by_value)

        structural = {
            "gcd_D_previous_6": math.gcd(d_previous, 6),
            "gcd_D_current_6": math.gcd(d_current, 6),
            "labels": [
                {
                    "u": u,
                    "origins": labels_by_value[u],
                    "non_smooth": u > 1 and math.gcd(u, 6) == 1,
                    "invertible_mod_D": math.gcd(u, d_current) == 1,
                }
                for u in label_values
            ],
        }
        if structural["gcd_D_previous_6"] != 1:
            failures.append(
                {
                    "kind": "gcd_previous_6",
                    "rung": current,
                    "value": structural["gcd_D_previous_6"],
                }
            )
        for row in structural["labels"]:
            if not row["non_smooth"] or not row["invertible_mod_D"]:
                failures.append(
                    {
                        "kind": "canonical_label_scope",
                        "rung": current,
                        "label": row,
                    }
                )

        inverses = {
            u: pow(u, -1, d_current)
            for u in label_values
            if u > 1 and math.gcd(u, 6 * d_current) == 1
        }
        stats: dict[tuple[int, int], dict[str, object]] = {}
        for u in label_values:
            for sign in (1, -1):
                stats[(u, sign)] = {
                    "u": u,
                    "origins": labels_by_value[u],
                    "sign": sign,
                    "minimum_z": d_current,
                    "argmin": None,
                    "tightest_slack": None,
                    "failure_count": 0,
                    "first_failures": [],
                    "quotient_nonpositive_count": 0,
                }

        monomial_count = 0
        max_monomial = 0
        p3 = 1
        b = 0
        while 2 * p3 <= d_current:
            value = p3
            i = 0
            while 2 * value <= d_current:
                monomial_count += 1
                total_monomials += 1
                if monomial_count > args.max_monomials_per_rung:
                    raise RuntimeError(
                        f"per-rung monomial cap hit at {current}: "
                        f"{monomial_count}"
                    )
                if total_monomials > args.max_total_monomials:
                    raise RuntimeError(
                        f"total monomial cap hit at {current}: "
                        f"{total_monomials}"
                    )
                if (monomial_count & 8191) == 0 and time.monotonic() > deadline:
                    raise TimeoutError(
                        f"registered Q2 deadline reached at {current}, "
                        f"monomial {monomial_count}"
                    )
                max_monomial = value
                for u, inv in inverses.items():
                    for sign in (1, -1):
                        z = (sign * value * inv) % d_current
                        product = z * u
                        slack = product - (d_current - value)
                        quotient_numerator = (
                            product - value if sign == 1 else product + value
                        )
                        if quotient_numerator % d_current != 0:
                            raise AssertionError(
                                (current, u, sign, b, i, "divisibility")
                            )
                        quotient = quotient_numerator // d_current
                        row = stats[(u, sign)]
                        if z < row["minimum_z"]:
                            row["minimum_z"] = z
                            row["argmin"] = {
                                "b": b,
                                "i": i,
                                "monomial": value,
                            }
                        if (
                            row["tightest_slack"] is None
                            or slack < row["tightest_slack"]
                        ):
                            row["tightest_slack"] = slack
                        if slack < 0:
                            row["failure_count"] += 1
                            if len(row["first_failures"]) < 20:
                                row["first_failures"].append(
                                    {
                                        "b": b,
                                        "i": i,
                                        "monomial": value,
                                        "z": z,
                                        "slack": slack,
                                    }
                                )
                        if quotient <= 0:
                            row["quotient_nonpositive_count"] += 1
                value <<= 1
                i += 1
            p3 *= 3
            b += 1

        if monomial_count == 0:
            failures.append({"kind": "empty_window", "rung": current})
        cell_rows = list(stats.values())
        for row in cell_rows:
            if row["failure_count"] or row["quotient_nonpositive_count"]:
                failures.append(
                    {
                        "kind": "floor_cell",
                        "rung": current,
                        "u": row["u"],
                        "sign": row["sign"],
                        "failure_count": row["failure_count"],
                        "quotient_nonpositive_count": row[
                            "quotient_nonpositive_count"
                        ],
                        "first_failures": row["first_failures"],
                    }
                )

        # Registered smooth mutation: u=1, sign +, M=1 has z=M and m=0.
        mutation_monomial = 1
        mutation_z = mutation_monomial % d_current
        mutation_quotient = (
            mutation_z - mutation_monomial
        ) // d_current
        mutation = {
            "u": 1,
            "sign": 1,
            "monomial": mutation_monomial,
            "z": mutation_z,
            "quotient_m": mutation_quotient,
            "m_zero": mutation_z == mutation_monomial
            and mutation_quotient == 0,
        }
        if not mutation["m_zero"]:
            failures.append(
                {"kind": "smooth_mutation", "rung": current, "row": mutation}
            )

        rung_rows.append(
            {
                "previous": previous,
                "current": current,
                "D_previous": d_previous,
                "D_current": d_current,
                "D_current_bits": d_current.bit_length(),
                "eprime": eprime,
                "structural": structural,
                "monomial_count": monomial_count,
                "max_monomial": max_monomial,
                "cells": cell_rows,
                "smooth_u1_mutation": mutation,
            }
        )

    twin = verify_twin()
    if not twin["all_rotations_ok"]:
        failures.append({"kind": "twin_rotation", "row": twin})
    outcome = "survived-probe" if not failures else "falsified-as-probed"
    result = {
        "probe": "Q2 expanded-rung sharpened Lemma F floor",
        "domain": {
            "chain": CHAIN,
            "current_rungs": len(CHAIN) - 1,
            "label_rule": "{D_previous, |eprime|}, deduplicated by value",
            "signs": [-1, 1],
            "monomial_rule": "b,i >= 0 and 3^b 2^i <= D/2",
            "max_monomials_per_rung": args.max_monomials_per_rung,
            "max_total_monomials": args.max_total_monomials,
        },
        "rungs": rung_rows,
        "total_monomials": total_monomials,
        "twin_cycle": twin,
        "failures": failures,
        "outcome": outcome,
    }
    args.output.write_text(json.dumps(result, indent=2) + "\n")
    print(f"rungs={len(rung_rows)}")
    print(f"total_monomials={total_monomials}")
    print(f"failures={len(failures)}")
    print(f"twin_rotations_ok={twin['all_rotations_ok']}")
    print(f"outcome={outcome}")
    return 0 if outcome == "survived-probe" else 1


if __name__ == "__main__":
    raise SystemExit(main())

