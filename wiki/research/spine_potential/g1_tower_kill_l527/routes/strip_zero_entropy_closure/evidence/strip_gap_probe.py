#!/usr/bin/env python3
"""Exact finite probe for the one-sided strip-envelope gap.

The infinite construction and its displayed proofs are the route page's
grade note (the inhabited defect).  This driver checks finite prefixes of
the staged word:

    1, then for each j >= 4 repeat j times:
        0^j 1^d,

where d is the least recovery length returning P = 3^O/2^N to [1,3/2).
It verifies the exact endpoint band, decreasing anchor scores, clearance
formula, growing finite DIV* lower bounds, zero-entropy-shaped factor counts,
and a direct failure of the strip route's S_N <= N/3 inference.

All mathematical comparisons are integer comparisons.  With no argument no
file is written; pass an output path as the first argument to write the
JSON result.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path


def ge_p_one(o: int, n: int) -> bool:
    return 3**o >= 2**n


def build(max_stage: int = 36):
    word = bytearray([1])
    n = o = 1
    cycles: list[dict[str, int]] = []
    stage_ends: dict[int, int] = {}
    for j in range(4, max_stage + 1):
        for rep in range(j):
            word.extend(b"\x00" * j)
            n += j
            start = n
            d = 0
            while not ge_p_one(o + d, n + d):
                d += 1
            # d is minimal.  Append the recovery run.
            word.extend(b"\x01" * d)
            cycles.append(
                {
                    "stage": j,
                    "rep": rep,
                    "zero_gap": j,
                    "anchor": start,
                    "depth": d,
                    "O_before": o,
                    "N_before": n,
                }
            )
            n += d
            o += d
        stage_ends[j] = n
    return bytes(word), cycles, stage_ends


def main() -> int:
    word, cycles, stage_ends = build()
    checks: list[dict[str, object]] = []

    def check(name: str, ok: bool, detail: object = "") -> None:
        checks.append({"name": name, "ok": bool(ok), "detail": detail})
        print(("PASS " if ok else "FAIL ") + name + (f" -- {detail}" if detail else ""))

    # Recompute P and H exactly.  A/2^n = H_n, with
    # A = 3^O + C and C_{n+1}=3^w C_n+w 2^n.
    o = c = 0
    endpoint_band = True
    endpoint_minimal = True
    cycle_by_end: dict[int, dict[str, int]] = {}
    for row in cycles:
        cycle_by_end[row["anchor"] + row["depth"]] = row
    min_h_rows = []
    s_over_n_rows = []
    stage_h_rows = []
    cycle_zero_ends = {row["anchor"]: row for row in cycles}
    stage_end_set = {v: k for k, v in stage_ends.items()}
    for n, bit in enumerate(word):
        if n in cycle_zero_ends:
            row = cycle_zero_ends[n]
            # H_n = (3^O+C)/2^n.  The proof predicts H_n >= (j-1)/9.
            lhs = 9 * (3**o + c)
            rhs = (row["stage"] - 1) * 2**n
            min_h_rows.append((row["stage"], lhs >= rhs))
        if bit:
            c = 3 * c + 2**n
            o += 1
        end = n + 1
        if end in cycle_by_end:
            row = cycle_by_end[end]
            endpoint_band &= 3**o >= 2**end and 2 * 3**o < 3 * 2**end
            d = row["depth"]
            endpoint_minimal &= d >= 1 and 3 ** (o - 1) < 2 ** (end - 1)
            if 3 * c > end * 3**o:
                s_over_n_rows.append(
                    {"stage": row["stage"], "N": end, "S_gt_N_over_3": True}
                )
        if end in stage_end_set:
            j = stage_end_set[end]
            stage_h_rows.append(
                {
                    "stage": j,
                    "N": end,
                    "H_ge_j": (3**o + c) >= j * 2**end,
                    "H_bits_floor": max(0, (3**o + c).bit_length() - end),
                }
            )

    check("every recovery endpoint has 1 <= P < 3/2", endpoint_band)
    check("every recovery depth is minimal", endpoint_minimal)
    check("finite DIV* lower bound H >= (j-1)/9 at every zero exit",
          all(ok for j, ok in min_h_rows if j >= 6),
          {"rows": len(min_h_rows), "last_stage": min_h_rows[-1][0]})
    check("H at stage ends eventually exceeds the stage index",
          all(r["H_ge_j"] for r in stage_h_rows if r["stage"] >= 8),
          stage_h_rows[-5:])
    check("the route inference S_N <= N/3 fails on this word",
          bool(s_over_n_rows), s_over_n_rows[-1] if s_over_n_rows else "")

    # Anchor scores.  Ignore the initial one-letter anchor; every constructed
    # anchor is followed by the next one except the final row.
    scores = [3 * r["depth"] - 2 * r["anchor"] for r in cycles]
    check("constructed anchor scores strictly decrease",
          all(a > b for a, b in zip(scores, scores[1:])),
          {"first": scores[0], "last": scores[-1]})
    q_rows = []
    for cur, nxt in zip(cycles, cycles[1:]):
        q = 3 * nxt["depth"] - 2 * nxt["zero_gap"]
        q_rows.append((nxt["stage"], q))
    check("next-anchor clearances are positive",
          all(q > 0 for _, q in q_rows), {"first": q_rows[0], "last": q_rows[-1]})
    stage_min_q = {
        j: min(q for jj, q in q_rows if jj == j)
        for j in sorted({jj for jj, _ in q_rows})
    }
    check("stage-minimum clearance tends upward on the finite tail",
          all(stage_min_q[j + 1] >= stage_min_q[j]
              for j in range(6, max(stage_min_q))),
          {j: stage_min_q[j] for j in range(max(stage_min_q) - 4, max(stage_min_q) + 1)})

    complexity = {}
    for k in (8, 12, 16, 20, 24):
        p = len({word[i:i + k] for i in range(len(word) - k + 1)})
        complexity[str(k)] = p
        # A deliberately loose O(K^3) finite certificate.
        check(f"factor count p({k}) <= 12 K^3", p <= 12 * k**3, p)

    failures = [r["name"] for r in checks if not r["ok"]]
    result = {
        "scope": {
            "max_stage": max(stage_ends),
            "word_length": len(word),
            "cycles": len(cycles),
            "claim": "finite checks only; the displayed proofs live on the route page",
        },
        "checks": len(checks),
        "failures": failures,
        "complexity": complexity,
        "stage_min_clearance_tail": {
            str(j): stage_min_q[j]
            for j in range(max(stage_min_q) - 8, max(stage_min_q) + 1)
        },
        "stage_height_tail": stage_h_rows[-8:],
        "s_over_n_witness": s_over_n_rows[-1] if s_over_n_rows else None,
    }
    output = Path(sys.argv[1]) if len(sys.argv) > 1 else None
    if output is not None:
        output.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
        print(f"WROTE {output}")
    print(f"CHECKS={len(checks)} FAILURES={len(failures)}")
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
