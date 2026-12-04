---
name: theory/g1_tower/pointwise_slack/L8864_uniform_clock_threshold
desc: |
  Open length-independent clock threshold for finite positive floor paths, stronger than the finite small-source supplier at the same slack.
tags: []
sources: []
id: L8864
statement: |
  There exist integers h,k_star>=2 and a real B0>=0 such that every
  nonempty finite r-edge path 2^K_i m_(i+1)=3^D_i m_i+C_i, with
  positive integer banks and tolls prime to six, integers D_i,K_i>=h,
  K_i>=k_star and C_i^1000<=2^(951K_i), satisfies
  N-log2 m_0-sum_i log2 C_i < log2(2^N m_r)/100+log2(r+1)+B0,
  where N=sum_i K_i. All constants are independent of source, clocks
  and length. No real envelope or clock-growth condition is imposed
  on these finite inputs.
status: open
depends_on: []
created: 2026-10-28T15:26:19Z
updated: 2026-10-28T15:26:19Z
---

# theory/g1_tower/pointwise_slack/L8864_uniform_clock_threshold

[[theory/g1_tower/pointwise_slack/_index|..]]

***

**Standing.** Open uniform clock threshold, abbreviated UCT at slack .01.
No proof, refutation, independent tier or narrower-keystone classification
is asserted.

The [[theory/g1_tower/pointwise_slack/L8863_fixed_length_clock_threshold/_index|fixed-length
threshold]] allows a different k for each r and does not prove this
statement. The [[theory/g1_tower/pointwise_slack/L8865_uniform_threshold_consumers/_index|conditional
consumers]] show that UCT implies FSS and the target exclusion, and also
excludes every floor cycle at its joint cutoffs, uniformly over banks.
These stronger cycle consequences remain unpaid.

**How to verify.** Read the exact quantifiers, the conditional consumers,
and the [[research/spine_potential/pointwise_slack/thresholds|threshold and
cycle controls]]. Finite positive excesses with zero additive constant
do not refute this statement with unspecified B0.

## Roadmap

Prove a length-independent arithmetic bound or refute the exact statement.
No bound on exceptional coefficient heights uniform in dimension is held.
