---
name: theory/g2_divergence/L1018_bounded_repetition_formal_h2/_proof
title: Proof of formal H2 tapes with bounded repetition score
desc: "A nonempty class of aperiodic depth-two-or-three tapes has exponential multiplier growth and every raw repetition score below sixty. This refutes a formal H2 repetition supplier, not integer-orbit exclusion."
tags: []
sources: []
created: 2026-10-24T23:20:58Z
updated: 2026-10-24T23:20:58Z
---

# Proof of formal H2 tapes with bounded repetition score

***

Use the conventions of [[theory/g2_divergence/L1018_bounded_repetition_formal_h2/_index|the precise statement]].

Give the block choices the independent fair product measure. For any
parity prefix and any prescribed continuation of L bits, its conditional
probability is at most

```text
4*2^(-L/4).                                             (1)
```

To prove this, also reveal the block currently being read if its choice
is not yet known. At most four of the L bits are thereby fixed. Each
subsequent full block, of length at most four, fixes one fresh fair
choice. There are at least `floor(L/4)-1` such blocks, with zero as
the lower cutoff. The probability is at most
`2^(-max(0,floor(L/4)-1))<=4*2^(-L/4)`. Averaging over the current
block preserves the bound. No independence of overlapping repetitions
is assumed.

Write `gamma=log_2(3/2)` and `J=kp-p log_2 3-a gamma`.
Conditional on the first a+p bits, repetition prescribes the next
`L=(k-1)p` bits. The condition J>=K means `L>=K+gamma(a+p)`.
Let `r=2^(-1/4)` and `q=2^(-gamma/4)`. Summing the geometric tail
over the permitted k, then the nonnegative a and positive p, gives

```text
Pr(some repetition has J>=K)
 <= [4/(1-r)] [q/(1-q)^2] 2^(-K/4)
 < 8192*2^(-K/4).                                      (2)
```

For the first sum, permitted L values are spaced by p>=1, so their
ratio is at most r; using the threshold as the first value only
increases the upper bound. For the second sum,
`sum_(a>=0,p>=1)q^(a+p)=q/(1-q)^2`. The numerical constant follows
from exact rational inequalities `(8/7)^4<2` and
`(16/15)^4<3/2`, which give r<7/8 and q<15/16.
At K=60 the upper bound is strictly below 1/4.

Thus a class of probability greater than 3/4 has every J<60. It is
also specified exactly by excluding every repetition satisfying
`2^(kp+a-60)>=3^(a+p)`. This defines a nonempty class without claiming
an explicit computable member. A negative exponent on the left makes
that inequality impossible.

Bounded J rules out an eventually periodic tail, because one could
then hold a,p fixed and let k tend to infinity. It forces infinitely
many depth-three blocks, because an eventual all-depth-two tail is
periodic. Every depth-three start is present-dominated: all future
depths are at most three, so `3d_(t+u)-2u<=9=3d_t`.

Each complete block multiplies P by either 9/8 or 27/16. At most
four bits occur per block, and every partial block multiplier is
bounded below by a positive constant. Hence P grows exponentially.
It follows directly that formal `P_t(1+S_t)->infinity` for the
nonnegative ordinary seed sum S_t, and that the displayed even-deposit
series `sum 1/P_t` over even positions converges.

## Scope of the refutation

The false implication is that aperiodic formal DIV*/H2 forces an
unbounded raw repetition score J. No density estimate is applied to
positive integer seeds. A member of this formal countermodel class
need not be an integer orbit. Large odd content in a periodic or
joint determinant form can reduce primitive height beyond the crude
repetition estimate; (2) says nothing against that possible repair.

For the 3x-1 control, the parity probability calculation is unchanged;
it supplies no sign claim. The same positional model for 5x+1 also
has exponential multiplier growth, with a different arithmetic size
threshold. Known control cycles fail the aperiodicity and bounded-J
conditions, so they do not refute the theorem. ∎
