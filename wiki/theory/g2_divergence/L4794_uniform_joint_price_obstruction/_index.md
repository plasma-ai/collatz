---
name: theory/g2_divergence/L4794_uniform_joint_price_obstruction
title: "Shared-prefix obstruction to a uniform joint price"
desc: "For actual positive integer binary-tail cuts in one residue class, contact and source spacing force every common-order polynomial above the uniform absolute price."
tags: []
sources: []
id: L4794
statement: |
  Let a>b=2^t with a odd, t>=1, and let M be a positive odd integer.
  Let (y_n,e_n) be one infinite path of positive ordinary integers satisfying
  b y_(n+1)=a y_n+M e_n, with e_n in {0,1}. Select K+1 distinct cuts,
  K>=1, whose states y_i lie in one class modulo M. Put y_*=max y_i,
  A_i=a y_i, F_i(X)=sum_(j>=0) e_(i+j)X^j, and
  ell_ij=ord_X(F_i-F_j). Then v_2(y_i-y_j)=t ell_ij and
  M b^ell_ij<=|y_i-y_j|<y_*.
  For every nonzero integer polynomial P of X-degree d and Y-degree at
  most K with P(X,F_i) divisible by X^m at every selected cut,
  b^m<=b^d(y_*/M)^K. In particular the region
  a^d(a y_*+M)^K<b^m has zero formal kernel.
  If P has actual Y-degree K and coefficients c_hj, its absolute monomial
  price U_*=sum_(h,j)|c_hj|a^(d-h)b^h(a y_*)^j M^(K-j)
  satisfies U_*>b^m.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T17:07:03Z
updated: 2026-10-28T17:07:03Z
---

# Shared-prefix obstruction to a uniform joint price

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4794_uniform_joint_price_obstruction/_proof|_proof]]: Complete author proof with its exact hypotheses and limitations.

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
