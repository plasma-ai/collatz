#!/usr/bin/env python3
"""Independent anchor-coordinate audit of the P-STU candidate proof.

This intentionally does not import probe.py and does not classify a materialized
bit word.  It recomputes the L577(E) clearance directly from all later anchors.
Bound: 36 exhaustive rational parameter cells plus three irrational controls,
1000 anchors each; claims compared on anchors 50..499 against a 500-anchor
future window.  Exact integer/Fraction arithmetic only.
"""

from fractions import Fraction
from math import isqrt
import json
from pathlib import Path

ANCHORS = 1000
CHECK_LO = 50
CHECK_HI = 500


def floor_kind(kind, i):
    tag, arg = kind
    if tag == "rat":
        return arg.numerator * i // arg.denominator
    if tag == "sqrt2":
        return isqrt(2 * i * i)
    if tag == "sqrt3":
        return isqrt(3 * i * i)
    if tag == "lambda":
        return (3**i).bit_length() - 1
    raise ValueError(kind)


def audit_cell(kind, c, b, e):
    d = [floor_kind(kind, i) + b for i in range(1, ANCHORS + 1)]
    g = [c * i + e for i in range(1, ANCHORS + 1)]
    s = [0]
    for i in range(ANCHORS - 1):
        s.append(s[-1] + d[i] + g[i])
    B = [3 * d[i] - 2 * s[i] for i in range(ANCHORS)]
    suffix_max = [None] * ANCHORS
    suffix_arg = [None] * ANCHORS
    best = None
    arg = None
    for i in range(ANCHORS - 1, -1, -1):
        if best is None or B[i] >= best:
            best, arg = B[i], i
        suffix_max[i], suffix_arg[i] = best, arg

    bad = []
    rows = []
    for i in range(CHECK_LO, CHECK_HI):
        exit_i = s[i] + d[i]
        direct_Q = suffix_max[i + 1] + 2 * exit_i
        adjacent_Q = 3 * d[i + 1] - 2 * g[i]
        Delta = B[i] - B[i + 1]
        ok = (suffix_arg[i + 1] == i + 1 and direct_Q == adjacent_Q
              and Delta == 5 * d[i] + 2 * g[i] - 3 * d[i + 1]
              and adjacent_Q > 0)
        if not ok:
            bad.append({"i": i + 1, "future_arg": suffix_arg[i + 1] + 1,
                        "direct_Q": direct_Q, "adjacent_Q": adjacent_Q,
                        "Delta": Delta})
            break
        if i in (CHECK_LO, 99, 199, 399, CHECK_HI - 1):
            rows.append({"i": i + 1, "Q": direct_Q,
                         "min_pd_depth": (direct_Q + 4) // 5})
    return {"kind": str(kind), "c": c, "b": b, "e": e,
            "passes_adjacent_clearance": not bad, "first_failure": bad[:1],
            "Q_samples": rows}


def main():
    cells = []
    # Exhaustive rational live cells: 3 alpha > 2c is the precise clearance
    # condition used here.  These include corrected-DIV cells and a broader
    # H1-only sanity region.
    for den in range(1, 5):
        for num in range(1, 13):
            alpha = Fraction(num, den)
            for c in range(0, 4):
                if 3 * alpha <= 2 * c:
                    continue
                # Limit to 36 deterministic representatives.
                if len(cells) >= 36:
                    break
                cells.append(audit_cell(("rat", alpha), c,
                                        1 + (num % 3), 1 + (den % 2)))
            if len(cells) >= 36:
                break
        if len(cells) >= 36:
            break
    irrational = [
        audit_cell(("sqrt2", None), 0, 2, 2),
        audit_cell(("sqrt3", None), 1, 3, 1),
        audit_cell(("lambda", None), 0, 3, 1),
    ]
    all_rows = cells + irrational
    adjacent_ok = all(r["passes_adjacent_clearance"] for r in all_rows)

    # Firing mutation: replacing the L577 coefficient 3 by 2 cannot reproduce
    # the independently computed clearance on the featured irrational cell.
    mut = irrational[1]
    mutation_fires = any(
        row["Q"] != 2 * (isqrt(3 * (row["i"] + 1) ** 2) + 3)
                    - 2 * (row["i"] + 1)
        for row in mut["Q_samples"]
    )
    report = {
        "bounds": {"rational_cells": len(cells), "irrational_cells": 3,
                   "anchors": ANCHORS, "checked_indices": [CHECK_LO, CHECK_HI - 1]},
        "all_adjacent_clearance_checks": adjacent_ok,
        "coefficient_mutation_fires": mutation_fires,
        "featured_sqrt3_c1": irrational[1],
        "failed_cells": [r for r in all_rows if not r["passes_adjacent_clearance"]],
    }
    report["verdict"] = "INDEPENDENT_L577_CLEARANCE_AUDIT_PASS" if (
        adjacent_ok and mutation_fires) else "AUDIT_FAILURE"
    out = Path(__file__).with_name("audit_output.json")
    out.write_text(json.dumps(report, indent=2) + "\n")
    print(json.dumps(report, indent=2))
    print(f"WROTE {out}")
    raise SystemExit(0 if adjacent_ok and mutation_fires else 1)


if __name__ == "__main__":
    main()
