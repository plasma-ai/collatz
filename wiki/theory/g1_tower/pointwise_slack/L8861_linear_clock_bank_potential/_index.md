---
name: theory/g1_tower/pointwise_slack/L8861_linear_clock_bank_potential
desc: |
  Linear clock-debt and nonnegative log-bank potentials cannot bound every floor edge by a logarithmic clock price.
tags: []
sources: []
id: L8861
statement: |
  There exist an integer h>=2 and constants A,beta,kappa>=0 such that
  for every positive integer edge 2^K n=3^D m+C with m,n,C prime to
  six, integer D,K>=h and C^1000<=2^(951K), the base-two inequality
  (99/100)K-log2 C-(log2 n-log2 m)/100
  <=A(1+log2(D+K))+beta(D-K)+kappa(log2 m-log2 n) holds.
status: refuted
tier: 0
depends_on: []
created: 2026-10-28T12:48:46Z
updated: 2026-10-28T13:12:21Z
---

# theory/g1_tower/pointwise_slack/L8861_linear_clock_bank_potential

[[theory/g1_tower/pointwise_slack/_index|..]]

[[theory/g1_tower/pointwise_slack/L8861_linear_clock_bank_potential/_refutation|_refutation]]: Linear clock-debt and nonnegative log-bank potentials cannot bound every floor edge by a logarithmic clock price.

***

**Standing.** Author-recorded refutation, tier 0. No independent review or formal verification is claimed.



**How to verify.** Read the [complete argument](_refutation.md) and the
[[theory/g1_tower/pointwise_slack/evidence/_index|shared exact evidence and its finite coverage]].
The [[research/spine_potential/pointwise_slack/spans|small-source analysis]] explains the role of this
statement and the remaining arithmetic gap.

## Roadmap

The stated argument has no open step at author standing. The generalized
infinite-path exclusion remains open.
