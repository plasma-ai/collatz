---
name: theory/g2_divergence/L11084_finite_source_flatness
title: "Finite source flatness and transported pins"
desc: "Finite source flatness and transported pins. Exact scope and author standing."
tags: []
sources: []
id: L11084
statement: |
  Let a>b>=2 be coprime positive integers, M>0, W a binary word of
  length ell=h+K+1, h,K>=0. For B in Z[X] of degree at most h with
  (BW)_k=0 for h<k<ell, set A=(BW)_{<=h}, q=a^h B(b/a),
  p=a^h A(b/a), Q=(||B||_1+|B(1)|)/2, c=M/(a-b).
  Every positive integral realization b*y_(j+1)=a*y_j+M*W_j
  of this whole word has integer u=(a*y_0*q+M*p)/b^ell and
  |u|<=xi_W*a*|q|/b^ell+c*Q/a^K, where
  xi_W=y_0+(M/a)*sum_(j<ell)W_j*(b/a)^j.
  Consequently all pairs with this price at an upper bound Xi for xi_W
  strictly below one lie on a*y_0*q+M*p=0. Two nonproportional such
  pairs exclude the bounded realizer. At shift n the pair in original
  source coordinates is (a^n*q_n,b^n*p_n+a*C_n*q_n), with
  C_n=sum_(j<n)a^(n-1-j)b^j*e_j. Positivity of a higher-difference
  face does not force its pin -M*p/(a*q) to be a nonpositive or
  nonintegral number.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T11:00:56Z
---

# Finite source flatness and transported pins

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L11084_finite_source_flatness/_proof|_proof]]: Complete argument, controls and exact limitations.

***

**Standing.** Complete author argument, tier 0. No independent review or
Lean warrant is claimed. This result does not settle L528 or any whole
literal language.

Read the [complete argument](_proof.md). The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/power_banks/common_slope/positive_approximants/polynomial_selection/balanced_auxiliaries/weighted_content/selected_source_price/evidence/_index|shared evidence reconstructs the exact finite witnesses and source prices]].
The written argument, rather than finite enumeration, carries the universal
and limiting deductions.

**Research role.** The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/power_banks/common_slope/positive_approximants/polynomial_selection/balanced_auxiliaries/weighted_content/selected_source_price/_index|selected-source sketch retains the missing nonzero quotient price and unrestricted-H2 bridge]].

## Roadmap

The stated result is closed at author standing. The general ordinary-source
supplier remains open.
