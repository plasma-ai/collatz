---
name: theory/g1_tower/pointwise_slack/L8859_finite_small_source_supplier
desc: |
  Open uniform finite-path inequality with a fixed linear allowance and a source smaller than its clock span.
tags: []
sources: []
id: L8859
statement: |
  There exist an integer h>=2 and real constants A,B0>=0, lambda0>=1,
  and 0<=epsilon<49/1000-log2(3)/100 such that every nonempty finite
  path 2^K_i m_(i+1)=3^D_i m_i+C_i, with positive integer banks and
  tolls prime to six, integer D_i,K_i>=h and C_i^1000<=2^(951K_i), satisfies
  s-log2 m_0-sum_i log2 C_i <= (s+log2 m_t)/100
  +A sum_i(1+log2(D_i+K_i))+epsilon*s+B0 whenever
  s=sum_i K_i>=lambda0*max(1,log2 m_0). All constants are independent
  of the source, clocks and number t of edges. No real envelope or
  clock-growth hypothesis is imposed on these finite paths.
status: open
depends_on: []
created: 2026-10-28T12:48:46Z
updated: 2026-10-28T15:26:19Z
---

# theory/g1_tower/pointwise_slack/L8859_finite_small_source_supplier

[[theory/g1_tower/pointwise_slack/_index|..]]

***

**Standing.** Open; no proof, refutation or tier is asserted.

This is the fixed-allowance small-source supplier FSS. Its conditional
[[theory/g1_tower/pointwise_slack/L8862_small_source_supplier_consequences/_index|path
exclusion and uniform cycle-mean consequences]] are proved separately.
It is sufficient for L3797; the reverse implication is unknown. It is not
claimed to narrow the original profile-dependent arithmetic obligation.

The stronger SS version requires the coefficient of s to be a function
of the span/source ratio tending to zero, with h and A fixed. A form with
epsilon=0 and fixed lambda0,B0 is stronger still; no equivalence between
these variants is asserted. The exact finite tests use A=2,B0=0,
lambda0 in {15,100}, and epsilon in {0,.02}; they do not prove those
constants valid on every path.

**How to verify.** Read the precise statement and the
[[theory/g1_tower/pointwise_slack/L8862_small_source_supplier_consequences/_proof|complete
conditional consumers]]. The [[theory/g1_tower/pointwise_slack/evidence/_index|shared
exact evidence]] documents the finite tests and their limited coverage.
The [[research/spine_potential/pointwise_slack/spans|small-source analysis]] explains the role of this
statement and the remaining arithmetic gap.

The [[theory/g1_tower/pointwise_slack/L8865_uniform_threshold_consumers/_index|uniform
threshold comparison]] proves that UCT at slack .01 implies this
supplier after enlarging the cutoff. No converse is established.

## Roadmap

Construct the stated all-length arithmetic inequality or refute it. Finite
controls and its conditional consequences do not settle it.
