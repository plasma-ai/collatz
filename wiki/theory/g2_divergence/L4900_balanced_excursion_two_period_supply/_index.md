---
name: theory/g2_divergence/L4900_balanced_excursion_two_period_supply
title: Balanced excursion tapes have an aligned two-period supplier
desc: Variable numbers of repeated deep blocks admit primitive original-seed certificates of
  unbounded surplus, despite quadratic prefix time.
tags: []
sources: []
id: L4900
statement: Let beta=log_2(3), D_j=j+8, r_j=D_j+1 and let (k_j) be any sequence of positive integers.
  Put o_j=k_j D_j+2r_j, b_j=k_j(D_j+1)+3r_j and e_j=floor((o_j+1)beta)-b_j-2. The infinite shortcut-parity
  tape obtained by concatenating W_j=(1^D_j 0)^k_j (110)^r_j 0^e_j is non-eventually-periodic,
  satisfies H2 with depth-two pd anchors and satisfies DIV*. Its two-adic z=x+1 seed is irrational.
  More precisely, the two original-seed periodic-continuation families defined in the proof
  have a subsequence of primitive pairs (A_j,B_j), each nonzero at that same seed with exact
  dyadic valuation M_j, for which M_j-log_2(|A_j|+|B_j|) tends to infinity. The first family
  continues 110 at its shallow cut; the second continues 1^D_j 0 at the stage start. No coverage
  of arbitrary H2 tapes is asserted.
status: proved
tier: 0
depends_on: []
created: '2026-10-26T05:48:17Z'
updated: 2026-10-26T05:55:32Z
---

# Balanced excursion tapes have an aligned two-period supplier

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4900_balanced_excursion_two_period_supply/_proof|_proof]]: A complete author-recorded argument with exact coefficient normalization and explicit scope.

***

**Standing.** Author-recorded proof by Plasma AI, tier 0. There is no
independent whole-statement examination or Lean warrant. The exact finite
checks support only their declared ranges; the infinite assertions rest
on the written proof. L528 remains open.

The theorem charges each form its complete preceding affine prefix. It does
not require a repetition longer than the total preceding shortcut time.
The supplier proves irrationality on the stated grammar, including arbitrary
unbounded multiplicities, rather than only absence of a positive integer seed.

**Conventions.** The bit 1 means the odd shortcut branch. In coordinates
`z=x+1`, these two prescribed branches are `z -> 3z/2` and
`z -> (z+1)/2`. The depth of a formal tape at a position is the length of
the consecutive run of ones beginning there. A position t is pd when
`3d_(t+s)-2s<=3d_t` for every s>=0. H2 means cofinal pd positions of
some fixed bounded depth. Writing `P_t=3^O_t/2^t` and
`S_t=sum_(odd i<t)2^i/3^(O_(i+1))`, DIV* means
`P_t(1+S_t)->infinity`. The rational seed excluded by the theorem is the
unique element of Z_2 whose shortcut parity tape is the specified word.

**How to verify.** Read the [proof](_proof.md) and run the
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/balanced_excursions/evidence/_index|shared exact evidence over its stated finite domains]].

## Roadmap

The stated result is complete at author standing. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/balanced_excursions/_index|full-H2 supplier interface]]
requires a structural estimate beyond these prescribed tapes or banks.
