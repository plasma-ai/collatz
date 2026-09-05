#!/usr/bin/env python3
"""Exact toy probe of survey lead [06-B].

Two checks:
1. For v_i = 3^(k-i)4^(i-1) mod L (the initial unit is immaterial as j
   ranges), exhaust the orbit r_{i+1}=(4/3)r_i mod L.  Search for a
   counterexample to the sketch's literal boundary-free estimate

       sum_{i<s} ||j v_i/L||^2 >= s/(154 log_2 L).

   A counterexample is certified without logarithms by the stronger test
       sum < s/(154 bit_length(L)).
   Also verify the corrected block estimate obtained by the escape proof.
2. Exhaust true fixed-weight carry fibers on selected balanced cells.  This
   does not fill the k-section gap; it records its finite shadow exactly.

All decisions use integers only.
"""

from __future__ import annotations

import argparse
import itertools
import json
from math import comb, gcd
from pathlib import Path


def signed_residue(n: int, modulus: int) -> int:
    r = n % modulus
    return r - modulus if 2 * r > modulus else r


def block_length(modulus: int) -> int:
    """1 + least t with (4/3)^t >= L/8, by exact integers."""
    t, p4, p3 = 0, 1, 1
    while 8 * p4 < modulus * p3:
        t += 1
        p4 *= 4
        p3 *= 3
    return t + 1


def S_of_positions(qs: tuple[int, ...]) -> int:
    k = len(qs)
    return sum(pow(3, k - i - 1) * (1 << q) for i, q in enumerate(qs))


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--max-modulus", type=int, required=True)
    ap.add_argument("--max-s", type=int, required=True)
    ap.add_argument("--fiber-max-modulus", type=int, required=True)
    ap.add_argument("--json-out", type=Path, required=True)
    args = ap.parse_args()
    assert 5 <= args.max_modulus <= 10000
    assert 1 <= args.max_s <= 256
    assert 5 <= args.fiber_max_modulus <= args.max_modulus

    first_counterexample = None
    worst_counterexample = None
    corrected_failures = []
    orbit_rows = 0
    for L in range(5, args.max_modulus + 1, 2):
        if L % 3 == 0:
            continue
        inv3 = pow(3, -1, L)
        B = block_length(L)
        for j in range(1, L):
            if gcd(j, L) != 1:
                # The argument only needs nonzero j, and v_i is a unit; this
                # branch is still nonzero but may live modulo L/gcd(j,L).
                # Keeping it makes the check stronger.
                pass
            r = signed_residue(j, L)
            sumsq = 0
            for s in range(1, args.max_s + 1):
                sumsq += r * r
                orbit_rows += 1
                # Sufficient exact certificate of failure of the literal
                # 1/(154 log_2 L) inequality.
                if sumsq * 154 * L.bit_length() < s * L * L:
                    rec = {"L": L, "j": j, "s": s, "sumsq_num": sumsq,
                           "sumsq_den": L * L, "log_free_rhs_den": 154 * L.bit_length()}
                    if first_counterexample is None:
                        first_counterexample = rec
                    # Compare severity by (rhs_lower / lhs), all positive.
                    if (worst_counterexample is None or
                            s * L * L * worst_counterexample["sumsq_num"] *
                            worst_counterexample["log_free_rhs_den"] >
                            worst_counterexample["s"] * worst_counterexample["sumsq_den"] *
                            sumsq * 154 * L.bit_length()):
                        worst_counterexample = rec
                # Correct block consequence: at least one norm >=1/8 per
                # disjoint block of length B.
                if sumsq * 64 < (s // B) * L * L:
                    corrected_failures.append({"L": L, "j": j, "s": s,
                                               "B": B, "sumsq": sumsq})
                    break
                r = signed_residue(4 * r * inv3, L)

    cells = [(8, 4), (12, 6), (16, 8), (18, 9)]
    fiber_rows = []
    worst_fiber = None
    for a, k in cells:
        vals = [S_of_positions(qs) for qs in itertools.combinations(range(a), k)]
        assert len(vals) == comb(a, k)
        cell_worst = None
        for L in range(5, args.fiber_max_modulus + 1, 2):
            if L % 3 == 0 or L > len(vals):
                continue
            counts = [0] * L
            for value in vals:
                counts[value % L] += 1
            mx, mn, hit = max(counts), min(counts), sum(c != 0 for c in counts)
            # C=max/(N/L)=max*L/N, exact.
            rec = {"a": a, "k": k, "L": L, "words": len(vals), "hit": hit,
                   "min": mn, "max": mx, "C_num": mx * L, "C_den": len(vals)}
            if cell_worst is None or rec["C_num"] * cell_worst["C_den"] > cell_worst["C_num"] * rec["C_den"]:
                cell_worst = rec
            if worst_fiber is None or rec["C_num"] * worst_fiber["C_den"] > worst_fiber["C_num"] * rec["C_den"]:
                worst_fiber = rec
        fiber_rows.append(cell_worst)

    result = {
        "parameters": {k: str(v) if isinstance(v, Path) else v for k, v in vars(args).items()},
        "arithmetic": "integer only",
        "orbit_prefix_rows": orbit_rows,
        "literal_bound_first_counterexample": first_counterexample,
        "literal_bound_worst_counterexample": worst_counterexample,
        "corrected_block_bound_failures": corrected_failures,
        "fiber_cell_worst": fiber_rows,
        "fiber_global_worst": worst_fiber,
    }
    args.json_out.write_text(json.dumps(result, indent=2) + "\n")

    print("[06-B] escape sequence and fixed-k fiber probe")
    print(f"bounds: odd L <= {args.max_modulus}, all 1<=j<L, all 1<=s<={args.max_s}")
    print(f"orbit prefix rows: {orbit_rows}")
    print("literal boundary-free bound first counterexample:", first_counterexample)
    print("literal boundary-free bound worst recorded counterexample:", worst_counterexample)
    print("corrected block-bound failures:", len(corrected_failures))
    print(f"fixed-k fiber bounds: odd 3-free L <= {args.fiber_max_modulus}, L<=word count")
    for row in fiber_rows:
        print("  cell worst:", row)
    print("global fiber worst:", worst_fiber)

    assert first_counterexample is not None
    assert not corrected_failures
    assert all(r is not None for r in fiber_rows)
    print("RESULT: PASS (literal estimate refuted; corrected escape block verified on bounded range)")


if __name__ == "__main__":
    main()
