---
name: theory/models_computation/L9650_two_path_boundary_completion
desc: "Two fixed paths have an exact finite divisor completion for either moment or shifted-product balance."
tags: []
sources: []
id: L9650
statement: |
  Fix four distinct positive odd integers a,b,c,d, interpreted as the
  endpoints of two fixed paths a to c and b to d when native paths exist.
  Put p=ab, q=cd, s=a+b, t=c+d, delta=s-t and R=p-q. For Q2 set
  F=R, G=-q delta and C=q(a-c)(b-c)(a-d)(b-d). For Q01 set
  p_1=(a+1)(b+1), q_1=(c+1)(d+1), F=q p_1-p q_1,
  G=q(p_1-q_1) and C=q q_1(a-c)(b-c)(a-d)(b-d).
  All disjoint positive odd completions (a,b,e,f),(c,d,g,h) with equal sums,
  equal products and either equal second moments (Q2) or equal shift-1
  products (Q01), when F is nonzero, are given by the factored equation
  (Fe+G)(Ff+G)=C and the square-discriminant test in the proof. There are at
  most 2*tau(|C|) signed factor trials, and e,f<=(|C|+|G|)/|F|,
  g,h<=2(|C|+|G|)/|F|+|a+b-c-d|. If F=0, e+f=c+d and g+h=a+b,
  so the enumeration is again finite. Actual native joining is an additional
  condition. Allowing overlap retains the identical-boundary solution
  {e,f}={c,d}, {g,h}={a,b}, unique among equal-boundary-multiset solutions;
  removing it does not exclude an ordinary cycle.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T10:43:46Z
updated: 2026-10-28T11:01:12Z
---

# theory/models_computation/L9650_two_path_boundary_completion

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9650_two_path_boundary_completion/_proof|_proof]]: Exact argument, hypotheses, costs and limits.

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
