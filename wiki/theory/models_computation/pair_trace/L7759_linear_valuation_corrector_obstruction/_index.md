---
name: theory/models_computation/pair_trace/L7759_linear_valuation_corrector_obstruction
desc: "No bounded-below linear log-height and future-valuation potential with a sublinear time-dependent window certifies universal unit-log coefficient growth."
tags: []
sources: []
id: L7759
statement: |
  Let T be shortcut Collatz on positive integers. There is no family
  F_u(x)=alpha_u*log(x+1)+sum_{j=0}^{h_u}w_(u,j)*v_2(T^j(x)+1),
  u>=2, with real coefficients independent of the source, finite
  nonnegative integer h_u=o(u), and each F_u bounded below on all
  positive integers, such that for every positive integer m and every
  u>=2 with sigma(m)>u+1,
  log(lambda_(u+1)(m)/lambda_u(m))
    +F_(u+1)(T^(u+1)(m))-F_u(T^u(m)) <= log((u+2)/(u+1)).
  Here lambda_u=3^o_u/2^u, o_u counts odd inputs before u, and
  sigma=min{u>=1:lambda_u<1}, or infinity.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T11:25:00Z
updated: 2026-10-27T11:35:28Z
---

# theory/models_computation/pair_trace/L7759_linear_valuation_corrector_obstruction

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L7759_linear_valuation_corrector_obstruction/_proof|_proof]]: Integer burst families force transport inequalities for coefficient tails; all-odd tests then contradict sublinear accumulated drift.

***

The [proof](_proof.md) includes arbitrary signed coefficients and their time
dependence. Each potential is bounded below, but no uniform lower bound in
time is assumed. The displayed form has no separate time-dependent additive
constant. All coefficients are common to every positive source.

This is a declared-class obstruction. It does not refute a fixed-interval
supplier with source-dependent constants, nonlinear or aggregate correctors,
windows outside the stated growth condition, or
[[theory/models_computation/pair_trace/L7757_factorial_area_budget/_index|the signed factorial budget]].
Its [[research/spine_potential/fixed_source_phase_discrepancy/valuation_corrector|role in the signed phase argument]]
is to rule out one attempted local closure.

## Verification

Author-recorded, tier 0. The
[[research/spine_potential/fixed_source_phase_discrepancy/evidence/_index|exact burst checks]]
test the construction at finite positions; the analytic proof treats every
finite position and horizon. No independent or kernel verification is asserted.

## Roadmap

The stated certificate class is excluded. The aggregate signed upper bound
remains outside its hypotheses and open.
