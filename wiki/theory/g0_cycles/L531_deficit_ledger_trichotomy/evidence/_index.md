---
name: theory/g0_cycles/L531_deficit_ledger_trichotomy/evidence
desc: |
  Machine evidence for L531, exact where the clause is exact: the
  corner ladder re-derived from an exact log2 3 enclosure, the exact
  binomial censuses behind Def_word(92) = 11255.667 and the +121.14
  increment, the envelope constant and W(500), the corner ladder's
  entry rungs and per-rung threshold monotonicity, exact Lemma T
  fits, the trichotomy scan, freshly constructed all-survive
  families at p = 13 and 17218217 with perturbation controls, and
  the flicker family's strata.
tags: []
sources: []
created: 2026-07-24T11:38:46Z
updated: 2026-12-04T02:12:50Z
---

# theory/g0_cycles/L531_deficit_ledger_trichotomy/evidence

[[theory/g0_cycles/L531_deficit_ledger_trichotomy/_index|..]]

[[theory/g0_cycles/L531_deficit_ledger_trichotomy/evidence/main.py|main.py]]: ...

***

From the repository root, run `uv run --no-sync python wiki/theory/g0_cycles/L531_deficit_ledger_trichotomy/evidence/main.py --quick` for the fast pass (40 checks, ~10 s) or
`uv run --no-sync python wiki/theory/g0_cycles/L531_deficit_ledger_trichotomy/evidence/main.py` for the full run (the per-rung m = 92..500 threshold
monotonicity sweep and the larger Lemma T and trichotomy scans; ~1
min). Exact integer and Fraction arithmetic wherever the clause is
exact; floats appear only in base-2 logarithms of exact integers and
in the declared calibrated-model curves. The corner ladder, the
ledger prime's orders, both all-survive constructions, and the
flicker strata are all re-derived from scratch — no constant is
consumed from the claim text without recomputation.
