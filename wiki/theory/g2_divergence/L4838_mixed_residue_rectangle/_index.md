---
name: theory/g2_divergence/L4838_mixed_residue_rectangle
title: "Mixed residue cells and a permanent endpoint correction"
desc: "Commuting spatial root averages yield exact signed covariance formulas, a finite residue rectangle and an endpoint cost independent of its number of cells."
tags: []
sources: []
id: L4838
statement: |
  Let a be 3 or 5, Q=sum_(t<N)s^(t+1)u^y_t with integer y_t,
  Y=|Q|^2, and C_q the spatial average over q-th roots of unity.
  For lambda>0 write H(q)=integral log(1+lambda C_qY) and
  W(q)=integral lambda C_qY/(1+lambda C_qY). For q=2^i a^j,
  I_ij=H(q)+H(2aq)-H(2q)-H(aq) and
  J_ij=W(q)+W(2aq)-W(2q)-W(aq) have the exact finite-fiber
  covariance formulas in the proof, with their original conditional
  denominators. Summing over i<L,j<M gives the corresponding four-corner
  rectangle identity. When 2^L and a^M exceed the spatial width,
  the last three corners have the same time-only density; if all y_t
  are distinct they equal the constant N.
  For an exact original prefix with Q_N=F_N+s^N u^(x_N)-u^n,
  every modulus satisfies |W_Q(q)-W_F(q)|<=2 sqrt(lambda).
  For a rectangle resolving both polynomials its signed payment
  P=W(2^L)+W(a^M)-W(2^L a^M)-W(1) therefore changes by at most
  8 sqrt(lambda), or 2 sqrt(lambda) when x_0,...,x_N are distinct.
  In the distinct case the endpoint correction summed over lambda=4^(-r),
  r>=r0, has absolute value at most 4*2^(-r0); its changes across any
  successive source windows telescope to at most 8*2^(-r0).
  No sign or cumulative interior-payment estimate is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T23:19:21Z
updated: 2026-10-27T23:23:38Z
---

# Mixed residue cells and a permanent endpoint correction

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4838_mixed_residue_rectangle/_proof|_proof]]: Author proof of L4838: Commuting spatial root averages yield exact signed covariance formulas, a finite residue rectangle and an endpoint cost independent of its number of cells.

***

**Standing.** Author-recorded proof, tier 0. The identities are finite and preserve the original time and spatial phases. The Chinese remainder decomposition below is within one finite root fiber; it does not replace the orbit by independent phases.

The proof includes exact coefficient-packet forcing, both parity cases of source-pair transport, and the weak-density curvature with explicit remainders. [[theory/g2_divergence/L4839_residue_fiber_nonpositivity/_index|A positive fiber on source 27]] and [[theory/g2_divergence/L4840_integrated_residue_nonpositivity/_index|a positive integrated forcing-failing control]] prevent assigning a free sign to the mixed covariance.

The [[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/mixed_correlation/phase_bank/source_budget/signed_tail/conditional_products/carry_residue/_index|research argument states the still-open permanent interior payment, including scale and residue births]]. The [[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/mixed_correlation/phase_bank/source_budget/signed_tail/conditional_products/carry_residue/evidence/_index|evidence reconstructs packets, transport, corner resolutions and the signed witnesses]]. These identities apply to five as well; a sufficient arithmetic distinction has not been proved.

## Roadmap

The stated identities and permanent endpoint correction are proved at author standing. The weighted interior reset covariance still needs an original-source bound. [[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/mixed_correlation/phase_bank/source_budget/signed_tail/conditional_products/carry_residue/_index|The signed residue construction states the remaining payment and its controls]].
