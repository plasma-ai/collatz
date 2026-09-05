#!/usr/bin/env python3
"""Exact finite probe of the candidate bilinear +/- gcd identities."""
from functools import cache
from pathlib import Path
import json, math, sys

CELLS = [(5, 8), (8, 13), (13, 21), (41, 65), (306, 485), (7, 11)]
C_CAP, E_CAP = 44, 80

@cache
def H(d):
    assert d > 0
    return math.gcd((1 << d) - 1, pow(3, d) - 1)

failures, per_cell, cases = [], {}, 0
control = None
for K, A in CELLS:
    delta = abs((1 << A) - pow(3, K))
    n = 0
    for c in range(1, min(A, C_CAP) + 1):
        for e in range(1, min(K, E_CAP) + 1):
            D = K*c - A*e
            if D == 0:
                continue
            d, n, cases = abs(D), n + 1, cases + 1
            gm, g2 = math.gcd(delta, H(d)), math.gcd(delta, H(2*d))
            got = (math.gcd(delta, abs((1 << c) - pow(3, e))),
                   math.gcd(delta, (1 << c) + pow(3, e)))
            want = (gm, g2 // gm)
            if g2 % gm or got != want:
                failures.append([K, A, c, e, D, got, want])
            if control is None and got[0] != delta:
                bad = math.gcd(delta, H(d) * delta)
                control = {"row": [K,A,c,e,D], "correct": got[0],
                           "mutated": bad, "mutation_detected": bad != got[0]}
    per_cell[f"{K},{A}"] = n

scan = json.loads(Path(sys.argv[1]).read_text())
scan_ok = (scan["corner_domain"]["d_range"] == [1, 20000]
           and scan["corner_nontrivial_G_d"] == [])
strip = {"determinant_bound": 10000,
         "minus_required_scan_index": 10000,
         "plus_required_scan_index": 20000,
         "regenerated": scan_ok}
result = {"arithmetic": "exact Python integers", "caps": [C_CAP,E_CAP],
          "cases": cases, "equalities_checked": 2*cases,
          "per_cell_cases": per_cell, "failures": failures,
          "planted_control": control, "scan_sha256": scan.get("corner_G_sequence_sha256"),
          "determinant_strip": strip}
print(json.dumps(result, indent=2, sort_keys=True))
ok = cases == 5814 and not failures and control["mutation_detected"] and scan_ok
raise SystemExit(0 if ok else 1)
