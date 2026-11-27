---
name: theory/g1_tower/pointwise_slack/L8849_flat_packet_barrier
desc: |
  A source-alone fixed-arity positive packet certificate loses all but its terminal deficits.
tags: []
sources: []
id: L8849
statement: |
  For a nonempty finite positive integer path with D_i,K_i>=2 and
  all banks and tolls prime to six, let N=B_n, X=2^N m_n,
  x_0=3^E_n M and x_(i+1)=2^B_i 3^(E_n-E_(i+1))C_i.
  Partition the toll indices into d-1 nonempty packets I_l and keep
  x_0 alone. Put P_l=sum_(i in I_l)x_(i+1), u_l=max I_l,
  g=gcd(x_0,P_1,...,P_(d-1)), H=X/g, and let out(z) remove
  all powers of two and three from a positive integer z.
  Then g is prime to six, g divides M and m_n, H>=2^N, and
  psi=N-log2 M-sum_l log2 out(P_l)+d log2 g
  obeys psi<=sum_l(K_(u_l)-log2 C_(u_l))-log2 M+d log2 g
  <=sum_l K_(u_l)+(d-1)log2 M.
  Consequently, for fixed M,d and prefixes with max_i K_i=o(N),
  the flat certificate psi<=epsilon log2 H+c_d is automatically
  satisfied eventually for every fixed epsilon>0 and finite c_d,
  uniformly over all such packet partitions.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T08:41:36Z
updated: 2026-10-28T08:51:00Z
---

# theory/g1_tower/pointwise_slack/L8849_flat_packet_barrier

[[theory/g1_tower/pointwise_slack/_index|..]]

[[theory/g1_tower/pointwise_slack/L8849_flat_packet_barrier/_proof|_proof]]: Complete author-recorded argument for L8849.

***

## Statement and standing

The [_proof.md](_proof.md) gives the complete author argument. Standing is author-recorded, tier 0. No infinite-path exclusion or keystone classification is claimed.

## How to verify

Read the argument with all its hypotheses. The shared [[theory/g1_tower/pointwise_slack/evidence/_index|evidence]] replays the retained finite controls; finite replay is not a proof of an all-length arithmetic bound.

## Scope

The [[research/spine_potential/pointwise_slack/_index|research sketch]] identifies the remaining arithmetic input and the role of this result.

## Roadmap

The stated result is settled at author standing. Its scope does not discharge the remaining arithmetic input in the research sketch.
