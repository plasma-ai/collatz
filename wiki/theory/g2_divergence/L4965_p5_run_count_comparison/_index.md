---
name: theory/g2_divergence/L4965_p5_run_count_comparison
title: "Full P5 counts and ordinary run lengths"
desc: |
  L4965: A long ordinary P5 run supplies many complete joint hits;
  sublinear total counts impose a uniform asymptotic run-length bound.
tags: []
sources: []
id: L4965
statement: |
  With the complete ordinary P5 sets and run(y) defined below, put
  S_B=sum_(3<=b<=B)|F_b intersect P_b|, c=log2(3),
  lambda1=1+2c/3 and lambda0=1+3c/4. If run(y)<=lambda log2(y)+C
  for all integers y>=4, with lambda<lambda1, then all sufficiently
  large bands have F_b intersect P_b empty. Conversely S_B=o(B)
  implies every run is finite and limsup_(y->infinity)run(y)/log2(y)
  <=lambda0. The stronger count S_B=O(B^(2/3)) implies uniformly
  run(y)<=lambda0 log2(y)+O((log2 y)^(2/3)+1).
  These are implications with different constants, not an equivalence;
  no corresponding necessary run bound from cofinal empty bands alone
  is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T17:20:00Z
updated: 2026-10-27T17:34:50Z
---

# Full P5 counts and ordinary run lengths

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4965_p5_run_count_comparison/_proof|_proof]]: L4965: Exact affine bounds give a lower count from a long run and
a converse source-run bound for every complete joint hit.

***

**Standing.** Author-recorded proof, tier 0. No independent review,
P5 exclusion or solution of L528 is claimed.

**Conventions.** In z=x+1 use D={z>=4:v2(z) in {2,3}} and
f_d(z)=(3^d z+2^d)/2^(d+1). A permitted run has every intermediate
and terminal anchor in D; its cost is the sum of d+1 over its blocks.
run(y) is the supremum of these complete prefix costs, possibly infinite,
and is zero for y outside D. In I_b=[2^b,2^(b+1)), F_b requires a future
of cost at least b+1 with a terminal anchor in D; P_b requires a positive
inverse history of odd cost at least K_b=min{k:3^k>2^(b+1)}, current
anchor in D and oldest anchor at least four. Integers are deduplicated.

These are the sets in
[[theory/g2_divergence/L1016_p5_dyadic_joint_hit_criterion/_index|the fixed-source dyadic joint-hit criterion]].
The [proof](_proof.md) derives the comparison directly from the full
affine identities. It uses no distributional premise.

## Roadmap

The stated comparison is complete at author standing. It does not exhaust
other sufficient counts: the
[[theory/g2_divergence/L4967_p5_lacunary_selected_consumer/_index|lacunary-band consumer counts occupied separated labels instead of all hits]].
The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/cross_scale_counts/selected_zero/band_selection/run_scope|run-scope account separates these implications from unsupported equivalences]].

**How to verify.** Read the proof. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/cross_scale_counts/selected_zero/band_selection/evidence/_index|finite source-run checks replay the retained ordinary inputs with exact guards]];
they are consistency checks, not the asymptotic proof.
