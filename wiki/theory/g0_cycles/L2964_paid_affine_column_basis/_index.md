---
name: theory/g0_cycles/L2964_paid_affine_column_basis
desc: >-
  A paid rank-two column combination attains the least-residue ceiling for positive affine context bounds; larger source-conditioned or guarded bounds remain open.
tags: []
sources: []
id: L2964
statement: >-
  Suppose two actual-label cubic determinants sharing two columns have the forms D_j=c^2(A_j*m+B_j*c) after an explicit common two-three entry clearing, and Gamma=A_1*B_2-A_2*B_1 is nonzero. For integer h, replacing the third column by (B_2-A_2*h) times its first choice plus (A_1*h-B_1) times its second choice gives Gamma*c^2*(m+h*c). All column coefficients, common content and degree-three clearing are retained. For integers 0<r<Delta with Delta supported on 2,3, on the class r+Delta*Z the choice h=Delta-r gives the normalized unit certificate m+Delta-r with ceiling r. Any affine form aX+b with integer a>0,b>=0 and positive fixed divisor G on the whole class has its monotone ceiling (G-b)/a<=r. Rank-two choices with fully specified integer column weights exist on the three contexts of L2963; no uniform rank or height supplier is claimed.
status: proved
tier: 0
depends_on: [L2962, L2963]
created: 2026-10-27T22:10:49Z
updated: 2026-10-27T22:15:54Z
---

# theory/g0_cycles/L2964_paid_affine_column_basis

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2964_paid_affine_column_basis/_proof|_proof]]: A paid rank-two column combination attains the least-residue ceiling for positive affine context bounds; larger source-conditioned or guarded bounds remain open.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) gives
the general deductions and identifies its finite inputs. The executable
checks are author checks, not independent verification or formalization.
No solution of L526 is asserted.

**Dependency roles.** [[theory/g0_cycles/L2962_sparse_green_cofactors/_index|L2962 supplies the sparse linear cofactor identity and actual-label scalings]]; [[theory/g0_cycles/L2963_three_cubic_context_certificates/_index|L2963 supplies the three retained contexts for the finite basis instances]]. The optimality assertion quantifies over a positive affine form and its full-context fixed divisor only.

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
