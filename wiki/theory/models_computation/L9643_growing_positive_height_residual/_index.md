---
name: theory/models_computation/L9643_growing_positive_height_residual
desc: "An unbounded family has direct positive two-coordinate residuals with explicit growing coefficients and full-source height bounds."
tags: []
sources: []
id: L9643
statement: |
  For every integer p>=6 let a=3^(p-1), t=2^a, q=3^p,
  u=(t+1)/q, P_0=(1,2,1^(p-3),a-p) and P_1=(2,1,1^(p-3),a-p).
  There are r in {1,2} and a positive l, maximal for that r subject to
  2^(a+l+r)>3^(p+l), such that 1/16<a+l+r-(p+l)log_2(3)<1/2.
  Permit every tail of length l and weight l+r. For every cyclic
  concatenation of blocks P_i V, the value u y-x at every block cut,
  where y is its native prefix endpoint, lies strictly between zero and
  two. The literal vector has even sum u-1, support two, mass u+1 and
  height u; its original numerator satisfies 0<N<2D. Two such blocks
  with distinct prefixes form a primitive complete word of surplus
  A-K log_2(3)<1, giving arbitrarily long thin sources in this family.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T08:02:56Z
updated: 2026-10-28T08:02:56Z
---

# theory/models_computation/L9643_growing_positive_height_residual

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9643_growing_positive_height_residual/_proof|_proof]]: Exact argument, coefficient costs, scope and controls.

***

The [proof](_proof.md) states the full parameter scope and the precise
ordinary-integrality input. This result does not establish exclusion of every
nonterminal positive integer cycle.

## Standing and verification

Author-recorded proof, tier 0. No independent examination or Lean proof is
claimed. The [[research/models_computation/constructive_cycle_residuals/nonlocal_energy/source_transfers/evidence/_index|shared exact evidence]] recomputes the
specified finite domains, original numerators, costs and native controls.
Finite tests do not replace the written argument for an unbounded conclusion.
From the repository root:

```sh
uv run --no-sync python wiki/research/models_computation/constructive_cycle_residuals/nonlocal_energy/source_transfers/evidence/main.py
```

## Roadmap

The stated result is proved at author standing. The
[[research/models_computation/constructive_cycle_residuals/nonlocal_energy/source_transfers/_index|source-transfer sketch]] keeps universal interval selection
open and distinguishes restricted family coverage from the cycle-exclusion target.
