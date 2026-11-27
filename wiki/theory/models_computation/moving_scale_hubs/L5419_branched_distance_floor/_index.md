---
name: theory/models_computation/moving_scale_hubs/L5419_branched_distance_floor
title: "Three inverse branches force entrance-pair distance"
desc: "Three disjoint fertile cones and a two-height pigeonhole give a direct boxed predecessor lower bound for the complete masked distance."
id: "L5419"
statement: "Use Z(A) from L5418, theta=41/64, c=236623599/222935164968095780060, C0=2^40, and B0=9330. For a positive odd integer w not divisible by 3, choose e0 in {1,...,6} with 2^e0 w=7 mod 9, set r_i=(2^(e0+6i)w-1)/3 for i=0,1,2, R0=max_i r_i, and delta0=min_i 2^(-floor(log_2 r_i)). If A>=4 is dyadic, X=(A/2-1)/C0>=64R0, and w reaches 4A, then Z(A)+Z(2A)>=delta0*[c(X/R0)^theta/(B0*(2+floor(log_2 X)))]^2. Consequently an eventual dyadic upper bound Z(A)=O(A^beta) for any beta<41/32 implies boundedness of every positive integer Collatz orbit."
status: "proved"
tier: 0
depends_on: ["L5400", "L5416", "L5418"]
created: "2026-10-26T20:59:22Z"
updated: 2026-10-26T21:08:04Z
---

# Three inverse branches force entrance-pair distance

[[theory/models_computation/moving_scale_hubs/_index|..]]

[[theory/models_computation/moving_scale_hubs/L5419_branched_distance_floor/_proof|_proof]]: Exact argument, quantifiers, and limitations for the claim.

***

The distance removes the common suffix, yet each of two disjoint predecessor
cones still pays a fixed positive incoming cost. Three cones ensure that
two substantial populations land at the same one of the two available heights.

**Dependency roles.**
[[theory/models_computation/moving_scale_hubs/L5400_boxed_predecessor_exit_floor/_index|The boxed floor]]
supplies distinct predecessors of each fertile root.
[[theory/models_computation/moving_scale_hubs/L5416_unit_entrance_cap/_index|The supported unit-entrance construction]]
places them at the two heights with explicit multiplicity control.
[[theory/models_computation/moving_scale_hubs/L5418_exit_pair_distance/_index|The complete pair-distance definition]]
supplies the positive cost on the two separate incoming arms.

For a fixed hypothetical unbounded orbit, the lower bound is
\(c_w A^{41/32}/(\log A)^2\) with \(c_w>0\). A cofinal
adjacent-pair little-o estimate at that normalization also suffices.
The concrete
[[theory/models_computation/moving_scale_hubs/L5420_masked_cut_bound/_index|masked upper estimate]]
remains open; no strict weakness relative to boundedness is asserted.

The proof also gives an exact obstruction to deleting the upper-exit mask:
the bounded basin of \(1\), with roots \(5,341,21845\), already has the
same order of unmasked distance pressure.

## How to verify

The proof is in [_proof.md](_proof.md). The
[[research/models_computation/moving_scale_hubs/evidence/_index|shared evidence]]
recomputes the finite witnesses and exact arithmetic. From the repository root:

~~~sh
uv run --no-sync python wiki/research/models_computation/moving_scale_hubs/evidence/main.py
~~~

The computations do not establish an asymptotic upper bound or an independent
verification tier.

## Roadmap

No mathematical obligation remains in the stated reduction. It is
author-recorded, tier 0; independent verification is not claimed.
