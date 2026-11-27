---
name: theory/models_computation/sparse_transport/L5159_all_clock_ternary_reserve/_proof
title: "Proof: an all-clock ternary reserve"
desc: "An original ternary congruence excludes every smaller positive ancestor through its odd-letter reserve, including interior burst roots."
tags: []
sources: []
created: 2026-10-26T19:30:00Z
updated: 2026-10-26T19:30:00Z
---

# Proof: an all-clock ternary reserve

***

Reverse the given literal word. At reverse clock r, with q_r odd
letters, write its positive integer value as

\[
p_r=\alpha_rt-c_r,\qquad
\alpha_r=2^{r-i}3^{i-q_r},\qquad c_0=1.
\]

The inverse branches E and O send (alpha,c) respectively to
(2alpha,2c) and (2alpha/3,(2c+1)/3). Hence c_r>=1. Put
p_r^*=2alpha_r-c_r. Since q_r<=i+D and 3^D divides t-2,
alpha_r(t-2) has reduced denominator prime to three. The equality
p_r^*=p_r-alpha_r(t-2) shows the same for p_r^*.

For r<=i, the all-O comparison gives

\[
p_r^*\ge 2(3/2)^{i-r}-1\ge1.
\]

Indeed the initial value is 2(3/2)^i-1, and O(z)=(2z-1)/3 is
the smaller of the two increasing inverse branches on positive inputs.
This comparison stays positive through clock i. At that clock the
powers of two in the denominator of alpha have cleared, and c has only
powers of three in its denominator. Thus p_i^* has only a possible
three-power denominator, already ruled out: it is a positive integer.
The same denominator argument applies at every later clock. An integral
inverse O of a positive integer is positive; inverse E is positive too.
Consequently p_r^*>=1 throughout, including when the word ends before i.

Since 2alpha_r=p_r^*+c_r>=2, alpha_r>=1. At the endpoint,

\[
p=\alpha(t-2)+p^*\ge t-1.
\]

Only integrality and this positive comparison were used; the formal
point t=2 need not have a positive literal forward itinerary.

For the sparse endpoint R=(3^j v-1)/2 in the core, R=1 mod 3.
A nonempty inverse word from R must start with E, reaching 3^j v-1,
since inverse O is not integral at R. Apply the result with i=j.
The empty word is also not smaller. This proves the second conclusion.

A finite catalogue of inverse heads at roots n_i, with bounded q-i,
cannot supply a smaller source on sufficiently deep cylinders
2^j v=2 mod 3^D. At q=i+D+1, alpha(t-2) may have a denominator
three, so the proof's ordinary-integer comparison no longer applies.
That fractional crossing is outside the theorem. The argument concerns
one positive integer at every step; replacing it by an arbitrary
3-adic point would lose the positivity conclusion.
