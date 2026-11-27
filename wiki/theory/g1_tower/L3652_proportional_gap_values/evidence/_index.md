---
name: theory/g1_tower/L3652_proportional_gap_values/evidence
desc: Exhaustive finite-state certificate and direct determinant checks for the period-twenty kernel.
tags: []
sources: []
created: 2026-10-26T23:01:58Z
updated: 2026-10-26T23:01:58Z
---

# theory/g1_tower/L3652_proportional_gap_values/evidence

[[theory/g1_tower/L3652_proportional_gap_values/_index|..]]

[[theory/g1_tower/L3652_proportional_gap_values/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/g1_tower/L3652_proportional_gap_values/evidence/main.py
```

The default full check takes a few seconds and needs the installed
Python environment and python-flint. It uses exact integers and
residues modulo powers of two. There are no external inputs or
generated witnesses to trust. It checks the complete finite residue
box for the band bound and all 128 odd multiplier classes modulo 256,
including equality of the whole boundary states and every precision
and support bound used in the proof. It also checks 64 arbitrary
integral lifts of the boundary precision classes and 24 larger direct
determinants, and the row/column normalization back to the tail weights.
It writes no output files. Failure is nonzero under ordinary Python
and `python -O`; no theorem check relies on `assert`.

Observed result: all 128 transition cases, all 88 direct determinant
checks, and the algebraic clock checks pass; the full entry point reports
`ALL CHECKS PASS (229 checks)`, including under `python -O`. This is author evidence,
not an independent verification. The infinite deduction is the
separate [mathematical proof](../_proof.md), particularly its window
support and precision-class induction. The code does not establish
the remaining ordinary norm theorem.
