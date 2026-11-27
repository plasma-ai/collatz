---
name: theory/spine_potential/paid_excursion/L11407_native_kernel_spanning_price
title: "L11407: Native kernel spanning price"
desc: "An open unchanged-source upper bound on complete integer kernel spanning sets at unbounded normal indices."
tags: []
sources: []
id: L11407
statement: |
  For each (p,q,r) in {(9,8,0),(2187,2048,0),(243,128,106)},
   suppose one fixed positive integer v_0 has an infinite recurrence
   qv_(n+1)=pv_n+r+e_n with binary e_n. Write rho=p/q.
   For the shifted tape a_n=e_(n+1), there are unbounded integers M
   with det(a_(i+j))_(i,j<=M)!=0 and finite integer rational-spanning
   sets B_M of ker_Q(a_(i+j))_(i<M,j<2M) such that
   q^(-M) max_(c in B_M)sum_(j<2M)|c_j|rho^j tends to zero
   along that subsequence. The original v_0 remains unchanged.
status: open
depends_on: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T13:14:01Z
---

# L11407: Native kernel spanning price

[[theory/spine_potential/paid_excursion/_index|..]]

***

No upper bound of the stated strength is proved.
 [[theory/spine_potential/paid_excursion/L11401_native_hankel_kernel_price/_index|The kernel source consumer]] contradicts it at the fixed shifted original
 Z_1=(p-q)v_1+r. Conversely the assertion is vacuous if the three
 positive infinite native sources do not exist. It is therefore equivalent
 to those three exclusions through this consumer and vacuity, not a K
 claim. No converse from those exclusions to L529 is supplied.
 [[theory/spine_potential/paid_excursion/L11395_unbounded_hankel_normal_indices/_index|Unbounded normal indices supply useful ranks]], but no coefficient price.
 [[theory/spine_potential/paid_excursion/L11403_uniform_filtered_binary_kernel_height/_index|Uniform binary height, even with the fixed native cutoff, is false]].

## Verification

The [[research/spine_potential/paid_excursion/paid_ancestry/rational_blocks/evidence/_index|local evidence entry point]] recomputes the exact finite checks and controls. Its finite coverage does not replace the proof or confer independent standing.

## Roadmap

Bound the final independent direction using the unchanged positive binary source, with all source and endpoint costs retained.
The [[research/spine_potential/paid_excursion/paid_ancestry/rational_blocks/kernel_prices|kernel-price argument]] states the remaining implications and failed suppliers.
