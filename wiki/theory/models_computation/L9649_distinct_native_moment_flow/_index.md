---
name: theory/models_computation/L9649_distinct_native_moment_flow
desc: "Four disjoint native paths balance the product and first two moments without forming a cycle."
tags: []
sources: []
id: L9649
statement: |
  There exist 46 distinct positive odd inputs n>3 for the accelerated
  3x+1 map T, with 46 distinct outputs T(n)>3, such that the input and
  output products, sums and sums of squares agree. The flow consists of
  four vertex-disjoint nonclosed paths, with 50 total vertices and maximum
  2693. Its exponent weight is 73, so 2^73>3^46 and 4*73<7*46.
  The start and end boundary polynomials differ by 3133440 X, and their
  shift-1 products differ by -3133440. Thus product balance plus two
  moments and Boolean distinctness do not force native closure; the
  example does not satisfy the stronger shift-1 product requirement.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T10:43:46Z
updated: 2026-10-28T11:01:12Z
---

# theory/models_computation/L9649_distinct_native_moment_flow

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9649_distinct_native_moment_flow/_proof|_proof]]: Exact argument, hypotheses, costs and limits.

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
