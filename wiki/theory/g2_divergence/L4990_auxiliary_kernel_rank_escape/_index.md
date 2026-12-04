---
name: theory/g2_divergence/L4990_auxiliary_kernel_rank_escape
title: 'Rank and parity escape for auxiliary kernels'
desc: |
  Shifted odd minors prove two-dimensional evaluated image and a nonzero remainder criterion; uniform height remains open.
tags: []
sources: []
id: L4990
statement: |
  Use the binary-perturbed series and forms of L4986. For every even n>=4
  set ell=n/2,m=9n,d=n+1-ell and K=ker_Z A, where i=1,...,ell,j=0,...,n,
  E_ij=j(j+1)/2-ij+delta_(m+i-j)-delta_(m+i), lo_i=min_j E_ij,
  hi_i=max_j E_ij, A_ij=2^[3(E_ij-lo_i)]3^[2(hi_i-E_ij)].
  Extend these row definitions to i>=0. Then rank K=d and
  X -> (P_X(t),Q_X(t)) has rank two on K tensor Q. Its kernel equals
  (aS-b)K0 over Q, identifying X with sum X_j S^j, where
  a=3^(2m+7), b=2^(3m+10), and K0 consists of degree<=n-1 vectors
  killed by coefficient rows i=0,...,ell.
  Put Delta=3m+10 and K_Delta={X in K:A_(ell+1).X=0 mod 2^Delta}.
  Then [K:K_Delta]=2^Delta, and every X outside K_Delta satisfies
  v2(R_X(t))=3e_m+10m+(3m+10)(ell+1)+v2(A_(ell+1).X)<infinity.
  If lambda_d denotes the last sup-norm successive minimum of K,
  an odd-functional vector exists with norm<=max(1,d/2)lambda_d.
  A uniform bound lambda_d<=2^(eta*n^2+o(n^2)), eta<135-82log2(3),
  on a common unbounded order set implies L4989; neither bound is asserted.
status: proved
tier: 0
depends_on: [L4986]
created: 2026-10-28T05:10:00Z
updated: 2026-10-28T05:16:25Z
---

# Rank and parity escape for auxiliary kernels

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4990_auxiliary_kernel_rank_escape/_proof|_proof]]: Exact Toeplitz normalization, shifted odd minors and polynomial division give rank two and the escape criterion.

***

**Standing.** Author-recorded proof, tier 0. No independent review or Lean warrant is asserted.

**Dependency role.** [[theory/g2_divergence/L4986_p5_perturbed_auxiliary_forms/_index|L4986 supplies the series, auxiliary forms and integer norm consumer]]. The [proof](_proof.md) gives the matrix identities and all nonvanishing steps.

## Roadmap

The algebraic statement is complete at author standing. [[theory/g2_divergence/L4989_perturbed_two_image_bound/_index|L4989 retains the uniform small-image estimate]], and [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/arithmetic_precision/kernel_geometry/_index|the kernel-geometry sketch records the tested arithmetic repairs and their exact gaps]]. Neither a full P5 count nor an H2 bridge follows.

**How to verify.** Read the proof and run [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/arithmetic_precision/kernel_geometry/evidence/_index|the exact profile, evaluation and lattice checks at their finite scope]].
