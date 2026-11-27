---
name: theory/spine_potential/paid_excursion/L11381_uniform_run_height_consumer/_proof
title: "Argument for L11381"
desc: "The fixed-run arithmetic premise gives source-uniform subexponential log-height growth in the number of runs."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# Argument for L11381

***

The premise is exactly the epsilon=1 fixed-run specialization of
[[theory/models_computation/sparse_transport/L5196_fixed_burst_arithmetic_budget/_index|L5196]],
at its author standing. Its imported fixed-dimensional rational
Subspace Theorem is used through that claim, not reverified here.
Only the quantifier that C_r works for every positive original is
consumed; no estimate uniform in r is assumed.

Put alpha=log2(3/2), B=1+2alpha, and H_i=log2(n_i+1) at an odd
run start. Odd inputs multiply x+1 by 3/2, while even inputs decrease
it. The largest log2(x+1) anywhere in the next r full runs is at most

    H_i+alpha sum k_j <= B H_i+alpha C_r.

Because alpha C_r=(B-1)C_r/2, the shifted quantity H_i+C_r/2
increases by at most a factor B per block. This bounds interior
peaks as well as block endpoints.

Complete the last block along the same ordinary orbit when the
displayed prefix ends partway through it. Every needed run exists:
k=v2(n+1) is finite, and if n+1=2^k v with v odd, the positive
even integer 3^k v-1 has finite two-adic valuation and leads to
another positive odd state. This step uses ordinary positive
integrality; an arbitrary two-adic source does not justify it.
The premise concerns all actual orbits, so crossing coefficient
stopping in that continuation is permitted.

For a prefix meeting R runs this proves

    log2(M+1)<=B^ceil(R/r)[H_0+C_r/2].              (1)

Given eta>0 choose r once so that (log B)/r<=eta. Since H_0>=1,
(1) implies the result with D_eta=B(1+C_r/2).
This order of quantifiers is essential. The actual 1,2 cycle forces
C_r>=r-2, so one cannot replace C_r by a common constant or choose r
as a function of a growing endpoint without further information.

This source-uniform estimate permits ordinary exponential growth
of states. It supplies no native run bound, coefficient stopping or
exclusion of an infinite survivor. Reflection does not authorize
using L5196 for a different signed map, and native five has a
different multiplier.
