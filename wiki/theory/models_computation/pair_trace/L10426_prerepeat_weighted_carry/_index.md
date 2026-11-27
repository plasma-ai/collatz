---
name: theory/models_computation/pair_trace/L10426_prerepeat_weighted_carry
desc: "Conditional distinct-prefix counting bounds the global low-exponent carry before the first repeated state."
tags: []
sources: []
id: L10426
statement: |
  Assume L6000 in its stated positive shortcut distinct-prefix form.
  Let alpha=1/40, 0<s<alpha, x_n(m)=T^n(m),
  lambda_n(m)=3^{o_n(m)}/2^n and theta_n(m)=x_n(m)/lambda_n(m).
  Let r(m) be the first repeated-state time, possibly infinity, and
  a_n(m)=lambda_n(m)^s(1/theta_n(m)-1/theta_{n+1}(m)).
  Then a_n(m)>=0 and
  sum_{m>=1}sum_{n<r(m)}a_n(m)
  <=8(1+1/s)/[3(1-2^{s-alpha})]<infinity.
  The transition into the first repeated state is included.
  This statement does not assert an uncut all-horizon bound.
status: proved
tier: 0
depends_on: [L6000]
created: 2026-10-28T12:30:00Z
updated: 2026-10-28T12:52:28Z
---

# theory/models_computation/pair_trace/L10426_prerepeat_weighted_carry

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L10426_prerepeat_weighted_carry/_proof|_proof]]: Conditional distinct-prefix shell counting pays the low-exponent pre-repeat carry.

***

The theorem is conditional on L6000 and does not promote that premise. L10421 gives an uncut marked carry payment which does not require this cutoff adapter.

**Dependency roles.** [[theory/models_computation/pair_trace/L6000_finite_prefix_reciprocal_bound/_index|L6000 supplies the distinct-positive-prefix count, conditionally at its recorded standing]].

The [proof](_proof.md) gives the argument.

## Verification

Author-recorded, tier 0. No independent review or Lean verification is asserted. [[research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/ordered_transport/evidence/_index|The executable evidence]] states its exact finite coverage; it does not replace the all-depth proof.

## Roadmap

The stated result is closed at author standing. [[research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/ordered_transport/_index|The consuming argument]] retains its unpaid forcing estimate.
