---
name: theory/models_computation/growing_burst_arithmetic/L8205_binary_arc_dictionary
title: "L8205: The signed arc dictionary with its source coset"
desc: "The signed arc dictionary with its source coset."
tags: []
sources: []
id: "L8205"
statement: "Put p=243, q=128, R=115 and r=p/q. Infinite positive integer paths q y_(j+1)=p y_j+R epsilon_j, epsilon_j in {0,1}, y_0=106 mod R, correspond exactly to real eta>0 satisfying 0<||eta r^j||<1/p for every j>=0, with nearest integers M_j, epsilon_j=1[eta r^j-M_j<0], M_0>=1, and q M_0-epsilon_0=106 mod R. The correspondence is y_j=q M_j-epsilon_j and eta=(lim r^(-j)y_j)/q. Such paths are exactly positive literal concatenations of 1101110 and 1110110 after the source-retaining paired normalization x=(36y-251)/115; for existence, any ordinary infinite concatenation enters this chart after one guarded block. No infinite path or exclusion is asserted."
status: "proved"
tier: 0
depends_on: []
created: 2026-10-28T18:30:22Z
updated: 2026-10-28T18:30:22Z
---

# L8205: The signed arc dictionary with its source coset

[[theory/models_computation/growing_burst_arithmetic/_index|..]]

[[theory/models_computation/growing_burst_arithmetic/L8205_binary_arc_dictionary/_proof|_proof]]: The signed arc dictionary with its source coset at its stated scope.

***

Put p=243, q=128, R=115 and r=p/q. Infinite positive integer paths q y_(j+1)=p y_j+R epsilon_j, epsilon_j in {0,1}, y_0=106 mod R, correspond exactly to real eta>0 satisfying 0<||eta r^j||<1/p for every j>=0, with nearest integers M_j, epsilon_j=1[eta r^j-M_j<0], M_0>=1, and q M_0-epsilon_0=106 mod R. The correspondence is y_j=q M_j-epsilon_j and eta=(lim r^(-j)y_j)/q. Such paths are exactly positive literal concatenations of 1101110 and 1110110 after the source-retaining paired normalization x=(36y-251)/115; for existence, any ordinary infinite concatenation enters this chart after one guarded block. No infinite path or exclusion is asserted.

The coset and positivity conditions are part of the equivalence. The combined nearest-integer arc has width 2/243. An available theorem for one closed interval of width 1/243 does not apply to it.

The positive-one ternary carry is used in identifying the paired path with a restricted ceiling orbit. The signed and quinary controls have different affine constants.

This is author-recorded, tier 0. The [proof](_proof.md) has no independent verification or Lean warrant.

## How to verify

Read the proof and run the [[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/native_kernels/growing_prefixes/directional_price/evidence/_index|exact finite replay of the source lifts and controls]]. The finite replay does not establish an unbounded source estimate.

## Roadmap

The stated result has no remaining proof obligation at author standing. The [[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/native_kernels/growing_prefixes/directional_price/_index|directional-price argument]] identifies the unproved source estimate needed for L529 or GE_bin.
