---
name: theory/models_computation/L9633_complete_source_energy_residual
desc: "A complete-source quadratic identity forces a literal nonzero even residual when weighted fixed-point intervals strictly intersect."
tags: []
sources: []
id: L9633
statement: |
  Let w be a positive-exponent cyclic 3x+1 word of length K with
  D=2^(sum w)-3^K>0 and positive rational rotations x_i=rho_i/D.
  Partition it into m>=2 nonempty contiguous blocks with distinct boundary
  cuts c_s, affine maps x_(c_(s+1))=lambda_s x_(c_s)+beta_s, and cyclic s.
  Let h_s be positive odd integers and suppose mu_s=lambda_s h_(s+1)/h_s<1
  for every s. Put z_s=h_s x_(c_s), d_s=z_(s+1)-z_s,
  p_s=beta_s h_(s+1)/(1-mu_s), alpha_s=(1+mu_s)/(1-mu_s).
  Then sum alpha_s d_s^2=2 sum p_s d_s, and all d_s vanish if and only
  if all p_s are equal. If the p_s are not all equal and
  max_s(p_s-alpha_s)<min_s(p_s+alpha_s), some d_s satisfies 0<abs(d_s)<2.
  Its literal vector is -h_s at c_s and h_(s+1) at c_(s+1), zero elsewhere:
  the coefficient sum is even, support is two, mass is h_s+h_(s+1), and
  height is max(h_s,h_(s+1)). Its original numerator N satisfies 0<abs(N)<2D.
  Consequently this interval certificate is impossible on an odd integral source.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T04:05:31Z
updated: 2026-10-28T04:05:31Z
---

# theory/models_computation/L9633_complete_source_energy_residual

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9633_complete_source_energy_residual/_proof|_proof]]: Exact derivation and scope of the claim.

***

The [proof](_proof.md) uses one complete cyclic source. It removes the
exact-zero differences explicitly; positive collision mass alone is not a
hypothesis. The weights and common interval are inputs to the theorem, not
objects supplied uniformly for every word.

The coefficient vector uses only boundary rotations, hence is also a vector on
the full rotation and maximal-block quotient list. Integrality enters when
these particular rotations are the odd values of one ordinary cycle: the
weighted difference is then an even integer.

The theorem is an elementary conditional consumer. It applies to other affine
maps when its hypotheses hold, so a cycle-exclusion application must supply
map-specific interval overlap and noncollision. The native controls in the
evidence fail at one of those hypotheses.

## Standing and verification

Author-recorded proof, tier 0. No independent review or Lean proof is claimed. The [[research/models_computation/constructive_cycle_residuals/nonlocal_energy/evidence/_index|shared exact evidence]] checks the stated finite witnesses and controls; the infinite conclusion rests on the written proof. From the repository root:

```sh
uv run --no-sync python wiki/research/models_computation/constructive_cycle_residuals/nonlocal_energy/evidence/main.py
```

## Roadmap

The stated result is proved at author-recorded standing. [[research/models_computation/constructive_cycle_residuals/nonlocal_energy/_index|The residual sketch]] keeps the universal ordinary-source selection problem open. This claim does not prove cycle exclusion.
