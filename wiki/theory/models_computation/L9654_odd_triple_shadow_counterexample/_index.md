---
name: theory/models_computation/L9654_odd_triple_shadow_counterexample
desc: "A compressed positive nonintegral source refutes universal odd ternary norm selection."
tags: []
sources: []
id: L9654
statement: |
  Let n=2119641 and t=360180. Form (1,2) repeated n times and
  replace its last exponent by 2+t. This word is primitive, has
  K=4239282, A=6719103, D=2^A-3^K>0 and 4A<7K. All rotations exceed
  five and all maximal-block quotients exceed one, but the source is
  nonintegral. On its complete original list, the minimum of
  sigma(c.a)=|c.a|_infinity |c.a|_2 |c.a|_3 over odd-sum vectors of
  support at most three and nonzero coefficients in {-2,-1,1,2} is
  exactly one. Nevertheless q_1-q_0 has norm s/D<1, where quotients
  are indexed by pair number and s=5(2^t-1)/81. The proof gives its
  literal even compiler, with support at most four and explicit costs.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T13:33:53Z
updated: 2026-10-28T13:33:53Z
---

# theory/models_computation/L9654_odd_triple_shadow_counterexample

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9654_odd_triple_shadow_counterexample/_proof|_proof]]: Exact argument, source conventions, coefficient costs and limits.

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
