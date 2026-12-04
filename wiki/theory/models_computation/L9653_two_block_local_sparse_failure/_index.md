---
name: theory/models_computation/L9653_two_block_local_sparse_failure
desc: "A complete 41-letter source needs a nonlocal triple after all pair and local tests fail."
tags: []
sources: []
id: L9653
statement: |
  The primitive word displayed in the proof has K=41, A=65,
  D=420491770248316829, gcd(D,rho_0)=19, all rotations greater than five,
  and 17 maximal blocks. On its full original coordinate list the minimum
  nonzero pair six-free numerator is 472105548546000443>D. The minimum
  odd support-two numerator after removing powers of three is D; the
  same minimum holds for every support-three vector confined to two
  consecutive blocks including their final endpoint. Coefficients are
  bounded by two. In contrast the full odd support-three minimum is
  3226238371242083<D, attained by x_13+x_18-x_34 after removing 3^9.
  The displayed even literal vector has support five, numerator
  417265531877074746, mass 115326599146184144838 and height
  68922130324844619126 over the original D.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T13:33:53Z
updated: 2026-10-28T13:33:53Z
---

# theory/models_computation/L9653_two_block_local_sparse_failure

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9653_two_block_local_sparse_failure/_proof|_proof]]: Exact argument, source conventions, coefficient costs and limits.

***

The [proof](_proof.md) gives the hypotheses, complete argument and limitations.

## Standing and verification

Author-recorded, tier 0. No independent examination or Lean construction is
claimed. The [[research/models_computation/constructive_cycle_residuals/nonlocal_energy/sparse_residuals/evidence/_index|exact author evidence]] checks the stated finite
reductions, retained sources and costs; it does not verify L526. Run from the
repository root:

```sh
uv run --no-sync python wiki/research/models_computation/constructive_cycle_residuals/nonlocal_energy/sparse_residuals/evidence/main.py
```

For the noncomputational parts, read the complete proof; finite replay does
not replace its unbounded argument.

## Roadmap

The stated result is proved at author standing. The
[[research/models_computation/constructive_cycle_residuals/nonlocal_energy/sparse_residuals/_index|combined sparse-supplier sketch]] retains the unresolved
ordinary-cycle case and the precise role of this result.
