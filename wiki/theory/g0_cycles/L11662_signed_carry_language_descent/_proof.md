---
name: theory/g0_cycles/L11662_signed_carry_language_descent/_proof
desc: "Exact argument and limitations of L11662."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# theory/g0_cycles/L11662_signed_carry_language_descent/_proof

***

## Word convention and literal admission

For a positive exponent word W=(e_j) of length K and sum A put

    P_j=sum_(i<j) e_i,
    C(W)=sum_(j=0)^(K-1) 3^(K-1-j)2^P_j,
    D=2^A-3^K.

At forcing d the branch composition is (3^K X+dC(W))/2^A. Its fixed
point is dC(W)/D. For D>0, every rotated fixed point is positive. Its
entire orbit is an odd integer orbit exactly when

    q(W)=D/gcd(D,C(W)) divides the positive odd integer d.

Indeed 2^e C(next W)=3C(W)+D; the numerator carry is odd, D is odd
and prime to 3, and the denominators of all rotations are equal. This
also proves that the prescribed exponents are the exact odd valuations.

## Eight-state certificate

A state (a,b,c) denotes 2^a X-2^b Y=cd, with min(a,b)=0. If the two
letters are e,f, the next normalized state is

    t=min(a+e,b+f),
    (a+e-t,b+f-t,(3c+2^a-2^b)/2^t).

The following eleven edges use eight distinct states. Each is an exact
integer identity; the three loops may be traversed the indicated number
of times.

| State | Letters e/f | Next state | Multiplicity |
| --- | --- | --- | --- |
| (0,2,-1) | 1/1 | (0,2,-3) | 1 |
| (0,2,-3) | 2/2 | (0,2,-3) | u |
| (0,2,-3) | 2/3 | (0,3,-3) | 1 |
| (0,3,-3) | 5/1 | (1,0,-1) | 1 |
| (1,0,-1) | 1/1 | (1,0,-1) | v |
| (1,0,-1) | 4/1 | (4,0,-1) | 1 |
| (4,0,-1) | 1/2 | (3,0,3) | 1 |
| (3,0,3) | 1/5 | (0,1,1) | 1 |
| (0,1,1) | 1/1 | (0,1,1) | w |
| (0,1,1) | 1/3 | (0,3,1) | 1 |
| (0,3,1) | 2/1 | (0,2,-1) | 1 |

Reading the source and target columns gives the stated words, with
K=u+v+w+8 and A=2u+v+w+17. Returning to (0,2,-1) conjugates their
whole affine maps by X=4Y-d. Comparison of constants proves
4C(T)-C(S)=D. Concatenating any number of these paths preserves this
conjugacy, without requiring a positive determinant for individual blocks.
Only the determinant of the whole cyclic word must be positive.

Since D is odd, gcd(D,C(T))=gcd(D,C(S)). Thus every prime power of the
conductor agrees, in both directions. At any admitting forcing the initial
rows are Y=(X+d)/4 and X=4Y-d; all remaining forward and inverse rows
are the displayed states. Both words' positive fixed-point formulas prove
positivity and closure of the complete integer orbits. This is stronger
than matching their anchor congruences.

## Strict maximum

For d>0 an edge of exponent at least 2 sends x to at most max(x,d).
An exponent-one edge increases every positive x. In each target block
there are three maximal runs of ones; the first crosses the preceding
block boundary. Their endpoint values are, from the state table,

    Q1=(X_1+3d)/4,   Q2=16U+d,   Q3=(V-d)/2,

where U is the source phase just after exponent 4, V is the matched
source phase at the end of the third target run, and X_1 is the matched
phase just after the first exponent of the block. The source then has
w+3 consecutive ones after U, ending at

    P=gamma(U+d)-d,   gamma=(3/2)^(w+3)>16.

The guard follows from 3^7>16*2^7. In particular
P-Q2=(gamma-16)U+(gamma-2)d>0. If M is the maximum over the whole source,
then M>=P>Q2>d, Q1< M and Q3< M. This holds for every block. No
intervening edge of exponent at least 2 can create a larger target value
than these endpoints or d. Hence max(T)<M globally.

Removing the guard is false: (u,v,w)=(0,1,0) still has the carry identity
but its source and target maxima are respectively
1100621/242461 and 1256525/242461.

## Primitive rank and scale

Each single block has a unique letter 5, so both single-block words are
primitive. In an arbitrary concatenation whose original source is primitive
of length K, the actual target period divides K. It exceeds 1 because the
target word contains both 1 and 5. A proper period pays the first coordinate
of rank; otherwise the strict maximum pays the second. No rank credit is
assigned to a repeated source presentation.

For every positive word, every rotated carry is at least 3^K-2^K, because
its j-th prefix has sum at least j. Writing Lambda=A log 2-K log 3>0 gives

    min(x_j)>= (1-(2/3)^K)/(exp(Lambda)-1)

in unit-forcing rational coordinates. Upper continued-fraction approximants
to the irrational log_2(3) have K tending to infinity and Lambda tending
to zero. For one block set u=A-K-9, v=0, w=2K-A+1. These obey the
constraints for sufficiently large approximants; both minima tend to infinity.

For unboundedly many blocks take m=floor(sqrt K), for large enough K, and
set total u=A-K-9m, total v=1, total w=2K-A+m-1. Give m-1 blocks
parameters (0,0,4), and put the remaining u,w and the sole v=1 in one
block. Its w is at least 4 for large K. The unique cyclic occurrence of
5,1,4 makes the source primitive. There are at least m distinct runs, and
the same lower bound gives unbounded normalized minimum in both words.
These are rational families; no assertion that their conductor is 1 is made.

## Scope and controls

The rule is a finite transducer relation with loops, or a parser with
lookahead. It is not asserted to be a deterministic letterwise substitution.
Its seed at a block boundary is also (X_1-X_0)/2; a genuinely quadratic
seed is unnecessary. Its new content is literal target realization and the
maximum guard on the stated language.

The table uses multiplier 3. For multiplier 5 its first transition has
carry -4 rather than -3 and the table fails. Positive d and D enter the
positivity and maximum proof. At d=-1 the displayed D>0 words have
negative fixed points, so this does not exclude positive 3x-1 cycles or
their negative unit-forcing counterparts. Changed forcing remains its exact
d throughout. No assertion of ordinary source coverage is made.
