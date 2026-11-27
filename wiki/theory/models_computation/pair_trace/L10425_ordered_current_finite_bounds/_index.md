---
name: theory/models_computation/pair_trace/L10425_ordered_current_finite_bounds
desc: "Exact finite currents certify zero common primitive excess and a strict two-step cancellation gain."
tags: []
sources: []
id: L10425
statement: |
  Define A_n=sum_{k<n}tau_{n,k}[N(eta_{n,k})-log(3)/2]_+ on the
  actual root tree, with tau_{n,k}=Pr(Bin(n,1/7)>k).
  Then A_n=0 for every 1<=n<=16.
  Depth 16 has 65536 words and 36397 distinct terminal (r,q) states.
  The separate odd-count Abel and hinge budgets F_16^sep and G_16^sep
  of the linked primitive construction satisfy
  9/20<F_16^sep<53/100 and 37/100<G_16^sep<451/1000, while V_16=0.
  With B_n and Phi_n of L10422,
  B_12<1/100 and kappa Phi_12+Phi_13>23/1000.
  No all-depth forcing bound follows from these finite assertions.
status: proved
tier: 0
depends_on: [L10419, L10422]
created: 2026-10-28T12:30:00Z
updated: 2026-10-28T12:52:28Z
---

# theory/models_computation/pair_trace/L10425_ordered_current_finite_bounds

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L10425_ordered_current_finite_bounds/_proof|_proof]]: Exact finite endpoint enumeration certifies the stated primitive and block bounds.

***

These finite tests distinguish separate positive primitive bounds from complete endpoint cancellation.

**Dependency roles.** [[theory/models_computation/pair_trace/L10419_harmonic_current_transport/_index|L10419 defines the complete marked primitive]]; [[theory/models_computation/pair_trace/L10422_coalesced_forcing_transport/_index|L10422 defines the one- and two-step currents]].

The [proof](_proof.md) gives the argument.

## Verification

Author-recorded, tier 0. No independent review or Lean verification is asserted. [[research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/ordered_transport/evidence/_index|The executable evidence]] states its exact finite coverage; it does not replace the all-depth proof.

## Roadmap

The stated result is closed at author standing. [[research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/ordered_transport/_index|The consuming argument]] retains its unpaid forcing estimate.
