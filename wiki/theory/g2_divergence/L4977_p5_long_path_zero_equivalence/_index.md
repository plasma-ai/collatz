---
name: theory/g2_divergence/L4977_p5_long_path_zero_equivalence
title: "Long refinement paths and the actual zero-pair mass"
desc: |
  Long refinement paths and the actual zero-pair mass.
tags: []
sources: []
id: L4977
statement: |
  For L4971's complete starred sets on b_j=floor(12(3/2)^(j-1)), B=b_J,
  let e_i(m) count their pairs with 4m dividing a-p, Psi=sum_(i!=j)e_i e_j,
  N_i count their literal intersections, and D_J=sum_(i!=j)N_i N_j.
  For m_0=4, m_(s+1)=q_s m_s, q_s in {9,27}, define
  E_T=sum_s(m_(s+1)/m_T)[Psi(m_(s+1))-Psi(m_s)/q_s]_+.
  Every path satisfies E_T>=D_J-(m_0/m_T)Psi(m_0). On the all-q9 path
  stopped at its first m_T>=2^(2B), E_T=D_J+O(J^2 2^(-B/18)).
  Consequently existence, for each J, of paths reaching at least
  2^ceil(19B/20) with E_T=o(J^2) is equivalent to D_J=o(J^2).
  No bound on D_J, P5 exclusion, or unrestricted-H2 bridge is asserted.
status: proved
tier: 0
depends_on: [L4958, L4967, L4971]
created: 2026-10-27T23:39:40Z
updated: 2026-10-27T23:39:40Z
---

# Long refinement paths and the actual zero-pair mass

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4977_p5_long_path_zero_equivalence/_proof|_proof]]: Long refinement paths and the actual zero-pair mass.

***

**Standing.** Author-recorded proof, tier 0. No independent review or
Lean warrant is asserted. The [proof](_proof.md) establishes only the stated
scope; P5 exclusion and L528 remain open.

**Dependency roles.** [[theory/g2_divergence/L4958_p5_matching_path_consumer/_index|L4958 supplies the ordinary mass exponent]]; [[theory/g2_divergence/L4967_p5_lacunary_selected_consumer/_index|L4967 supplies the admissible endpoint]]; [[theory/g2_divergence/L4971_p5_common_oldest_intervals/_index|L4971 supplies the complete starred sets]].

## Roadmap

The scoped proposition is complete. [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/cross_scale_counts/selected_zero/band_selection/complete_prefix/type_transfer/zero_fibre/_index|The full zero-count
argument]] retains the uniform arithmetic estimate and the separate
fixed-source H2 obligation.

**How to verify.** Read the proof and run [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/cross_scale_counts/selected_zero/band_selection/complete_prefix/type_transfer/zero_fibre/evidence/_index|the exact
finite evidence]]. The finite checks do not certify an asymptotic bound.
