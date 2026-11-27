---
name: theory/g1_tower/pointwise_slack/L8846_profile_supplier_equivalence
desc: |
  With an explicit fixed-depth finiteness premise, a lower-profile supplier is equivalent to path exclusion.
tags: []
sources: []
id: L8846
statement: |
  Fix h>=2. Consider positive integer paths from one M prime to six,
  with all banks and tolls prime to six, D_i,K_i>=h,
  2^K_i m_(i+1)=3^D_i m_i+C_i, log2 C_i<=.951K_i, and
  log2 m_j-log2 M<=(log2 3-1)B_j+c, c>=0, B_j=sum_(i<j)K_i.
  Put N=B_n, X=2^N m_n, Lambda=N-log2 M-sum_(i<n)log2 C_i,
  and H_D=sum_(i<n)(1+log2(D_i+K_i)). Assume that for each fixed
  depth r there is a finite c_r, independent of M,c and the path,
  such that every r-edge path in this
  class obeys N<=log2 M+sum log2 C_i+.01log2 X+c_r.
  Then the exclusion G_h of all infinite such paths, for any M,c,
  with K_i tending to infinity is equivalent to: for every M,c and every nondecreasing
  integer phi(i)>=h tending to infinity, the finite-prefix tree with
  K_i>=phi(i) is finite. It is also equivalent to existence of one
  A_h>=0 such that each such tree has a finite B_(M,c,phi) with
  Lambda<=.01log2 X+A_h H_D+B_(M,c,phi) on every prefix.
  If G_h holds, A_h=0 is sufficient. Conversely the supplier implies
  G_h without the fixed-depth premise.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T08:41:36Z
updated: 2026-10-28T08:51:00Z
---

# theory/g1_tower/pointwise_slack/L8846_profile_supplier_equivalence

[[theory/g1_tower/pointwise_slack/_index|..]]

[[theory/g1_tower/pointwise_slack/L8846_profile_supplier_equivalence/_proof|_proof]]: Complete author-recorded argument for L8846.

***

## Statement and standing

The [_proof.md](_proof.md) gives the complete author argument. Standing is author-recorded, tier 0. No infinite-path exclusion or keystone classification is claimed.

## How to verify

Read the argument with all its hypotheses. The shared [[theory/g1_tower/pointwise_slack/evidence/_index|evidence]] replays the retained finite controls; finite replay is not a proof of an all-length arithmetic bound.

## Scope

The [[research/spine_potential/pointwise_slack/_index|research sketch]] identifies the remaining arithmetic input and the role of this result.

## Roadmap

The stated result is settled at author standing. Its scope does not discharge the remaining arithmetic input in the research sketch.
