---
name: theory/models_computation/annular_gluing/L5003_unbounded_additive_logarithmic_delay/_proof
title: "Unbounded additive logarithmic delay: proof"
desc: "Author-recorded argument for L5003, with its hypotheses and limits explicit."
tags: []
sources: []
created: 2026-10-26T06:28:43Z
updated: 2026-10-26T06:28:43Z
---

# Unbounded additive logarithmic delay: proof

***

Write S(n)=(3n+1)/2^v2(3n+1) on positive odd integers.

There is an
explicit family whose forced orbit prefix has arbitrarily more than
log2(start) steps, with a surviving final point greater than 1.

Start with N=1, t=v2(5*3^N+1)=4. Given N and this exact t, replace

    N by N+2^(t-2).

The valuation strictly increases. Indeed v2(3^(2^(t-2))-1)=t; this identity
follows by repeated squaring from v2(3^2-1)=3. Adding the two terms of exact
valuation t in

    5*3^(N+2^(t-2))+1
      = (5*3^N+1)+5*3^N*(3^(2^(t-2))-1)

raises the valuation by at least one. Hence t tends to infinity in the lift.

For each such N, put m=5*2^N-1. Its actual word begins with

    1 repeated N-1 times, then 2, then 1 repeated t-2 times.          (23)

Before the 2-step the integer is 10*3^(N-1)-1, and after it the integer is
(5*3^N-1)/2, whose successor-shadow depth is t-1. After the final run of
ones the integer is

    2*3^(t-2)*(5*3^N+1)/2^t - 1 > 1.

Thus the orbit survives N+t-2 steps while log2(m)<N+log2(5). The excess
is greater than t-2-log2(5), and is unbounded. No assumption about the
eventual convergence of these integers is needed. The screen checks the
lift at N=1,5,21,53,117,245,757, with respective t=4,6,7,8,9,11,16;
it checks the forced word directly for N<256 and its exact compressed
integer formula throughout. This family is a subsequence of the
chain 10*2^d-1, with d=N-1 except for the initial N=1 example.

Consequently there is no globally bounded-below unit-descent potential with

    V(n) <= log2(n)+K

for one constant K. Telescoping (23) contradicts such an upper bound. This
does not rule out V(n)<=kappa*log2(n)+K with kappa>1, or a general annular
potential; the coefficient in the proved obstruction is exactly 1.
