---
name: theory/g1_tower/pointwise_slack/L8851_fixed_bank_cycle_ladder
desc: |
  Unbounded minimum dyadic clocks in cycles through one bank produce an admissible infinite ladder.
tags: []
sources: []
id: L8851
statement: |
  Fix h>=2 and a positive integer b prime to six. Suppose that
  for every integer L there is a nonempty finite cycle from b to b,
  with positive integer banks and tolls prime to six, D_i,K_i>=h,
  2^K_i m_(i+1)=3^D_i m_i+C_i, log2 C_i<=.951K_i, and every K_i>=L.
  Then finite repetitions of such cycles can be concatenated into one
  infinite path from b with K_i tending to infinity and
  log2 m_j-log2 b<=(log2 3-1)sum_(i<j)K_i+c for one finite c.
  Consequently G_h implies that cycles of this kind through each fixed
  b have bounded minimum K. No divergence of their minimum D is required.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T08:41:36Z
updated: 2026-10-28T08:51:00Z
---

# theory/g1_tower/pointwise_slack/L8851_fixed_bank_cycle_ladder

[[theory/g1_tower/pointwise_slack/_index|..]]

[[theory/g1_tower/pointwise_slack/L8851_fixed_bank_cycle_ladder/_proof|_proof]]: Complete author-recorded argument for L8851.

***

## Statement and standing

The [_proof.md](_proof.md) gives the complete author argument. Standing is author-recorded, tier 0. No infinite-path exclusion or keystone classification is claimed.

## How to verify

Read the argument with all its hypotheses. The shared [[theory/g1_tower/pointwise_slack/evidence/_index|evidence]] replays the retained finite controls; finite replay is not a proof of an all-length arithmetic bound.

## Scope

The [[research/spine_potential/pointwise_slack/_index|research sketch]] identifies the remaining arithmetic input and the role of this result.

## Roadmap

The stated result is settled at author standing. Its scope does not discharge the remaining arithmetic input in the research sketch.
