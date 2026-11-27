---
name: theory/g2_divergence/L4332_saturated_overlap_precision
title: Full content and charged precision in saturated overlap kernels
desc: |
  Full content and charged precision in saturated overlap kernels.
tags: []
sources: []
id: L4332
statement: |
  Let C be a full-row-rank integer m-by-n constraint matrix, 1<=m<n,
  and R a two-row integer output matrix with rows f,g. Let delta(C) denote the positive
  gcd of its maximal minors. Column Bezout operations give a unimodular
  U with CU=[H 0]; its last n-m columns K form a saturated basis of ker_Z C.
  If n=m+1, signed maximal minors p_i give the primitive generator
  w=p/delta(C); the complete output is, up to common sign,
  (det[C;f],det[C;g])/delta(C). When the output is nonzero, its full
  content and primitive height follow by the coordinate gcd.
  If n=m+2 and G=RK has rank two, then
  |det G|=delta([C;f;g])/delta(C) and its first Smith invariant is
  d1=gcd(delta([C;f]),delta([C;g]))/delta(C).
  With PGQ=diag(d1,d2), x!=0, c=gcd(x)>0, x=c*x_prim and
  u=Q^(-1)*x_prim, its complete
  individual content is content(Gx)=c*d1*gcd(u_1,d2/d1).
  For positive rational original-coordinate prices rho_i, two integer
  linear guards nonzero on ker_Z C and an integer linear evaluation
  functional e nonzero there, for every integer N>=0 the minimum
  sum rho_i*|w_i| over w=Kx with e(w)=0 modulo 2^N and both guards
  nonzero is computable by the finite two-dimensional lattice and convex
  breakpoint procedure in the proof, when dim ker_Z C=2 and e is nonzero.
  These minimum prices are nondecreasing with N. The algorithm optimizes
  required raw precision and price, not primitive Q among all budgeted rows.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T08:19:05Z
---

# Full content and charged precision in saturated overlap kernels

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4332_saturated_overlap_precision/_proof|_proof]]: Exact argument, hypotheses, integrality and control scope.

***

**Standing.** Author-recorded argument, tier 0. No independent review,
grading or Lean verification is asserted.

**Dependency role.** The integer-kernel, determinant, Smith and convex arguments are proved here. [[theory/g2_divergence/L4329_common_exit_square_residual/_index|L4329 supplies one application dictionary]], not a premise of the general linear-algebra statement.

**How to verify.** Read [the proof](_proof.md) and run
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/relation_cosets/balanced_forks/costed_completion/joint_banks/charged_transport/moving_banks/evidence/_index|the source-reconstructing evidence]].
The finite checks do not replace the proof of the universal statement.

## Roadmap

The stated result is closed at author standing. It supplies a calculation or
a scoped obstruction for [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/relation_cosets/balanced_forks/costed_completion/joint_banks/charged_transport/moving_banks/_index|the moving-bank sketch]]. It does not
force a useful-height certificate on an arbitrary divergent positive orbit
and does not settle [[theory/spine_potential/L528_g2_prime_top_density_kill/_index|L528]].
