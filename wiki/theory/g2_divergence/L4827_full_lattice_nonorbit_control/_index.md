---
name: theory/g2_divergence/L4827_full_lattice_nonorbit_control
title: "A fixed-source full-lattice control still lacks exact forcing"
desc: "A single height-controlled non-orbit has a full shallow return lattice and divergent original and successor logarithmic masses."
tags: []
sources: []
id: L4827
statement: |
  Define one positive integer tape by the 19-state prefix
  (1,1,2,1,1,2,1,1,2,3,5,6,9,13,17,25,37,53,77)
  and x_(19+j)=4(j+5)^2+1 for j>=0. Its source is n=1, all depths
  v2(x_t+1) are at most two, and every tail time is full pd of depth one.
  It satisfies 2(x_(t+1)+1)<=3(x_t+1) for every t. At cut six, full-pd
  starts 0,3 supply (1,0) and starts 1,4 supply (1,1), so its original
  shallow return frequencies generate Z^2.
  Let F_N=sum_(t<N)s^t u^(x_t) and Q_N=sum_(t<N)s^(t+1)u^(T(x_t)),
  where T is the actual positive shortcut 3x+1 map. For every N>=1,
  both logarithmic masses are at least log(1+N)/21 and tend to infinity.
  The tape fails exact forcing already at 1 -> 1, since T(1)=2.
  It refutes a mass supplier using only source bits, full shallow membership,
  the ternary height bound and full phase-lattice generation, even with
  arbitrary polynomial degree; it is not an orbit counterexample to L528.
status: proved
tier: 0
depends_on: [L4823, L4824, L4807, L4820]
created: 2026-10-27T19:11:37Z
updated: 2026-10-27T19:16:50Z
---

# A fixed-source full-lattice control still lacks exact forcing

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4827_full_lattice_nonorbit_control/_proof|_proof]]: Author proof of L4827: A single height-controlled non-orbit has a full shallow return lattice and divergent original and successor logarithmic masses.

***

**Standing.** Author-recorded proof, tier 0. No independent examination or formal verification is claimed.


[[theory/g2_divergence/L4823_lag_collision_price_and_finite_lifts/_index|L4823 supplies the fourth-moment mass price used for both polynomials]]. The [proof](_proof.md) derives the all-N estimate from the explicit quadratic tail, not from finite numerical extrapolation.

For the explicit failure of the signed-tail allowance, [[theory/g2_divergence/L4824_signed_scale_tail_and_periodic_payment/_index|L4824 supplies the scale-sum implication]] and [[theory/g2_divergence/L4820_positive_scale_dissipation_budget/_index|L4820 specifies the deeper cutoff]]. [[theory/g2_divergence/L4807_positive_mixed_filter_budget/_index|L4807 supplies the variational mass inequality]], applied directly to the actual T-applied polynomial without an endpoint comparison for a non-orbit.

This control retains one ordinary initial monomial and all literal shallow restrictions. Its precise missing premise is the original successor equation. Computing Q_N by applying T to each x_t makes that failure visible rather than silently relabeling the tail as an orbit.


The [[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/mixed_correlation/phase_bank/source_budget/signed_tail/evidence/_index|shared exact evidence]] rebuilds the finite inputs and checks the stated identities. It does not infer an infinite supplier from finite successes.

## Roadmap

The [[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/mixed_correlation/phase_bank/source_budget/signed_tail/_index|signed-tail and joint-product sketch]] states the remaining fixed-source arithmetic link toward L528.
