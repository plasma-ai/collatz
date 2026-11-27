---
name: theory/models_computation/growing_burst_arithmetic/L8200_native_bounded_directional_price
title: "L8200: Bounded directional price on one native source"
desc: "Bounded directional price on one native source."
tags: []
sources: []
id: "L8200"
statement: "For every positive ordinary integer n_0 and its native Collatz shortcut orbit, there exist a finite C(n_0)>0 and an unbounded increasing sequence of integers N_t>=2 with N_(t+1)<=5N_t/4 such that, writing L_t=floor(3N_t/4), M_t=N_t+L_t+1 and using the chart, kernel K_t, and functionals s,Gamma,B_Y of L8199, every sufficiently large selected scale has either rank_Q((Gamma,s)|K_t)<=1 or an actual integer a in K_t with Gamma(a)!=0 and B_Y(a)<=C(n_0)2^L_t|Gamma(a)|. The integer row is evaluated through the full original affine lift of L8197; no unpriced projection or separately chosen source is substituted."
status: "open"
depends_on: []
created: "2026-10-28T00:00:00Z"
updated: 2026-10-28T18:30:22Z
---

# L8200: Bounded directional price on one native source

[[theory/models_computation/growing_burst_arithmetic/_index|..]]

***

For every positive ordinary integer n_0 and its native Collatz shortcut orbit, there exist a finite C(n_0)>0 and an unbounded increasing sequence of integers N_t>=2 with N_(t+1)<=5N_t/4 such that, writing L_t=floor(3N_t/4), M_t=N_t+L_t+1 and using the chart, kernel K_t, and functionals s,Gamma,B_Y of L8199, every sufficiently large selected scale has either rank_Q((Gamma,s)|K_t)<=1 or an actual integer a in K_t with Gamma(a)!=0 and B_Y(a)<=C(n_0)2^L_t|Gamma(a)|. The integer row is evaluated through the full original affine lift of L8197; no unpriced projection or separately chosen source is substituted.

This is the missing arithmetic assertion (BQ). The source-zero condition s(a)=0 and a primitive quotient generator are not required. Its sufficient consumer is [[theory/models_computation/growing_burst_arithmetic/L8199_native_two_functional_consumer/_index|L8199, which would exclude divergent originals if this estimate held]]. The real-only analogue is false, while the statement for one ordinary native source is neither proved nor refuted here. Its strict weakness relative to L529 is unknown.

This is an open statement; no proof or refutation is recorded.

## How to verify

Read the exact hypotheses and argument. The [[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/native_kernels/growing_prefixes/evidence/_index|shared finite replay]] checks the retained witnesses and controls with integers and rational numbers; it does not establish any unbounded source estimate. Run its documented command from the repository root.

## Roadmap

The missing estimate is discussed in the [[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/native_kernels/growing_prefixes/_index|same-source growing-prefix sketch]].

The [[theory/models_computation/growing_burst_arithmetic/L8202_normalized_directional_optimum/_index|exact optimization in L8202]] rewrites the price branch as the lower bound D_N>=(3/2)^L/C(n_0) for its native weighted row-space distance. Clearing denominators does not change that normalized optimum. [[theory/models_computation/growing_burst_arithmetic/L8203_cyclicity_and_bounded_price/_index|L8203 proves sourcewise equivalence with eventual cyclicity, conditional on L6000 in the direction from BQ]]. The unqualified source estimate remains open, and no strict-weakness or independent keystone ruling is asserted.
