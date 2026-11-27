---
name: theory/g0_cycles/L2962_sparse_green_cofactors
desc: >-
  Sparse ordered-row coordinates linearize cyclic minors with paid denominators and give a uniformly nonzero cubic at a positive cycle minimum.
tags: []
sources: []
id: L2962
statement: >-
  For periodic positive exponents e_i and affine rows 3x_i+c=2^(e_i)x_(i+1), set m=x_0 and let B_0=0, B_(i+1)-B_i=e_i, sigma_(-1)=0 and sigma_t-sigma_(t-1)=2^(B_i)/3^(i+1) at t=B_i and zero elsewhere. Then U_t=m+c*sigma_t=2^(B_(i+1))*3^(-i-1)*x_(i+1) on B_i<=t<B_(i+1). For any n>=2 and increasing integer row and column masks r_i,s_j, put Sigma_ij=sigma_(r_i-s_j) and let J be the all-ones matrix. Then det[mJ+cSigma]=c^(n-1)(am+bc), where a is the determinant of the first-row/column rectangle differences and b=det Sigma. If W is the total positive jump mass on an interval containing -1 and the mask differences, |a|<=(n-1)!W^(n-1), |b|<=n!W^n; denominators are retained. On a positive closed source with c>0 and minimum m>c, the mask (0,1,2) on each side has determinant c^2(m+c)/27 or c^2(7m+3c)/81 according as e_1=1 or 2, and is nonzero. No simultaneous subunit norm bound is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T22:10:49Z
updated: 2026-10-27T22:15:54Z
---

# theory/g0_cycles/L2962_sparse_green_cofactors

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2962_sparse_green_cofactors/_proof|_proof]]: Sparse ordered-row coordinates linearize cyclic minors with paid denominators and give a uniformly nonzero cubic at a positive cycle minimum.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) gives
the general deductions and identifies its finite inputs. The executable
checks are author checks, not independent verification or formalization.
No solution of L526 is asserted.

**Scope.** This gives uniform nonvanishing for one interleaved actual-label cubic. It does not combine that selection with a strict two-prime norm estimate. The free-root identity preserves the closing defect until the same source is imposed.

## How to verify

Read the proof and run the [[research/g0_cycles/cyclic_lag_minors/sparse_green_minors/evidence/_index|shared exact evidence]]
from the repository root:

```sh
uv run --no-sync python wiki/research/g0_cycles/cyclic_lag_minors/sparse_green_minors/evidence/main.py
```

The entry point reconstructs the retained words, symbolic identities,
ordinary controls and declared finite domains. General conclusions use
the written proof; saved output is never an input premise.

## Roadmap

The scoped statement is complete at author standing. The
[[research/g0_cycles/cyclic_lag_minors/sparse_green_minors/_index|simultaneous nonvanishing, context and source-height supplier]]
for every hypothetical positive ordinary unit cycle remains open.
