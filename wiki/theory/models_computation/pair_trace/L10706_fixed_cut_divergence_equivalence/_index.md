---
name: theory/models_computation/pair_trace/L10706_fixed_cut_divergence_equivalence
desc: "Fixed finite center-cut bounds are equivalent to excluding divergence, using the finite-prefix reciprocal bound."
tags: []
sources: []
id: L10706
statement: |
  For the positive shortcut map let x_n(j)=T^n(j), lambda_n(j)=3^o_n(j)/2^n,
  theta_n(j)=x_n(j)/lambda_n(j), and A_n(z)=sum over positive j=2 mod3
  of lambda_n(j)^(1/4) times the indicator theta_n(j)<=z. Using L6000,
  the following are equivalent: every positive integer orbit is bounded;
  for every fixed finite z>0, A_n(z) eventually vanishes; and for every
  fixed finite z>0, sup_n A_n(z) is finite. Integer z suffice.
  At a fixed cut A_(n+1)=kappa A_n+d(O_n-E_n)-a X_n, with the weights
  and exiting odd mass defined in the proof. Pointwise contraction fails
  at z=44,n=6 despite zero exiting mass, with exact excess polynomial
  2P_7(c)-(1+c)P_6(c)=c^4(c-1)^2, c=3^(1/4).
  No universal fixed-cut bound or exclusion of divergence is asserted.
status: proved
tier: 0
depends_on: [L6000]
created: 2026-10-28T21:47:53Z
updated: 2026-10-28T21:47:53Z
---

# theory/models_computation/pair_trace/L10706_fixed_cut_divergence_equivalence

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L10706_fixed_cut_divergence_equivalence/_proof|_proof]]: Finite centers on unbounded orbits give the fixed-cut equivalence; an exact polynomial refutes one-step contraction.

***

[The proof](_proof.md) gives the equivalence and the zero-exit counterexample.
**Dependency roles.** [[theory/models_computation/pair_trace/L6000_finite_prefix_reciprocal_bound/_index|L6000 bounds the reciprocal sum on nonrepeating finite prefixes]], which yields a finite limiting center on an unbounded integer orbit.

## Standing and verification

Author-recorded, tier 0; no independent review or Lean verification is asserted.
[[research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/ordered_transport/pair_energy/phase_density/anchored_current/finite_cut/evidence/_index|The exact finite checks]] reproduce the masks, polynomial witness and original-source interfaces.

## Roadmap

[[research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/ordered_transport/pair_energy/phase_density/anchored_current/finite_cut/_index|The fixed-cut argument]] leaves the signed time estimate open. This is an equivalent reformulation of L529, not a strictly weaker keystone.
