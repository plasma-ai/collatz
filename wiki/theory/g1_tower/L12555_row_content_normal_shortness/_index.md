---
name: theory/g1_tower/L12555_row_content_normal_shortness
title: Homogeneous normal shortness with all row contents paid
desc: |
  An exact box count includes every high-row content and the complete head reconstruction; it supplies homogeneous shortness without source selection.
tags: []
sources: []
id: L12555
statement: |
  Let m>=3, rho=2/3, N=2m-2, U=2m-2, R=m-2 and
  Delta=(m-1)(m-2)/2. Let the formal series F have nonnegative integer coefficients.
  Write f_j(k)=[z^k]F^j for j=1,2, and let B>=1 bound both sums
  sum_(k<N)f_j(k)rho^k. Suppose every row ell=m,...,2m-3 of the matrix
  (f_j(ell-a))_(ell;(j,a)), j=1,2, 0<=a<=m-2, is nonzero and has
  positive content g_ell. Put G=product_ell g_ell and
  H=ceil(2(U+1)B max(1,(rho^(-Delta)/G)^(1/m))). There exists a
  nonzero integral A=P0+P1 X+P2 X^2 with deg P0<=m-1,
  deg P1,P2<=m-2, A(z,F)=O(z^N) and ||A||_w<=(1+B)UH.
  Thus its logarithmic price is at most
  max(0,(log2(3)-1)Delta/m-sum_ell log2(g_ell)/m)+O(log m+log B),
  with an absolute implied constant. This is a homogeneous existence
  statement and imposes no nonzero source evaluation.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T15:00:44Z
---

# Homogeneous normal shortness with all row contents paid

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L12555_row_content_normal_shortness/_proof|_proof]]: A complete integer box count gains every row content and pays P0; no source escape follows from the homogeneous saving.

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

The complete row-content count is closed at author standing. Selecting an escaping representative at the same affordable orders remains open.
