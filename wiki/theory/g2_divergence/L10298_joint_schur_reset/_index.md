---
name: theory/g2_divergence/L10298_joint_schur_reset
title: "Joint endpoint Schur reset with scalar-compatible finite covers"
desc: "Finite time Schur elimination retains both mixed evaluations, the complete changing weight and the original head; cyclic covers preserve scalar compatibility."
tags: []
sources: []
id: L10298
statement: |
  Let x_t=T_(a,c)^t(n), where n is a positive ordinary integer, a>=3 is odd
  and c is -1 or 1. Set sigma(x)=v^(x/2) for even x and phi w^((x-1)/2)
  for odd x. Its restrictions to (v,w,phi)=(u^2,u^2,u) and
  (u,u^a,u^((a+c)/2)) are u^x and u^(T_(a,c)x). For
  integers N>=1 and p>=0, set
  beta_N=1+|sum_(t<N)s^t sigma(x_t)|^2+|sum_(t<N)s^t|^2. Its time Gram
  G_(N,p) is positive definite and its normalized prediction error is the
  Schur complement epsilon=det G_(N,p)/det G_(N,p-1). These pointwise
  identities survive either restriction. After native restriction,
  G_new=G_shift+Q with q_0=2 and q_l=1+u^(x_l-n) for 1<=l<=N.
  If h is the old normalized minimizer, D_new the nonconstant block and
  r=(G_new h)_rest, then epsilon_new=epsilon_shift+h*Qh-r*D_new^(-1)r.
  For each integer m>=1 and cyclic unitary C_m(u)^m=uI, the same
  construction has a block Schur complement E whose optimizer commutes with C_m(u),
  det E=product_(t^m=u)epsilon(t), and
  (1/m) integral log det E=integral log epsilon.
  For each fixed N its limit as prediction order p tends to infinity is
  W_N=integral log(1+|F_N|^2+|D_N|^2). No uniform bound in N is asserted.
status: proved
tier: 0
depends_on: [L10294, L10292, L10293]
created: 2026-10-28T22:53:06Z
updated: 2026-10-28T22:58:25Z
---

# Joint endpoint Schur reset with scalar-compatible finite covers

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L10298_joint_schur_reset/_proof|_proof]]: Finite time Schur elimination retains both mixed evaluations, the complete changing weight and the original head; cyclic covers preserve scalar compatibility.

***

**Standing.** Author-recorded proof, tier 0. No independent examination or
formal verification is asserted.

Read the [argument](_proof.md) for the complete statement, proof and limits.

## How to verify

Read the argument and run the [[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/mixed_correlation/phase_bank/source_budget/signed_tail/conditional_products/carry_residue/source_corrections/endpoint_curvature/mixed_roots/signed_transport/evidence/_index|shared evidence]].
The finite tests supplement the proof; they do not establish an infinite
original-source mass bound.

## Roadmap

The stated result is complete at author scope. Its role and the remaining
quantitative gap are in the [[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/mixed_correlation/phase_bank/source_budget/signed_tail/conditional_products/carry_residue/source_corrections/endpoint_curvature/mixed_roots/signed_transport/joint_schur/_index|joint Schur sketch]].
Neither L528 nor any of the three full ordinary infinite block exclusions
is proved here.
