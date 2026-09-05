#!/usr/bin/env python3
"""Exhaustively challenge the candidate nonemptiness-threshold formula.

The sampled domain is all odd cylinder residues at every N=2..13 and every
integer V=1..64.  The checker evaluates the definition-style predicate at
all admissible F and compares the observed first nonempty F with the closed
formula in threshold_lemma.md.
"""

from __future__ import annotations

import json
from pathlib import Path

import census_source as cs


HERE = Path(__file__).resolve().parent


def predicted_threshold(v: int) -> int:
    r = 2
    while 2 * 3 ** (r - 1) - 2 ** (r - 1) <= v * 2**r:
        r += 1
    return r


checks = 0
predicate_evaluations = 0
failures = []

for n in range(2, 14):
    observed = {v: None for v in range(1, 65)}
    for residue in range(1, 1 << n, 2):
        word = cs.word_direct(residue, n)
        anchors, trunc = cs.runs_of(word, n)
        gauge = cs.deltas_A(word, n)
        for v in range(1, 65):
            if observed[v] == 0:
                continue
            ld = cs.last_dip(gauge, v, n)
            for f in range(n):
                predicate_evaluations += 1
                if cs.test_A(anchors, trunc, ld, v, f, n):
                    if observed[v] is None or f < observed[v]:
                        observed[v] = f
                    break
    for v in range(1, 65):
        predicted = predicted_threshold(v)
        expected = predicted if predicted < n else None
        checks += 1
        if observed[v] != expected:
            failures.append(
                {
                    "N": n,
                    "V": v,
                    "observed": observed[v],
                    "expected": expected,
                }
            )

payload = {
    "status": "PASS" if not failures else "FAIL",
    "domain": {
        "N": [2, 13],
        "V": [1, 64],
        "residues": "all odd modulo 2^N",
        "F": "all integers 0..N-1",
    },
    "parameter_pairs_checked": checks,
    "predicate_evaluations": predicate_evaluations,
    "failures": failures[:20],
    "n_failures": len(failures),
}
(HERE / "threshold_formula_check.json").write_text(
    json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8"
)
print(json.dumps(payload, sort_keys=True))
raise SystemExit(0 if not failures else 1)
