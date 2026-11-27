---
name: theory/models_computation/growing_burst_arithmetic/L8202_normalized_directional_optimum
title: "L8202: The exact normalized directional optimum"
desc: "The exact normalized directional optimum."
tags: []
sources: []
id: "L8202"
statement: "Use the positive native chart, integer matrix T, kernel K, b=N+1, L>=1 and functionals Gamma and B_Y of L8199. Put w_i=Y_(b-i), u_i=g_(b-i), u^M_i=g_(b+L-i), and D=min_c max_i |u^M_i-(T^t c)_i|/w_i over real c. If Gamma is nonzero on K over Q, the minimum of B_Y(a)/(2^L|Gamma(a)|) over integer a in K with Gamma(a)!=0 is attained by a primitive row and equals 2^(-L) min_(a in K_R,Gamma(a)=1) B_Y(a)=(3/2)^L/D. If Gamma vanishes on K, D=0. All denominators and the full original affine lift are retained; the assertion does not require an integer row with Gamma=1."
status: "proved"
tier: 0
depends_on: ["L8199"]
created: 2026-10-28T18:30:22Z
updated: 2026-10-28T18:30:22Z
---

# L8202: The exact normalized directional optimum

[[theory/models_computation/growing_burst_arithmetic/_index|..]]

[[theory/models_computation/growing_burst_arithmetic/L8202_normalized_directional_optimum/_proof|_proof]]: The exact normalized directional optimum at its stated scope.

***

Use the positive native chart, integer matrix T, kernel K, b=N+1, L>=1 and functionals Gamma and B_Y of L8199. Put w_i=Y_(b-i), u_i=g_(b-i), u^M_i=g_(b+L-i), and D=min_c max_i |u^M_i-(T^t c)_i|/w_i over real c. If Gamma is nonzero on K over Q, the minimum of B_Y(a)/(2^L|Gamma(a)|) over integer a in K with Gamma(a)!=0 is attained by a primitive row and equals 2^(-L) min_(a in K_R,Gamma(a)=1) B_Y(a)=(3/2)^L/D. If Gamma vanishes on K, D=0. All denominators and the full original affine lift are retained; the assertion does not require an integer row with Gamma=1.

**Dependency roles.** [[theory/models_computation/growing_burst_arithmetic/L8199_native_two_functional_consumer/_index|L8199 supplies the chart, kernel and endpoint transport identity]]. Only its finite assertions are consumed. The optimization is finite rational linear algebra and does not use L6000.

The equality rules out a positive denominator-clearance premium for this homogeneous ratio. It does not bound the raw coefficients or the height of a row with a prescribed integer Gamma, and it does not prove L8200.

This is author-recorded, tier 0. The [proof](_proof.md) has no independent verification or Lean warrant.

## How to verify

Read the proof and run the [[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/native_kernels/growing_prefixes/directional_price/evidence/_index|exact finite replay of the source lifts and controls]]. The finite replay does not establish an unbounded source estimate.

## Roadmap

The stated result has no remaining proof obligation at author standing. The [[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/native_kernels/growing_prefixes/directional_price/_index|directional-price argument]] identifies the unproved source estimate needed for L529 or GE_bin.
