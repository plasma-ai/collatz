---
name: g0_cycles/L531_deficit_ledger_trichotomy/evidence
desc: |
  Machine evidence for L531, exact where the clause is exact: the
  corner ladder re-derived from an exact log2 3 enclosure, the exact
  binomial censuses behind Def_word(92) = 11255.667 and the +121.14
  increment, the envelope constant and W(500), the crossover model's
  entry rungs and per-rung threshold monotonicity, exact Lemma T
  fits, the trichotomy scan, freshly constructed all-survive
  families at p = 13 and 17218217 with perturbation controls, and
  the flicker family's strata.
tags: []
sources: []
created: 2026-07-24T11:38:46Z
updated: 2026-07-24T11:38:46Z
---

# g0_cycles/L531_deficit_ledger_trichotomy/evidence

[[g0_cycles/L531_deficit_ledger_trichotomy/_index|..]]

[[g0_cycles/L531_deficit_ledger_trichotomy/evidence/main.py|main.py]]: entry
point; exit 0 = green. Runtime ~10 s with --quick, ~1 min full.

***

Run `python3 main.py --quick` for the fast pass (43 checks, ~10 s) or
`python3 main.py` for the full run (the per-rung m = 92..500 threshold
monotonicity sweep and the larger Lemma T and trichotomy scans; ~1
min). Exact integer and Fraction arithmetic wherever the clause is
exact; floats appear only in base-2 logarithms of exact integers and
in the declared calibrated-model curves. The corner ladder, the
ledger prime's orders, both all-survive constructions, and the
flicker strata are all re-derived from scratch — no constant is
consumed from the claim text without recomputation.
