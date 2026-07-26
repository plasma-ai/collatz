#!/usr/bin/env python3
"""Entry point for the second-route check: re-verifies the two
pinned j%16 Farkas duals (D_jm16.json, Dp_jm16.json) obtained by
the fresh-context verifier's own engine. For each system the
frozen encoder (msaff.py) regenerates the MS-Aff(1, 16) cone
system deterministically from its own row tables, the pinned
dual's row labels are diffed against the regenerated labels, and
the dual is checked exactly (y >= 0, yT A <= 0, yT b > 0, Fraction
arithmetic) by the frozen standalone checker (simplex.py). A
corrupted-dual negative control on each system confirms the
checker can reject. Exit 0 = green."""

import json
import os
import sys
from fractions import Fraction

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import msaff  # noqa: E402
from simplex import check_farkas  # noqa: E402

CELLS = [
    ("D", "D_jm16.json", msaff.ROWS_D),
    ("Dprime", "Dp_jm16.json", msaff.ROWS_DP),
]


def main():
    failures = []
    checks = 0
    for sysname, fname, rows in CELLS:
        with open(os.path.join(HERE, fname)) as f:
            rec = json.load(f)
        A, b, _, n, labels = msaff.encode(rows, rec["M"], rec["Mp"])
        checks += 1
        if rec["verdict"] != "UNSAT" or not rec["self_verified"]:
            failures.append(f"{sysname}: pinned record not a "
                            "self-verified UNSAT")
            continue
        checks += 1
        if rec["labels"] != labels or rec["nvars"] != n \
                or rec["nrows"] != len(A):
            failures.append(f"{sysname}: regenerated system differs "
                            "from the pinned record")
            continue
        y = [Fraction(v) for v in rec["farkas"]]
        checks += 1
        if not check_farkas(A, b, y):
            failures.append(f"{sysname}: pinned Farkas dual fails "
                            "exact re-check")
            continue
        print(f"[ok] {sysname} j%16: {len(A)} rows / {n} vars, "
              "pinned dual verifies exactly")
        # negative control: a corrupted dual must be rejected
        bad = list(y)
        k = next(i for i, v in enumerate(bad) if v != 0)
        bad[k] = -bad[k]
        checks += 1
        if check_farkas(A, b, bad):
            failures.append(f"{sysname}: corrupted dual was accepted")
            continue
        print(f"[ok] {sysname} j%16: corrupted-dual control rejected")
    print(f"l137 second route: {checks} checks, {len(failures)} failed")
    for msg in failures:
        print(f"   FAIL: {msg}")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
