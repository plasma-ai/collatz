---
name: theory/models_computation/L9655_fixed_mass_shadow_barrier
desc: "Every fixed coefficient mass fails on a positive shadow family despite a pair norm certificate."
tags: []
sources: []
id: L9655
statement: |
  For every positive integer M there is a primitive complete positive
  3x+1 rational source with 4A<7K, every rotation greater than five,
  and nonintegral original list a, such that every odd-sum integer vector
  c with ||c||_1<=M has sigma(c.a)>=1. The same source has no even-sum
  vector v of mass at most M with 0<|v.a|<2. It nevertheless has a
  nonzero pair difference of sigma below one and hence admits the
  growing-cost literal compiler. This is a barrier to fixed mass on
  the rational source class, not an exclusion of ordinary cycles.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T13:33:53Z
updated: 2026-10-28T13:33:53Z
---

# theory/models_computation/L9655_fixed_mass_shadow_barrier

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9655_fixed_mass_shadow_barrier/_proof|_proof]]: Exact argument, source conventions, coefficient costs and limits.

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
