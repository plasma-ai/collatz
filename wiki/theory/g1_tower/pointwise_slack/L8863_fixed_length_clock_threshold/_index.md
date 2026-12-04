---
name: theory/g1_tower/pointwise_slack/L8863_fixed_length_clock_threshold
desc: |
  A fixed number of positive affine edges admits a uniform minimum-clock threshold, conditional on the published Subspace Theorem.
tags: []
sources: []
id: L8863
statement: |
  Assume the rational specialization of Evertse (1984), Theorem 4,
  display (17). For every integer r>=1 and real delta>0 there is an
  integer k(r,delta)>=2 such that every r-edge path
  2^K_i m_(i+1)=3^D_i m_i+C_i with positive integer banks and tolls
  prime to six, D_i,K_i>=2 and min_i K_i>=k(r,delta), satisfies
  N-log2 m_0-sum_i log2 C_i < delta log2(2^N m_r)+log2(r+1),
  where N=sum_i K_i. The threshold is uniform in the source and
  exponents at this fixed r; no bound on its dependence on r is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T15:26:19Z
updated: 2026-10-28T15:26:19Z
---

# theory/g1_tower/pointwise_slack/L8863_fixed_length_clock_threshold

[[theory/g1_tower/pointwise_slack/_index|..]]

[[theory/g1_tower/pointwise_slack/L8863_fixed_length_clock_threshold/_proof|_proof]]: Exact place product and an integral coefficient obstruction prove the fixed-length threshold from the Subspace Theorem.

***

**Standing.** Author-recorded conditional proof, tier 0. The published
Subspace Theorem is an explicit external premise. No independent review
or uniform-dimension theorem is asserted. Neither a floor nor a real
envelope is needed for this fixed-length result.

**Source role.** [[../library/evertse_1984_sums_of_s_units/_index|Evertse's
Theorem 4, display (17)]] supplies finitely many exceptional rational
subspaces for each fixed system of linear forms. Their coefficient
heights, not merely their number, determine the threshold.

**How to verify.** Read the [complete specialization and coefficient
argument](_proof.md). The [[theory/g1_tower/pointwise_slack/evidence/_index|shared
evidence]] replays exact one- and two-edge threshold witnesses and a
small coefficient test; finite replay does not prove the theorem.
The [[research/spine_potential/pointwise_slack/thresholds|uniformity analysis]]
identifies the unresolved passage to unbounded length.

## Roadmap

The conditional fixed-length deduction has no open step at author standing.
Controlling the threshold as the number of edges varies remains open.
