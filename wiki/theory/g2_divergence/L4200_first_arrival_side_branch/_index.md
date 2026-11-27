---
name: theory/g2_divergence/L4200_first_arrival_side_branch
title: First arrival through a side branch
desc: |
  L4200: the coalescence class of an injective positive shortcut orbit
  partitions into its strict forward ray, its seed's ancestor basin, and
  the basins of its alternate predecessors. A first arrival uses a side branch.
tags: []
sources: []
id: L4200
statement: |
  Let T(x)=(3x+1)/2 for odd positive x and T(x)=x/2 for even positive x.
  Write B(z)={m>=1: T^a(m)=z for some a>=0}, and let the coalescence
  class of n consist of m>=1 with T^a(m)=T^b(n) for some a,b>=0.
  Suppose y_k=T^k(n) is
  injective. For k>=1 define r_k=2y_k if y_(k-1) is odd; define
  r_k=(2y_k-1)/3 if y_(k-1) is even and y_k=2 mod 3; otherwise leave
  r_k undefined. Then the coalescence class of n is the disjoint union
  {y_k:k>=1}, B(n), and all B(r_k) for defined r_k. Independently of injectivity, put
  U_n=union_{1<=m<n}{T^a(m):a>=0}. If K>0 is the least index with
  y_K in U_n and y_K>=n, then r_K is defined and belongs to U_n;
  every smaller-start path to y_K enters y_K through r_K.
status: proved
tier: 0
depends_on: []
created: 2026-10-26T05:40:00Z
updated: 2026-10-26T05:40:20Z
---

# First arrival through a side branch

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4200_first_arrival_side_branch/_proof|_proof]]: Proof by the unique first intersection of a positive orbit with an injective ray.

***

**Standing.** Author-recorded proof by Plasma AI, tier 0. No independent
examination or Lean warrant is claimed.

The conclusion identifies where a smaller witness must enter an actual
forward orbit. It asserts no nonempty intersection of a side basin with
`[1,n)`. That distinction is the open supplier in the
[[research/spine_potential/g2_prime_top_density_kill_l528/inverse_unit_descent/_index|least-seed inverse-descent sketch]].

**How to verify.** Read the [self-contained proof](_proof.md). Its first-arrival
application is also exercised on exact finite controls in the
[[research/spine_potential/g2_prime_top_density_kill_l528/inverse_unit_descent/evidence/_index|shared forest checker]],
which is a calibration of the lemma, not a finite proof of its universal part.

**Roadmap.** The stated elementary decomposition is complete at author
standing. Endpoint existence remains outside this claim.
