#!/usr/bin/env python3
"""Emit the cheap halving-oriented dual reading of the 18 primary rows."""

from __future__ import annotations

import argparse
import csv
from pathlib import Path


SPINE = (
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

FIELDS = (
    "rung",
    "A",
    "K",
    "D",
    "D_prev",
    "sign",
    "stream_direction",
    "window_offset",
    "window_length",
    "minimum",
    "witness_stream_offset",
    "witness_two_exponent",
    "chain_count",
    "status",
)


def d(pair: tuple[int, int]) -> int:
    return abs(2 ** pair[0] - 3 ** pair[1])


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--window-offset", type=int, required=True)
    parser.add_argument("--window-length", type=int, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    if args.window_length <= 0 or args.window_offset < 0:
        raise SystemExit("this dual reading requires nonnegative offset and positive length")

    rows = []
    for i, pair in enumerate(SPINE):
        modulus = d(pair)
        previous = None if i == 0 else d(SPINE[i - 1])
        for sign in (1, -1):
            common = {
                "rung": i + 1,
                "A": pair[0],
                "K": pair[1],
                "D": modulus,
                "D_prev": "" if previous is None else previous,
                "sign": "+1" if sign == 1 else "-1",
                "stream_direction": "halving",
                "window_offset": args.window_offset,
                "window_length": args.window_length,
            }
            if modulus == 1:
                rows.append(
                    {
                        **common,
                        "minimum": "",
                        "witness_stream_offset": "",
                        "witness_two_exponent": "",
                        "chain_count": 0,
                        "status": "empty:no-unit-residues",
                    }
                )
                continue
            state = (sign * pow(previous, -1, modulus)) % modulus
            for _ in range(args.window_offset):
                state = (state + (state & 1) * modulus) // 2
            heads = set()
            minimum = None
            witness = None
            for local in range(args.window_length):
                stream_offset = args.window_offset + local
                if state & 1 and 2 * state < modulus:
                    heads.add(state)
                    if minimum is None or state < minimum:
                        minimum = state
                        witness = stream_offset
                state = (state + (state & 1) * modulus) // 2
            if minimum is None:
                raise AssertionError("halving dual window contains no chain head")
            rows.append(
                {
                    **common,
                    "minimum": minimum,
                    "witness_stream_offset": witness,
                    "witness_two_exponent": -witness,
                    "chain_count": len(heads),
                    "status": "ok",
                }
            )
    args.output.parent.mkdir(parents=True, exist_ok=True)
    with args.output.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=FIELDS, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    print(
        f"ALTERNATIVE_HALVING PASS rows={len(rows)} "
        f"window=[{args.window_offset},{args.window_offset + args.window_length})"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
