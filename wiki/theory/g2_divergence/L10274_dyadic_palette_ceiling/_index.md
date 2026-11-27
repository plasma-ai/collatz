---
name: theory/g2_divergence/L10274_dyadic_palette_ceiling
title: Source ceiling for the generic dyadic collision guarantee
desc: Enlarging the dyadic palette still gives a generic residue-collision quality guarantee below two thirds of the original source.
tags: []
sources: []
id: L10274
statement: |
  Fix an odd positive integer n and J>=2 distinct odd states
  X_i=T^N_i(n), with 1<=N_1<...<N_J and actual prefix rows
  2^N_i*X_i=3^s_i*n+C_i. Let B>=0 and R>=1 be integers with
  R<=min s_i, B<2*3^(R-1), and J*(B+1)>2*3^(R-1).
  There are distinct cuts i<j and integers 0<=k_i,k_j<=B
  whose residues 2^k_i*X_i and 2^k_j*X_j agree modulo 3^R.
  Their weight d=N_j-N_i+k_i-k_j gives rho>=R in L4913.
  If its evaluation is nonzero, its primitive quality is at least
  G=3^R/(H*P*(1+2^B)), where H=1+max C_i/3^s_i and
  P=max 3^s_i/2^N_i. Always
  G<n*J/(2*J-1)<=2*n/3. This bounds the generic guarantee G,
  not the actual quality of exceptional collisions.
status: proved
tier: 0
depends_on: [L4913]
created: 2026-10-28T04:45:00Z
updated: 2026-10-28T05:00:54Z
---

# Source ceiling for the generic dyadic collision guarantee

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L10274_dyadic_palette_ceiling/_proof|_proof]]: Complete author argument at the stated parameter range.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) is complete at the stated scope; no independent examination or formal verification is asserted.

**Dependency.** [[theory/g2_divergence/L4913_original_pair_content/_index|L4913]] supplies the actual-prefix notation and complete pair content used in this statement and proof.

**Role.** This decides against obtaining an unbounded same-source rate from this counting argument alone. Extra arithmetic content or dyadic valuation is not bounded by the conclusion.

**How to verify.** Read the proof and replay the [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/original_pair_selection/evidence/_index|exact finite checks]]. The computations test the specified finite domains and witnesses; the universal conclusion rests on the argument.

## Roadmap

The stated proposition is complete at author standing. The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/original_pair_selection/_index|original-pair construction]] still lacks a source-specific, unbounded same-row quality rate. This result supplies no proof of L528.
