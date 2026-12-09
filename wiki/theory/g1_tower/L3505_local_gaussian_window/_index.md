---
name: theory/g1_tower/L3505_local_gaussian_window
title: Local Gaussian windows with literal source cost
desc: Exact finite run windows give sign-certified affine sources, with the right endpoint, arbitrary prefix cost and full primitive content retained.
tags: []
sources: []
id: L3505
statement: |
  For an infinite run-gap word (d_j,g_j) of positive integers, let
  S_j=sum_(i<j)d_i, G_j=sum_(i<j)g_i and
  f(x)=1+sum_(j>=1)2^G_(j-1)(2^g_(j-1)-1)x^S_j.
  Suppose r>=m>=1, c>=1, d_(r+u)=d_r+cu for 1-m<=u<=m,
  and g_i=g>=1 for r-m<=i<=r+m-1. Set
  a_k=(-1)^k 2^(gk)x^(d_r k)[m;k]_(x^c),
  A=sum_(k=0)^m a_k, B=sum_(k=0)^m a_k f_(<=r-k),
  L=max_(0<=k<=m)(d_r k+c k(m-k)+S_(r-k)) and
  T=S_r+G_r+(m+1)d_r+gm. Then deg(A),deg(B)<=L and
  v2((Af-B)(2/p))=T for every odd integer p>=3.
  For q=2/3, delta=(1+2^g q^d_r)^m-1 and F_r=f_(<=r)(q),
  D_L(A)<=3^L(1+delta), D_L(B)<=3^L(1+delta)F_r, where
  D_L(P)=sum_i |P_i|2^i3^(L-i). If delta<1 then A(q),B(q)>0,
  and any nonnegative integer x_0 with f(q)=-x_0 in Q_2 satisfies
  x_0>=2^T/(3^L(1+delta))-F_r. The full gcd of 3^L A(q)
  and 3^L B(q) is odd.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T09:17:05Z
updated: 2026-12-09T08:08:24Z
---

# Local Gaussian windows with literal source cost

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3505_local_gaussian_window/_proof|_proof]]: Gaussian cancellation, a unique least dyadic term and a coefficientwise norm bound give the integer exclusion.

***

The [proof](_proof.md) is author-recorded at tier 0. It includes the
right endpoint needed for exact order. No automatic occurrence of such a
window in an arbitrary H1 word is asserted.

The [[research/spine_potential/g1_tower_kill_l527/nonlinear_values/compressed_sources/entropy_family|positive-entropy construction]] uses these sources to exclude
a specified family of H1 words with free shallow fillers. The
[[research/spine_potential/g1_tower_kill_l527/nonlinear_values/compressed_sources/evidence/_index|executable checks]] reconstruct arbitrary finite prefixes,
windows and tails and retain both offset signs and multiplier five.

## Roadmap

The stated local Gaussian run-window construction is closed at author standing (tier 0; no independent review or Lean formalization). Establishing occurrence of such windows or nonuniform transfer across arbitrary H1 words in [[research/spine_potential/g1_tower_kill_l527/nonlinear_values/compressed_sources/entropy_family|the compressed-sources construction]] remains open.
