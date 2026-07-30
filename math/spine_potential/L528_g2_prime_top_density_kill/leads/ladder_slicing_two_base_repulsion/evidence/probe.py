#!/usr/bin/env python3
"""Exact finite two-prime digit-set proxy for ladder-slicing link 4."""

from __future__ import annotations

import argparse
import json
from pathlib import Path


SPINE = (
    (3, 2), (5, 3), (8, 5), (19, 12), (27, 17),
    (46, 29), (65, 41), (84, 53), (149, 94),
)


def conductor(pair: tuple[int, int]) -> int:
    return abs((1 << pair[0]) - 3 ** pair[1])


def event_set(anchor: int, D: int, base: int, step: int, length: int) -> set[int]:
    out: set[int] = set()
    x = anchor
    for _ in range(length):
        if x % base and base * x < D:
            out.add(x)
        x = x * step % D
    return out


def profile(values: set[int], D: int, max_level: int) -> dict[str, list[int]]:
    answer: dict[str, list[int]] = {}
    for grid_base in (2, 3):
        counts: list[int] = []
        bins = 1
        for _ in range(max_level):
            bins *= grid_base
            counts.append(len({(x * bins) // D for x in values}))
        answer[str(grid_base)] = counts
    return answer


def main() -> int:
    p = argparse.ArgumentParser()
    p.add_argument("--window-length", type=int, required=True)
    p.add_argument("--min-rung", type=int, required=True)
    p.add_argument("--max-rung", type=int, required=True)
    p.add_argument("--profile-levels", type=int, required=True)
    p.add_argument("--output", type=Path, required=True)
    args = p.parse_args()
    if not (0 < args.window_length and 2 <= args.min_rung <= args.max_rung <= 9):
        raise SystemExit("invalid explicit rung/window bounds")
    if not 1 <= args.profile_levels <= 24:
        raise SystemExit("profile level bound must lie in [1,24]")

    rows: list[dict[str, object]] = []
    W = args.window_length
    for rung in range(args.min_rung, args.max_rung + 1):
        pair = SPINE[rung - 1]
        previous = SPINE[rung - 2]
        D = conductor(pair)
        Dprev = conductor(previous)
        for sign in (1, -1):
            anchor = sign * pow(Dprev, -1, D) % D
            A2 = event_set(anchor, D, 2, 2, W)
            A3 = event_set(anchor, D, 3, 3, W)

            # Deterministic affine exponent walk e_t=(2W+1)+(W+1)t.
            scrambled_start = anchor * pow(3, 2 * W + 1, D) % D
            scrambled_step = pow(3, W + 1, D)
            A3_scr = event_set(scrambled_start, D, 3, scrambled_step, W)

            n2, n3 = len(A2), len(A3)
            aligned = A2 & A3
            scrambled = A2 & A3_scr
            product = n2 * n3
            lower = pow(product, 27) >= D
            upper = product * product < D
            aligned_nondegenerate = pow(len(aligned), 27) >= D
            scrambled_degenerate = pow(len(scrambled), 27) < D
            rows.append({
                "rung": rung,
                "A": pair[0],
                "K": pair[1],
                "D": D,
                "sign": "+1" if sign == 1 else "-1",
                "window_length": W,
                "n2": n2,
                "n3": n3,
                "product": product,
                "yu_lower_1_over_27": lower,
                "yu_upper_1_over_2": upper,
                "in_registered_band": lower and upper,
                "aligned_intersection": len(aligned),
                "aligned_nondegenerate": aligned_nondegenerate,
                "scrambled_intersection": len(scrambled),
                "scrambled_degenerate": scrambled_degenerate,
                "row_good": lower and upper and aligned_nondegenerate and scrambled_degenerate,
                "profiles": {
                    "A2": profile(A2, D, args.profile_levels),
                    "A3": profile(A3, D, args.profile_levels),
                    "aligned": profile(aligned, D, args.profile_levels),
                    "scrambled": profile(scrambled, D, args.profile_levels),
                },
            })

    successful_blocks: list[list[int]] = []
    for start in range(max(6, args.min_rung), min(7, args.max_rung - 2) + 1):
        block = [start, start + 1, start + 2]
        relevant = [row for row in rows if row["rung"] in block]
        if len(relevant) == 6 and all(bool(row["row_good"]) for row in relevant):
            successful_blocks.append(block)

    aligned_live = [row for row in rows if row["aligned_nondegenerate"]]
    mutation_fired_rows = [
        {"rung": row["rung"], "sign": row["sign"]}
        for row in aligned_live if row["scrambled_degenerate"]
    ]
    decision = {
        "successful_three_rung_blocks": successful_blocks,
        "registered_overall_pass": bool(successful_blocks),
        "rows_in_band": sum(bool(row["in_registered_band"]) for row in rows),
        "rows_aligned_nondegenerate": len(aligned_live),
        "rows_scrambled_degenerate": sum(bool(row["scrambled_degenerate"]) for row in rows),
        "mutation_fired_rows": mutation_fired_rows,
    }
    result = {
        "bounds": {
            "window_length": W, "min_rung": args.min_rung,
            "max_rung": args.max_rung, "profile_levels_per_base": args.profile_levels,
        },
        "definition": {
            "A2": "first W powers of 2 times b=0 anchor; retain y odd and 2y<D",
            "A3": "first W powers of 3 times b=0 anchor; retain 3∤y and 3y<D",
            "scramble": "3-exponents (2W+1)+(W+1)t, 0<=t<W",
        },
        "rows": rows,
        "decision": decision,
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    print(json.dumps(decision, sort_keys=True))
    for row in rows:
        print(
            f"rung={row['rung']} sign={row['sign']} D={row['D']} "
            f"n2={row['n2']} n3={row['n3']} band={row['in_registered_band']} "
            f"I={row['aligned_intersection']} I27={row['aligned_nondegenerate']} "
            f"Iscr={row['scrambled_intersection']} scrdeg={row['scrambled_degenerate']}"
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
