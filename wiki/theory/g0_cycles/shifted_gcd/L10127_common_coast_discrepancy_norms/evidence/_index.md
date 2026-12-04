---
name: theory/g0_cycles/shifted_gcd/L10127_common_coast_discrepancy_norms/evidence
title: "L10127 executable evidence"
desc: "Exact resultant valuations, full selected-root gcd identities and pair-partition counterexamples modulo seven and forty-nine."
tags: []
sources: []
created: "2026-10-28T00:00:00Z"
updated: 2026-10-28T16:22:37Z
---

# L10127 executable evidence

[[theory/g0_cycles/shifted_gcd/L10127_common_coast_discrepancy_norms/_index|..]]

[[theory/g0_cycles/shifted_gcd/L10127_common_coast_discrepancy_norms/evidence/main.py|main.py]]: ...

***

Run from the repository root:

    uv run --no-sync python wiki/theory/g0_cycles/shifted_gcd/L10127_common_coast_discrepancy_norms/evidence/main.py

The default and `--quick` perform the same complete finite check, normally
in a few seconds. All failed obligations exit nonzero, also under
`python -O`. These are author checks; the universal deductions and exact
scope are in the [proof](../_proof.md). No output file is written.

Exact resultant valuations, full selected-root gcd identities and pair-partition counterexamples modulo seven and forty-nine.

The selected input words are explicit in the two local legs; they are tests of the claimed identities, not an exhaustive search. The norm leg also needs SymPy. The selected-root leg uses only integers.
