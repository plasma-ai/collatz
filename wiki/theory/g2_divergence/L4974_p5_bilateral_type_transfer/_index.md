---
name: theory/g2_divergence/L4974_p5_bilateral_type_transfer
title: "Bilateral full-type lattice-path transfer"
desc: |
  L4974: Every word order is summed by an exact two-dimensional character recurrence, paired with its literal past or future window.
tags: []
sources: []
id: L4974
statement: |
  Fix full backward counts A,B, J=3A+4B,K=2A+3B,M=2^(J+4).
  At prefix counts a,b set j=3a+4b,k=2a+3b and
  c(a,b)=2^(J-j-1)3^k. Every full word satisfies C_w=sum c(a,b)
  over its proper backward prefixes. Thus its character sum over all
  remaining orders obeys Z(a,b)=chi_xi(-3^(-K)c(a,b))
  times (Z(a+1,b)+Z(a,b+1)), omitting exhausted counts, with terminal
  value1 or the appropriate frozen-last-letter boundary.
  A prescribed prefix contributes chi_xi(-2^(J-J_pi)C_pi3^(-K));
  restricting the next edge defines G_(pi,tau,d)(xi).
  For tau=(A,B,last) with K-last<K_b<=K and the periodized window
  H_tau(y)=1_(y in I*,y>=4)1_(last!=2 or3 does not divide y),
  W_(tau,pi,r,d)=M^(-1)sum_xi Hhat_tau(xi)
  chi_xi(2^J r3^(-K))G_(pi,tau,d)(xi).
  The analogous formula gives each exact future coefficient: for a reversed
  future word with total L,O and carry E, terminal residue eta gives
  a=(2^L eta-E)3^(-O) mod2^(L+4); the window retains the original interior
  band, current residue r and selected ternary residue rho modulo3^s.
  Sum all types, terminal residues and first reversed letters d satisfying
  L-(d+1)<L_b<=L. These formulas count ordinary integers once, keep every
  affine carry, and require O((A+1)(B+1)) states per past type and character.
  They assert no polynomial complexity for the entire frequency sum and no
  uniform cancellation estimate.
status: proved
tier: 0
depends_on: [L4971, L4969]
created: 2026-10-27T22:06:32Z
updated: 2026-10-27T22:06:32Z
---

# Bilateral full-type lattice-path transfer

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4974_p5_bilateral_type_transfer/_proof|_proof]]: Every word order is summed by an exact two-dimensional character recurrence, paired with its literal past or future window.

***

**Standing.** Author-recorded proof, tier 0. No independent review or Lean warrant is asserted.

**Dependency roles.** [[theory/g2_divergence/L4971_p5_common_oldest_intervals/_index|L4971 makes the oldest interval independent of word order and proves the binary lift interpretation]]; [[theory/g2_divergence/L4969_p5_complete_prefix_factorization/_index|L4969 gives the canonical full-prefix weights and selected future coefficients to be represented]].



The [proof](_proof.md) supplies the stated result. [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/cross_scale_counts/selected_zero/band_selection/complete_prefix/type_transfer/_index|The research argument distinguishes its use from the open uniform estimate]].

## Roadmap

The representation is complete at author standing. [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/cross_scale_counts/selected_zero/band_selection/complete_prefix/type_transfer/_index|The open task is a signed interval-weighted estimate coupled to the actual future coefficients]].

**How to verify.** Read the proof and run [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/cross_scale_counts/selected_zero/band_selection/complete_prefix/type_transfer/evidence/_index|the corpus-local finite evidence]]. Finite checks do not prove an asymptotic count.
