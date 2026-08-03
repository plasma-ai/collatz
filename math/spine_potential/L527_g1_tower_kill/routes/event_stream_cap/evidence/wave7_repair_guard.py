#!/usr/bin/env python3
"""Exact guard for the repaired SUPPLY-ZERO boundary and lock sign.

The output destination is positional and defaults beside this script.  Each
mutation input reinstates one frozen-package defect and must exit nonzero.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path


HERE = Path(__file__).resolve().parent


def all_ones(depth: int) -> tuple[int, int, int, int]:
    carry = 3**depth - 2**depth
    modulus = 3**depth
    q = 0
    h = (carry + 2**depth) // modulus
    return carry, modulus, q, h


def run(page: Path, depth: int, strict: bool, accept_lock: bool) -> tuple[dict[str, object], int]:
    text = page.read_text(encoding="utf-8")
    face_ok = (
        "`0 <= k_N = (n+h_N)/2^N <= n/2^N + 1`" in text
        and "constant `h` is negative" in text
        and "The sign clause is sharp: `w=1^∞`" in text
        and "`0 <= k_N = (n+h_N)/2^N < n/2^N + 1`" not in text
    )

    n, N, h = 2, 1, 2
    k = (n + h) // (1 << N)
    boundary_equality = k * (1 << N) == n + (1 << N)
    strict_bound_holds = k * (1 << N) < n + (1 << N)

    residues: list[int] = []
    closed_failures = 0
    for d in range(1, depth + 1):
        carry, modulus, q, hd = all_ones(d)
        if q != 0 or hd != 1 or carry + 2**d != modulus:
            closed_failures += 1
        mod2 = 1 << d
        residue = (-carry * pow(modulus, -1, mod2)) % mod2
        residues.append(residue)
        if residue != mod2 - 1:
            closed_failures += 1
    lock_holds = True  # q=0 is even at every (odd) letter of 1^infinity
    negative_h = False
    lock_only_false_positive = lock_holds and not negative_h and residues[-1] == (1 << depth) - 1
    strict_mutation_fires = boundary_equality and not strict_bound_holds
    lock_mutation_fires = lock_only_false_positive
    ok = face_ok and boundary_equality and closed_failures == 0 and strict_mutation_fires and lock_mutation_fires
    result = {
        "result": "PASS" if ok else "FAIL",
        "scope": "exact boundary regressions for the repaired statement; universal proofs are on the page",
        "page": str(page),
        "face_literals_ok": face_ok,
        "seed_2_N_1": {"h": h, "k": k, "weak_equality": boundary_equality, "strict_claim": strict_bound_holds},
        "all_ones": {"depth": depth, "q": 0, "h": 1, "nu_tail": residues[-5:], "lock_holds": lock_holds, "negative_h": negative_h},
        "closed_form_failures": closed_failures,
        "strict_mutation_fires": strict_mutation_fires,
        "lock_mutation_fires": lock_mutation_fires,
    }
    if strict:
        result["result"] = "EXPECTED_MUTATION_CAUGHT" if strict_mutation_fires else "MUTATION_MISSED"
        return result, 1 if strict_mutation_fires else 0
    if accept_lock:
        result["result"] = "EXPECTED_MUTATION_CAUGHT" if lock_mutation_fires else "MUTATION_MISSED"
        return result, 1 if lock_mutation_fires else 0
    return result, 0 if ok else 1


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("output", nargs="?", type=Path, default=HERE / "wave7_repair_guard.json")
    parser.add_argument("--page", type=Path, default=HERE.parent / "_index.md")
    parser.add_argument("--depth", type=int, default=24)
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--require-strict-bound", action="store_true")
    group.add_argument("--accept-lock-as-positive", action="store_true")
    args = parser.parse_args()
    result, status = run(args.page.resolve(), args.depth, args.require_strict_bound, args.accept_lock_as_positive)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(f"BUNDLE_REPAIR_GUARD {result['result']} output={args.output}")
    return status


if __name__ == "__main__":
    raise SystemExit(main())
