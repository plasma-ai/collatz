---
name: theory/g0_cycles/L13131_signed_local_time_bounds/_proof
desc: "Weighted local time has different valid bounds for positive and negative forcing."
tags: []
sources: []
created: 2026-10-30T00:00:00Z
updated: 2026-10-30T00:00:00Z
---

# theory/g0_cycles/L13131_signed_local_time_bounds/_proof

***

For u>=0,

    2u/(2+u)<=log(1+u)<=u.

The left inequality holds at zero and its derivative difference is
u^2/((1+u)(2+u)^2)>=0. Apply this with u_i=1/(m x_i)<=1/(m z).
Summing the upper bound gives Lambda<=S/(m z). Summing the lower
bound gives Lambda>=S/(m z+1/2). Rearrangement proves both positive
forcing inequalities, without a minimum-size assumption.

For negative forcing a positive literal row m x_i-1=2^a_i x_(i+1)
forces x_i>1/m. Put u_i=1/(m x_i)<1. The elementary inequalities

    u<=-log(1-u)<=u/(1-u)

and u_i<=1/(m z) give S/(m z)<=|Lambda|<=S/(m z-1), proving
the signed statement. These inequalities do not require integer phases;
that limitation matters when seeking an ordinary-source selector.

## False extensions and the missing localization

The proposed positive upper bound m z Lambda/(1-1/(2m z)) is not
valid without its denominator being positive. The rational one-letter
3x+1 word (4) has x=z=1/13, S=1 and Lambda=log(16/3); that
expression is negative. The proved upper bound above remains valid.
Nor can absolute Lambda transplant the positive lower bound to negative
forcing: on the 3x-1 cycle (5,7), S=12/7<15 log(9/8).
The cycle through 17 is retained as a further control.

Let n(t)=#{i:x_i<=t z}, t>=1. Exact integration gives
S=integral_1^infinity n(t)dt/t^2. For c>1, using each summand's upper
bound inside and outside [z,cz] yields
n(c)>=max(0,(cS-K)/(c-1)). A weighted S alone does not force many
phases in [z,2z]. For the native selector counterexample, S is about
20.5708 but only nine phases lie there. Local integer paths also leave
considerable capacity: the [[research/g0_cycles/nonaffine_words/source_selection/continuation/local_tests|retained finite window test]] has 7880 distinct forward windows at floor 330750. They are separate
paths, not a single closed orbit. Source-conditioned cyclic correlation
remains the missing input; neither density nor local availability fills it.

The numerical replay checks one-letter rational words (2) through (14),
the false-bound witness, both negative controls and the 5x+1 controls.
Decimal evaluations are supplementary calibration, not proof of the
analytic inequalities. The proofs above establish the infinite statements.
