---
name: theory/g2_divergence/L4333_double_root_exit_kernels
title: Double-root exit kernels and their first changed branch
desc: |
  Double-root exit kernels and their first changed branch.
tags: []
sources: []
id: L4333
statement: |
  Fix one ordinary positive ternary source z>=2 and three actual exits
  T_0<T_1<T_2. Write n_i=a_i*z+b_i=2^u_i*q_i, W_ij=a_i*b_j-a_j*b_i,
  p=(n_1*n_2*W_12,-n_0*n_2*W_02,n_0*n_1*W_01), h=gcd(p), w=p/h,
  and A=W_01*W_02*W_12/h. For the exact two-prefix square dictionary
  S_i=(a_i^2*z+2a_i*b_i,b_i^2), its raw mixture initially is
  F_0=(-A*z,A*z^2), A odd and nonzero, and its formal quadratic is
  sum w_i*(a_i*X+b_i)^2=A*(X-z)^2. Put k_i=u_i-T_i, k=min k_i.
  The same original weights shifted by j give F_j=F_0 for all 0<=j<k.
  At j=k, with I={i:k_i=k} and c_i=-n_i-b_i*z_(T_i),
  F_k=F_0+sum_(i in I) w_i*c_i*(2a_i,2b_i+2^u_i).
  Its full content has dyadic valuation v2(z). If I is a singleton,
  this is the first nonzero evaluated shift, with primitive precision
  u_1+u_2-u_0 for I={0} and u_2 for I={1} or {2}.
  Nonvanishing is not asserted for multiple minimizers: the positive
  cycle z=2 with exits (1,3,5) has w=(192,-28,1), A=189 and every
  shifted evaluation zero despite a genuine initial polynomial.
status: proved
tier: 0
depends_on: [L4324]
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T08:19:05Z
---

# Double-root exit kernels and their first changed branch

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4333_double_root_exit_kernels/_proof|_proof]]: Exact argument, hypotheses, integrality and control scope.

***

**Standing.** Author-recorded argument, tier 0. No independent review,
grading or Lean verification is asserted.

**Dependency role.** [[theory/g2_divergence/L4324_moving_exit_square_content/_index|L4324 supplies actual primitive exits and their prefix representation]]. The double-root, transport and nonvanishing calculations are proved here.

**How to verify.** Read [the proof](_proof.md) and run
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/relation_cosets/balanced_forks/costed_completion/joint_banks/charged_transport/moving_banks/evidence/_index|the source-reconstructing evidence]].
The finite checks do not replace the proof of the universal statement.

## Roadmap

The stated result is closed at author standing. It supplies a calculation or
a scoped obstruction for [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/relation_cosets/balanced_forks/costed_completion/joint_banks/charged_transport/moving_banks/_index|the moving-bank sketch]]. It does not
force a useful-height certificate on an arbitrary divergent positive orbit
and does not settle [[theory/spine_potential/L528_g2_prime_top_density_kill/_index|L528]].
