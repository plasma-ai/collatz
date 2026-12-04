---
name: theory/models_computation/L9647_quantitative_native_window_depth
desc: "A fixed-center native window has an explicit detection depth conditional on source nonintegrality."
tags: []
sources: []
id: L9647
statement: |
  In the three native charts of L9645, fix positive odd contraction
  weights and a real energy center C. Assume every edge admits an even integer
  pair. Enumerate each edge's nonzero even-pair differences in the closed
  interval between 0 and 2(p_s-C)/alpha_s. At an endpoint with unit-conductor
  chart U, invert each pair to an integer X. Let Y be the maximum of 1 and
  all |X|, let x_* be the largest complete-source rotation, and let kappa_s
  be the dyadic valuation offset specified in the proof. If the positive
  source of original conductor D=2^A-3^K is nonintegral, relative depth
  max(1,A+ceil(log_2(Y+x_*))+max_s kappa_s+1) eliminates every such bad pair.
  Thus every strict native energy window contains C. The bound depends on C
  through Y and assumes nonintegrality; it does not select a certificate
  on an ordinary integer source.
status: proved
tier: 0
depends_on: [L9645]
created: 2026-10-28T10:43:46Z
updated: 2026-10-28T11:01:12Z
---

# theory/models_computation/L9647_quantitative_native_window_depth

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9647_quantitative_native_window_depth/_proof|_proof]]: Exact argument, hypotheses, costs and limits.

***

The [proof](_proof.md) gives the full scope, exact arithmetic and limitations.

## Standing and verification

Author-recorded proof, tier 0. No independent examination or Lean construction
is claimed. The [[research/models_computation/constructive_cycle_residuals/nonlocal_energy/closure_arithmetic/evidence/_index|shared exact evidence]]
recomputes the stated finite tests from retained inputs; these tests do not
replace the unbounded written argument. Run from the repository root:

```sh
uv run --no-sync python wiki/research/models_computation/constructive_cycle_residuals/nonlocal_energy/closure_arithmetic/evidence/main.py
```

## Roadmap

The stated result is proved at author standing. The
[[research/models_computation/constructive_cycle_residuals/nonlocal_energy/closure_arithmetic/_index|closure-arithmetic sketch]] retains the exact ordinary-cycle
gap and does not infer L526 from this result.
