#!/usr/bin/env python3
"""Exact class-tree computation of the per-scale extinction clock."""

from __future__ import annotations

import argparse
import json
from pathlib import Path


def top(d):
    return (5 * d + 2) // 3


def step(state, letter, relax=False):
    run, prev = state
    if letter:
        if prev is not None and run + 1 > top(prev):
            return None
        return run + 1, prev
    if run == 0:
        return None
    if prev is None:
        if run < 2:
            return None
    elif run < prev + (0 if relax else 1):
        return None
    return 0, run


def clocks(max_J, max_N, relax=False):
    nodes = [(0, 0, 0, 0, None)]
    clocks = {}
    rows = []
    for N in range(1, max_N + 1):
        nxt = []
        for R, C, O, run, prev in nodes:
            for b in (0, 1):
                Rc = R + (b << (N - 1))
                t = 3**O * Rc + C
                w = (t >> (N - 1)) & 1
                st = step((run, prev), w, relax)
                if st is None:
                    continue
                C2 = 3 * C + (1 << (N - 1)) if w else C
                nxt.append((Rc, C2, O + w, st[0], st[1]))
        nodes = nxt
        minbits = min((R.bit_length() for R, *_ in nodes), default=10**9)
        rows.append({"N": N, "nodes": len(nodes), "min_bitlength": minbits})
        for J in range(1, max_J + 1):
            if J not in clocks and minbits > J:
                clocks[J] = N
        if len(clocks) == max_J:
            break
    return clocks, rows


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--max-J", type=int, required=True)
    ap.add_argument("--max-N", type=int, required=True)
    ap.add_argument("--output", type=Path, required=True)
    args = ap.parse_args()
    clock, rows = clocks(args.max_J, args.max_N)
    mut, mutrows = clocks(min(20, args.max_J), args.max_N, relax=True)
    known = {
        2: 4,
        3: 6,
        4: 6,
        5: 8,
        6: 8,
        7: 14,
        8: 14,
        9: 14,
        10: 14,
        11: 15,
        12: 17,
        13: 17,
        14: 19,
        15: 23,
        16: 23,
        17: 23,
        18: 24,
        19: 26,
        20: 26,
    }
    result = {
        "bounds": {"J": [1, args.max_J], "N": [1, args.max_N]},
        "clock": {str(k): v for k, v in sorted(clock.items())},
        "frontier_rows": rows,
        "strict_depth_growth_mutation_clock": {
            str(k): v for k, v in sorted(mut.items())
        },
        "assertions": {
            "complete_through_max_J": len(clock) == args.max_J,
            "reproduces_J2_through_J20": all(clock.get(k) == v for k, v in known.items()),
            "forced_N_above_J": all(v > k for k, v in clock.items()),
            "strict_depth_growth_load_bearing": any(
                mut.get(k) != clock.get(k) for k in mut
            ),
        },
    }
    args.output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))
    return 0 if all(result["assertions"].values()) else 1


if __name__ == "__main__":
    raise SystemExit(main())

