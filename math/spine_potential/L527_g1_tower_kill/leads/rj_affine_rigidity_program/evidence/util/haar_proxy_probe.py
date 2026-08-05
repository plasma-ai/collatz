#!/usr/bin/env python3
"""Exact Haar-frequency probe for the finite-horizon shallow-record event.

Usage: python3 haar_proxy_probe.py [OUTPUT_DIR] [--drift 2]
The output destination defaults beside this driver.  All predicates use integers.
Decimals are report strings only.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
from collections import defaultdict
from decimal import Decimal, getcontext
from fractions import Fraction
from pathlib import Path


def horizon(V: int, W: int, drift: int) -> int:
    # More than enough bits to decide every run beginning at j <= W.
    return W + V + (drift * W) // 3 + 3


def count_conditioned(V: int, W: int, d: int, drift: int = 2) -> tuple[int, int]:
    """Count N-bit words in E(V,W), conditioned on depth(0)=d.

    Event: 0 <= d <= V and 3*a_j - drift*j <= 3*d for 1 <= j <= W,
    where a_j is the 1-run length beginning at j.  The prefix is 1^d 0.
    Returns (valid_count, N).
    """
    assert 0 <= d <= V and V >= 0 and W >= 1 and drift >= 0
    N = horizon(V, W, drift)
    prefix_len = d + 1
    assert prefix_len <= N
    # State None means current bit is 0; integer s means an active 1-run
    # started at s.  Counts are counts of prefixes, never probabilities.
    states: dict[int | None, int] = {None: 1}
    for pos in range(prefix_len, N):
        nxt: dict[int | None, int] = defaultdict(int)
        for start, count in states.items():
            # Append 0: every active run ends.
            nxt[None] += count
            # Append 1: continue or start a run.
            s = pos if start is None else start
            run_len = pos - s + 1
            if s <= W:
                max_len = (3 * d + drift * s) // 3
                if run_len > max_len:
                    continue
            nxt[s] += count
        states = dict(nxt)
    # The horizon guarantees that no undecided constrained run survives.
    for start in states:
        if start is not None and start <= W:
            max_len = (3 * d + drift * start) // 3
            assert N - start <= max_len, (V, W, d, start, N, max_len)
    return sum(states.values()), N


def frequency(V: int, W: int, drift: int = 2) -> Fraction:
    N = horizon(V, W, drift)
    total = 0
    for d in range(V + 1):
        count, Nd = count_conditioned(V, W, d, drift)
        assert Nd == N
        # count_conditioned fixes d+1 prefix bits and counts the rest.
        total += count
    return Fraction(total, 1 << N)


def depth(bits: tuple[int, ...], j: int) -> int:
    k = j
    while k < len(bits) and bits[k] == 1:
        k += 1
    if k == len(bits):
        # This is a lower bound on the infinite run length.  The chosen
        # horizon makes it already larger than every permitted length for a
        # constrained start, so it is sufficient to reject the word.
        return len(bits) - j
    return k - j


def brute_frequency(V: int, W: int, drift: int = 2) -> Fraction:
    N = horizon(V, W, drift)
    good = 0
    for mask in range(1 << N):
        bits = tuple((mask >> j) & 1 for j in range(N))
        d = depth(bits, 0)
        if d > V:
            continue
        if all(3 * depth(bits, j) - drift * j <= 3 * d for j in range(1, W + 1)):
            good += 1
    return Fraction(good, 1 << N)


def dec(q: Fraction, digits: int = 16) -> str:
    getcontext().prec = digits + 10
    return format(Decimal(q.numerator) / Decimal(q.denominator), f".{digits}f")


def build_table(drift: int) -> list[dict[str, object]]:
    rows: list[dict[str, object]] = []
    for V in range(1, 9):
        prev: Fraction | None = None
        for W in range(10, 61):
            q = frequency(V, W, drift)
            assert q > 0
            if prev is not None:
                assert q <= prev  # E(V,W+1) is nested in E(V,W).
            prev = q
            rows.append({
                "V": V,
                "W": W,
                "numerator": q.numerator,
                "denominator": q.denominator,
                "decimal_report_only": dec(q),
            })
    return rows


def digest_rows(rows: list[dict[str, object]]) -> str:
    core = "\n".join(
        f"{r['V']},{r['W']},{r['numerator']}/{r['denominator']}" for r in rows
    ).encode()
    return hashlib.sha256(core).hexdigest()


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("output_dir", nargs="?", type=Path,
                    default=Path(__file__).resolve().parent.parent / "output" / "haar_proxy_probe")
    ap.add_argument("--drift", type=int, default=2)
    args = ap.parse_args()
    assert args.drift in (1, 2)
    out = args.output_dir
    out.mkdir(parents=True, exist_ok=True)

    # Independent exhaustive checks on tractable cells.
    brute_cells = [(1, 1), (1, 2), (2, 2), (2, 3)]
    for V, W in brute_cells:
        a = frequency(V, W, args.drift)
        b = brute_frequency(V, W, args.drift)
        assert a == b, (V, W, a, b)

    rows = build_table(args.drift)
    with (out / "frequencies.csv").open("w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)

    selected = [r for r in rows if int(r["W"]) % 10 == 0]
    canonical = build_table(2)
    mutant = build_table(1)
    changed = sum(
        (a["numerator"], a["denominator"]) != (b["numerator"], b["denominator"])
        for a, b in zip(canonical, mutant)
    )
    assert changed > 0
    assert changed == len(canonical), changed

    payload = {
        "definition": "E_loc(V,W): a_0<=V and 3*a_j-drift*j<=3*a_0 for 1<=j<=W",
        "drift": args.drift,
        "arithmetic": "exact integers/Fraction; decimals report-only",
        "cells": len(rows),
        "bruteforce_cells": brute_cells,
        "table_sha256": digest_rows(rows),
        "canonical_vs_drift1_changed_cells": changed,
        "selected_rows": selected,
    }
    (out / "results.json").write_text(json.dumps(payload, indent=2) + "\n")

    # Stability report: exact endpoint losses over W=50..60, plus strings.
    lines = [
        "EXACT HAAR PROXY PROBE PASS",
        f"drift={args.drift} cells={len(rows)} table_sha256={digest_rows(rows)}",
        f"bruteforce_cross_checks={len(brute_cells)}",
        f"mutation_control_changed={changed}/{len(canonical)}",
        "endpoint rows (fractions exact; decimals report-only):",
    ]
    lookup = {(int(r['V']), int(r['W'])): r for r in rows}
    for V in range(1, 9):
        a = Fraction(int(lookup[(V, 50)]["numerator"]), int(lookup[(V, 50)]["denominator"]))
        b = Fraction(int(lookup[(V, 60)]["numerator"]), int(lookup[(V, 60)]["denominator"]))
        loss = a - b
        assert loss >= 0 and b > 0
        lines.append(
            f"V={V}: f50={a} f60={b} loss={loss} "
            f"f60_decimal={dec(b)} loss_decimal={dec(loss)}"
        )
    lines.append("CHECKS=positivity,nesting,bruteforce,mutation; FAILURES=0")
    (out / "summary.txt").write_text("\n".join(lines) + "\n")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
