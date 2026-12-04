---
name: theory/models_computation/L9637_geometric_weight_selection_failure
desc: "Common-ratio odd rounding fails at every scale on EEC, while a direct sharp-interval choice succeeds with explicit coefficients."
tags: []
sources: []
id: L9637
statement: |
  Let E=(1,2), C=(2), with affine maps (9x+5)/8 and (3x+1)/4,
  and gamma=(243/256)^(1/3). For every positive odd H, put
  h=(H, odd(8H gamma/9), odd(64H gamma^2/81)), where
  odd(y)=2 floor(y/2)+1. On the cyclic parsing E,E,C, either some scaled
  multiplier lambda_s h_(s+1)/h_s is at least one, or the fixed-point
  intervals in L9633 fail to have a strict common point. Thus no scale
  in this common-ratio rounding family gives that certificate.
  In contrast h=(413,359,313) gives scaled multipliers below one and a
  strict common interval (556146/55,131760/13), with nonconstant fixed
  points. The complete source at the three cuts is (319,367,421)/13,
  its weighted differences are (6/13,20/13,-2), and the first strict
  residual has support two, even coefficient sum, mass 772 and height 413.
status: proved
tier: 0
depends_on: ["L9633"]
created: 2026-10-28T04:05:31Z
updated: 2026-10-28T04:05:31Z
---

# theory/models_computation/L9637_geometric_weight_selection_failure

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9637_geometric_weight_selection_failure/_proof|_proof]]: Exact derivation and scope of the claim.

***

This is a refutation of one precise weight-selection rule, together with a successful replacement on the same source. [[theory/models_computation/L9633_complete_source_energy_residual/_index|L9633 supplies the sharp unequal-interval test]]. The [proof](_proof.md) combines an exact all-scale bound with a finite remainder; it does not extrapolate failure from a bounded search.

## Standing and verification

Author-recorded proof, tier 0. No independent review or Lean proof is claimed. The [[research/models_computation/constructive_cycle_residuals/nonlocal_energy/evidence/_index|shared exact evidence]] checks the stated finite witnesses and controls; the infinite conclusion rests on the written proof. From the repository root:

```sh
uv run --no-sync python wiki/research/models_computation/constructive_cycle_residuals/nonlocal_energy/evidence/main.py
```

## Roadmap

The stated result is proved at author-recorded standing. [[research/models_computation/constructive_cycle_residuals/nonlocal_energy/_index|The residual sketch]] keeps the universal ordinary-source selection problem open. This claim does not prove cycle exclusion.
