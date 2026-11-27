---
name: theory/models_computation/growing_burst_arithmetic/L8207_mixed_native_borders
title: "L8207: A mixed Hankel border identity"
desc: "A mixed Hankel border identity."
tags: []
sources: []
id: "L8207"
statement: "Over a field of characteristic zero let p,q be nonzero, and suppose q u_(j+1)=p u_j+R d_j. Define H_l(j)=det(d_(j+i+s)) for 0<=i,s<l, H_0(j)=1, and D_l^u(j) as the determinant with l rows (d_(j+i+s))_(0<=s<=l), 0<=i<l, followed by (u_(j+s))_(0<=s<=l). For every l>=0 for which the entries exist, p D_(l+1)^u(j) H_l(j+2)=q[H_(l+1)(j)D_l^u(j+2)-H_(l+1)(j+1)D_l^u(j+1)], without any nonvanishing hypothesis on the minors."
status: "proved"
tier: 0
depends_on: []
created: "2026-10-28T20:43:07Z"
updated: 2026-10-28T20:53:04Z
---

# L8207: A mixed Hankel border identity

[[theory/models_computation/growing_burst_arithmetic/_index|..]]

[[theory/models_computation/growing_burst_arithmetic/L8207_mixed_native_borders/_proof|_proof]]: The proof at the stated finite or conditional scope.

***

Over a field of characteristic zero let p,q be nonzero, and suppose q u_(j+1)=p u_j+R d_j. Define H_l(j)=det(d_(j+i+s)) for 0<=i,s<l, H_0(j)=1, and D_l^u(j) as the determinant with l rows (d_(j+i+s))_(0<=s<=l), 0<=i<l, followed by (u_(j+s))_(0<=s<=l). For every l>=0 for which the entries exist, p D_(l+1)^u(j) H_l(j+2)=q[H_(l+1)(j)D_l^u(j+2)-H_(l+1)(j+1)D_l^u(j+1)], without any nonvanishing hypothesis on the minors.



This is author-recorded, tier 0. The [proof](_proof.md) has no independent verification or Lean warrant.

## How to verify

Read the argument and run the [[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/native_kernels/growing_prefixes/directional_price/repairs/evidence/_index|exact finite replay]]. The replay checks the stated finite witnesses and identities; it proves no unbounded source estimate.

## Roadmap

The stated proved result has no remaining obligation at author standing. The [[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/native_kernels/growing_prefixes/directional_price/repairs/_index|source-price repair sketch]] retains the open estimates needed for the infinite targets.
