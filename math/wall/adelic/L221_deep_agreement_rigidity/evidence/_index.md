---
name: wall/adelic/L221_deep_agreement_rigidity/evidence
desc: |
  Machine evidence for L221: R exhaustive on small cells both
  twins; the exact (0, 100) reach set {17} with cross-agreements;
  the (65, 41) toy-cell counterexample sweep with the cubic gap
  certificate; the corner sandwich 2^26 < Lambda(q') x_max(92) <
  2^27 re-derived from scratch in exact rational interval
  arithmetic (atanh enclosures, explicit tails); the LTE ruler at
  the corner; and the R2 drift-count conclusions. Quick ~0.10 s,
  full ~0.10 s.
tags: []
sources: []
created: 2026-07-23T23:07:27Z
updated: 2026-07-23T23:07:27Z
---

# wall/adelic/L221_deep_agreement_rigidity/evidence

[[wall/adelic/L221_deep_agreement_rigidity/_index|..]]

[[wall/adelic/L221_deep_agreement_rigidity/evidence/main.py|main.py]]: Exact
integer/rational checks: R exhaustively on small cells (both twins, words to
length 7, |n| <= 40: 2^ell | D and 2^ell <= |D|), the R1 reach set pinned to
exactly {17} on the (0, 100) window with the cross-agreement table, the (65,
41) toy cell where the naive certificate fails and the cubic Taylor
certificate holds, the corner certification from scratch by atanh-series
enclosures with the Lambda(q') x_max(92) sandwich, the LTE ruler v2(3^n - 1),
and the R2 drift identities and strata counts. ~0.1 s.

***

Run `python3 main.py` (full) or `python3 main.py --quick`. Exact
integer/rational arithmetic only; deterministic; exit 0 = green.
Measured runtimes: ~0.10 s quick, ~0.10 s full.
