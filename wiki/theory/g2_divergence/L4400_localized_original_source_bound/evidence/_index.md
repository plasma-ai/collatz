---
name: theory/g2_divergence/L4400_localized_original_source_bound/evidence
title: Exact finite controls for the localized source bound
desc: Rational quadratic transfer and source balances, complete control cycles, and integer valuation-height checks; the infinite localization estimate is analytic.
tags: []
sources: []
created: 2026-10-26T12:24:10Z
updated: 2026-10-26T12:24:10Z
---

# Exact finite controls for the localized source bound

[[theory/g2_divergence/L4400_localized_original_source_bound/_index|..]]

[[theory/g2_divergence/L4400_localized_original_source_bound/evidence/main.py|main.py]]: ...

***

From the repository root run
`uv run --no-sync python -O wiki/theory/g2_divergence/L4400_localized_original_source_bound/evidence/main.py`.
It uses the repository's shared checker, Python integers, and exact
fractions, without external inputs or output files. Runtime is below
two seconds on the tested environment. The optional `--quick` has the
same inexpensive domain.

The checked clauses of the
[[theory/g2_divergence/L4400_localized_original_source_bound/_index|source-bound
claim]] are finite algebraic controls:

- The 3x+1 sources 1 and (4^j-1)/3 for 1<=j<=6 and the positive
  3x-1 sources 5 and 17 close into complete cycles with zero error.
  The 24-step quinary history from 7 has endpoint 68354.
- For three 40-coefficient polynomials from seeds 27, 5, and 7 in
  the positive ternary, signed ternary, and positive quinary maps,
  the quadratic transfer identity is checked at levels 1 through 7
  and s=2/5: 21 exact cases.
- Complete orbits from positive ternary sources 1,3,27, signed
  source 5, and quinary source 1 test the one-level source balance
  and every partial telescope through level 6, at s=2/5 and -2/5.
  These are 60 cases, each retaining its terminal energy.
- The first 200 steps from each of the ternary sources 3,27,85,
  and the first 24 quinary steps from 7, give 624 nonreturn checks
  of the exact inequality 2^{v+h}<=2(n+1)a^h.

A failed obligation raises a nonzero exit even under `python -O`.
Neither a finite quinary history nor the checked precision bounds
prove an infinite trajectory statement. The uniform bound follows
from the Fourier majorant in the analytic proof. This is author
evidence, not independent verification.
