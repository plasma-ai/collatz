---
name: theory/g2_divergence/L4290_paired_macro_additive_rigidity
title: "Low-weight additive rigidity of paired macro endpoints"
desc: "An infinite positive integer chain in the paired 32/23 alphabet has unique h-multiset sums for h at most 127; counting gives a finite seed floor."
tags: []
sources: []
id: L4290
statement: |
  Let (v_j)_{j>=0} be positive integers and epsilon_j in {0,1} satisfy
  128v_{j+1}=243v_j-9+epsilon_j for every j>=0. For every nonzero
  finitely supported integer sequence (c_i) with sum_i c_i=0 and
  h=sum_{c_i>0}c_i<=127, sum_i c_i v_i is nonzero. Consequently
  all multisets of h endpoints have distinct sums for 1<=h<=127,
  and, for m>=2, binom(m+h-1,h)<h((243/128)^(m-1)-1)v_0+1.
  In particular v_0>=70393769113211895262619608856177380929.
status: proved
tier: 0
depends_on: []
created: 2026-10-26T10:10:39Z
updated: 2026-10-26T10:30:38Z
---

# Low-weight additive rigidity of paired macro endpoints

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4290_paired_macro_additive_rigidity/_proof|_proof]]: Integer zero propagation forces a periodic binary tail, whose rational fixed point lies below one; multiset counting gives the finite floor.

***

**Standing.** Author-recorded proof, tier 0, by Plasma AI. No independent
review or Lean warrant is claimed. The hypothetical infinite chain is not
proved to exist or to be impossible.

The [proof](_proof.md) derives integer zero propagation, excludes an
eventually periodic digit tail, and gives the exact counting consequence.
The normalized recurrence describes the restricted paired depth alphabet
32/23 in the [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/paired_carry_relations/_index|paired-return sketch]]. It is not an
extraction theorem for arbitrary bounded-depth pd returns.

## Roadmap

The stated implication is proved at author standing. Its finite seed floor
does not exclude all positive integers. The research sketch retains the
unbounded-weight and same-seed certificate obligations toward L528.


## How to verify

Read the proof and the
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/paired_carry_relations/evidence/_index|shared exact evidence, which states its finite scope]].
From the repository root, run:

~~~sh
uv run --no-sync python wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/paired_carry_relations/evidence/main.py
~~~
