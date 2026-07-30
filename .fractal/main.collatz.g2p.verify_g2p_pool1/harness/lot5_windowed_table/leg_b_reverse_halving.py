#!/usr/bin/env python3
"""Reverse-halving reconstruction of the anchored L568 window table.

Unlike Leg A, this leg jumps directly to the far endpoint with modular
exponentiation and enumerates offsets in decreasing order using the unique
section predecessor of doubling.  It intentionally shares no scan routine with
Leg A.  Bounds are supplied explicitly on the command line.
"""

from __future__ import annotations

import argparse
import csv
import hashlib
from pathlib import Path


SPINE = [
    {"A": 3, "K": 2},
    {"A": 5, "K": 3},
    {"A": 8, "K": 5},
    {"A": 19, "K": 12},
    {"A": 27, "K": 17},
    {"A": 46, "K": 29},
    {"A": 65, "K": 41},
    {"A": 84, "K": 53},
    {"A": 149, "K": 94},
]

COLUMNS = [
    "rung",
    "A",
    "K",
    "D",
    "D_prev",
    "sign",
    "anchor_three_exponent",
    "window_offset",
    "window_length",
    "effective_window_length",
    "period_if_detected",
    "minimum",
    "witness_two_exponent",
    "witness_exponents",
    "chain_count",
    "status",
]


def delta(row: dict[str, int]) -> int:
    return abs((1 << row["A"]) - 3 ** row["K"])


def reproduce(
    window_offset: int, window_length: int, three_exponent: int
) -> list[dict[str, object]]:
    answer: list[dict[str, object]] = []
    for position, rung_data in enumerate(SPINE):
        modulus = delta(rung_data)
        prior = None if position == 0 else delta(SPINE[position - 1])
        for sigma in (1, -1):
            common: dict[str, object] = {
                "rung": position + 1,
                "A": rung_data["A"],
                "K": rung_data["K"],
                "D": modulus,
                "D_prev": "" if prior is None else prior,
                "sign": "+1" if sigma > 0 else "-1",
                "anchor_three_exponent": three_exponent,
                "window_offset": window_offset,
                "window_length": window_length,
            }
            if modulus == 1:
                answer.append(
                    {
                        **common,
                        "effective_window_length": 0,
                        "period_if_detected": "",
                        "minimum": "",
                        "witness_two_exponent": "",
                        "witness_exponents": "",
                        "chain_count": 0,
                        "status": "empty:no-unit-residues",
                    }
                )
                continue
            if prior is None:
                raise AssertionError("missing previous conductor")

            final_exponent = window_offset + window_length - 1
            far_state = (
                sigma
                * pow(3, three_exponent, modulus)
                * pow(prior, -1, modulus)
                * pow(2, final_exponent, modulus)
            ) % modulus
            if far_state == 0:
                raise AssertionError("far endpoint left the unit section")

            unique_states: set[int] = set()
            unique_heads: set[int] = set()
            least: int | None = None
            least_exponent: int | None = None
            current = far_state
            for exponent in range(
                final_exponent, window_offset - 1, -1
            ):
                unique_states.add(current)
                if current % 2 == 1 and current < (modulus + 1) // 2:
                    unique_heads.add(current)
                    if (
                        least is None
                        or current < least
                        or (current == least and exponent < least_exponent)
                    ):
                        least = current
                        least_exponent = exponent
                # Unique y in (0,D) satisfying 2*y == current (mod D).
                current = (
                    current // 2
                    if current % 2 == 0
                    else (current + modulus) // 2
                )

            if least is None or least_exponent is None:
                raise AssertionError("bounded reverse walk found no chain head")
            if (
                least * prior
                - sigma
                * pow(3, three_exponent, modulus)
                * pow(2, least_exponent, modulus)
            ) % modulus:
                raise AssertionError("reverse witness fails anchor congruence")

            candidate_period = len(unique_states)
            period: int | str = (
                candidate_period
                if pow(2, candidate_period, modulus) == 1
                else ""
            )
            answer.append(
                {
                    **common,
                    "effective_window_length": candidate_period,
                    "period_if_detected": period,
                    "minimum": least,
                    "witness_two_exponent": least_exponent,
                    "witness_exponents": f"2^{least_exponent}*3^{three_exponent}",
                    "chain_count": len(unique_heads),
                    "status": "ok",
                }
            )
    return answer


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--window-offset", type=int, required=True)
    parser.add_argument("--window-length", type=int, required=True)
    parser.add_argument("--anchor-three-exponent", type=int, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    if args.window_length <= 0:
        raise SystemExit("--window-length must be positive")

    rows = reproduce(
        args.window_offset, args.window_length, args.anchor_three_exponent
    )
    args.output.parent.mkdir(parents=True, exist_ok=True)
    with args.output.open("w", newline="") as handle:
        out = csv.DictWriter(handle, fieldnames=COLUMNS, lineterminator="\n")
        out.writeheader()
        out.writerows(rows)
    digest = hashlib.sha256(args.output.read_bytes()).hexdigest()
    print(
        "LEG_B_REVERSE_HALVING PASS "
        f"rows={len(rows)} window=[{args.window_offset},"
        f"{args.window_offset + args.window_length}) sha256={digest}"
    )
    for row in rows:
        minimum_text = (
            "EMPTY" if row["minimum"] == "" else str(row["minimum"])
        )
        witness_text = (
            "EMPTY"
            if row["witness_two_exponent"] == ""
            else str(row["witness_two_exponent"])
        )
        print(
            f"rung={row['rung']} sign={row['sign']} D={row['D']} "
            f"minimum={minimum_text} "
            f"witness={witness_text} "
            f"chains={row['chain_count']}"
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
