---
name: research/g0_cycles/dyadic_hole_lifting/actual_transport/low_responses
desc: "Conditional LOW avoidance by complete affine permutation responses, with actual carriers and fixed-dimensional S-unit hypotheses."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-12-04T04:12:38Z
---

# research/g0_cycles/dyadic_hole_lifting/actual_transport/low_responses

***

This is an author argument. The external S-unit bounds and the uniform
carrier event below are hypotheses, not accepted source proofs. It proves
rarity on the rational BOD law only. The target remains L526; no integer
full-return supplier is deduced.

[[theory/g0_cycles/L10885_conditional_low_response_avoidance/_index|L10885 records the conditional statement]].
Use [[research/g0_cycles/dyadic_hole_lifting/actual_transport/conventions|the actual BOD conventions]] throughout.

[[theory/g0_cycles/L10885_conditional_low_response_avoidance/_proof|The proof page of L10885]] holds the exact statement with its three inputs and the whole argument: the deterministic height scale, the complete affine response (D), the adaptive coefficients with the slope floor (F), the long-gap response and the uniform union. Under those inputs it proves that a distinct close normalized gap between two nonaligned LOW members has probability o(1).

## Before-support correction and controls

For a free block beginning at r with r+4<=a, the correct response is

    Delta Z = Lambda*(P/rho)*mu_(r+4,a)*Delta d_B,
    d_B in {228,147,93,57}/32.

The factor 1/rho is essential. The formula with P alone is false. On
the K17,E27 word (3111)^4 followed by 3, take the actual pair forms
T1=x4-x5, u1=1/6 and T2=x5-x6, u2=-1/24. The frozen combined recipe
is gamma=(1/6,-1/8,-1/24) at labels 4,5,6. Replacing the first block
3111 by 1311 changes its value by -10911744/5077565. The formula
omitting 1/rho gives -43003674279/20797706240 instead. Their ratio is
1/rho, with rho=129140163/134217728. LOW's proof above does not use
this before-support run.

The generic qx+c identity has P_c=c*q^(K-1)/(2^E-q^K) and
w=Lambda P_c+(c/q)Lambda_>k. It holds on the native 3x-1 cycles through
5 and 17 and 5x+1 cycles through 13 and 17. Their shifts remain x-1
and x+1/3. The BOD probability argument is absent for a fixed word;
these identities alone are not cycle exclusion.

## Exact tests and remaining gap

`affine_responses.py` reconstructs full cyclic numerators and all 51 retained
LOW/nonperiodic comparisons, including K15601, with 102 single-form
identities and 624 exact permutation predictions. `tagged_expansion.py`
checks 641 unit tags on 57 examples, including the six retained large
primitive-divisor comparisons, and 168 separated deletion cuts.
`wrapped_responses.py` checks first strict pair/triangle examples at
K306 and K15601, the retained long-return comparison, and the exact
closing relation. `response_controls.py` checks 28 pair identities on
the four native cycles. These tests do not verify either external input
or the asymptotic carrier theorem.

Long-terminal B-G2 remains outside the LOW proof: the adaptive dimension
or the projective-height allowance can grow with K. The [[research/g0_cycles/dyadic_hole_lifting/actual_transport/wrapped_packets|binary-packet lemma]] and
[[research/g0_cycles/dyadic_hole_lifting/actual_transport/quiet_clusters|quiet-cluster reductions]] pay specified
long-arc subcases; they do not give a whole long-arc exclusion. Unmatched aligned
gaps and simultaneous family assembly remain open. The original
integer full-return supplier remains open, with no recognized external
open-problem implication known beyond its equivalence to L526 itself.
