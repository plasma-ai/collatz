---
name: research/spine_potential/paid_excursion/offset_admission/tail_controls
title: "Future minima and unbounded offset controls"
desc: "A false lingering count, its corrected future-minimum estimate, and an expanding unbounded-offset word."
tags: []
sources: []
created: 2026-10-30T00:00:00Z
updated: 2026-10-30T00:00:00Z
---

# Future minima and unbounded offset controls

***

## A large tail need not mean many low-coefficient visits

Consider the formal word 1^(2n)0^n(111110)^infinity. All global
coefficients survive: after its initial drop lambda=(9/8)^n>=1,
and each later period multiplies by 243/64. At the peak u=2n,

    t_u=2^n-1+2^n(32/179).

There are only O(n) future even letters with lambda_v<=2lambda_u:
n lie in the immediate drop and only O(n) more precede the periodic
tail's exponential departure from that threshold. Hence no absolute
constant C bounds t_u by C times that count on these formal words.
For n=32, t_u=906238099277/179 and the count is 48.

The evidence separately admits each finite record at its actual least
positive original, checks all selected states and coefficients, and
retains terminal t=32/179. The n=32 record has 204 steps. These
originals vary with n, and no infinite positive source is exhibited.
The counterexample refutes the inference from tail/coefficient data,
not a source-dependent eventual bound using additional admission.

## The complete count keeps the future minimum

On an admitted divergent survivor put M_u=min_(v>=u)x_v. Suppose
the inherited visit estimate is N(X)<=C X^theta, with theta<1.
Counting the states in dyadic intervals above M_u gives

    sum_(v>=u)1/x_v <= C' M_u^(theta-1).

Since x_v/lambda_v<=Gamma, the entire even tail obeys

    t_u <= C' Gamma lambda_u M_u^(theta-1).

Both the complete future and its minimum remain in this estimate.
At a future ladder minimum of lambda, monotonicity of x_v/lambda_v
gives M_u>=x_u, so this implies a sublinear power bound in x_u
after absorbing the resulting small t_u term: substitute
Gamma lambda_u=x_u+1+t_u, and use C' x_u^(theta-1)<1/2 at sufficiently
large x_u to obtain t_u<=2C'(x_u+1)x_u^(theta-1). At other times one
cannot replace M_u by x_u. Even the ladder-minimum estimate is not
a constant bound on t. The input is
[[theory/spine_potential/paid_excursion/L12950_entropy_visit_bound/_index|the retained visit-count bound]],
not an unproved local lingering count.

## Failure of uniform suffix expansion is not slow original growth

[[theory/spine_potential/paid_excursion/L12969_unbounded_offset_expanding_word/_index|The formal burst word]]
1^2 0,1^4 0^2,1^6 0^3,... has
lambda_u^3>=(9/8)^u at every original prefix, while its offsets
at the starts of the even runs exceed 2^j-1. Its carry series is
nonrational. Thus unbounded offsets are compatible with linear
growth of the formal original excursion.

The positive integer 27 first fails this word's admission at time 7,
where it is 161 and the word asks for an even letter. Its first
four blocks have an exact finite lift m=757737883, ending at
2460618167; that lift admits only the stated finite prefix.
An exclusion of unbounded-offset positive survivors must therefore
use additional unchanged-source arithmetic. Neither the formal
example nor the finite lift refutes that native assertion.
