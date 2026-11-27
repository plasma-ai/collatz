---
name: theory/g1_tower/L12554_first_binary_source_character
title: The first nonzero binary layer of the full normal source image
desc: |
  The full normal source image supplies a cofinally present binary character, an exact finite determination rule and a stronger ordinary integer consumer.
tags: []
sources: []
id: L12554
statement: |
  For m>=3, rho=2/3, N=2m-2 and an integral series F, let Lambda_m
  be the normal quadratic lattice with deg P0<=m-1, deg P1,P2<=m-2 and
  A(z,F)=O(z^N). Put v=F(rho) in Z_2 and J_m(A)=3^(m-1)A(rho,v).
  At each nonzero-image order define k_m=min_(J_m(A)!=0) v2(J_m(A)).
  Then chi_m(A)=2^(-k_m)J_m(A) mod 2 is a nontrivial character of the
  entire lattice. Such orders are cofinal if F is nonrational. For a
  complete literal series c_k=2^(E_<(k)+r_k)-2^(E_<(k)), k_m is at least
  N+E_<(ceil(m/2)) and at least the coefficientwise bound
  D_m=min_(j=1,2;0<=a<=m-2;a+k>=N)(a+k+v2([z^k]F^j)).
  A complete literal prefix of length L determines chi_m whenever the
  minimum valuation computed from its value modulo 2^K is less than K,
  where K<=L+E_<(L). With a_l=[z^l]A(z,F), chi_m is also the reduction
  modulo 2 of 2^(-k_m)sum_(l=N..k_m)a_l 2^l 3^(k_m-l).
  For one actual positive source v=-C, every escaping A obeys
  2^k_m<=|J_m(A)|<=3^(m-1)C^2||A||_w. No selected price is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T15:00:44Z
---

# The first nonzero binary layer of the full normal source image

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L12554_first_binary_source_character/_proof|_proof]]: Literal valuation, full-image filtration, finite determination and the complete escaped jet yield a stronger integer consumer while selection remains open.

***

The [proof](_proof.md) states the complete conventions and limitations.
This result supplies the corresponding held link in
[[research/spine_potential/g1_tower_kill_l527/selected_quadratic_characters/_index|the selected-quadratic L527 sketch]].

**Standing.** Author-recorded proof, tier 0. No independent examination or
formal verification is claimed. L527 and its cofinal selected-price
supplier remain open.

**How to verify.** Read the exact statement and [proof](_proof.md).
The finite illustrations are checked by
[[theory/g1_tower/L12557_selected_quadratic_certificates/_index|L12557's full replay]];
those finite checks do not establish the general theorem or its open cofinal extension.

## Roadmap

The source-image character and consumer are closed at author standing. The cofinal first-layer price, or unbounded normalized precision-to-price ratio on actual H1, remains open.
