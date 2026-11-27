---
name: theory/g2_divergence/L9405_binary_macro_ceiling_dictionary
title: "Binary macro paths are ordinary restricted ceiling paths"
desc: "The 243/128 ceiling recurrence retains the ordinary coset, full-depth consequence and exact two-sided real shadow of an infinite binary macro source."
tags: []
sources: []
id: L9405
statement: |
  Let p=243, q=128, R=115, r=p/q, and encode epsilon=1 by
  M0=1101110 and epsilon=0 by M1=1110110.
  Existence of a positive ordinary shortcut Collatz source with an
  infinite concatenation of these words is equivalent to existence
  of a positive integer Y0=106 mod115 such that all iterates
  Y_(i+1)=ceil(pY_i/q) satisfy Y_i mod128 in {0,127}.
  The digit epsilon_i is 1 exactly in residue127, and
  qY_(i+1)=pY_i+115epsilon_i. Every macro path yields this
  normalized recurrence after dropping its first block; conversely
  x_i=(36Y_i-251)/115 gives all macro starts of a positive source.
  Such a source diverges, has d(t)=v2(T^t(x0)+1)<=3 and full
  D(t)=max_{s>=0}(3d(t+s)-2s)<=9, with a pd clock in every block.
  No positive ordinary ceiling path has eventually periodic digits.
  For an infinite path, C=lim r^(-i)Y_i exists and is positive.
  With phi_i=C r^i-Y_i, M_i=(Y_i+epsilon_i)/q, eta=C/q
  and h_i=eta r^i-M_i, one has
  0<phi_i<1, -1/p<h_i<1/p, sign(h_i)=1-2epsilon_i,
  qM_(i+1)-pM_i=epsilon_(i+1)-epsilon_i and
  M_i=17+62epsilon_i mod115.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T17:00:00Z
updated: 2026-10-28T17:10:19Z
---

# Binary macro paths are ordinary restricted ceiling paths

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L9405_binary_macro_ceiling_dictionary/_proof|_proof]]: Literal branch composition, integrality and a convergent real tail give the normalized recurrence and its exact shadow.

***

**Standing.** Author-recorded proof, tier 0. The [proof](_proof.md)
proves a dictionary and conditional consequences, not ordinary exclusion.

**Target role.**
[[theory/g2_divergence/L9400_binary_macro_ordinary_exclusion/_index|L9400 asks whether any positive ordinary source of these infinite paths exists]].
The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/infinite_affine_transport/ge_bin_shadows|shadow comparison records why the available narrow-interval theorem does not answer that question]].

## Roadmap

The dictionary is proved at author standing. The ordinary stopping theorem
remains open. [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/infinite_affine_transport/evidence/_index|Exact CRT lifts replay both macro guards, coset, shadows and finite full-language witnesses]].
