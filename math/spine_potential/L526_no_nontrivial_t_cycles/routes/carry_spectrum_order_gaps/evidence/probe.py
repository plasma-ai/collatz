#!/usr/bin/env python3
"""Bounded exact carry-spectrum census around 3^K and Delta-multiples."""

from __future__ import annotations

import argparse
import bisect
import itertools
import json
import math


def carry(qs: tuple[int, ...], k: int) -> int:
    return sum(3 ** (k - i - 1) * 2**q for i, q in enumerate(qs))


def analyze(k: int, a: int, ladder_rungs: int, target_cap: int) -> dict[str, object]:
    delta = 2**a - 3**k
    n = abs(delta)
    spectrum = sorted((carry(qs, k), qs) for qs in itertools.combinations(range(a), k))
    values = [s for s, _ in spectrum]
    base = 3**k
    below = [(s, qs) for s, qs in spectrum if s <= base]
    above = [(s, qs) for s, qs in spectrum if s > base]
    expected_below = [base - 2**k, base - 2 ** (k - 1)]
    assert [s for s, _ in below] == expected_below
    assert above[0][0] == base + 2 ** (k - 2)
    assert base not in values

    max_x = values[-1] // n
    targets = []
    hit_rows = []
    hits = 0
    center_x = max(1, round(base / n))
    selected_x = set(
        range(
            max(1, center_x - target_cap // 2),
            min(max_x, center_x - target_cap // 2 + target_cap - 1) + 1,
        )
    )
    for x in range(1, max_x + 1):
        target = x * n
        i = bisect.bisect_left(values, target)
        if i < len(values) and values[i] == target:
            hits += 1
            if len(hit_rows) < target_cap:
                hit_rows.append({"x": x, "S": target, "q": spectrum[i][1], "rank": i})
        lower = spectrum[i - 1] if i else None
        upper = spectrum[i] if i < len(spectrum) else None
        if x in selected_x:
            targets.append(
                {
                    "x": x,
                    "target": target,
                    "insertion_rank": i,
                    "rank_fraction": f"{i}/{len(values)}",
                    "lower": None if lower is None else {"gap": target - lower[0], "S": lower[0], "q": lower[1]},
                    "upper": None if upper is None else {"gap": upper[0] - target, "S": upper[0], "q": upper[1]},
                    "hit": upper is not None and upper[0] == target,
                }
            )

    ladder = [
        {"offset": s - base, "scaled_offset": f"{s-base}/{2 ** (k-2)}", "q": qs}
        for s, qs in above[:ladder_rungs]
    ]
    return {
        "cell": {"K": k, "A": a, "signed_delta": delta},
        "spectrum_size": len(spectrum),
        "minimum": spectrum[0],
        "second": spectrum[1],
        "first_above": above[0],
        "ladder": ladder,
        "delta_multiples_in_spectrum_range": max_x,
        "exact_hits": hits,
        "hit_rows": hit_rows,
        "phase_targets_near_3K": targets,
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-A", required=True, type=int)
    parser.add_argument("--ladder-rungs", required=True, type=int)
    parser.add_argument("--target-cap", required=True, type=int)
    args = parser.parse_args()
    assert 11 <= args.max_A <= 16
    assert 4 <= args.ladder_rungs <= 40
    assert 1 <= args.target_cap <= 30
    cells = [(3, 7), (4, 9), (4, 11), (5, 8), (7, 11)]
    results = [
        analyze(k, a, args.ladder_rungs, args.target_cap)
        for k, a in cells
        if a <= args.max_A
    ]
    k4 = [r for r in results if r["cell"]["K"] == 4]
    assert len(k4) == 2
    common = min(len(k4[0]["ladder"]), len(k4[1]["ladder"]))
    stable = 0
    for j in range(common):
        if k4[0]["ladder"][j] == k4[1]["ladder"][j]:
            stable += 1
        else:
            break
    output = {"cells": results, "K4_A9_A11_common_ladder_prefix": stable}
    print(json.dumps(output, indent=2))
    assert stable >= min(12, args.ladder_rungs)
    print("PROBE_OK")


if __name__ == "__main__":
    main()
