---
name: theory/g1_tower/pointwise_slack/L8841_prefix_relation_lifts
desc: |
  Exact integer quotient indices and outside denominators of projected prefix relations.
tags: []
sources: []
id: L8841
statement: |
  For a finite positive integer path from m_0=M with 2^K_i m_(i+1)=3^D_i m_i+C_i
  with all banks and tolls prime to six and D_i,K_i>=2, put
  B_j=sum_(i<j)K_i, E_j=sum_(i<j)D_i,
  x_0=3^E_n M, x_(i+1)=2^B_i 3^(E_n-E_(i+1))C_i and
  d_j=gcd(M,C_0,...,C_(j-1)), d_0=M.
  A nonzero integral relation sum_(i=0)^n a_i x_i=0 has, at its first
  coefficient change j (a_0=...=a_j and a_(j+1)!=a_0),
  2^K_j dividing a_(j+1)-a_0 and max_i|a_i|>=2^(K_j-1).
  For 1<=j<=n the last-coordinate image of the integral kernel of (x_0,...,x_j)
  is q_j Z, where q_j=3^D_(j-1)d_(j-1)/d_j, and its kernel is the
  preceding integral relation kernel. Let u be the first j leaves
  divided by their gcd, Q=sum u_i^2, t=2^B_(j-1)C_(j-1)/d_j,
  and b=gcd(Q,t). The orthogonal lift with last coordinate q_j is
  (-t*u/Q,q_j), its least common denominator is L=Q/b, and
  (-(t/b)u,q_j L) is primitive integral. For j>=2,
  gcd(L,6)=1 and L>=Q/(2C_(j-1)/d_j).
status: proved
tier: 0
depends_on: []
created: 2026-10-28T04:58:45Z
updated: 2026-10-28T05:10:19Z
---

# theory/g1_tower/pointwise_slack/L8841_prefix_relation_lifts

[[theory/g1_tower/pointwise_slack/_index|..]]

[[theory/g1_tower/pointwise_slack/L8841_prefix_relation_lifts/_proof|_proof]]: Complete author-recorded argument for L8841.

***

## Statement and standing

The [_proof.md](_proof.md) retains the integer quotient and the
denominators lost by real orthogonal projection. Standing is
author-recorded, tier 0. No pointwise floor or real envelope is needed
for these identities. They do not supply a uniform arithmetic saving.

[[research/spine_potential/pointwise_slack/relations|The relation
analysis]] gives exact finite controls and the scoped cost bound for
paying independent integral rows.

## How to verify

Read the divisibility, Bezout and primitive-denominator arguments.
The shared [[theory/g1_tower/pointwise_slack/evidence/_index|evidence]]
reconstructs saturated kernels, certifies the reduced integer rows,
and recomputes the projected denominators from retained inputs.

## Roadmap

The identities are complete. A quotient norm is not an integral lift
height; the missing arithmetic conversion remains open.
