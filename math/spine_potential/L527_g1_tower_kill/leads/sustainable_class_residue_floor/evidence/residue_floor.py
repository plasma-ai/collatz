#!/usr/bin/env python3
"""Exact enumeration of min I_0(j,j-t) for bounded j and t.

The t zero positions parametrize the parity words.  The cylinder residue is
computed modulo 2^j from

  R = -sum_{i:w_i=1} 2^i 3^{-O_{i+1}} (mod 2^j).

A segment-prefix formula evaluates each t-tuple in O(t), rather than walking
all j letters.  Representative 0 is read as 2^j, matching I_0 in [1,2^j].
"""

from __future__ import annotations

import argparse
import itertools
import json
import math
import time


def direct_residue(j: int, zeros: tuple[int, ...]) -> int:
    modulus = 1 << j
    z = set(zeros)
    c = 0
    q = 0
    for i in range(j):
        if i not in z:
            c = (3 * c + (1 << i)) % modulus
            q += 1
    r = (-c * pow(pow(3, q, modulus), -1, modulus)) % modulus
    return modulus if r == 0 else r


def prefix_data(j: int) -> tuple[int, list[int]]:
    modulus = 1 << j
    inv3 = pow(3, -1, modulus)
    pref = [0]
    p3 = inv3
    p2 = 1
    for _ in range(j):
        pref.append((pref[-1] + p2 * p3) % modulus)
        p2 = (2 * p2) % modulus
        p3 = (p3 * inv3) % modulus
    return modulus, pref


def fast_residue(
    j: int, zeros: tuple[int, ...], modulus: int, pref: list[int]
) -> int:
    total = 0
    left = 0
    p3 = 1
    for z in zeros:
        total = (total + p3 * (pref[z] - pref[left])) % modulus
        p3 = (3 * p3) % modulus
        left = z + 1
    total = (total + p3 * (pref[j] - pref[left])) % modulus
    r = (-total) % modulus
    return modulus if r == 0 else r


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--max-j", type=int, required=True)
    ap.add_argument("--t-min", type=int, default=2)
    ap.add_argument("--t-max", type=int, default=6)
    ap.add_argument("--time-cap", type=float, required=True)
    ap.add_argument("--validate-through-j", type=int, default=12)
    args = ap.parse_args()

    started = time.monotonic()
    rows = []
    checked = 0
    completed_through = {}
    timed_out = False
    for t in range(args.t_min, args.t_max + 1):
        completed_through[str(t)] = t - 1
        for j in range(max(t + 1, 2), args.max_j + 1):
            modulus, pref = prefix_data(j)
            best = modulus
            witness: tuple[int, ...] | None = None
            count = 0
            for zeros in itertools.combinations(range(j), t):
                r = fast_residue(j, zeros, modulus, pref)
                if j <= args.validate_through_j:
                    assert r == direct_residue(j, zeros)
                if r < best:
                    best, witness = r, zeros
                count += 1
                checked += 1
                if (count & 0x3FFFF) == 0 and time.monotonic() - started > args.time_cap:
                    timed_out = True
                    break
            if timed_out:
                break
            rows.append(
                {
                    "j": j,
                    "t": t,
                    "q": j - t,
                    "patterns": count,
                    "minimum": best,
                    "minimum_bits": best.bit_length(),
                    "log2_min_over_j": math.log2(best) / j,
                    "zero_positions": list(witness or ()),
                }
            )
            completed_through[str(t)] = j
        if timed_out:
            break

    out = {
        "arithmetic": "exact integer residues; floating log is display only",
        "max_j_requested": args.max_j,
        "t_range": [args.t_min, args.t_max],
        "time_cap_seconds": args.time_cap,
        "timed_out": timed_out,
        "completed_through_j_by_t": completed_through,
        "patterns_checked": checked,
        "elapsed_seconds": time.monotonic() - started,
        "rows": rows,
    }
    print(json.dumps(out, indent=2, sort_keys=True))
    return 2 if timed_out else 0


if __name__ == "__main__":
    raise SystemExit(main())
