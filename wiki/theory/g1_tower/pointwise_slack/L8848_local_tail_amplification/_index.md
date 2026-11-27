---
name: theory/g1_tower/pointwise_slack/L8848_local_tail_amplification
desc: |
  An exact equal-clock path refutes a proposed local amplification ceiling.
tags: []
sources: []
id: L8848
statement: |
  For every finite positive integer floor path with D_i=K_i>=2,
  all banks and tolls prime to six and log2 C_i<=.951K_i, define r_n=0
  and 3^K_i r_i=2^K_i r_(i+1)+C_i. With theta=log2(3)-1,
  the local amplification Q_i=log2(1+2^K_i r_(i+1)/C_i)
  satisfies Q_i<=max(0,K_i-theta*K_(i+1))+1 for every i<n-1.
status: refuted
tier: 0
depends_on: []
created: 2026-10-28T08:41:36Z
updated: 2026-10-28T08:51:00Z
---

# theory/g1_tower/pointwise_slack/L8848_local_tail_amplification

[[theory/g1_tower/pointwise_slack/_index|..]]

[[theory/g1_tower/pointwise_slack/L8848_local_tail_amplification/_refutation|_refutation]]: Complete author-recorded argument for L8848.

***

## Statement and standing

The [_refutation.md](_refutation.md) gives the complete author argument. Standing is author-recorded, tier 0. No infinite-path exclusion or keystone classification is claimed.

## How to verify

Read the argument with all its hypotheses. The shared [[theory/g1_tower/pointwise_slack/evidence/_index|evidence]] replays the retained finite controls; finite replay is not a proof of an all-length arithmetic bound.

## Scope

The [[research/spine_potential/pointwise_slack/_index|research sketch]] identifies the remaining arithmetic input and the role of this result.

## Roadmap

The stated result is settled at author standing. Its scope does not discharge the remaining arithmetic input in the research sketch.
