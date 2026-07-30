#!/usr/bin/env python3
"""Forward-doubling reconstruction of the anchored L568 window table.

The searched offset interval is supplied explicitly on the command line.
All arithmetic is over Python integers.  A chain head is exactly an odd
section representative y with 2*y < D, as pinned by L568's EXACTNESS clause.
"""

from __future__ import annotations

import argparse
import csv
import hashlib
from pathlib import Path


RUNG_SPINE = (
    (3, 2),
    (5, 3),
    (8, 5),
    (19, 12),
    (27, 17),
    (46, 29),
    (65, 41),
    (84, 53),
    (149, 94),
)

FIELDNAMES = (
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
)


def conductor(pair: tuple[int, int]) -> int:
    a_exp, k_exp = pair
    return abs(2**a_exp - 3**k_exp)


def scan_row(
    rung: int,
    pair: tuple[int, int],
    previous: tuple[int, int] | None,
    sign: int,
    window_offset: int,
    window_length: int,
    anchor_three_exponent: int,
) -> dict[str, object]:
    a_exp, k_exp = pair
    modulus = conductor(pair)
    sign_text = "+1" if sign == 1 else "-1"
    base = {
        "rung": rung,
        "A": a_exp,
        "K": k_exp,
        "D": modulus,
        "D_prev": "" if previous is None else conductor(previous),
        "sign": sign_text,
        "anchor_three_exponent": anchor_three_exponent,
        "window_offset": window_offset,
        "window_length": window_length,
    }
    if modulus == 1:
        return {
            **base,
            "effective_window_length": 0,
            "period_if_detected": "",
            "minimum": "",
            "witness_two_exponent": "",
            "witness_exponents": "",
            "chain_count": 0,
            "status": "empty:no-unit-residues",
        }
    if previous is None:
        raise AssertionError("a nondegenerate rung requires a previous conductor")

    previous_modulus = conductor(previous)
    anchor = (
        sign
        * pow(3, anchor_three_exponent, modulus)
        * pow(previous_modulus, -1, modulus)
        * pow(2, window_offset, modulus)
    ) % modulus
    if not 0 < anchor < modulus:
        raise AssertionError("unit anchor did not land in the positive section")

    state = anchor
    seen: set[int] = set()
    heads: set[int] = set()
    minimum: int | None = None
    witness: int | None = None
    period: int | None = None
    for local_offset in range(window_length):
        if state in seen:
            period = local_offset
            break
        seen.add(state)
        absolute_offset = window_offset + local_offset
        if state & 1 and 2 * state < modulus:
            heads.add(state)
            if minimum is None or state < minimum:
                minimum = state
                witness = absolute_offset
        state = (2 * state) % modulus

    if minimum is None or witness is None:
        raise AssertionError(f"no chain head in bounded window at rung {rung}, {sign_text}")
    if period is None and state == anchor:
        period = len(seen)
    expected = sign * pow(3, anchor_three_exponent, modulus) * pow(2, witness, modulus)
    if (minimum * previous_modulus - expected) % modulus:
        raise AssertionError("minimum witness fails the exact anchor congruence")

    return {
        **base,
        "effective_window_length": len(seen),
        "period_if_detected": "" if period is None else period,
        "minimum": minimum,
        "witness_two_exponent": witness,
        "witness_exponents": f"2^{witness}*3^{anchor_three_exponent}",
        "chain_count": len(heads),
        "status": "ok",
    }


def build_rows(
    window_offset: int, window_length: int, anchor_three_exponent: int
) -> list[dict[str, object]]:
    rows: list[dict[str, object]] = []
    for index, pair in enumerate(RUNG_SPINE):
        previous = None if index == 0 else RUNG_SPINE[index - 1]
        for sign in (1, -1):
            rows.append(
                scan_row(
                    index + 1,
                    pair,
                    previous,
                    sign,
                    window_offset,
                    window_length,
                    anchor_three_exponent,
                )
            )
    return rows


def write_csv(path: Path, rows: list[dict[str, object]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=FIELDNAMES, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--window-offset", type=int, required=True)
    parser.add_argument("--window-length", type=int, required=True)
    parser.add_argument("--anchor-three-exponent", type=int, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    if args.window_length <= 0:
        raise SystemExit("--window-length must be positive")

    rows = build_rows(
        args.window_offset, args.window_length, args.anchor_three_exponent
    )
    write_csv(args.output, rows)
    digest = hashlib.sha256(args.output.read_bytes()).hexdigest()
    nonempty = [row for row in rows if row["status"] == "ok"]
    print(
        "LEG_A_FORWARD_DOUBLING PASS "
        f"rows={len(rows)} nonempty={len(nonempty)} "
        f"window=[{args.window_offset},{args.window_offset + args.window_length}) "
        f"sha256={digest}"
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
