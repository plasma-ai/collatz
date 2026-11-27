---
name: theory/g1_tower/pointwise_slack/L8850_signed_dual_index
desc: |
  Short dyadic duals have prefix support, and full relation frames conserve denominator and index.
tags: []
sources: []
id: L8850
statement: |
  For a positive integer path of n>=1 edges with all banks and
  tolls prime to six and positive integer clocks, put d=n+1, N=sum K_i,
  Q=2^N, z=(M,C_0,...,C_(n-1)), a_0=1 and
  a_(i+1)=2^B_i 3^(-E_(i+1)) modulo Q, with B_i=sum_(l<i)K_l
  and E_i=sum_(l<i)D_l. Let L={x in Z^d:a dot x=0 modulo Q}.
  Then L*=Z^d+(a/Q)Z. For real weights W_j>=z_j, every nonzero
  v in L* with sum_j |v_j|W_j<1 vanishes at z and has source
  coordinate of reduced denominator 2^t for some 1<=t<=N.
  Its toll coordinate i+1 is nonzero with reduced denominator
  2^(t-B_i) when B_i<t, and is zero otherwise.
  Such a nonzero short v exists if Q>d! product_j W_j.
  Let z'=z/gcd(z), R={b in Z^d:b dot z'=0}, and R_0=R intersect QL*.
  Then [R:R_0]=Q^(n-1), [R_0:QR]=Q. For every rank-n sublattice
  Gamma of R_0 with finite index e=[R_0:Gamma], put
  g=gcd(Q,all entries of a basis of Gamma) and D=Q/g.
  The common denominator of that basis divided by Q is D, g divides e,
  and D*e>=Q. In particular log2 D+log2 e>=N.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T08:41:36Z
updated: 2026-10-28T08:51:00Z
---

# theory/g1_tower/pointwise_slack/L8850_signed_dual_index

[[theory/g1_tower/pointwise_slack/_index|..]]

[[theory/g1_tower/pointwise_slack/L8850_signed_dual_index/_proof|_proof]]: Complete author-recorded argument for L8850.

***

## Statement and standing

The [_proof.md](_proof.md) gives the complete author argument. Standing is author-recorded, tier 0. No infinite-path exclusion or keystone classification is claimed.

## How to verify

Read the argument with all its hypotheses. The shared [[theory/g1_tower/pointwise_slack/evidence/_index|evidence]] replays the retained finite controls; finite replay is not a proof of an all-length arithmetic bound.

## Scope

The [[research/spine_potential/pointwise_slack/_index|research sketch]] identifies the remaining arithmetic input and the role of this result.

## Roadmap

The stated result is settled at author standing. Its scope does not discharge the remaining arithmetic input in the research sketch.
