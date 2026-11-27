---
name: theory/g1_tower/L3496_full_coefficient_norm
title: Full coefficient norm and aligned nonlinear squares
desc: |
  The literal numerator norm gives signed integer ceilings and a submultiplicative square operation with controlled primitive gain.
tags: []
sources: []
id: L3496
statement: |
  For odd p>=3, e in {1,-1}, theta=2/p, f an integer-coefficient formal power series, and alpha=-e f(theta)
  in Z_2, let nonzero evaluated polynomials R_i(Z)=p^L C_i(theta,Z) arise from
  C_i in Z[q,Z] with q-degree at most L and Z-degree at most D>=1.
  Define W_L(C)=sum_(j,k)|c_(j,k)|2^j p^(L-j), g_i=content(R_i),
  z_i=R_i/g_i, and G_i=2^k_i/(W_L(C_i)/g_i) for certified primitive orders k_i.
  Evaluation contracts this norm; it is submultiplicative with additive
  q-degrees. If alpha=N is one positive integer and R_i has no positive
  integer root, G_i<=N^D. If k_i=v2(z_i(alpha)) are exact and finite for
  i=1,2, scaling primitive lifts to equal orders and clearing denominators
  gives an integral sum-of-squares lift S of bidegree at most (2L,2D), with
  G_S>=2/(G_1^(-2)+G_2^(-2))>=min(G_1,G_2)^2. With lower-bound orders only,
  the first numerator is 1. S has no positive integer root when R_1,R_2
  have no common positive integer root. Contact O(q^(M+1)) of both C_i(q,-e f)
  becomes O(q^(2M+2)) for S. For C=sum (-e)^k A_k Z^k-B with
  B=[sum A_k f^k]_(0..L) and f coefficientwise nonnegative, W_L(C) is at most
  sum_k D_L(A_k)(1+F_L)^k, where F_L=sum_(n<=L)f_n theta^n and
  D_L(A)=sum_j |A_j|2^j p^(L-j).
status: proved
tier: 0
depends_on: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:53:10Z
---

# Full coefficient norm and aligned nonlinear squares

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3496_full_coefficient_norm/_proof|_proof]]: Exact norm, content, valuation and root accounting for actual polynomial lifts.

***

The [proof](_proof.md) establishes the statement at author-recorded tier 0.
No independent review or Lean proof is claimed.

The [[research/spine_potential/g1_tower_kill_l527/nonlinear_values/full_coefficient_norm/_index|full coefficient construction]] explains its role
in the conditional L527 argument. Its [[research/spine_potential/g1_tower_kill_l527/nonlinear_values/full_coefficient_norm/evidence/_index|exact evidence]]
reconstructs the finite witnesses and controls; it does not prove a cofinal
H1 supply theorem.

**Verification record.** The derivation and computational checks are
 author-recorded. Infinite conclusions rest on the mathematical proof.

## Roadmap

The stated theorem is proved at the recorded standing. The linked research
retains the separate open problem of economical certificates on arbitrary H1 words.
