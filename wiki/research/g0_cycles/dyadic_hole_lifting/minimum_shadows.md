---
name: research/g0_cycles/dyadic_hole_lifting/minimum_shadows
desc: "An exact deep minimum-window counterexample and a rational completion construction separate local ordinary shadows from global ordinary closure."
tags: []
sources: []
created: 2026-10-26T21:35:00Z
updated: 2026-10-26T21:42:26Z
---

# research/g0_cycles/dyadic_hole_lifting/minimum_shadows

***

An occupied arithmetic cylinder around a rational cycle's minimum
need not continue to one ordinary integer cycle. This remains true
after retaining all local dyadic binades and the requirement that
every ordinary state in the context is at least the chosen minimum.
[[theory/g0_cycles/L2288_deep_minimum_window_shadow/_index|L2288]] gives
a compact exact counterexample at K=8679,E=13756.

Its unique rational minimum is in (30.9,31). The actual integer 31
has the same 24 past and 30 future steps, all real binade guards,
and local minimality. The depths exceed respectively
min{m:3^m>2K^2}=18 and ceil(log_2 K)=14. The word lies in a far
coprime cell, with 13756*7867-8679*12469=1 and 3^7867<2^12469.
The next actual exponent at 3077 is four, while the word asks for
one. The counterexample therefore identifies a missing global
continuation, not an integer cycle or an all-boundary witness.

## A general finite-context completion

There is an elementary rational completion mechanism behind such
tests. Suppose an ordinary odd path A --p--> n --f--> B has n>1,
nonempty p and f, and every state other than n is strictly above n.
After f, append r exponent-one steps, then one exponent a, then p.
The bridge on its input z is exactly

\[
 G_{r,a}(z)=\frac{3^{r+1}(z+1)-2^{r+1}}{2^{r+a}}.
\]

Choose r tending to infinity and integers a such that
3*(3/2)^r/2^a tends to A/(B+1). Such a sequence exists by density
of the rotation with angle log_2(3/2). An elementary proof suffices:
pigeonhole gives nonzero multiples whose distance to an integer
tends to zero; their positive multiples form a circular mesh with
that spacing, in either direction, and approximate any prescribed
phase. The denominators of these approximations tend to infinity
because the angle is irrational. Irrationality follows from unique
factorization: no positive powers of two and three coincide.

Write the slopes of T_f and T_p as A_f=3^|f|/2^E(f) and
A_p=3^|p|/2^E(p). The slope of the full return tends to

\[
 \lambda_\infty=A_f\frac{A}{B+1}A_p<1.
\]

Indeed B=A_f*n+b_f and n=A_p*A+b_p with b_f,b_p>0,
so A_f*A_p*A/(B+1)<A_f*n/(B+1)<1. The return of n tends to n,
and its affine fixed point therefore tends to n and is positive.
For all sufficiently good approximations its p/f segment shares
every strict real binade guard with the ordinary segment. Those
guards are strict because its integer states are odd and above one,
so none lies on a power-of-two boundary.

The exponent-one bridge increases from near B>n and its last drop
lands near A>n. Consequently the fixed point near n remains the
unique minimum. The new exponent a eventually exceeds all fixed
letters of p and f, and occurs only once, so the word is primitive.
Each positive-word rational fixed point has the literal odd
valuations: its cyclic carry numerators and conductor are odd.
This construction makes a rational cycle close to any such fixed
finite ordinary context. It does not make an ordinary completion.

The construction is not an asymptotic counterexample for every
depth C*log K. Its finite-context quantifier must not be exchanged
with a period-dependent one. L2288 separately checks exactly the
two depth comparisons claimed for its compact word.

## Consequence for the whole sketch

The [[theory/g0_cycles/L2284_guarded_boundary_gluing/_index|all-boundary gluing theorem]]
survives: it assumes sufficiently deep compatibility at every cut.
The witness here occupies only one minimum gate. A full-period
decoder also survives, but it decodes integrality rather than
supplying a strict exclusion.

A repair must control the globally consistent future of one
ordinary source, or select another location or a longer context
adaptively. The [[research/g0_cycles/dyadic_hole_lifting/lowbit_circuits|nonlocal circuit approach]]
asks a different global question and is not refuted by this local
shadow. No finite shadow is evidence for an ordinary closed orbit.
