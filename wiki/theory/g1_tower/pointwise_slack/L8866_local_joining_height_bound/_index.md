---
name: theory/g1_tower/pointwise_slack/L8866_local_joining_height_bound
desc: |
  A reduced joining numerator cannot be paid locally by less than half its rational height and logarithmic clock costs.
tags: []
sources: []
id: L8866
statement: |
  There exist an integer h>=2 and reals A>=0 and 0<=delta<1/2 such
  that every two-edge positive unit-six integer path with D_i,K_i>=h,
  C_i^1000<=2^(951K_i), and log2 m_j-log2 m_0 at most
  (log2(3)-1)sum_(i<j)K_i+1, satisfies
  log2 out(p)<=delta log2 H+A sum_(i=0,1)(1+log2(D_i+K_i))
  whenever p/q is the reduced nonzero rational
  C_1/(3^D_1-2^K_1)-C_0/(3^D_0-2^K_0), q>0, H=max(|p|,q),
  and out(p)=|p|/(2^v2(p)3^v3(p)).
status: refuted
tier: 0
depends_on: []
created: 2026-10-28T15:26:19Z
updated: 2026-10-28T15:26:19Z
---

# theory/g1_tower/pointwise_slack/L8866_local_joining_height_bound

[[theory/g1_tower/pointwise_slack/_index|..]]

[[theory/g1_tower/pointwise_slack/L8866_local_joining_height_bound/_refutation|_refutation]]: Consecutive equal clocks and unit tolls yield an exact ordinary-source counterfamily to the local height payment.

***

**Standing.** Author-recorded refutation, tier 0. The counterfamily uses
actual finite ordinary sources, both individual floors and c=1. The
sources vary with the clocks; it does not refute a source-paid global
inequality or construct a fixed-source infinite path.

The [complete counterfamily](_refutation.md) handles every fixed A and
delta<1/2. Its role is to rule out a specific cheap local replacement in
the [[research/spine_potential/pointwise_slack/joins|nonperiodic joining
construction]], not every possible use of its rational fixed points.

**How to verify.** Read the refutation and run the
[[theory/g1_tower/pointwise_slack/evidence/_index|shared exact evidence]].
The checker reconstructs the family at k=12,40,100,300 with all banks.

## Roadmap

The stated local bound is refuted. A payment that retains an independently
bounded history of the original source is outside this counterexample.
