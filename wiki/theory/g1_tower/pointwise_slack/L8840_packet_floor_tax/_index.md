---
name: theory/g1_tower/pointwise_slack/L8840_packet_floor_tax
desc: |
  Arbitrary positive toll packets pay every discarded floor deficit and every hole clock.
tags: []
sources: []
id: L8840
statement: |
  Let m_0=M and 2^K_i m_(i+1)=3^D_i m_i+C_i be a finite path of
  positive integer banks and tolls prime to six, with D_i,K_i>=2.
  Put B_j=sum_(i<j)K_i, E_j=sum_(i<j)D_i, N=B_n and
  x_(i+1)=2^B_i 3^(E_n-E_(i+1))C_i. For a nonempty toll-index set I,
  write l=min I, u=max I, P_I=out(sum_(i in I)x_(i+1)), where out
  removes all factors two and three, and H_I=sum_(l<=i<u,i not in I)K_i.
  Then P_I>=2^(B_u-B_l)C_u. If log2 C_i<=951K_i/1000 for every i,
  Delta_I=log2 P_I-sum_(i in I)log2 C_i is at least
  (49/1000)sum_(i in I,i!=u)K_i+H_I. For a partition into packets,
  sum Delta_I >= (49/1000)(N-sum_I K_(max I))+sum_I H_I.
  Without the floor hypothesis, N-log2 M-sum_I log2 P_I is at most
  sum_I(K_(max I)-log2 C_(max I))-log2 M-sum_I H_I.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T04:58:45Z
updated: 2026-10-28T05:10:19Z
---

# theory/g1_tower/pointwise_slack/L8840_packet_floor_tax

[[theory/g1_tower/pointwise_slack/_index|..]]

[[theory/g1_tower/pointwise_slack/L8840_packet_floor_tax/_proof|_proof]]: Complete author-recorded argument for L8840.

***

## Statement and standing

The full statement is in the claim field. All logarithms are base two.
The [_proof.md](_proof.md) is elementary and author-recorded, tier 0.
This extends the last-toll phenomenon to arbitrary packets with holes.
It does not bound the full gcd credits of a source-containing tree.

[[research/spine_potential/pointwise_slack/blocks|The block analysis]]
explains why retaining this price matters when reducing dimension.

## How to verify

Read the valuation and partition proof. The shared
[[theory/g1_tower/pointwise_slack/evidence/_index|evidence]] also checks
arbitrary packet partitions on every retained path and the polynomial
controls, applying the floor conclusion only where the floors hold.

## Roadmap

The packet bound is complete. Source-chain gcd cancellation is a
separate open construction problem.
