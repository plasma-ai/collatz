---
name: theory/g2_divergence/pole_excursions/L4623_conditional_dense_h1_chain/_proof
title: "A return-speed bound implies a real-complete formal H1 companion — argument"
desc: "Exact argument, original guards, controls and scope."
tags: []
sources: []
created: "2026-10-27T08:24:35Z"
updated: 2026-10-27T08:24:40Z
---

# A return-speed bound implies a real-complete formal H1 companion — argument

***

Assume the displayed speed inequality S. L4620 already gives all finite
closed pairs and the boundary input D=12 without S. Put L_r=5r+g_r and
let O_r be their common odd count. The output burst gives O_r>=5r, so

    L_r<=39r/5+12,
    M_r^5=(3^O_r/2^L_r)^5 >= (3^25/2^39)^r/2^60.

The exact positive margin is 3^25=847288609443>549755813888=2^39.
Accumulating blocks r=60,61,... gives boundary multiplier growth
exp(c*r^2+O(r)) for c>0. Any interior prefix loses at most 2^L_r=exp(O(r)),
and each block has O(r) positions. Thus both all-time multipliers tend to
infinity and the sum of all reciprocal multipliers is finite.

Let b_r start the displayed output burst of length 5r. At its end the next
burst gives the score

    K_r=15(r+1)-2g_r >=47r/5-9.

At a point with q ones remaining in the preceding burst, the current and
next burst witnesses give

    D>=max(3q,K_r-2q)>=3K_r/5.

Through the gap the next burst gives at least K_r. Hence the output full
depth tends to infinity at every time. Each full depth is finite: the
possible odd-run lengths, including joined closing tails, are O(r), while
their locations are bounded below by a positive constant times r^2.
Their scores relative to a fixed time therefore tend to minus infinity.
This is actual formal H1, not an infinite-envelope degeneration or merely
failure at one fixed threshold.

For the input, L4620 gives D=12 at every block boundary independently of
the gap lengths, so it is H2. At every paired boundary the same phase phi
holds. Prescribed positive real branch histories remain positive. Finite
reciprocal-multiplier sums give their finite real completions; boundary
phase and equal weights give kappa_y=(49/64)*kappa_x.

Every finite closed concatenation has the original positive integer lifts
proved in L4620. An arbitrary finite prefix is extended to such a boundary.
Those realizers can change with the prefix. No compactness principle here
makes their2-adic limit one positive ordinary integer. Thus the conditional
construction would refute a formal real-completion-to-H2 transfer principle,
not the ordinary Collatz target.

S itself is unproved. The exact two-family formulation in L4621 and the
finite tests for r=1..1000 do not imply it. A more general sufficient bound
is g_r<=c*r+C with c<5*(log2(3)-1); the same growth and depth proof applies.
No necessity of this sufficient condition is asserted.
