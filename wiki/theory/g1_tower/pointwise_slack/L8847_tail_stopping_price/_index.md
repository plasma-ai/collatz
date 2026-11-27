---
name: theory/g1_tower/pointwise_slack/L8847_tail_stopping_price
desc: |
  A scale-aware positive tail sum has a uniform logarithmic normalization price.
tags: []
sources: []
id: L8847
statement: |
  Let theta=log2(3)-1, rho=49/1000, and let K_j be a finite or
  infinite sequence of integers K_j>=h>=2. For every nonterminal j put
  s_(j,i)=theta*sum_(l=j)^i K_l+rho*K_i,
  F_j=sum_(i>=j)2^(-s_(j,i)), and S_j=min_(i>=j)s_(j,i),
  where indices stop at the finite horizon when applicable.
  Then S_j=theta*K_j+min(rho*K_j,S_(j+1)), with S_n=infinity
  at a finite horizon, and
  F_j<=[8+log2(K_j+1)]2^(-S_j).
  Thus sum_(j<n)log2(8+log2(K_j+1))<=sum_(j<n)(2+log2(K_j+1)),
  which is o(sum_(j<n)K_j) if K_j tends to infinity.
  If K_(i+1)>=K_i/12 for every relevant adjacent pair, then
  S_j=(theta+rho)K_j. These estimates are uniform in the horizon.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T08:41:36Z
updated: 2026-10-28T08:51:00Z
---

# theory/g1_tower/pointwise_slack/L8847_tail_stopping_price

[[theory/g1_tower/pointwise_slack/_index|..]]

[[theory/g1_tower/pointwise_slack/L8847_tail_stopping_price/_proof|_proof]]: Complete author-recorded argument for L8847.

***

## Statement and standing

The [_proof.md](_proof.md) gives the complete author argument. Standing is author-recorded, tier 0. No infinite-path exclusion or keystone classification is claimed.

## How to verify

Read the argument with all its hypotheses. The shared [[theory/g1_tower/pointwise_slack/evidence/_index|evidence]] replays the retained finite controls; finite replay is not a proof of an all-length arithmetic bound.

## Scope

The [[research/spine_potential/pointwise_slack/_index|research sketch]] identifies the remaining arithmetic input and the role of this result.

## Roadmap

The stated result is settled at author standing. Its scope does not discharge the remaining arithmetic input in the research sketch.
