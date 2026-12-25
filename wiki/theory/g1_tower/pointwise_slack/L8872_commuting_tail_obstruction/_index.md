---
name: theory/g1_tower/pointwise_slack/L8872_commuting_tail_obstruction
desc: |
  An eventually commuting positive affine path consumes a fixed source valuation or lies on the constant-bank branch.
tags: []
sources: []
id: L8872
statement: |
  Assume the explicit published premise of L8863. An infinite
  positive integer path 2^K_i m_(i+1)=3^D_i m_i+C_i with banks
  and tolls prime to six, D_i,K_i>=2, K_i tending to infinity and
  log2 C_i<=.951K_i cannot have an eventually commuting tail:
  the pairs (R_i,C_i), R_i=3^D_i-2^K_i, cannot all be collinear
  on a tail. More precisely, if C_i/R_i=P/Q there in lowest terms
  with Q>0 and the tail starts at b, then every tail prefix obeys
  2^B(Qm+P)=3^E(Qb+P), where B and E are that prefix's sums
  of K_i and D_i. If Qb+P!=0, then
  B<=v2(Qb+P)-1. If Qb+P=0 all banks on that tail equal b;
  the growing-clock floor excludes this last case by L8863 at r=1.
status: proved
tier: 0
depends_on: [L8863]
created: 2026-10-28T19:44:41Z
updated: 2026-12-24T10:51:36Z
---

# theory/g1_tower/pointwise_slack/L8872_commuting_tail_obstruction

[[theory/g1_tower/pointwise_slack/_index|..]]

[[theory/g1_tower/pointwise_slack/L8872_commuting_tail_obstruction/_proof|_proof]]: A common affine fixed point gives finite ordinary-source divisibility, with its zero branch handled at fixed dimension one.

***

**Standing.** Author-recorded conditional proof, tier 0. The only
external premise is the fixed-dimensional premise already explicit in
L8863. No uniform dimension bound or real envelope is used.
[[theory/g1_tower/pointwise_slack/L15004_commuting_tails_without_subspace_premise/_index|L15004]]
(tier 0) proves the same exclusion without that premise, and already
when K_i>=74 for infinitely many i.

**How to verify.** Read the [source-valuation proof](_proof.md).
The [[theory/g1_tower/pointwise_slack/evidence/_index|finite commuting
and native zero controls]] preserve the constant-bank branch.

## Roadmap

This reduces a commuting tail only. It supplies no bound on the number,
cost or distribution of nonzero commutators in a general path.
