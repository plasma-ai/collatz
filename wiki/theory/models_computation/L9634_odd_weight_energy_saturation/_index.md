---
name: theory/models_computation/L9634_odd_weight_energy_saturation
desc: "Unrestricted odd-weight energy certificates exist exactly on nonintegral cyclic sources, with an explicit two-coordinate cost."
tags: []
sources: []
id: L9634
statement: |
  Let w be a positive-exponent cyclic 3x+1 word of length K>=2,
  with D=2^(sum w)-3^K>0, positive rotations rho_i/D, and g=gcd(D,rho_0).
  There is a contiguous parsing with positive odd weights satisfying the
  strict common-interval and unequal-fixed-point hypotheses of L9633
  if and only if g<D. When g<D the first odd edge and its complement suffice.
  Writing r=rho_0/g and s=rho_1/g, they admit weights h_0,h_1 with
  7<=h_0<10s and 7<=h_1<10r and literal difference
  h_1 x_1-h_0 x_0=2g/D. Thus support is two, mass is less than 10(r+s),
  and coefficient height is less than 10 max(r,s).
  The same displayed construction when g=D has difference exactly two
  and merely touching fixed-point intervals, not a strict certificate.
status: proved
tier: 0
depends_on: ["L9633"]
created: 2026-10-28T04:05:31Z
updated: 2026-10-28T04:05:31Z
---

# theory/models_computation/L9634_odd_weight_energy_saturation

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9634_odd_weight_energy_saturation/_proof|_proof]]: Exact derivation and scope of the claim.

***

The result identifies the exact limitation of arbitrary diagonal weighting. Its existence assertion is the nonintegrality condition again, not a new ordinary-cycle exclusion. [[theory/models_computation/L9633_complete_source_energy_residual/_index|L9633 supplies the interval consumer]] and the two-block identity used in the [proof](_proof.md).

## Standing and verification

Author-recorded proof, tier 0. No independent review or Lean proof is claimed. The [[research/models_computation/constructive_cycle_residuals/nonlocal_energy/evidence/_index|shared exact evidence]] checks the stated finite witnesses and controls; the infinite conclusion rests on the written proof. From the repository root:

```sh
uv run --no-sync python wiki/research/models_computation/constructive_cycle_residuals/nonlocal_energy/evidence/main.py
```

## Roadmap

The stated result is proved at author-recorded standing. [[research/models_computation/constructive_cycle_residuals/nonlocal_energy/_index|The residual sketch]] keeps the universal ordinary-source selection problem open. This claim does not prove cycle exclusion.
