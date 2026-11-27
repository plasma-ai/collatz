---
name: research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/word_phases/run_series/charged_modules/growth_counterexample
desc: "Coarse superexponential growth and increasing coefficient ratio do not guarantee a common positive Hankel extension; actual toll structure remains necessary."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/word_phases/run_series/charged_modules/growth_counterexample

***

All new arguments here have author standing. Finite controls do not supply a cofinal estimate or settle L527.

The abstract counterexample is [[theory/g1_tower/L12067_coarse_growth_common_positivity/_index|L12067]].

For tending toll-one words, the previously proved sparse selection gives
common positive coefficient matrices. That conclusion is NOT extended
to all complete words merely from superexponential growth, increasing
B_j/A_j, and log(B_j)/log(A_j) tending to 1. The following exact
counterexample tests that tempting repair.

For real t>=0 let f increase linearly from k to k+1 on each interval
[16^k,2*16^k], and let g make the corresponding increase on
[4*16^k,8*16^k], both constant between their intervals. Equivalently,
each is the sum of its unit ramps, beginning at value 0. Put

    U_j=floor(j f(j)),       V_j=floor(j(g(j)+6)),
    a_j=(3/2)^U_j,           b_j=3^V_j / 2^U_j.

Here a_0=b_0=1. Both sequences are positive and nondecreasing;
log a_j/j and log b_j/j tend to infinity. Also
V_j-U_j=O(j), U_j is of order j log j, so log b_j/log a_j tends
to 1. The ratio b_j/a_j=3^(V_j-U_j) increases: before rounding,
the derivative of j(g(j)+6-f(j)) is at least 3, enough to preserve
monotonicity after taking the two integer parts.

An interval [j,2j] cannot intersect the interiors of an f-ramp and
a g-ramp. Thus at least one of

    U_(2j)=2 U_j,             V_(2j)=2 V_j

holds, while both doubling defects are nonnegative. In the first
case the a-Hankel minor on indices {0,j} is zero. In the second,

    b_(2j)/b_j^2 = 2^[-(U_(2j)-2U_j)] <= 1,

so the b-Hankel minor is nonpositive. There is NO common strictly
positive 2 by 2 section extending the initial index 0. The script
checks 4096 indices using just exact rational ramps and integer
exponents; the displayed argument proves the assertion for all j.

This is an abstract sequence control, not an actual shortcut word.
Although b_j has an integer numerator with denominator 2^U_j, its
prefix toll is 3^V_j and is not shown to have the required actual
joint clock and last-toll structure. No counterexample to H1, to
L12061, or to L527 is claimed. The bounded-ratio TO hypothesis in
the earlier coefficient-positivity argument has not been retained
here. What is false is its proposed replacement by the three coarse
growth properties alone. A complete-word extension must use more
of the actual toll recurrence, or retain a different nonvanishing proof.
