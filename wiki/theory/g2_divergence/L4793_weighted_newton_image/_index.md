---
name: theory/g2_divergence/L4793_weighted_newton_image
title: "Weighted Newton module and exact joint evaluation image"
desc: "For binary tails and unequal orders, weighted Newton generators give the full formal module and the exact evaluation lattice once the X-degree reaches the maximum order."
tags: []
sources: []
id: L4793
statement: |
  Let a be a positive odd integer, b=2^t with t>=1, and let F_0,...,F_K
  be pairwise distinct formal power series with coefficients in {0,1}.
  Set ell_ij=ord_X(F_i-F_j), choose positive integers m_i, and L=max m_i.
  Recursively select a remaining index sigma_k maximizing
  m_i-sum_(j previously selected) ell_ij; put mu_k equal to the positive
  part of that maximum. The polynomials
  X^mu_k product_(j previously selected)(Y-F_j(X)), k=0,...,K,
  are a Z⟦X⟧-basis of the module of P of Y-degree at most K for which
  P(X,F_i(X)) is divisible by X^m_i for every i.
  Let theta_i=F_i(b/a) in Z_2. For every d>=L, the image of the integer
  polynomials in this module with X-degree at most d under
  Phi_d(P)=(a^d P_0(b/a),...,a^d P_K(b/a)) is precisely
  Lambda={p in Z^(K+1): sum_j p_j theta_i^j belongs to b^m_i Z_2 for all i}.
  Its index in Z^(K+1) is b^(sum_k mu_k).
status: proved
tier: 0
depends_on: []
created: 2026-10-28T17:07:03Z
updated: 2026-10-28T17:07:03Z
---

# Weighted Newton module and exact joint evaluation image

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4793_weighted_newton_image/_proof|_proof]]: Complete author proof with its exact hypotheses and limitations.

***

**Standing.** Complete author argument by Plasma AI, tier 0. No independent
review or Lean warrant is claimed. The [proof](_proof.md) gives all deductions.

**Research role.** [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/power_banks/common_slope/positive_approximants/polynomial_selection/balanced_auxiliaries/joint_interpolation|The joint interpolation analysis]]
uses this result to separate the exact algebra from the open coefficient and
ordinary-source exclusion obligations. It does not settle GE_bin or L528.

**How to verify.** Read the complete proof and its scope. The research page
links the finite exact evidence, which is not an asymptotic proof.

## Roadmap

The stated result is established at author standing. Its use in exclusion
still requires the additional hypotheses named in the proof and research page.
