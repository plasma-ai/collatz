#!/usr/bin/env python3
"""Deepening: local ladder stability and the actual-phase decoder interface."""

from __future__ import annotations

import argparse
import collections
import itertools
import json
import math


def v2(n: int) -> int:
    if n == 0:
        return 10**9
    return (n & -n).bit_length() - 1


def decode(target: int, k: int, a: int) -> dict[str, object]:
    remainder = target
    positions: list[int] = []
    for i in range(k):
        if remainder <= 0:
            return {"hit": False, "matched": i, "reason": "nonpositive remainder", "positions": positions}
        q = v2(remainder)
        if q >= a or (positions and q <= positions[-1]):
            return {"hit": False, "matched": i, "reason": "position order/range", "positions": positions, "next_q": q}
        term = 3 ** (k - i - 1) * 2**q
        if term > remainder:
            return {"hit": False, "matched": i, "reason": "forced term exceeds remainder", "positions": positions, "next_q": q}
        positions.append(q)
        remainder -= term
    return {
        "hit": remainder == 0,
        "matched": k,
        "reason": "exact" if remainder == 0 else "nonzero tail",
        "positions": positions,
        "tail": remainder,
    }


def carry(qs: tuple[int, ...], k: int) -> int:
    return sum(3 ** (k - i - 1) * 2**q for i, q in enumerate(qs))


def ladder_stability(max_k: int, rungs: int) -> dict[str, object]:
    rows = []
    expected_first7 = None
    for k in range(3, max_k + 1):
        a = k + 5
        base = 3**k
        above = sorted(
            (carry(qs, k) - base, qs)
            for qs in itertools.combinations(range(a), k)
            if carry(qs, k) > base
        )[:rungs]
        # Normalize by 2^(K-3); keep exact numerator/denominator.
        scale = 2 ** (k - 3)
        normalized = [(gap, scale, qs) for gap, qs in above]
        first7 = [gap // scale if gap % scale == 0 else [gap, scale] for gap, _, _ in normalized[:7]]
        if expected_first7 is None:
            expected_first7 = first7
        assert first7 == expected_first7
        rows.append({"K": k, "A": a, "first_offsets": above, "first7_normalized": first7})
    return {"stable_first7_normalized": expected_first7, "rows": rows}


def scan_cell(k: int, a: int, max_x: int) -> dict[str, object]:
    signed_delta = 2**a - 3**k
    n = abs(signed_delta)
    t = 3**k / n
    natural_limit = 2 ** (math.ceil(math.log2(max(2.0, t))) + 1)
    # The twin control scans a fixed 8-bit range so every known rotation
    # quotient is visible; forward cells scan the natural two-octave band.
    limit = min(max_x, 256 if signed_delta < 0 else natural_limit)
    rows = []
    hist: collections.Counter[int] = collections.Counter()
    hits = []
    for x in range(1, limit + 1):
        row = decode(x * n, k, a)
        hist[row["matched"]] += 1
        if row["hit"]:
            hits.append({"x": x, "positions": row["positions"]})
        rows.append((row["matched"], x, row["reason"], row["positions"][:12]))
    rows.sort(reverse=True)
    return {
        "cell": {"K": k, "A": a, "signed_delta": signed_delta},
        "T_approx": t,
        "x_limit": limit,
        "hits": hits,
        "failure_depth_histogram": dict(sorted(hist.items())),
        "deepest": [
            {"matched": matched, "x": x, "reason": reason, "position_prefix": prefix}
            for matched, x, reason, prefix in rows[:12]
        ],
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-K-ladder", required=True, type=int)
    parser.add_argument("--ladder-rungs", required=True, type=int)
    parser.add_argument("--max-x", required=True, type=int)
    args = parser.parse_args()
    assert 8 <= args.max_K_ladder <= 24
    assert 7 <= args.ladder_rungs <= 20
    assert 256 <= args.max_x <= 4096
    output = {
        "ladder_stability": ladder_stability(args.max_K_ladder, args.ladder_rungs),
        "phase_decoder_scans": [
            scan_cell(k, a, args.max_x)
            for k, a in [(5, 8), (41, 65), (306, 485), (7, 11)]
        ],
    }
    print(json.dumps(output, indent=2))
    twin = output["phase_decoder_scans"][-1]
    assert {h["x"] for h in twin["hits"]} == {17, 25, 34, 37, 41, 55, 61, 68, 82, 91, 136}
    print("PROBE_OK")


if __name__ == "__main__":
    main()
