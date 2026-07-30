#!/usr/bin/env python3
"""Bounded scan for exact minima of the 20.2 census outer surrogate.

For each odd C < CMAX, compute its orbit word once through NMAX and test
ACCEPT(C;N,V,F) at every requested N using both source semantics.  If an
accepted C is found, the reported minimum is exact because every smaller odd C
was scanned.  If none is found, the output says only min >= CMAX.
"""

from __future__ import annotations

import argparse
import json
from multiprocessing import Pool
from pathlib import Path

from census_source import runs_of, test_A, test_B


def orbit_word_numerators(c: int, length: int) -> tuple[list[int], list[int]]:
    word: list[int] = []
    x = c
    numerator = 1
    nums = [1]
    for k in range(length):
        bit = x & 1
        word.append(bit)
        x = (3 * x + 1) // 2 if bit else x // 2
        if bit:
            numerator = 3 * numerator + (1 << k)
        nums.append(numerator)
    return word, nums


def scan_chunk(args):
    lo, hi, levels, values, f = args
    nmax = max(levels)
    best = {v: {n: None for n in levels} for v in values}
    for c in range(lo, hi, 2):
        word, nums = orbit_word_numerators(c, nmax)
        for n in levels:
            anchors, trunc = runs_of(word[:n], n)
            if not anchors and trunc is None:
                continue
            for v in values:
                if best[v][n] is not None:
                    continue
                last = max(k for k in range(n + 1) if nums[k] <= (v << k))
                if last > f:
                    continue
                a = test_A(anchors, trunc, last, v, f, n)
                b = test_B(anchors, trunc, last, v, f, n)
                if a != b:
                    raise RuntimeError(f"A/B mismatch at C={c},N={n},V={v}")
                if a:
                    best[v][n] = c
    return best


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--cmax", type=int, required=True)
    parser.add_argument("--N", type=int, nargs="+", required=True)
    parser.add_argument("--V", type=int, nargs="+", required=True)
    parser.add_argument("--F", type=int, required=True)
    parser.add_argument("--procs", type=int, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    if args.cmax <= 1 or args.cmax & 1:
        raise SystemExit("--cmax must be an even integer > 1")
    if any(n < 2 for n in args.N):
        raise SystemExit("all N must be >= 2")

    chunks_count = max(args.procs * 8, 1)
    step = max(2, ((args.cmax // chunks_count) + 1) & ~1)
    chunks = []
    lo = 1
    while lo < args.cmax:
        hi = min(args.cmax, lo + step)
        chunks.append((lo, hi, args.N, args.V, args.F))
        lo = hi

    best = {v: {n: None for n in args.N} for v in args.V}
    with Pool(args.procs) as pool:
        for partial in pool.imap_unordered(scan_chunk, chunks):
            for v in args.V:
                for n in args.N:
                    candidate = partial[v][n]
                    if candidate is not None and (
                        best[v][n] is None or candidate < best[v][n]
                    ):
                        best[v][n] = candidate

    rows = []
    for v in args.V:
        for n in args.N:
            minimum = best[v][n]
            rows.append(
                {
                    "N": n,
                    "V": v,
                    "F": args.F,
                    "scan_odd_C_below": args.cmax,
                    "min": minimum,
                    "exact": minimum is not None,
                    "lower_bound_if_none": None if minimum is not None else args.cmax,
                }
            )
    result = {"rows": rows}
    args.output.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    print(json.dumps(result, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
