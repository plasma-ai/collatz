---
name: theory/g2_divergence/L4293_fixed_filter_source_annihilation
title: "Bounded fixed linear filters annihilate the paired-macro source"
desc: "For an expanding real paired-macro trajectory, a fixed integer polynomial filter is bounded exactly when it is divisible by 128X-243."
tags: []
sources: []
id: L4293
statement: |
  Put p=243,q=128,R=115,r=p/q. Let epsilon_j in {0,1} for j>=0
  and let real v_0>9/R, with qv_{j+1}=pv_j-9+epsilon_j. For any
  nonzero gamma in Z[X], the sequence sum_i gamma_i v_{j+i} is
  bounded as j tends to infinity if and only if gamma(r)=0,
  equivalently gamma=(qX-p)eta for some eta in Z[X]. In that case
  sum_i gamma_i v_{j+i}=sum_i eta_i(epsilon_{j+i}-9), so the
  bounded filter is independent of v_0 on each fixed digit tape.
status: proved
tier: 0
depends_on: []
created: 2026-10-26T10:10:39Z
updated: 2026-10-26T10:30:38Z
---

# Bounded fixed linear filters annihilate the paired-macro source

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4293_fixed_filter_source_annihilation/_proof|_proof]]: An inverse series separates the growing source mode from a bounded digit tail and identifies exactly the fixed filters that cancel the source.

***

**Standing.** Author-recorded proof, tier 0, by Plasma AI. The
[proof](_proof.md) applies to real trajectories and does not assert that
any infinite positive integer trajectory exists or is impossible.

The result explains why bounded integer innovations can coexist with
aperiodic binary tapes. In the [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/paired_carry_relations/_index|original-seed sketch]],
these filters remove the source they would need to constrain.
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/paired_carry_relations/moving_filters|Growing-width filters avoid this classification but retain an explicit primitive-height cost]].

## Roadmap

The fixed-filter classification is complete at author standing. It does
not cover changing filters, nonlinear observables or a same-seed supplier.


## How to verify

Read the proof and the
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/paired_carry_relations/evidence/_index|shared exact evidence, which states its finite scope]].
From the repository root, run:

~~~sh
uv run --no-sync python wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/paired_carry_relations/evidence/main.py
~~~
