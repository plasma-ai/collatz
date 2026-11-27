---
name: theory/g0_cycles/L10602_integral_clock_relaxation/_proof
desc: "Integral clock and forcing coordinates do not replace individual powers of two: an ordinary multiplier-five control has no admitted strict-rank binary rounding."
tags: []
sources: []
created: 2026-10-28T23:11:44Z
updated: 2026-10-28T23:11:44Z
---

# theory/g0_cycles/L10602_integral_clock_relaxation/_proof

***

Since c is odd and greater than one, it is strictly between consecutive
powers of two. Thus z is strictly between zero and one. Direct substitution
gives q'_i=c2^h_i and r'_i=c2^h_i y_i. These are integers and satisfy
the original clock equations. The scalar return formula gives
D r'_0=b sum W_i q'_i, so the asserted divisibility holds. Dividing
r' by q' cancels the same c and recovers y. Common scaling preserves
the strict maximum inequalities and all exponent ratios.

For the finite control, D=2^7-5^3=3. The exact clock rows are

    2*154-5*61=3,
    8*97-5*154=6,
    8*61-5*97=3.

The carry weights are (25,10,16), so sum W_iq'_i=183, divisible by
three. At a binary corner the forcing is
q_i(1-z_i/2), with q=(4,8,4). Checking the eight corners gives positive
word exponents in each case. Their carries modulo three vanish exactly
for z=010 and z=101. Their words are 133 and 313, and scalar closure
gives rotations of (17,43,27). Both have maximum 43. The fractional
point decodes to (61,77,97)/3, a strict rational descent with no such
binary rounding.

This distinguishes integral clock coordinates from an odd integer target:
the clock normalization must consist of individual powers of two.
The counterexample is an ordinary multiplier-five control, not an ordinary
positive unit Collatz cycle. A theorem using that unit condition remains
open and is not contradicted here.
